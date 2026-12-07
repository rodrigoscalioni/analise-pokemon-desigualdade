# Todos os Pokémon são iguais, mas alguns são mais iguais que outros

> Uma investigação sobre a desigualdade na representação das espécies de Pokémon ao longo da história do TCG.

**Autor:** Rodrigo Scalioni — Laboratório de Dados | O mundo, em dados.  
**Versão editorial:** 0.1.0 — para revisão, não publicada.  
**Recorte:** catálogo físico em inglês observado no TCGdex, corte de 6 de dezembro de 2026.  
**Evidência:** execuções 47731124844, 47732181493, 47732581430 e 47732989930.

## 1. Um mundo de 1.025 espécies

Imagine que cada espécie de Pokémon recebesse o mesmo espaço no jogo de cartas. Com 18.113 representações distribuídas entre 1.025 espécies, cada uma teria aproximadamente 18 aparições.

Mas o catálogo conta outra história.

Pikachu aparece em 231 cartas. Kubfu, em apenas uma. Entre esses extremos existe um universo de criaturas que, apesar de compartilharem a mesma Pokédex, ocupam espaços muito diferentes no Pokémon Trading Card Game.

O título desta investigação faz alusão a *A Revolução dos Bichos*, de George Orwell. Aqui, desigualdade tem um significado preciso: a distribuição das representações das espécies no catálogo observado.

## 2. O rosto do jogo — e o inesperado terceiro colocado

Pikachu lidera com 231 representações: mais que o dobro das 112 de Charizard, segundo colocado. O terceiro lugar, contudo, não é de Eevee nem de Mewtwo. É de Unown, com 97, seguido de Eevee (93) e Mewtwo (92).

O Índice de Representação Individual (IRI) compara a contagem de uma espécie com a média global de 17,67. Pikachu alcança 13,07; Charizard, 6,34; Unown, 5,49. Kubfu alcança aproximadamente 0,057.

A diversidade de formas de Unown é uma possível explicação para sua posição, ainda não investigada. Nosso método consolida formas na espécie, conta artes numeradas e reimpressões em outras coleções, mas não duplica acabamentos de uma mesma carta.

## 3. A desigualdade além do pódio

A mediana é de 15 representações por espécie. Nenhuma das 1.025 espécies ficou sem associação observada. Ainda assim, as 103 espécies do corte superior de 10% concentram 26,23% das incidências; as 11 do corte superior de 1% concentram 5,64%. O Gini é 0,3473.

A desigualdade não se resume à diferença entre Pikachu e Kubfu. Ela também aparece na distribuição do conjunto. Se todas as espécies tivessem a mesma contagem, a curva de Lorenz seguiria a diagonal. O afastamento dessa linha mostra a desigualdade acumulada. O Gini resume esse afastamento; não existe um limiar universal que classifique a desigualdade como alta ou baixa.

## 4. A vantagem de chegar primeiro

As 151 espécies da primeira geração representam 14,73% da Pokédex analisada, mas concentram 26,93% das incidências do catálogo. Seu índice de representação por geração (IR) é 1,83. O da nona geração é 0,45.

A primeira geração tem, em média, 83% mais representações por espécie que o conjunto observado. Mas os Pokémon de Kanto tiveram muito mais tempo para receber cartas. Uma comparação acumulada não resolve esse desequilíbrio temporal.

## 5. E se o tempo de existência for levado em conta?

**Investigação exploratória — datas aproximadas.** Dividimos a contagem pelo tempo de exposição aproximado de cada espécie e comparamos essa taxa à taxa global ponderada pela exposição. As introduções são referências de coortes de jogos; as datas das cartas derivam principalmente das coleções. Promoções podem herdar datas inadequadas.

Nesse modelo, o índice da primeira geração passa de 1,83 (acumulado) para 1,12 (ajustado), enquanto o da nona passa de 0,45 para 1,95. A nona geração tem uma média de 6,63 representações nos primeiros 730 dias de exposição aproximada, contra 3,89 da primeira.

