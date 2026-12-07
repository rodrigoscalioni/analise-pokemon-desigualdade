# Análise exploratória — acumulado
A execução 47730747245 validou Silver: 1025 espécies, 206 coleções, 17971 cartas Pokémon e 18113 incidências. Seis testes unitários passaram e quatro verificações SQL não detectaram falhas.

A análise acumulada inclui todo o universo de espécies presente no snapshot da PokéAPI. IRI, IRG e IR são calculados conforme metodologia v0.2.0; Gini e Lorenz incluem zeros. Ranking de competição (1,1,3), ordenação secundária pelo ID para apresentação; cortes top 1%, 5%, 10% usam ceil, com e sem extensão por empates. A série anual é apenas volume observado, sem índice relativo anual até validar elegibilidade. Contagem fracionária é complementar; soma reconciliada com cartas únicas. Hashes Silver conferidos. Gini populacional, sem correção amostral, máximo teórico (N-1)/N. IRG indefinido se média da geração zero.

Saídas: eda_especies.csv, eda_geracoes.csv, eda_lorenz.csv, eda_anual.csv e eda_report.json. Não há ajuste temporal, nem inferência causal, nem classificação de artes especiais nesta fase. Os totais dependem do catálogo e das seis divergências documentadas. A execução [47731124844](https://github.com/rodrigoscalioni/analise-pokemon-desigualdade/actions/runs/47731124844) foi concluída com sucesso; oito testes unitários aprovados e reconciliações executadas. A análise exploratória acumulada está validada estruturalmente.

## Resultados exploratórios confirmados
- 1025 espécies, 17971 cartas Pokémon e 18113 incidências; média 17,6712195122 e mediana 15 incidências por espécie.
- Gini populacional: 0,3473096402.
- Top 1% (11 espécies): 5,6368% das incidências; top 5% (52): 16,2204%, ou 16,4412% com 53 espécies incluindo empates; top 10% (103): 26,2298%, ou 26,7598% com 106 espécies incluindo empates.
- Pikachu: 231 incidências, IRI 13,0721, IRG 7,1507. Charizard: 112; Unown: 97; Eevee: 93; Mewtwo: 92. Kubfu: 1. Nenhuma espécie sem representação observada.
- IR acumulado por geração: 1,82809; 1,27552; 1,13178; 1,01120; 0,86625; 0,79146; 0,66364; 0,58240; 0,44988. Geração 1: 151 espécies (14,7317%) e 4878 incidências (26,9309%).
- A concentração e a sobrerrepresentação acumulada não demonstram favorecimento causal ou popularidade. A diferença de exposição, volumes históricos, formas e cobertura desigual precisam ser consideradas. Unown é candidato a estudo de sensibilidade por formas e versões; não excluir a espécie do indicador principal.

Próxima etapa: auditar as datas de introdução de cada espécie, inclusive lançamentos em DLC e estreias anteriores no TCG, definir exposição a partir da disponibilidade do TCG físico em inglês, e calcular IRIA, coortes de idade equivalente e comparação anual com universo elegível. A classificação de artes especiais, tipagem e revisão de datas de promoções permanecem pendentes.
