"""Extração congelada e auditoria estrutural do catálogo em inglês."""
import csv
import hashlib
import json
import subprocess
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
        if c.get("official") is not None and len(cartas) < c["official"]:
            problemas.append({"colecao": cid, "tipo": "abaixo_total_oficial",
                              "declarado": c["official"], "observado": len(cartas)})
        n = a = 0
        for carta in cartas:
            ident = carta.get("id")
            ids_cartas[ident] += 1
            numero = carta.get("localId")
            chaves[(cid, numero)] += 1
            if not ident or not numero:
                problemas.append({"colecao": cid, "carta": ident, "tipo": "chave_ausente"})
            if not ident or not ident.startswith(cid + "-"):
                problemas.append({"colecao": cid, "carta": ident, "tipo": "id_colecao_inconsistente"})
            categoria = carta.get("category", "ausente")
            categorias[categoria] += 1
            if categoria != "Pokemon":
                continue
            pokemon += 1
            n += 1
            dex = carta.get("dexId")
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
            ano_carta = carta.get("ano_corrigido", ano)
            if ano_carta is not None:
                anos[ano_carta] += 1
        resumo.append({"colecao": cid, "ano": ano, "registros": len(cartas),
                       "pokemon": n, "associados": a, "total_oficial": c.get("official")})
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

def candidatos_dex(cartas, nomes):
    """Sugere associações unívocas por nome; nunca modifica a origem."""
    indice = {}
    for linha in nomes:
        if linha["local_language_id"] == "9":
            indice.setdefault(linha["name"].casefold(), set()).add(int(linha["pokemon_species_id"]))
    candidatos = []
    for carta in cartas:
        if carta.get("category") != "Pokemon" or carta.get("dexId"):
            continue
        nome = carta["name"]
        # Primeiro, nome literal; depois, apenas modificadores explícitos.
        busca = nome
        metodo = "nome_exato"
        ids = indice.get(busca.casefold(), set())
        if not ids:
            for prefixo in ("Mega ", "Alolan ", "Galarian ", "Hisuian ", "Paldean "):
                if busca.startswith(prefixo):
                    busca = busca[len(prefixo):]
                    break
            for sufixo in (" ex", " EX", "-GX", " GX", " VMAX", " VSTAR", " V"):
                if busca.endswith(sufixo):
                    busca = busca[:-len(sufixo)]
                    break
            ids = indice.get(busca.casefold(), set())
            metodo = "nome_com_modificador"
        candidatos.append({"carta": carta["id"], "nome": nome, "origem": carta.get("origem"),
                           "dex_candidato": sorted(ids) if len(ids) == 1 else [],
                           "metodo": metodo if len(ids) == 1 else "revisao_manual"})
    return candidatos

def corrigir_catalogo(catalogo, correcoes, especies):
    """Aplica somente correções revisadas, em cópia, sem alterar Bronze."""
    from copy import deepcopy
    resultado = deepcopy(catalogo)
    validos = {int(e["id"]) for e in especies}
    cartas = {c["id"]: c for c in resultado["cartas"]}
    if len(cartas) != len(resultado["cartas"]):
        raise ValueError("IDs de cartas duplicados")
    vistos = set()
    for regra in correcoes["dex"]:
        ident = regra["id"]
        if ident in vistos:
            raise ValueError(f"Correção duplicada: {ident}")
        vistos.add(ident)
        c = cartas[ident]
        if c["name"] != regra["nome"] or c["category"] != "Pokemon" or c.get("dexId"):
            raise ValueError(f"Correção não corresponde à origem: {ident}")
        dex = regra["dexId"]
        if not dex or len(set(dex)) != len(dex) or any(type(i) is not int or i not in validos for i in dex):
            raise ValueError(f"Dex inválido em correção: {ident}")
        c["dexId_original"] = c.get("dexId")
        c["dexId"] = dex
        c["metodo_associacao"] = regra["metodo"]
    for regra in correcoes["ano"]:
        c = cartas[regra["id"]]
        if c["name"] != regra["nome"]:
            raise ValueError("Correção temporal não corresponde à origem")
        c["ano_corrigido"] = regra["ano"]
        c["fonte_ano_corrigido"] = regra["fonte"]
    return resultado

