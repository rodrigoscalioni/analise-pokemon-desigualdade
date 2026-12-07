"""Análise exploratória acumulada; não estima exposição temporal."""
import csv
import hashlib
import json
import math
from collections import defaultdict
from itertools import accumulate

import duckdb

from src.auditoria import ROOT

def indicadores(registros):
    """Calcula índices no universo completo; ranking de competição e cortes com empates."""
    if not registros:
        raise ValueError("Universo vazio")
    n = len(registros)
    total = sum(r["representacoes"] for r in registros)
    if total <= 0:
        raise ValueError("Sem incidências")
    grupos = defaultdict(list)
    for r in registros:
        grupos[r["geracao"]].append(r)
    geracoes = []
    ir_por_g = {}
    for g, grupo in sorted(grupos.items()):
        ng = len(grupo)
        rg = sum(r["representacoes"] for r in grupo)
        ir = (rg / total) / (ng / n)
        ir_por_g[g] = (ir, rg / ng)
        geracoes.append({"geracao": g, "especies": ng, "representacoes": rg,
                         "participacao_especies": ng/n, "participacao_representacoes": rg/total,
                         "ir": ir})
    ranking = []
    anterior = None
    for i, r in enumerate(sorted(registros, key=lambda r: (-r["representacoes"], r["id_pokedex"])), 1):
        v = r["representacoes"]
        if v != anterior:
            posicao = i
        anterior = v
        ir, media_g = ir_por_g[r["geracao"]]
        iri = v / (total/n)
        irg = v/media_g if media_g else None
        if irg is not None and not math.isclose(iri, ir*irg, abs_tol=1e-12):
            raise ValueError("Identidade IRI = IR x IRG violada")
        ranking.append(dict(r, ranking=posicao, iri=iri, irg=irg,
                            participacao=v/total))
    valores = sorted(r["representacoes"] for r in registros)
    lorenz = [{"proporcao_especies":0.0,"proporcao_representacoes":0.0}]
    lorenz += [{"proporcao_especies":i/n,"proporcao_representacoes":s/total}
               for i,s in enumerate(accumulate(valores),1)]
    gini = 2*sum(i*v for i,v in enumerate(valores,1))/(n*total)-(n+1)/n
    gini = max(0.0, min(1.0,gini))
    concentracao = []
    for p in (0.01,0.05,0.10):
        k = math.ceil(n*p)
        limiar = ranking[k-1]["representacoes"]
        empatados = [r for r in ranking if r["representacoes"] >= limiar]
        concentracao.append({"proporcao_alvo":p,"especies_alvo":k,
            "especies_com_empates":len(empatados),"limiar":limiar,
            "participacao_exata":sum(r["representacoes"] for r in ranking[:k])/total,
            "participacao_com_empates":sum(r["representacoes"] for r in empatados)/total})
    if not math.isclose(sum(r["iri"] for r in ranking)/n,1,abs_tol=1e-12):
        raise ValueError("Média IRI divergente")
    return ranking, geracoes, lorenz, {"especies":n,"incidencias":total,"media":total/n,
        "gini":gini,"concentracao":concentracao,"especies_sem_cartas":sum(v==0 for v in valores),
        "mediana": (valores[(n-1)//2]+valores[n//2])/2}

def consultar(con, sql):
    cur = con.execute(sql)
    colunas = [d[0] for d in cur.description]
    return [dict(zip(colunas, r)) for r in cur.fetchall()]

def gravar_csv(p, linhas):
    with p.open("w",encoding="utf-8",newline="") as f:
        w = csv.DictWriter(f,fieldnames=list(linhas[0]))
        w.writeheader()
        w.writerows(linhas)

def main():
    saida = ROOT / "outputs"
    silver = ROOT / "data/silver"
    relatorio = json.loads((saida/"silver_report.json").read_text())
    with duckdb.connect() as con:
        for arquivo in relatorio["arquivos"]:
            p = silver / arquivo["arquivo"]
            if hashlib.sha256(p.read_bytes()).hexdigest()!=arquivo["sha256"]:
                raise ValueError(f"Hash Silver divergente: {p}")
            con.read_parquet(str(p)).create_view(p.stem)
        base = consultar(con, """SELECT e.id_pokedex,e.nome,e.geracao,
            count(p.id_carta) AS representacoes,coalesce(sum(p.peso_representacao),0) AS representacoes_fracionarias
            FROM dim_especie e LEFT JOIN ponte_carta_especie p USING(id_pokedex)
            GROUP BY e.id_pokedex,e.nome,e.geracao""")
        anual = consultar(con, """SELECT f.ano_lancamento AS ano, e.geracao,
            count(*) AS representacoes
            FROM ponte_carta_especie p JOIN fato_carta f USING(id_carta)
            JOIN dim_especie e USING(id_pokedex)
            GROUP BY 1,2 ORDER BY 1,2""")
    ranking, geracoes, lorenz, resumo = indicadores(base)
    if resumo["incidencias"] != relatorio["contagens"]["ponte_carta_especie"] or resumo["especies"] != relatorio["contagens"]["dim_especie"]:
        raise ValueError("Reconciliação EDA/Silver falhou")
    if sum(r["representacoes"] for r in anual)!=resumo["incidencias"]:
        raise ValueError("Reconciliação anual falhou")
    if not math.isclose(sum(r["representacoes_fracionarias"] for r in base),relatorio["contagens"]["fato_carta"],abs_tol=1e-8):
        raise ValueError("Reconciliação fracionária falhou")
    resumo.update({"top20":ranking[:20],"menores20":sorted(ranking,key=lambda r:(r["representacoes"],r["id_pokedex"]))[:20],
                   "geracoes":geracoes,"status":"exploratorio; acumulado sem ajuste temporal",
                   "fontes":relatorio["fontes"],"divergencias_catalogo":relatorio["divergencias_catalogo"]})
    for nome, linhas in [("eda_especies",ranking),("eda_geracoes",geracoes),("eda_lorenz",lorenz),("eda_anual",anual)]:
        gravar_csv(saida/f"{nome}.csv",linhas)
    (saida/"eda_report.json").write_text(json.dumps(resumo,ensure_ascii=False,indent=2),encoding="utf-8")
    print(json.dumps(resumo,ensure_ascii=False,indent=2))

if __name__ == "__main__":
    main()