Pikachu e Ogerpon se destacam em ritmo de representação. No cenário que inclui todas as cartas e ajusta o início de exposição diante de registros anteriores à coorte, os IRIA são 8,03 e 7,63, respectivamente. Sem as 11 coleções cujo nome contém “promo”, os índices passam a 5,92 e 8,73. A liderança muda: ela não é robusta a essas escolhas metodológicas. O ajuste não controla a oferta histórica de cartas.

## 6. Quando uma coleção muda o jogo

**Investigação exploratória — anos atribuídos pelas coleções.** Em 2025, a quinta geração concentra 385 das 1.201 incidências atribuídas ao ano (32,06%). Retirando exclusivamente Black Bolt e White Flare, sobram 62 de 878 (7,06%). As duas coleções respondem por 323 incidências da quinta geração, 83,9% do total da geração no recorte.

O Gini individual também muda: de 0,5523 no recorte completo para 0,6288 sem essas expansões. Trata-se de uma comparação descritiva, não de inferência causal. Concentração por geração e desigualdade entre espécies são conceitos distintos.

No recorte parcial de 2026, 36 das 40 incidências de Pikachu atribuídas ao ano pertencem aos conjuntos comemorativos identificados por 30th e 30th-c. Esse é outro exemplo do papel das coleções temáticas. As datas individuais ainda não estão integralmente auditadas.

## 7. Onde está o seu Pokémon favorito?

Explore a Pokédex do catálogo. Cada espécie possui número nacional, nome, geração, posição acumulada, representações, participação nas incidências, IRI e IRG (representação em relação à média da própria geração). O índice 1 equivale à referência do respectivo universo.

A ficha permite comparar duas espécies. O histórico por ano de coleção e o IRIA ficam em uma seção exploratória opcional, com as respectivas limitações.

## 8. O que descobrimos

O universo observado contém representações associadas a todas as espécies do cadastro, mas elas estão distribuídas de maneira desigual. Pikachu lidera a contagem histórica; Unown surpreende no pódio; e a primeira geração apresenta vantagem acumulada. O ajuste exploratório de exposição reduz essa vantagem e evidencia o ritmo de representação de espécies recentes, embora seja sensível às datas e aos recortes. Coleções temáticas alteram substancialmente a distribuição observada.

Representação não equivale a popularidade, vendas, tiragem, raridade comercial ou preferência intencional da fabricante. A conclusão descreve o catálogo e não estabelece causas.

## 9. Como fizemos a análise

Fontes: TCGdex (cartas e coleções) e PokéAPI (espécies e gerações), fixadas nos commits de config/fontes.json. Unidade principal: coleção e número da carta; promoções catalogadas entram na contagem, acabamentos de uma mesma carta não são duplicados. Formas e transformações são consolidadas pela espécie; cartas multiespécies geram uma incidência por espécie formalmente representada. São 17.971 cartas e 18.113 incidências. Aparições incidentais na arte não entram.

As 114 associações ausentes foram recuperadas e revisadas; 100% de preenchimento não equivale a validação semântica integral ou cobertura completa de todas as cartas lançadas. Seis divergências de total oficial permanecem documentadas. Datas das coleções são aproximações; 48 antecipações aparentes foram identificadas e o filtro promocional por nome não é exaustivo. O recorte de 2026 é parcial.

Indicadores calculados em Python e DuckDB, com Parquet e agregados JSON. O pipeline teve 14 testes unitários aprovados na execução Gold. Classificação de artes especiais, tipos e intervalos entre lançamentos ainda não está concluída; não são apresentados como descobertas.

**Fontes:** [TCGdex](https://github.com/tcgdex/cards-database), [PokéAPI](https://github.com/PokeAPI/pokeapi), [repositório](https://github.com/rodrigoscalioni/analise-pokemon-desigualdade), [execução Gold](https://github.com/rodrigoscalioni/analise-pokemon-desigualdade/actions/runs/47732989930), [metodologia](metodologia.md), [investigação temporal](investigacao_temporal.md).

**Licenciamento:** conteúdo editorial e infográficos autorais com direitos reservados; código MIT, dados e marcas de terceiros sujeitos às respectivas condições. Revisão de direitos necessária antes da publicação. Projeto independente, sem afiliação oficial.
