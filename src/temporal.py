"""Investiga recortes recentes e ajuste de exposição por coortes aproximadas."""
import hashlib
import json
import math
from collections import Counter, defaultdict
from datetime import date, timedelta

import duckdb
from src.auditoria import ROOT
from src.eda import consultar, gravar_csv, indicadores

def expandir_coortes(config, ids):
    datas = {}
    for c in config["coortes"]:
        for i in range(c["de"], c["ate"]+1):
            if i in datas:
                raise ValueError("Coorte sobreposta")
            datas[i] = date.fromisoformat(c["data"])
    if set(datas) != set(ids):
        raise ValueError("Coortes não cobrem exatamente as espécies")
    return datas

def intervalo(carta):
    """Data exata da coleção é proxy; ano corrigido permanece um intervalo."""
    if carta["precisao_temporal"] == "ano_corrigido":
        ano = carta["ano_lancamento"]
        return date(ano,1,1), date(ano+1,1,1)
    d = carta["data_colecao_original"]
    if d is None:
        return None
    return d, d+timedelta(days=1)

def contar_janela(especies, eventos, inicio, fim, excluir=()):
    contagem = Counter()
    ambiguos = 0
    for e, lo, hi in eventos:
        if e["id_colecao"] in excluir:
            continue
        if inicio <= lo and hi <= fim:
            contagem[e["id_pokedex"]] += 1
        elif lo < fim and hi > inicio:
            ambiguos += 1
    base = [dict(s,representacoes=contagem[s["id_pokedex"]]) for s in especies]
    ranking, geracoes, _, resumo = indicadores(base)
    return ranking, geracoes, resumo, ambiguos

def ajuste(especies, eventos, datas, inicio, fim):
    por_especie = defaultdict(list)
    for e, lo, hi in eventos:
        por_especie[e["id_pokedex"]].append((lo,hi))
    linhas, antecipacoes = [], []
    for s in especies:
        i = s["id_pokedex"]
        jogo = max(inicio,datas[i])
        obs = por_especie[i]
        anteriores = [(lo,hi) for lo,hi in obs if hi<=jogo]
        cruzam = [(lo,hi) for lo,hi in obs if lo<jogo<hi]
        # Inclui antecipações observadas; início nunca anterior à janela do TCG.
        inicio_ajustado = max(inicio,min([jogo]+[lo for lo,hi in obs]))
        dias = (fim-inicio_ajustado).days
        dias_jogo = (fim-jogo).days
        if min(dias,dias_jogo)<=0:
            raise ValueError("Exposição não positiva")
        r = len(obs)
        r_jogo = sum(lo>=jogo for lo,hi in obs)
        # Sensibilidade sem as antecipações; intervalos ambíguos também excluídos.
        # Coorte de 730 dias: mesma duração, não mesma oferta histórica de cartas.
        fim730 = inicio_ajustado+timedelta(days=730)
        r730 = sum(lo>=inicio_ajustado and hi<=fim730 for lo,hi in obs) if fim730<=fim else None
        ambiguos730 = sum(lo<fim730<hi for lo,hi in obs) if r730 is not None else None
        linhas.append(dict(s,data_coorte=datas[i].isoformat(),inicio_exposicao=inicio_ajustado.isoformat(),
            dias_exposicao=dias,representacoes=r,antecipacoes=len(anteriores),
            ambiguos_estreia=len(cruzam),dias_exposicao_sem_antecipacao=dias_jogo,
            representacoes_sem_antecipacao=r_jogo,representacoes_primeiros_730_dias=r730,
            ambiguos_730_dias=ambiguos730))
        if anteriores or cruzam:
            antecipacoes.append({"id_pokedex":i,"nome":s["nome"],"antecipacoes":len(anteriores),
                "ambiguos":len(cruzam),"inicio_ajustado":inicio_ajustado.isoformat(),"coorte":datas[i].isoformat()})
    taxa = sum(r["representacoes"] for r in linhas)/sum(r["dias_exposicao"] for r in linhas)
    taxa_alt = sum(r["representacoes_sem_antecipacao"] for r in linhas)/sum(r["dias_exposicao_sem_antecipacao"] for r in linhas)
    if taxa<=0 or taxa_alt<=0:
        raise ValueError("Taxa global indefinida")
    for r in linhas:
        r["anos_exposicao"] = r["dias_exposicao"]/365.2425
        r["taxa_anual"] = r["representacoes"]/r["anos_exposicao"]
        r["iria_coorte"] = (r["representacoes"]/r["dias_exposicao"])/taxa
        r["iria_sem_antecipacao"] = (r["representacoes_sem_antecipacao"]/r["dias_exposicao_sem_antecipacao"])/taxa_alt
    ponderada = sum(r["iria_coorte"]*r["dias_exposicao"] for r in linhas)/sum(r["dias_exposicao"] for r in linhas)
    if not math.isclose(ponderada,1,abs_tol=1e-12):
        raise ValueError("Média ponderada IRIA divergente")
    return linhas, antecipacoes

