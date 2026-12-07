"""Empacota agregados auditáveis para a publicação, sem dados brutos ou imagens."""
import csv
import hashlib
import json
import math
from collections import Counter, defaultdict

import duckdb

from src.auditoria import ROOT
from src.eda import indicadores, consultar

VERSAO = "0.1.0"

def ler_json(p):
    return json.loads(p.read_text(encoding="utf-8"))

def gravar_json(p, valor):
    p.write_text(json.dumps(valor, ensure_ascii=False, indent=2, allow_nan=False)+"\n", encoding="utf-8")

def ler_csv(p):
    with p.open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))

def validar_publicacao(especies, geracoes, lorenz, resumo, esperado):
    """Bloqueia publicação de agregados inconsistentes."""
    ids = {x["id_pokedex"] for x in especies}
    if len(ids) != len(especies) or len(ids) != esperado["dim_especie"]:
        raise ValueError("Universo de espécies divergente")
    if sum(x["representacoes"] for x in especies) != esperado["ponte_carta_especie"]:
        raise ValueError("Incidências divergentes")
    if sum(x["especies"] for x in geracoes) != len(ids):
        raise ValueError("Universo por geração divergente")
    if sum(x["representacoes"] for x in geracoes) != resumo["incidencias"]:
        raise ValueError("Incidências por geração divergentes")
    if not math.isclose(sum(x["representacoes_fracionarias"] for x in especies),
                        esperado["fato_carta"], abs_tol=1e-8):
        raise ValueError("Pesos fracionários divergentes")
    if not math.isclose(sum(x["iri"] for x in especies)/len(especies),1,abs_tol=1e-12):
        raise ValueError("Média IRI divergente")
    if lorenz[0] != {"proporcao_especies":0.0,"proporcao_representacoes":0.0} or lorenz[-1] != {"proporcao_especies":1.0,"proporcao_representacoes":1.0}:
        raise ValueError("Extremos Lorenz inválidos")
    if any(b["proporcao_representacoes"] < a["proporcao_representacoes"]
           for a,b in zip(lorenz,lorenz[1:])):
        raise ValueError("Lorenz não monotônica")

