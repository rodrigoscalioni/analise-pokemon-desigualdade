# Todos os Pokémon são iguais, mas alguns são mais iguais que outros

> Laboratório de Dados — O mundo, em dados.

Uma investigação sobre a desigualdade na representação das espécies de Pokémon ao longo da história do TCG. Projeto independente de Rodrigo Scalioni, integrante do [Laboratório de Dados](https://rodrigo.eng.br).

## Objetivo

Investigar concentração, desigualdade histórica, diferenças entre gerações e tempo de espera por novas cartas. Representação editorial não equivale a popularidade, vendas ou tiragem.

## Metodologia

A unidade principal é a carta catalogada por coleção e número; as espécies são identificadas pelo número da Pokédex Nacional. O indicador individual principal é o IRI (representação em relação à média global), complementado pelo IRIA (ajustado por exposição), IRG (dentro da geração), IR (por geração), Gini, Lorenz e concentração. A publicação prevê uma ficha interativa por espécie. Consulte o [protocolo preliminar](docs/metodologia.md).

## Fontes candidatas

- [Pokémon TCG Data](https://github.com/PokemonTCG/pokemon-tcg-data)
- [TCGdex](https://github.com/tcgdex/cards-database)
- [PokéAPI](https://github.com/PokeAPI/pokeapi)

Cobertura, versões e direitos de uso serão auditados antes da implementação.

## Roteiro

- [x] Tema e repositório
- [x] Metodologia preliminar
- [ ] Auditoria das fontes
- [ ] Engenharia de dados e testes
- [ ] Investigação estatística
- [ ] Narrativa e visualizações
- [ ] Revisão e publicação

## Arquitetura proposta

Python, Pandas, DuckDB e Parquet; camadas Bronze, Silver e Gold; publicação estática no site Astro. A auditoria inicial utiliza apenas a biblioteca padrão do Python 3.12. Não há resultados empíricos ainda.

## Execução da auditoria

Na raiz do repositório:

```bash
python -m unittest discover -s tests -v
python -m src.auditoria
```

A extração requer acesso HTTPS ao GitHub e utiliza versões fixadas em `config/fontes.json`. Os arquivos originais ficam em `data/bronze/`, ignorados pelo Git. Os relatórios são gerados em `outputs/`.

No GitHub, abra **Actions → Auditoria das fontes → Run workflow**. Alterações no pipeline também acionam o workflow. Os relatórios ficam disponíveis como artefato `auditoria-fontes` por 14 dias. A auditoria estrutural não certifica a correção semântica dos identificadores ou direitos de uso. TCGdex, datas de elegibilidade e artes especiais ainda exigem avaliação adicional.

## Licenciamento

Código e documentação técnica: [MIT](LICENSE). Conteúdo editorial e infográficos autorais: direitos reservados salvo indicação contrária. Dados, marcas e imagens de terceiros sujeitos às condições dos titulares. Projeto sem afiliação oficial com Pokémon.
