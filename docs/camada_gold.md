# Camada Gold — contrato de dados v0.1.0

A camada Gold serve à futura publicação Astro. Não inclui imagens, texto de cartas, nem base bruta. As fontes são fixadas e os hashes da Silver são verificados. A saída é regenerável; nenhuma cópia estática é publicada no site nesta etapa.

## Arquivos

- representacao.json: 1025 espécies com ranking, IRI, IRG, contagem principal e fracionária, 9 gerações com IR, curva de Lorenz, Gini, concentração, coleções e limitações. Este é o conjunto prioritário da narrativa, com validação estrutural, não certificação semântica exaustiva.
- temporal_exploratorio.json: resultados de exposição, sensibilidade, contagens por ano de coleção e espécie. Avisos obrigatórios: data proxy não é data individual, coortes aproximadas, 2026 parcial, filtro promocional não exaustivo. Não é cronologia definitiva.
- inventario_raridades.json: frequência de rótulos de raridade originais, sem assumir equivalência histórica ou classificar artes especiais.
- manifesto.json: versão do contrato, contagens, fontes e SHA-256 dos três JSONs.

## Validação

Reconcilia contagens, pesos, indicadores, Gini e universo de espécies; verifica extremos e monotonicidade da Lorenz. A Gold depende da execução completa do pipeline. Os JSONs ficam em data/gold/ (ignorado pelo Git) e em artefato gold-representacao, com retenção de 14 dias. A execução [47732989930](https://github.com/rodrigoscalioni/analise-pokemon-desigualdade/actions/runs/47732989930) foi concluída com sucesso: 14 testes unitários aprovados, três JSONs e manifesto gerados; artefato 16022162271 com 105.209 bytes compactados.

## Decisão editorial

Não apresentar IRIA como ranking definitivo, nem datas promocionais como datas reais. O conjunto acumulado é o principal; os cenários temporais constituem investigação exploratória com avisos visíveis. Pendências: auditoria individual de datas, taxonomia de artes especiais, tipos, estudo de intervalos entre cartas e licenciamento para publicação. Não criar métricas não validadas nem publicar imagens de terceiros automaticamente.
