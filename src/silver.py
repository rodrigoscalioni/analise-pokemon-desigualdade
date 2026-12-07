"""Materializa tabelas Silver a partir do Bronze e das correções versionadas."""
import csv
import hashlib
import json
from datetime import date
from pathlib import Path

import duckdb

from src.auditoria import ROOT, corrigir_catalogo

ESQUEMAS = {
    "dim_especie": """id_pokedex INTEGER PRIMARY KEY, nome VARCHAR NOT NULL,
        identificador VARCHAR NOT NULL, geracao INTEGER NOT NULL,
        cadeia_evolutiva INTEGER, lendario BOOLEAN NOT NULL, mitico BOOLEAN NOT NULL,
        data_introducao DATE""",
    "dim_colecao": """id_colecao VARCHAR PRIMARY KEY, nome VARCHAR NOT NULL,
        serie VARCHAR NOT NULL, data_lancamento DATE, total_oficial INTEGER,
        arquivo_origem VARCHAR NOT NULL""",
    "fato_carta": """id_carta VARCHAR PRIMARY KEY, id_colecao VARCHAR NOT NULL
        REFERENCES dim_colecao(id_colecao), numero VARCHAR NOT NULL, nome VARCHAR NOT NULL,
        raridade VARCHAR, data_colecao_original DATE, ano_lancamento INTEGER,
        precisao_temporal VARCHAR NOT NULL, fonte_ano_corrigido VARCHAR,
        arquivo_origem VARCHAR NOT NULL, UNIQUE(id_colecao, numero)""",
    "ponte_carta_especie": """id_carta VARCHAR REFERENCES fato_carta(id_carta),
        id_pokedex INTEGER REFERENCES dim_especie(id_pokedex),
        peso_representacao DOUBLE NOT NULL, metodo_associacao VARCHAR NOT NULL,
        PRIMARY KEY(id_carta, id_pokedex)""",
}

def ler_csv(p):
    with p.open(encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))

def data_iso(valor):
    return date.fromisoformat(valor.replace("/", "-")) if valor else None

def inteiro(valor):
    return int(valor) if valor not in ("", None) else None

def montar_tabelas(especies, nomes, catalogo):
    """Mantém espécies sem cartas e não duplica variantes de impressão."""
    nomes_en = {}
    for n in nomes:
        if n["local_language_id"] == "9":
            ident = int(n["pokemon_species_id"])
            if ident in nomes_en:
                raise ValueError(f"Nome inglês duplicado: {ident}")
            nomes_en[ident] = n["name"]
    linhas = {k: [] for k in ESQUEMAS}
    for e in especies:
        ident = int(e["id"])
        linhas["dim_especie"].append((ident, nomes_en[ident], e["identifier"],
            int(e["generation_id"]), inteiro(e.get("evolution_chain_id")),
            e["is_legendary"] == "1", e["is_mythical"] == "1", None))
    datas = {}
    for c in catalogo["colecoes"]:
        d = data_iso(c["releaseDate"])
        datas[c["id"]] = d
        linhas["dim_colecao"].append((c["id"], c["name"], c["serie"],
            d, c["official"], c["origem"]))
    for c in catalogo["cartas"]:
        if c["category"] != "Pokemon":
            continue
        d = datas[c["setId"]]
        ano = c.get("ano_corrigido", d.year if d else None)
        precisao = "ano_corrigido" if "ano_corrigido" in c else ("data_colecao" if d else "desconhecida")
        linhas["fato_carta"].append((c["id"], c["setId"], c["localId"], c["name"],
            c.get("rarity"), d, ano, precisao, c.get("fonte_ano_corrigido"), c["origem"]))
        ids = c.get("dexId")
        if not ids or len(set(ids)) != len(ids):
            raise ValueError(f"Associação ausente ou repetida: {c['id']}")
        for ident in sorted(ids):
            linhas["ponte_carta_especie"].append((c["id"], ident, 1 / len(ids),
                c.get("metodo_associacao", "dexid_original")))
    return linhas

