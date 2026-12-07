# Todos os Pokémon são iguais, mas alguns são mais iguais que outros

> Laboratório de Dados — O mundo, em dados.

Uma investigação sobre a desigualdade na representação das espécies de Pokémon ao longo da história do TCG. Projeto independente de Rodrigo Scalioni, integrante do [Laboratório de Dados](https://rodrigo.eng.br).

Categoria editorial prevista: **Pop**, primeira análise da categoria. Direção visual definitiva: símbolos genéricos de criação própria.

## Objetivo

Investigar concentração, desigualdade histórica e diferenças entre gerações. A análise temporal é exploratória; intervalos entre novas cartas ficam como aprofundamento futuro. Representação editorial não equivale a popularidade, vendas ou tiragem.

## Metodologia

A unidade principal é a carta catalogada por coleção e número; as espécies são identificadas pelo número da Pokédex Nacional. O indicador individual principal é o IRI (representação em relação à média global), complementado pelo IRIA (ajustado por exposição), IRG (dentro da geração), IR (por geração), Gini, Lorenz e concentração. A publicação prevê uma ficha interativa por espécie. Consulte o [protocolo preliminar](docs/metodologia.md).

## Fontes de dados

- [TCGdex](https://github.com/tcgdex/cards-database)
- [PokéAPI](https://github.com/PokeAPI/pokeapi)

TCGdex é a única fonte de cartas; PokéAPI é o cadastro de espécies. Cobertura estrutural auditada, com limitações documentadas. Licenças e riscos de terceiros inventariados em [licenciamento](docs/licenciamento.md).

## Roteiro

- [x] Tema e repositório
- [x] Metodologia preliminar
- [x] Auditoria estrutural inicial e extração Bronze (com limitações documentadas)
- [x] Engenharia de dados Bronze/Silver e testes iniciais
- [x] Análise exploratória acumulada
- [x] Investigação estatística inicial (temporal exploratória, com limitações)
- [x] Consolidação Gold (execução validada)
- [x] Primeira versão da narrativa editorial e plano de visualizações
- [x] Implementação das visualizações e testes iniciais no navegador
- [x] Reteste do ranking e inventário de licenças
- [x] Decisão visual final: símbolos genéricos, sem personagens
- [ ] Reteste da versão visual final e acessibilidade
- [ ] Revisão e publicação

## Arquitetura proposta

Python, DuckDB e Parquet; camadas Bronze, Silver e Gold; publicação estática no site Astro. A auditoria usa Python 3.12 e Bun 1.3.5 para exportar os módulos TypeScript congelados. A camada Silver é construída com DuckDB e Parquet. Resultados acumulados disponíveis na Gold; resultados temporais são exploratórios.

## Execução da auditoria

Com Git, Python 3.12 e Bun 1.3.5 instalados, na raiz do repositório:

```bash
python -m pip install -r requirements.txt
python -m unittest discover -s tests -v
python -m src.auditoria
python -m src.silver
python -m src.eda
python -m src.temporal
python -m src.gold
```

A extração requer acesso HTTPS ao GitHub e utiliza versões fixadas em `config/fontes.json`. O checkout do TCGdex, a exportação derivada e os arquivos originais ficam em `data/bronze/`, ignorados pelo Git. Os relatórios são gerados em `outputs/`.

No GitHub, abra **Actions → Auditoria das fontes → Run workflow**. Alterações no pipeline também acionam o workflow. Os relatórios ficam disponíveis como artefato `auditoria-fontes` por 14 dias. A auditoria estrutural não certifica a correção semântica dos identificadores ou direitos de uso. Datas de elegibilidade, classificação de artes especiais e cobertura semântica ainda exigem avaliação adicional.

A camada Silver fica em `data/silver/` e contém quatro tabelas relacionais. Consulte [modelagem e testes](docs/camada_silver.md). Relatórios de qualidade e agregados exploratórios são publicados como artefatos; as tabelas Silver são regeneradas no pipeline. Consulte [análise exploratória](docs/analise_exploratoria.md).

O ajuste temporal exploratório por coortes e as comparações recentes estão descritos em [investigação temporal](docs/investigacao_temporal.md).

A camada Gold produz agregados JSON para futura integração com Astro. Consulte o [contrato de dados](docs/camada_gold.md). Resultados acumulados e temporais exploratórios ficam separados.

A [narrativa editorial](docs/narrativa_editorial.md) e o [plano de visualizações](docs/plano_visualizacoes.md) são a referência para o protótipo, ainda não publicado.

## Protótipo para revisão

Execute `python -m src.prototipo` após a Gold. Abra `outputs/prototipo-pokemon.html` no navegador. O HTML é independente e não consulta APIs. O workflow também disponibiliza o artefato `prototipo-pokemon`. A integração Astro ainda não foi realizada; consulte [requisitos de revisão](docs/prototipo.md).

Consulte o [registro da revisão técnica](docs/revisao_final.md) e as [pendências de direitos](docs/licenciamento.md).

O [plano de integração](docs/integracao.md) registra o contrato editorial e os procedimentos para preparar a publicação no site.

## Licenciamento

Código e documentação técnica: [MIT](LICENSE). Conteúdo editorial, incluindo `docs/narrativa_editorial.md`, e infográficos autorais: direitos reservados salvo indicação contrária. Dados, marcas e imagens de terceiros sujeitos às condições dos titulares. Projeto sem afiliação oficial com Pokémon.