def main():
    saida = ROOT/"outputs"
    silver = ROOT/"data/silver"
    gold = ROOT/"data/gold"
    gold.mkdir(parents=True,exist_ok=True)
    rel = ler_json(saida/"silver_report.json")
    temporal = ler_json(saida/"temporal_report.json")
    eda = ler_json(saida/"eda_report.json")
    cfg = ler_json(ROOT/"config/coortes.json")
    if rel["fontes"] != temporal["fontes"] or rel["fontes"] != eda["fontes"]:
        raise ValueError("Versões das fontes incompatíveis")
    if temporal["sha256_coortes"] != hashlib.sha256((ROOT/"config/coortes.json").read_bytes()).hexdigest():
        raise ValueError("Coortes divergentes")
    with duckdb.connect() as con:
        for a in rel["arquivos"]:
            p = silver/a["arquivo"]
            if hashlib.sha256(p.read_bytes()).hexdigest()!=a["sha256"]:
                raise ValueError("Hash Silver divergente")
            con.read_parquet(str(p)).create_view(p.stem)
        base = consultar(con, """SELECT e.id_pokedex,e.nome,e.geracao,
            count(p.id_carta) AS representacoes,
            coalesce(sum(p.peso_representacao),0) AS representacoes_fracionarias
            FROM dim_especie e LEFT JOIN ponte_carta_especie p USING(id_pokedex)
            GROUP BY e.id_pokedex,e.nome,e.geracao""")
        anual = consultar(con, """SELECT f.ano_lancamento AS ano,p.id_pokedex,
            count(*) AS representacoes
            FROM ponte_carta_especie p JOIN fato_carta f USING(id_carta)
            GROUP BY 1,2 ORDER BY 1,2""")
        raridades = consultar(con, """SELECT raridade,count(*) AS cartas
            FROM fato_carta GROUP BY 1 ORDER BY 2 DESC,1""")
        colecoes = consultar(con, """SELECT c.id_colecao,c.nome,
            count(DISTINCT f.id_carta) AS cartas,count(p.id_pokedex) AS representacoes
            FROM dim_colecao c LEFT JOIN fato_carta f USING(id_colecao)
            LEFT JOIN ponte_carta_especie p USING(id_carta)
            GROUP BY 1,2 ORDER BY 1""")
    especies, geracoes, lorenz, resumo = indicadores(base)
    validar_publicacao(especies,geracoes,lorenz,resumo,rel["contagens"])
    if resumo["incidencias"] != eda["incidencias"] or not math.isclose(resumo["gini"],eda["gini"],abs_tol=1e-12):
        raise ValueError("Reconciliação Gold/EDA falhou")
    if sum(x["representacoes"] for x in anual) != resumo["incidencias"]:
        raise ValueError("Série temporal não reconciliada")
    if sum(x["cartas"] for x in raridades) != rel["contagens"]["fato_carta"]:
        raise ValueError("Inventário de raridades não reconciliado")
    if sum(x["representacoes"] for x in colecoes) != resumo["incidencias"]:
        raise ValueError("Coleções não reconciliadas")
    por_id = {r["id_pokedex"]: r["representacoes"] for r in especies}
    coortes = ler_csv(saida/"temporal_especies.csv")
    sem_promos = ler_csv(saida/"temporal_especies_sem_promos.csv")
    for tabela in (coortes,sem_promos):
        if len(tabela)!=len(por_id) or {int(x["id_pokedex"]) for x in tabela}!=set(por_id):
            raise ValueError("Universo temporal divergente")
    if sum(int(x["representacoes"]) for x in coortes)!=temporal["incidencias_na_janela"]:
        raise ValueError("Contagem temporal divergente")
    sens = temporal["sensibilidade_sem_colecoes_promocionais"]
    if sum(int(x["representacoes"]) for x in sem_promos)!=temporal["incidencias_na_janela"]-sens["incidencias_excluidas"]:
        raise ValueError("Contagem da sensibilidade divergente")
    ajuste = []
    alternativo = {int(x["id_pokedex"]):x for x in sem_promos}
    for x in coortes:
        i=int(x["id_pokedex"])
        y=alternativo[i]
        if int(x["representacoes"])>por_id[i] or int(y["representacoes"])>int(x["representacoes"]):
            raise ValueError("Contagem temporal individual inválida")
        ajuste.append({"id_pokedex":i,"data_coorte":x["data_coorte"],
            "anos_exposicao":float(x["anos_exposicao"]),
            "representacoes":int(x["representacoes"]),"iria_coorte":float(x["iria_coorte"]),
            "iria_sem_antecipacao":float(x["iria_sem_antecipacao"]),
            "representacoes_sem_colecoes_promocionais":int(y["representacoes"]),
            "iria_sem_colecoes_promocionais":float(y["iria_coorte"])})
    principal = {"versao":VERSAO,"data_corte":cfg["corte_inclusivo"],
        "status":"agregado_validado_estruturalmente",
        "universo":"catálogo físico em inglês observado no TCGdex; não é censo certificado",
        "fontes":rel["fontes"],"contagens":rel["contagens"],"resumo":resumo,
        "geracoes":geracoes,"especies":especies,"lorenz":lorenz,"colecoes":colecoes,
        "limitacoes":["Seis divergências de totais oficiais documentadas.",
            "Identificadores originais não revisados semanticamente de forma exaustiva.",
            "Representação não mede popularidade, tiragem ou intenção comercial."],
        "divergencias_catalogo":rel["divergencias_catalogo"]}
    exploratorio = {"versao":VERSAO,"data_corte":cfg["corte_inclusivo"],
        "status":"exploratorio_nao_publicar_como_cronologia_definitiva",
        "avisos":["Datas de coleção não equivalem à data de lançamento de cada carta.",
            "Coortes de jogos são aproximações, não datas individuais verificadas.",
            "O cenário sem promoções usa somente nomes de coleção contendo promo.",
            "2026 possui cobertura parcial; o ajuste não controla a oferta histórica.",
            "A liderança do IRIA é sensível às escolhas metodológicas."],
        "especies":sorted(ajuste,key=lambda x:x["id_pokedex"]),
        "historico_por_especie_data_proxy":anual,"resumo":temporal}
    inventario={"versao":VERSAO,"status":"inventario_sem_classificacao_editorial",
        "raridades":raridades}
    arquivos={"representacao.json":principal,"temporal_exploratorio.json":exploratorio,
        "inventario_raridades.json":inventario}
    manifesto=[]
    for nome,valor in arquivos.items():
        p=gold/nome
        gravar_json(p,valor)
        manifesto.append({"arquivo":nome,"bytes":p.stat().st_size,
            "sha256":hashlib.sha256(p.read_bytes()).hexdigest()})
    resultado={"versao":VERSAO,"data_corte":cfg["corte_inclusivo"],
        "contagens":rel["contagens"],"fontes":rel["fontes"],"arquivos":manifesto,
        "status":"gold_validada_estruturalmente",
        "categorias_raridade":len(raridades),"raridades_sem_valor":sum(x["cartas"] for x in raridades if not x["raridade"])}
    gravar_json(gold/"manifesto.json",resultado)
    gravar_json(saida/"gold_report.json",resultado)
    print(json.dumps(resultado,ensure_ascii=False,indent=2))

if __name__=="__main__":
    main()