def materializar(linhas, destino):
    """Cria Parquet somente após validar chaves e reconciliação."""
    destino.mkdir(parents=True, exist_ok=True)
    with duckdb.connect() as con:
        for tabela, esquema in ESQUEMAS.items():
            con.execute(f"CREATE TABLE {tabela} ({esquema})")
            registros = linhas[tabela]
            if registros:
                placeholders = ",".join("?" for _ in registros[0])
                con.executemany(f"INSERT INTO {tabela} VALUES ({placeholders})", registros)
        verificacoes = {
            "cartas_sem_especie": """SELECT count(*) FROM fato_carta f
                WHERE NOT EXISTS (SELECT 1 FROM ponte_carta_especie p WHERE p.id_carta=f.id_carta)""",
            "pesos_incorretos": """SELECT count(*) FROM (
                SELECT id_carta FROM ponte_carta_especie GROUP BY id_carta
                HAVING abs(sum(peso_representacao)-1)>1e-9)""",
            "pesos_nao_positivos": "SELECT count(*) FROM ponte_carta_especie WHERE peso_representacao<=0 OR peso_representacao>1",
            "anos_anteriores_1999": "SELECT count(*) FROM fato_carta WHERE ano_lancamento<1999",
        }
        erros = {k: con.execute(sql).fetchone()[0] for k, sql in verificacoes.items()}
        if any(erros.values()):
            raise ValueError(f"Falhas Silver: {erros}")
        contagens = {k: con.execute(f"SELECT count(*) FROM {k}").fetchone()[0] for k in ESQUEMAS}
        sem_cartas = con.execute("""SELECT count(*) FROM dim_especie e WHERE NOT EXISTS
            (SELECT 1 FROM ponte_carta_especie p WHERE p.id_pokedex=e.id_pokedex)""").fetchone()[0]
        manifesto = []
        for tabela in ESQUEMAS:
            arquivo = destino / f"{tabela}.parquet"
            con.execute(f"COPY (SELECT * FROM {tabela} ORDER BY 1,2) TO ? (FORMAT PARQUET, COMPRESSION ZSTD)", [str(arquivo)])
            manifesto.append({"arquivo": arquivo.name, "sha256": hashlib.sha256(arquivo.read_bytes()).hexdigest(),
                              "registros": contagens[tabela]})
        return {"contagens": contagens, "testes": erros, "especies_sem_cartas": sem_cartas,
                "arquivos": manifesto}

def main():
    bruto = ROOT / "data/bronze"
    fontes = json.loads((ROOT / "config/fontes.json").read_text())
    regras = json.loads((ROOT / "config/correcoes.json").read_text())
    if regras["tcgdex_commit"] != fontes["tcgdex"]["commit"] or regras["pokeapi_commit"] != fontes["pokedex"]["commit"]:
        raise ValueError("Versões incompatíveis")
    saida = ROOT / "outputs"
    auditoria = json.loads((saida / "quality_report.json").read_text())
    if auditoria["fontes"] != fontes:
        raise ValueError("Auditoria incompatível")
    # Confere os três insumos de Bronze usados nesta transformação.
    manifesto = json.loads((saida / "manifesto.json").read_text())
    hashes = {item["arquivo"]: item["sha256"] for item in manifesto}
    caminhos = [bruto / "pokedex/pokemon_species.csv",
                bruto / "pokedex/pokemon_species_names.csv",
                bruto / "tcgdex/exportacao/catalogo.json"]
    for arquivo in caminhos:
        if hashlib.sha256(arquivo.read_bytes()).hexdigest() != hashes[str(arquivo.relative_to(ROOT))]:
            raise ValueError(f"Hash divergente: {arquivo}")
    especies, nomes = ler_csv(caminhos[0]), ler_csv(caminhos[1])
    catalogo = corrigir_catalogo(json.loads(caminhos[2].read_text()), regras, especies)
    linhas = montar_tabelas(especies, nomes, catalogo)
    apos = auditoria["apos_correcoes"]
    esperado = {"dim_especie": apos["especies"], "dim_colecao": apos["colecoes"],
                "fato_carta": apos["pokemon"], "ponte_carta_especie": apos["incidencias_provisorias"]}
    if {k: len(v) for k,v in linhas.items()} != esperado:
        raise ValueError("Contagens Silver não reconciliadas com auditoria")
    resultado = materializar(linhas, ROOT / "data/silver")
    if resultado["contagens"] != esperado:
        raise ValueError("Contagens materializadas divergentes")
    resultado["fontes"] = fontes
    resultado["divergencias_catalogo"] = apos["problemas"]
    resultado["sha256_correcoes"] = hashlib.sha256((ROOT / "config/correcoes.json").read_bytes()).hexdigest()
    (saida / "silver_report.json").write_text(json.dumps(resultado, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps(resultado, ensure_ascii=False, indent=2))

if __name__ == "__main__":
    main()
