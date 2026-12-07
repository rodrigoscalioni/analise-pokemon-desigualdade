# Protótipo funcional — versão 0.4.0
Implementação isolada em web/prototipo, gerada por src/prototipo.py. Segue docs/publicacoes.md e docs/componentes.md do repositório principal consultados antes da implementação. Usa HTML, CSS, SVG e JavaScript nativos; não usa imagens oficiais. O gerador confere hashes Gold e produz HTML autossuficiente com dados embutidos, sem consultas externas. O JSON temporal é analisado somente ao abrir seções exploratórias; por ser um HTML local, seus bytes estão presentes desde a abertura. noindex, sem publicação no site. Os links externos são apenas referências.

Módulos: abertura, ranking filtrável, matriz de espécies com navegação por setas, Lorenz com cursor, cortes com/sem empates, geração, ajuste temporal e cenário IRIA, expansões, Pokédex pesquisável e comparação. A cronologia é explicitamente aproximada. O protótipo não inclui artes especiais, tipos ou intervalos entre lançamentos.

Execução: python -m src.prototipo após Gold; abrir outputs/prototipo-pokemon.html. O workflow gera artefato prototipo-pokemon. Testes de renderização e escaping; validação de sintaxe JS. Ainda exige revisão visual real em desktop/mobile, teclado e leitor de tela, conferência de interações, revisão de direitos e revisão editorial antes de integração ao Astro. A primeira execução 47734238065 concluiu com sucesso e gerou o artefato 16023450933.

Revisão visual: incorpora motivos vetoriais geométricos em SVG na abertura, pódio e seções temáticas, conforme direção aprovada. A revisão 0.2.0 ainda exige validação da execução e do navegador. Não foram adicionadas artes oficiais ou chamadas a APIs de imagens.

Revisão 0.3.0: substitui símbolos genéricos por silhuetas reconhecíveis estilizadas conforme preferência expressa do autor. Mantém SVG incorporado, sem recursos externos. Nova execução e conferência visual pendentes.

## Revisão técnica — 06/12/2026
Execução 47736699636, commit a4d99f2, artefato 16023308797: sucesso. HTML extraído e carregado no Chromium via Playwright (set_content; navegação file:// indisponível no ambiente). Testes em 1440, 390 e 320 px: sem erros JS ou overflow horizontal; 1025 células; Pikachu 231, Kubfu 1; busca Unown 97, busca inexistente, expansão do ranking a 40, setas da matriz, busca Gyarados #130 e comparação com Pikachu, Lorenz 100%, top 10% com empates 106, IRIA Pikachu/Ogerpon por cenário, Unova 32,06%/7,06%, cenário sem Unova e promos 762 incidências, histórico 28 anos. Revisão de capturas detectou escala desigual entre pontos da abertura e título comprimido em telas pequenas. Correção CSS usa uma unidade de ponto compartilhada pelas duas espécies e título em coluna única no celular. Categoria Pop registrada no cabeçalho. Nova execução pendente; repetir testes. Leitor de tela, direitos de uso de silhuetas e revisão final de licenciamento de dados ainda pendentes. Nenhuma integração ao site realizada.

## Ajuste após teste do autor
Após esclarecimento do autor, a busca por número no ranking continua sendo pelo identificador nacional (50 ou #50 = Diglett), não pela posição histórica. O rótulo exibe posição e número da Pokédex separadamente. Controle independente de quantidade (20, 50, 100, todas) e contagem de resultados. Escala das barras permanece global por métrica, inclusive ao filtrar. Nova execução pendente.

Reteste da busca na execução 47737634129 aprovado nas três larguras, conforme docs/revisao_final.md. Avisos de licenças incorporados nesta revisão, nova execução pendente. Direitos das silhuetas e leitor de tela ainda não resolvidos.

## Decisão visual final
Símbolos genéricos em SVG substituem as seis ilustrações temáticas do HTML. A versão oficial exclui contornos de personagens e partes reconhecíveis. Avisos de licença das fontes validados na execução 47738155839. Nova execução do protótipo necessária após a troca visual.
