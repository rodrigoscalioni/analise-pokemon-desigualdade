# Investigação das inconsistências — execução 47703829845

Fonte: artefato original 16009149709 (quality_report.json e manifesto.json), extração de 06/12/2026. TCGdex 444a7c9, PokéAPI 5787c89. Catálogo 21439 registros; 17971 Pokémon; 17857 associados; 17999 incidências provisórias. O relatório não comprova a exatidão semântica.

## Identificadores ausentes
Todos os 114 casos pertencem a Delta Reign (me06). Amostras de arquivos 001.ts (Heracross) e 104.ts (Masquerain) confirmam nome em inglês e ausência do dexId. Gerar candidatos com pokemon_species_names.csv, idioma 9 (en), correspondência literal ou remoção explícita de modificadores. Não aplicar automaticamente, revisar a lista completa e registrar cada decisão em camada Silver, preservando dexId original. Não usar cameos.

## Coleções abaixo do total oficial
| ID | Nome | Declarado | Observado | Diagnóstico |
|---|---|---:|---:|---|
| wp | W Promotional | 7 | 0 | Arquivo de coleção marcado deprecated; cartas com selo W são variantes de cartas existentes; não imputar novas cartas. Verificar variantes. |
| rc | Radiant Collection | 25 | 0 | Os 25 arquivos RC1–RC25 existem em Legendary Treasures; RC1 aponta para esse set. Confirmar todos os registros exportados antes de encerrar. |
| sp | Sample | 10 | 0 | Sem pasta de cartas no manifesto; lacuna a documentar. |
| jumbo | Jumbo cards | 160 | 0 | Sem pasta de cartas no manifesto; variantes jumbo fora da contagem principal quando não possuem numeração própria; verificar exceções. |
| mfb | My First Battle | 48 | 34 | Diferença de 14; não presumir que sejam cartas Pokémon ausentes. Checklist observado contém 34 números. |
| tk-sm-l | SM trainer Kit (Lycanroc) | 30 | 18 | Diferença de 12; avaliar repetição de cartas físicas e números ausentes. |

Total oficial não equivale necessariamente a registros distintos. Não adicionar registros de outras bases de cartas; TCGdex permanece fonte única.

## Data de Ancient Mew
miscp-001 é Ancient Mew (dexId 151); coleção miscp declara 1996-01-01. Referência histórica: distribuição internacional em 2000, conforme https://bulbapedia.bulbagarden.net/wiki/Ancient_Mew_(The_Power_of_One_promo) e https://www.elitefourum.com/t/ancient-mew-variants-and-versions-differences/40111. Propor correção do ano para 2000 em Silver, mantendo data original, justificativa e fonte. Não atribuir dia exato a todo o grupo de promos. Referências históricas apenas para validação pontual, não ingestão de catálogo.

## Status
Auditoria estrutural executada; correções semânticas ainda pendentes. Relatório de candidatos automatizado não representa mapeamentos aprovados. Datas de elegibilidade, classificação de raridades e completude continuam pendentes.

## Revisão de associações — execução 47707463888
Execução concluída com sucesso. 92 correspondências exatas, 20 com modificadores e 2 revisões de Heat Rotom ex (me06-023 e me06-119), espécie 479 confirmada pelo registro rotom-heat no pokemon.csv da PokéAPI. Todas as 114 associações foram revisadas pela lista de nomes e registradas em config/correcoes.json, vinculada aos commits das fontes. A aplicação em cópia valida nome, ausência original e IDs. A data de Ancient Mew é corrigida somente no nível de ano da carta; não inventar dia/mês. Os valores pós-correções dependem da nova execução. A cobertura do catálogo e os IDs originalmente presentes ainda não foram validados semanticamente de maneira integral. Os seis desvios de coleção continuam documentados; não imputar cartas inexistentes no catálogo.
