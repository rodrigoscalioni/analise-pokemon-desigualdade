"""Extração congelada e auditoria estrutural do catálogo em inglês."""
import csv
import hashlib
import json
import re
import time
from collections import Counter
from datetime import date, datetime, timezone
from pathlib import Path
from urllib.request import urlopen

ROOT = Path(__file__).resolve().parents[1]

def baixar(fonte, caminho, destino, manifesto):
    """Preserva bytes originais e registra a proveniência."""
    url = f"https://raw.githubusercontent.com/{fonte['repo']}/{fonte['commit']}/{caminho}"
    for tentativa in range(3):
        try:
            with urlopen(url, timeout=60) as resposta:
                dados = resposta.read()
            break
        except OSError:
            if tentativa == 2:
                raise
            time.sleep(2 ** tentativa)
    destino.parent.mkdir(parents=True, exist_ok=True)
    destino.write_bytes(dados)
    manifesto.append({"url": url, "arquivo": str(destino.relative_to(ROOT)),
                      "sha256": hashlib.sha256(dados).hexdigest(),
                      "bytes": len(dados)})
    return dados.decode("utf-8-sig")

def auditar(especies, colecoes, cartas_por_colecao):
    """Não imputa identificadores nem elimina registros silenciosamente."""
    ids_especies = {int(e["id"]) for e in especies}
    ids_cartas, chaves = Counter(), Counter()
    ids_colecoes = Counter(c["id"] for c in colecoes)
    problemas, resumo, anos = [], [], Counter()
    categorias, representacoes = Counter(), Counter()
    pokemon = associados = multi = 0
    for c in colecoes:
        cid = c["id"]
        try:
            ano = date.fromisoformat(c["releaseDate"].replace("/", "-")).year
        except (KeyError, ValueError, AttributeError):
            ano = None
            problemas.append({"colecao": cid, "tipo": "data_invalida"})
        cartas = cartas_por_colecao[cid]
        if len(cartas) != c.get("total"):
            problemas.append({"colecao": cid, "tipo": "total_divergente",
                              "declarado": c.get("total"), "observado": len(cartas)})
        n = a = 0
        for carta in cartas:
            ident = carta.get("id")
            ids_cartas[ident] += 1
            numero = carta.get("number")
            chaves[(cid, numero)] += 1
            if not ident or not numero:
                problemas.append({"colecao": cid, "carta": ident, "tipo": "chave_ausente"})
            if not ident or not ident.startswith(cid + "-"):
                problemas.append({"colecao": cid, "carta": ident, "tipo": "id_colecao_inconsistente"})
            categoria = carta.get("supertype", "ausente")
            categorias[categoria] += 1
            if categoria != "Pokémon":
                continue
            pokemon += 1
            n += 1
            dex = carta.get("nationalPokedexNumbers")
            if not isinstance(dex, list) or not dex:
                problemas.append({"carta": ident, "tipo": "dex_ausente"})
                continue
            if any(type(i) is not int or i not in ids_especies for i in dex):
                problemas.append({"carta": ident, "tipo": "dex_invalido", "valores": dex})
                continue
            unicos = set(dex)
            if len(unicos) != len(dex):
                problemas.append({"carta": ident, "tipo": "dex_repetido"})
            associados += 1
            a += 1
            multi += len(unicos) > 1
            representacoes.update(unicos)
            if ano is not None:
                anos[ano] += 1
        resumo.append({"colecao": cid, "ano": ano, "registros": len(cartas),
                       "pokemon": n, "associados": a})
    for tipo, contagens in [("id_carta_duplicado", ids_cartas),
                            ("chave_duplicada", chaves), ("colecao_duplicada", ids_colecoes)]:
        problemas.extend({"tipo": tipo, "chave": k, "quantidade": v}
                         for k, v in contagens.items() if v > 1)
    if len(ids_especies) != len(especies):
        problemas.append({"tipo": "especie_duplicada"})
    return {"especies": len(ids_especies), "colecoes": len(colecoes),
            "registros": sum(categorias.values()), "categorias": dict(categorias),
            "pokemon": pokemon, "associados": associados,
            "cobertura": associados / pokemon if pokemon else None,
            "cartas_multiespecies": multi, "incidencias_provisorias": sum(representacoes.values()),
            "especies_sem_associacao_observada": len(ids_especies - representacoes.keys()),
            "associados_por_ano": dict(sorted(anos.items())),
            "por_colecao": resumo, "problemas": problemas,
            "problemas_por_tipo": dict(Counter(p["tipo"] for p in problemas))}

def main():
    fontes = json.loads((ROOT / "config/fontes.json").read_text())
    bruto = ROOT / "data/bronze"
    saida = ROOT / "outputs"
    saida.mkdir(exist_ok=True)
    manifesto = []
    especies = list(csv.DictReader(baixar(fontes["pokedex"],
        "data/v2/csv/pokemon_species.csv", bruto / "pokedex/pokemon_species.csv", manifesto).splitlines()))
    colecoes = json.loads(baixar(fontes["tcg"], "sets/en.json",
        bruto / "tcg/sets/en.json", manifesto))
    cartas = {}
    for c in colecoes:
        cid = c["id"]
        if not re.fullmatch(r"[a-zA-Z0-9_-]+", cid):
            raise ValueError(f"Identificador de coleção inválido: {cid}")
        caminho = f"cards/en/{cid}.json"
        cartas[cid] = json.loads(baixar(fontes["tcg"], caminho,
            bruto / "tcg" / caminho, manifesto))
    relatorio = auditar(especies, colecoes, cartas)
    relatorio["status"] = "auditoria estrutural; não certifica exatidão semântica nem licença"
    relatorio["extraido_em"] = datetime.now(timezone.utc).isoformat()
    relatorio["fontes"] = fontes
    for nome, valor in [("quality_report.json", relatorio), ("manifesto.json", manifesto)]:
        (saida / nome).write_text(json.dumps(valor, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps({k: v for k, v in relatorio.items()
                      if k not in ("por_colecao", "problemas")}, ensure_ascii=False, indent=2))

if __name__ == "__main__":
    main()
