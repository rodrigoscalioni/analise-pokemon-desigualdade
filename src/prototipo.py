"""Gera protótipo HTML independente a partir dos agregados Gold verificados."""
import hashlib
import json
from pathlib import Path
from src.auditoria import ROOT

def json_script(objeto):
    # Impede fechamento prematuro de script por texto proveniente de dados.
    return json.dumps(objeto,ensure_ascii=False,separators=(",",":"),allow_nan=False).replace("<","\\u003c").replace(">","\\u003e").replace("&","\\u0026")

def renderizar(modelo,css,js,dados,temporal):
    valores={"/* CSS */":css,"/* JS */":js,"/* DADOS */":json_script(dados),
             "/* TEMPORAL */":json_script(temporal)}
    import re
    for marcador in valores:
        if modelo.count(marcador)!=1:
            raise ValueError(f"Marcador inválido: {marcador}")
    return re.sub("|".join(re.escape(m) for m in valores),lambda m:valores[m.group()],modelo)

def carregar_gold(pasta):
    manifesto=json.loads((pasta/"manifesto.json").read_text(encoding="utf-8"))
    if manifesto["status"]!="gold_validada_estruturalmente":
        raise ValueError("Gold não validada")
    dados={}
    for item in manifesto["arquivos"]:
        arquivo=pasta/item["arquivo"]
        bruto=arquivo.read_bytes()
        if hashlib.sha256(bruto).hexdigest()!=item["sha256"] or len(bruto)!=item["bytes"]:
            raise ValueError(f"Hash ou tamanho divergente: {arquivo}")
        dados[item["arquivo"]]=json.loads(bruto)
    return dados["representacao.json"],dados["temporal_exploratorio.json"]

def main():
    d,t=carregar_gold(ROOT/"data/gold")
    pasta=ROOT/"web/prototipo"
    html=renderizar((pasta/"index.html").read_text(encoding="utf-8"),(pasta/"estilo.css").read_text(encoding="utf-8"),
        (pasta/"interacoes.js").read_text(encoding="utf-8"),d,t)
    out=ROOT/"outputs/prototipo-pokemon.html"
    out.parent.mkdir(exist_ok=True)
    out.write_text(html,encoding="utf-8")
    print(f"Protótipo: {out.name}; {out.stat().st_size} bytes; SHA-256 {hashlib.sha256(out.read_bytes()).hexdigest()}")

if __name__=="__main__":
    main()
