# Revisão técnica e editorial — 06/12/2026

Versão validada: commit 7f7d9382daf99fee96476a7c31bd8f9a59e5014c, execução [47737634129](https://github.com/rodrigoscalioni/analise-pokemon-desigualdade/actions/runs/47737634129), artefato 16024786169. HTML de 1.175.751 bytes, SHA-256 21d1218d7aaeb7f8f878a6367127eb47b9e9462b1cec6e185fd04606c953ed59, conferido após extração. 16 testes unitários aprovados, geração Gold e sintaxe JS aprovadas.

## Reteste no navegador
Chromium via Playwright, carregamento do HTML com set_content. Nas três larguras 320, 390, 1440 px: busca 50, #0050 e Diglett retorna apenas Diglett (#0050), posição 131, 29 representações e barra 12,5541%; seleção 20, 50, 100, 1025 retorna contagens exatas; busca 99999 sem resultado; zero overflow horizontal, zero eventos pageerror durante os testes. Outros módulos foram testados na revisão anterior, conforme docs/prototipo.md. Não houve teste de leitor de tela nem em dispositivo físico nesta rodada.

## Revisão de escopo
Resultados acumulados validados estruturalmente; datas proxy e IRIA continuam exploratórios. Cobertura integral do catálogo e auditoria semântica exaustiva não certificadas. Artes especiais, tipos e intervalos entre cartas adiados. Categoria Pop, slug proposto pokemon-desigualdade, primeira publicação da categoria. Nenhuma alteração no site principal.

## Pendências
- Avisos integrais das fontes incorporados nesta revisão; executar novamente o pipeline após alteração.
- Testar leitor de tela e revisar navegação/acessibilidade na versão integrada.
- Decisão de direitos das silhuetas conforme docs/licenciamento.md; não afirmar autorização.
- Revisão editorial e integração Astro com documentação atualizada do repositório principal. Revisar os dados efetivamente distribuídos, links, avisos e build antes de publicação.

## Complemento: decisão visual
O autor optou por símbolos genéricos, descartando silhuetas e partes de personagens para publicação. As licenças integrais das fontes constam do HTML e foram incluídas na execução bem-sucedida 47738155839. Retestar o HTML da versão 0.4.0 e acessibilidade na integração. Não houve parecer jurídico. O histórico Git das versões anteriores não foi reescrito.
