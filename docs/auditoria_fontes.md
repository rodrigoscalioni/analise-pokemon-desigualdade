# Auditoria das fontes — 06/12/2026

Status: registro histórico da auditoria amostral inicial. A auditoria estrutural integral foi executada posteriormente; consulte as camadas Silver/Gold e a revisão final. Os resultados do Pokémon TCG Data abaixo são históricos e não integram o pipeline vigente.

## Versões
- Pokémon TCG Data: [90f27d0](https://github.com/PokemonTCG/pokemon-tcg-data/tree/90f27d0e14cefe48ccb2b8922a7a356b2fcf0072).
- TCGdex: [444a7c9](https://github.com/tcgdex/cards-database/tree/444a7c98bb27f7b3c70515c299fdb7f87941bb39).
- PokéAPI: [5787c89](https://github.com/PokeAPI/pokeapi/tree/5787c890a4d0650e4c624bf1d17e5e7286b4500c).

## PokéAPI
data/v2/csv/pokemon_species.csv contém 1025 registros; generations.csv contém 9. Contagem por generation_id: 151,100,135,107,156,72,88,96,120. version_groups.csv contém 32 registros, mas não fornece datas de introdução por espécie. Estas datas ainda precisam de fonte complementar verificável. Não assumir que todas as espécies de uma geração foram introduzidas juntas.

## Pokémon TCG Data
sets/en.json contém 177 coleções, com 20671 cartas declaradas (todas as categorias). Amostra de cards/en/{id}.json: filtro supertype = Pokémon; presença de array nationalPokedexNumbers não vazio.
| Coleção ID | Pokémon | Identificador presente |
|---|---:|---:|
| base1 |69|69|
| neo1 |81|81|
| ex1 |87|87|
| dp1 |107|107|
| bw1 |94|94|
| xy1 |120|120|
| sm1 |130|130|
| sm10 |196|196|
| swsh1 |173|173|
| sv1 |209|209|
| me6 |114|114|
| Total |1380|1380|

Amostra intencional por era, não probabilística; não extrapolar completude para todas as coleções. Presença não equivale à validade semântica. sm10-20 Reshiram & Charizard-GX possui IDs 6 e 643.

## TCGdex
Inspeção de data/Base/Base Set/4.ts e data/Sun & Moon/Unbroken Bonds/20.ts: dexId [6] e [6,643], respectivamente, concordantes com Pokémon TCG Data. Estrutura TypeScript, licença MIT declarada na raiz conforme auditoria anterior. Não implica licença irrestrita para imagens e marcas.

## Decisão aprovada
TCGdex é a única fonte de cartas; PokéAPI é a dimensão de espécies. Pokémon TCG Data foi retirado da configuração operacional. Exportação direta de módulos TypeScript do commit fixado, com Bun; sem consulta a API mutável. Segue os critérios de idioma do catálogo upstream (nome em inglês na carta e coleção), exclui série tcgp e usa apenas dexId, não cameoDexIds. Total oficial da coleção não é total observado, pois pode excluir cartas secretas. Datas localizadas sem inglês ficam ausentes para revisão. Direitos de imagens e marcas continuam pendentes.

## Critérios de conclusão
Inventariar integralmente cartas e coleções; reconciliar totais, testar unicidade de IDs e chaves, validade dos IDs de espécies, ausência de mapeamento, duplicidades, cartas multiespécies, datas e cobertura temporal. Verificar cobertura e consistência do TCGdex; não unir fontes de cartas. Registrar hashes SHA-256 e versão de cada insumo, divergências e restrições de uso. Auditar datas de elegibilidade e classificação de artes especiais. Não calcular índices definitivos antes de resolver ou quantificar lacunas. Na etapa inicial ainda não haviam sido executados. A execução 47737634129 confirma extração, auditoria, Silver, EDA, temporal, Gold e 16 testes aprovados. A cobertura semântica integral e datas individuais permanecem limitações.