def diagnostico_datas(especies, eventos, datas, inicio):
    """Lista antecipações por carta, sem inferir data individual pela coleção."""
    nomes = {s["id_pokedex"]: s["nome"] for s in especies}
    linhas = []
    for e, lo, hi in eventos:
        estreia = max(inicio,datas[e["id_pokedex"]])
        if lo < estreia:
            linhas.append({"id_pokedex":e["id_pokedex"],"nome":nomes[e["id_pokedex"]],
                "id_carta":e["id_carta"],"nome_carta":e["nome_carta"],
                "id_colecao":e["id_colecao"],"nome_colecao":e["nome_colecao"],
                "data_proxy":lo.isoformat(),"fim_intervalo_exclusivo":hi.isoformat(),
                "data_coorte":estreia.isoformat(),"antecipacao":hi<=estreia,
                "colecao_promocional":e["colecao_promocional"]})
    return sorted(linhas,key=lambda r:(r["id_pokedex"],r["data_proxy"],r["id_carta"]))

def colecao_promocional(nome):
    """Filtro conservador por nome, não uma classificação exaustiva de promoções."""
    return "promo" in nome.casefold()

def main():
    saida = ROOT/"outputs"
    cfg = json.loads((ROOT/"config/coortes.json").read_text())
    inicio = date.fromisoformat(cfg["inicio_janela"])
    fim = date.fromisoformat(cfg["corte_inclusivo"])+timedelta(days=1)
    rel = json.loads((saida/"silver_report.json").read_text())
    with duckdb.connect() as con:
        for a in rel["arquivos"]:
            p = ROOT/"data/silver"/a["arquivo"]
            if hashlib.sha256(p.read_bytes()).hexdigest()!=a["sha256"]:
                raise ValueError("Hash Silver divergente")
            con.read_parquet(str(p)).create_view(p.stem)
        especies = consultar(con,"SELECT id_pokedex,nome,geracao FROM dim_especie ORDER BY id_pokedex")
        registros = consultar(con, """SELECT p.id_pokedex,f.id_carta,f.id_colecao,
            f.data_colecao_original,f.ano_lancamento,f.precisao_temporal,
            f.nome AS nome_carta,c.nome AS nome_colecao
            FROM ponte_carta_especie p JOIN fato_carta f USING(id_carta)
            JOIN dim_colecao c USING(id_colecao)""")
    if len(registros)!=rel["contagens"]["ponte_carta_especie"]:
        raise ValueError("Contagens Silver divergentes")
    datas = expandir_coortes(cfg,[s["id_pokedex"] for s in especies])
    eventos, fora = [], Counter()
    for e in registros:
        e["colecao_promocional"] = colecao_promocional(e["nome_colecao"])
        inter = intervalo(e)
        if inter is None:
            fora["sem_data"] += 1
        elif inter[0]>=fim or inter[1]<=inicio:
            fora["fora_janela"] += 1
        elif inter[0]<inicio or inter[1]>fim:
            fora["intervalo_ambiguo"] += 1
        else:
            eventos.append((e,*inter))
    if len(eventos)+sum(fora.values())!=len(registros):
        raise ValueError("Reconciliação temporal falhou")
    # 2025 e 2026: todas as espécies das coortes já estavam presentes no início.
    janelas = [("2025",date(2025,1,1),date(2026,1,1),()),
               ("2025_sem_unova",date(2025,1,1),date(2026,1,1),cfg["colecoes_tema_unova"]),
               ("2026_parcial",date(2026,1,1),fim,())]
    resumos, gen_janelas, ranks = {}, [], []
    for nome,a,b,excluir in janelas:
        if max(datas.values())>=a:
            raise ValueError("Universo não integralmente elegível")
        rank, gen, resumo, amb = contar_janela(especies,eventos,a,b,excluir)
        resumos[nome] = dict(resumo,ambiguos=amb,geracoes=gen,top10=rank[:10])
        gen_janelas.extend(dict(g,janela=nome) for g in gen)
        ranks.extend(dict(r,janela=nome) for r in rank)
    linhas, antecipacoes = ajuste(especies,eventos,datas,inicio,fim)
    detalhes = diagnostico_datas(especies,eventos,datas,inicio)
    if sum(r["antecipacao"] for r in detalhes) != sum(r["antecipacoes"] for r in linhas):
        raise ValueError("Reconciliação de antecipações falhou")
    sem_promo = [e for e in eventos if not e[0]["colecao_promocional"]]
    linhas_sem_promo, _ = ajuste(especies,sem_promo,datas,inicio,fim)
    excluidas = Counter(e["id_colecao"] for e,lo,hi in eventos if e["colecao_promocional"])
    sens = {}
    for nome,a,b,excluir in janelas:
        _,g,rs,amb = contar_janela(especies,sem_promo,a,b,excluir)
        sens[nome] = {"incidencias":rs["incidencias"],"gini":rs["gini"],
                      "geracoes":g,"ambiguos":amb}
    pikachu_2026 = Counter(e["id_colecao"] for e,lo,hi in eventos
                           if e["id_pokedex"]==25 and lo>=date(2026,1,1) and hi<=fim)
    (saida/"temporal_auditoria_datas.json").write_text(json.dumps(detalhes,ensure_ascii=False,indent=2),encoding="utf-8")
    gravar_csv(saida/"temporal_especies_sem_promos.csv",linhas_sem_promo)
    if sum(r["representacoes"] for r in linhas)!=len(eventos):
        raise ValueError("Reconciliação IRIA falhou")
    geracoes_ajuste = []
    total_r = sum(r["representacoes"] for r in linhas)
    total_d = sum(r["dias_exposicao"] for r in linhas)
    for g in sorted({s["geracao"] for s in especies}):
        grupo = [r for r in linhas if r["geracao"]==g]
        r,d = sum(x["representacoes"] for x in grupo),sum(x["dias_exposicao"] for x in grupo)
        completos = [x for x in grupo if x["representacoes_primeiros_730_dias"] is not None]
        geracoes_ajuste.append({"geracao":g,"especies":len(grupo),"representacoes":r,"dias_exposicao":d,
            "ir_ajustado_coorte":(r/d)/(total_r/total_d),"especies_730_dias":len(completos),
            "media_primeiros_730_dias":sum(x["representacoes_primeiros_730_dias"] for x in completos)/len(completos) if completos else None,
            "ambiguos_730_dias":sum(x["ambiguos_730_dias"] for x in completos)})
    resumo = {"status":cfg["status"],"corte":cfg["corte_inclusivo"],"incidencias_na_janela":len(eventos),
        "fora_da_janela":dict(fora),"janelas":resumos,"geracoes_ajuste":geracoes_ajuste,
        "antecipacoes":sum(r["antecipacoes"] for r in linhas),"especies_com_antecipacao_ou_ambiguidade":len(antecipacoes),
        "sensibilidade_sem_colecoes_promocionais":{"criterio":"nome da coleção contém promo; não exaustivo",
            "colecoes_excluidas":dict(excluidas),"incidencias_excluidas":len(eventos)-len(sem_promo),
            "janelas":sens,"top10_iria":sorted(linhas_sem_promo,key=lambda r:(-r["iria_coorte"],r["id_pokedex"]))[:10]},
        "antecipacoes_por_colecao":dict(Counter(r["id_colecao"] for r in detalhes if r["antecipacao"])),
        "ogerpon_antecipacoes":[r for r in detalhes if r["id_pokedex"]==1017],
        "pikachu_2026_por_colecao":dict(pikachu_2026),
        "top20_iria":sorted(linhas,key=lambda r:(-r["iria_coorte"],r["id_pokedex"]))[:20],
        "pikachu":next(r for r in linhas if r["id_pokedex"]==25),
        "charizard":next(r for r in linhas if r["id_pokedex"]==6),
        "unown":next(r for r in linhas if r["id_pokedex"]==201),
        "fontes":rel["fontes"],"sha256_coortes":hashlib.sha256((ROOT/"config/coortes.json").read_bytes()).hexdigest()}
    for nome,rows in [("temporal_especies",linhas),("temporal_geracoes",gen_janelas),
                      ("temporal_rankings",ranks),("temporal_geracoes_ajuste",geracoes_ajuste)]:
        gravar_csv(saida/f"{nome}.csv",rows)
    (saida/"temporal_antecipacoes.json").write_text(json.dumps(antecipacoes,ensure_ascii=False,indent=2),encoding="utf-8")
    (saida/"temporal_report.json").write_text(json.dumps(resumo,ensure_ascii=False,indent=2),encoding="utf-8")
    print(json.dumps(resumo,ensure_ascii=False,indent=2))

if __name__=="__main__":
    main()