def main():
    fontes = json.loads((ROOT / "config/fontes.json").read_text())
    bruto = ROOT / "data/bronze"
    saida = ROOT / "outputs"
    saida.mkdir(exist_ok=True)
    manifesto = []
    especies = list(csv.DictReader(baixar(fontes["pokedex"],
        "data/v2/csv/pokemon_species.csv", bruto / "pokedex/pokemon_species.csv", manifesto).splitlines()))
    nomes = list(csv.DictReader(baixar(fontes["pokedex"],
        "data/v2/csv/pokemon_species_names.csv", bruto / "pokedex/pokemon_species_names.csv", manifesto).splitlines()))
    # Checkout isolado e fixado no commit aprovado; não usa a API mutável.
    fonte = fontes["tcgdex"]
    checkout = bruto / "tcgdex/repositorio"
    checkout.mkdir(parents=True, exist_ok=True)
    def git(*args):
        return subprocess.run(["git", "-C", str(checkout), *args],
                              check=True, capture_output=True, text=True).stdout.strip()
    git("init")
    git("fetch", "--depth=1", f"https://github.com/{fonte['repo']}.git", fonte["commit"])
    git("checkout", "--detach", "FETCH_HEAD")
    if git("rev-parse", "HEAD") != fonte["commit"]:
        raise RuntimeError("Commit da fonte divergente")
    # Dependências da origem resolvidas pelo lockfile; exportação sem API.
    subprocess.run(["bun", "install", "--frozen-lockfile"], cwd=checkout, check=True)
    destino = bruto / "tcgdex/exportacao"
    subprocess.run(["bun", str(ROOT / "src/exportar_tcgdex.ts"),
                    str(checkout), str(destino)], check=True)
    catalogo_path = destino / "catalogo.json"
    dados = catalogo_path.read_bytes()
    manifesto.append({"arquivo": str(catalogo_path.relative_to(ROOT)),
                      "repo": fonte["repo"], "commit": fonte["commit"],
                      "sha256": hashlib.sha256(dados).hexdigest(), "bytes": len(dados),
                      "tipo": "exportacao_derivada"})
    # Hash dos arquivos de origem efetivamente disponíveis no checkout.
    for arquivo in sorted((checkout / "data").rglob("*.ts")):
        bytes_arquivo = arquivo.read_bytes()
        manifesto.append({"arquivo": str(arquivo.relative_to(ROOT)),
                          "commit": fonte["commit"],
                          "sha256": hashlib.sha256(bytes_arquivo).hexdigest(),
                          "bytes": len(bytes_arquivo)})
    catalogo = json.loads(dados)
    colecoes = catalogo["colecoes"]
    cartas = {c["id"]: [] for c in colecoes}
    for c in catalogo["cartas"]:
        if c["setId"] not in cartas:
            raise ValueError(f"Carta sem coleção exportada: {c['id']}")
        cartas[c["setId"]].append(c)
    relatorio = auditar(especies, colecoes, cartas)
    candidatos = candidatos_dex(catalogo["cartas"], nomes)
    relatorio["candidatos_dex_por_metodo"] = dict(Counter(c["metodo"] for c in candidatos))
    (saida / "revisao_dex.json").write_text(json.dumps(candidatos, ensure_ascii=False, indent=2), encoding="utf-8")
    print("CANDIDATOS PARA REVISÃO (não aplicados):")
    for c in candidatos:
        print(c["carta"], c["nome"], c["dex_candidato"], c["metodo"])
    correcoes = json.loads((ROOT / "config/correcoes.json").read_text())
    if correcoes["tcgdex_commit"] != fontes["tcgdex"]["commit"] or correcoes["pokeapi_commit"] != fontes["pokedex"]["commit"]:
        raise ValueError("Correções requerem revisão para as novas versões das fontes")
    corrigido = corrigir_catalogo(catalogo, correcoes, especies)
    cartas_corrigidas = {c["id"]: [] for c in colecoes}
    for c in corrigido["cartas"]:
        cartas_corrigidas[c["setId"]].append(c)
    apos = auditar(especies, colecoes, cartas_corrigidas)
    relatorio["apos_correcoes"] = {k: v for k, v in apos.items() if k != "por_colecao"}
    if apos["associados"] != apos["pokemon"]:
        raise ValueError("Persistem cartas de Pokémon sem associação")
    relatorio["exclusoes_colecoes"] = catalogo["excluidos"]
    relatorio["registros_exportados"] = len(catalogo["cartas"])
    relatorio["status"] = "auditoria estrutural; não certifica exatidão semântica nem licença"
    relatorio["extraido_em"] = datetime.now(timezone.utc).isoformat()
    relatorio["fontes"] = fontes
    for nome, valor in [("quality_report.json", relatorio), ("manifesto.json", manifesto)]:
        (saida / nome).write_text(json.dumps(valor, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps({k: v for k, v in relatorio.items()
                      if k not in ("por_colecao", "problemas")}, ensure_ascii=False, indent=2))

if __name__ == "__main__":
    main()
