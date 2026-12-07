# Camada Silver
A execução 47712983383 confirmou 17971 cartas Pokémon, 18113 incidências, 1025 espécies, 206 coleções e 100% de preenchimento pós-correções. Seis divergências de total oficial permanecem documentadas; não equivalem a seis coleções necessariamente incompletas. Os IDs originais não foram revisados semanticamente de forma exaustiva.

## Tabelas
- dim_especie: uma linha por espécie, incluindo espécies sem cartas. Nome inglês, geração, cadeia evolutiva, lendário/mítico. data_introducao permanece nula até auditoria das datas.
- dim_colecao: uma linha por coleção, inclusive coleções sem registros; data de lançamento conforme origem.
- fato_carta: uma linha por carta Pokémon catalogada; preserva número textual, raridade original, caminho de origem, data de coleção e precisão temporal. Ancient Mew usa ano corrigido sem inventar dia ou mês.
- ponte_carta_especie: uma linha por par carta/espécie; peso fracionário 1/k; contagem principal é uma incidência por linha. Método de associação distingue origem e correções. Cameos não entram.

DuckDB com constraints e Parquet ZSTD. O script reconcilia contagens com quality_report.json, confere hashes dos insumos Bronze, verifica vínculos, pesos por carta e anos anteriores a 1999. Relatório Silver e hashes dos arquivos gerados em outputs/silver_report.json. Os Parquets não são publicados nesta etapa, são gerados localmente ou no runner. A execução 47730747245 confirmou as quatro tabelas e seis testes unitários; quatro verificações SQL sem falhas.

## Pendências
Datas de elegibilidade (IRIA), taxonomia de artes especiais, tipos das espécies, revisão temporal das promoções e análise de sensibilidade das lacunas de catálogo. Não se presume cobertura completa do TCG físico. A data da coleção é uma aproximação de lançamento de carta, não prova de disponibilidade individual.
