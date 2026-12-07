# Metodologia preliminar — v0.2.0

## Pergunta
Como a representação das espécies de Pokémon no TCG está distribuída e como evoluiu historicamente? Representação no catálogo não é popularidade, tiragem, vendas ou intenção comercial.

## Hipóteses
H01 concentração em poucas espécies; H02 sobrerrepresentação da primeira geração; H03 desigualdade persiste após ajuste temporal; H04 mudanças históricas na desigualdade; H05 concentração de artes especiais; H06 intervalos desiguais entre lançamentos; H07 diferenças por tipo. Todas são testáveis, sem pressupor resultados.

## Escopo e unidades
Cartas físicas em inglês, incluindo promocionais catalogadas, excluindo Treinadores, Energias e TCG Pocket. Fixar data de corte e explicitar anos incompletos. Unidade principal: carta catalogada por coleção e número, incluindo artes alternativas numeradas e reimpressões em outras coleções. Não contar acabamentos ou edições da mesma carta como novos registros. Análises complementares de versões mecânicas e variantes dependem de cobertura e regras reproduzíveis.
Espécie: número da Pokédex Nacional, incluindo formas regionais e transformações consolidadas. Considerar universo de espécies elegíveis em cada período, inclusive zero representações. Definir elegibilidade por data verificável de introdução no mercado dos jogos em inglês; antecipações no TCG exigem registro e regra explícita para exposição, sem descartar cartas anteriores à estreia nos jogos.
Cartas multiespécies: uma incidência por espécie formalmente representada; em análise complementar, peso 1/k por espécie, com k espécies distintas. Não contar aparições incidentais em ilustrações. Preservar registros não associados e auditar manualmente casos ambíguos; não inferir espécie apenas pelo nome sem validação.

## Indicadores
- Contagem de cartas únicas e contagem de incidências separadas; participação por espécie usa total de incidências como denominador. Contagem fracionária complementar soma uma unidade por carta associada.
- Curva de Lorenz e Gini (incluindo zeros elegíveis); para n espécies com contagens ordenadas x_i, G = 2*sum(i*x_i)/(n*sum(x_i)) - (n+1)/n, i começando em 1. Indefinido se soma zero. Reportar n, total e período; séries anuais de lançamentos e cumulativas separadas, com universo temporal adequado. Sensibilidade por coortes de mesma idade e janelas fixas de exposição.
- Participação das top 1%, 5%, 10% (arredondar quantidade de espécies para cima, explicitar empates; incidências como denominador).
- Taxa de incidências por ano de exposição (usar tempo exato, tratar exposição zero separadamente; documentar antecipações). Comparar também coortes com janelas de idade equivalentes, pois taxa média não elimina efeitos de era.
- IR (por geração): (R_g/R_T)/(N_g/N), no mesmo período.
- IRI (Índice de Representação Individual, principal): R_i/(R_T/N).
- IRIA (Índice de Representação Individual Ajustado): (R_i/T_i)/(sum_j R_j/sum_j T_j), com T em anos de exposição positiva; referência global ponderada pela exposição, usando a mesma população e janela no numerador e denominador.
- IRG (Índice de Representação dentro da Geração): R_i/(R_g/N_g).
- Notação: R_i e R_g são incidências da espécie e da geração; R_T é o total de incidências; N e N_g são contagens de espécies elegíveis. Todos os índices têm referência 1; zero indica ausência de incidências quando o denominador é positivo. Denominadores nulos geram valor indefinido, não zero. Calcular versões acumuladas e anuais com população elegível correspondente; divulgar contagens e exposição junto aos índices.
- Identidade de validação: IRI_i = IR_g × IRG_i para a mesma janela e população, quando as razões são definidas. A média dos IRI é 1; a média dos IRIA ponderada pela exposição é 1.
- O IRIA não elimina diferenças de oferta de cartas entre eras; complementar com comparações anuais e janelas equivalentes de existência. Taxas de espécies recém-introduzidas podem ser instáveis; informar exposição e sinalizar períodos curtos.
- Produto editorial proposto: ficha pesquisável por espécie com contagem, ranking (empates explicitados), participação nas incidências, IRI, IRIA, IRG e histórico de lançamentos. Não interpretar índices como popularidade ou evidência causal de favorecimento.
- Artes especiais: classificação auditada por era e raridade, reportar desconhecidos; não assumir equivalência histórica das categorias.
- Tempo até primeira carta: análise de sobrevivência com censura à direita para espécies ainda sem carta na data de corte; antecipações ao lançamento nos jogos tratadas explicitamente (reportar separadamente ou evento no tempo zero em análise de sensibilidade). Intervalos entre lançamentos e tempo desde última carta separados; não tratar intervalo em andamento como completo.
- Tipos: usar tipagem das espécies com versão identificada, explicitar mudanças históricas e evitar dupla contagem via ponderação ou denominadores por tipo.

## Modelo conceitual
dim_especie (id_pokedex, nome, geração, introdução); dim_colecao (id_colecao, nome, série, lançamento); fato_carta (id_carta, id_colecao, número, nome, raridade, arte especial, categoria, lançamento); ponte_carta_especie (id_carta, id_pokedex, peso, método de associação). Dimensão complementar de tipos se necessário. Identificadores de origem, proveniência e versões preservados.

## Limitações e validação
Datas de coleções podem ser aproximações de lançamentos individuais. Catálogo não mede tiragem. Cobertura de promoções, variantes, datas e artes especiais pode variar por era. Reportar não associados e divergências. Nenhuma conclusão empírica nesta fase. Revisar regras após auditoria das fontes, documentando alterações.
