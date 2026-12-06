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

Python, Pandas, DuckDB e Parquet; camadas Bronze, Silver e Gold; publicação estática no site Astro. Instruções de execução serão adicionadas com o pipeline. Não há resultados empíricos ainda.

## Licenciamento

Código e documentação técnica: [MIT](LICENSE). Conteúdo editorial e infográficos autorais: direitos reservados salvo indicação contrária. Dados, marcas e imagens de terceiros sujeitos às condições dos titulares. Projeto sem afiliação oficial com Pokémon.
