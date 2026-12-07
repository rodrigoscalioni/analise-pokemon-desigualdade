# Protótipo funcional — versão 0.3.0
Implementação isolada em web/prototipo, gerada por src/prototipo.py. Segue docs/publicacoes.md e docs/componentes.md do repositório principal consultados antes da implementação. Usa HTML, CSS, SVG e JavaScript nativos; não usa imagens oficiais. O gerador confere hashes Gold e produz HTML autossuficiente com dados embutidos, sem consultas externas. O JSON temporal é analisado somente ao abrir seções exploratórias; por ser um HTML local, seus bytes estão presentes desde a abertura. noindex, sem publicação no site. Os links externos são apenas referências.

Módulos: abertura, ranking filtrável, matriz de espécies com navegação por setas, Lorenz com cursor, cortes com/sem empates, geração, ajuste temporal e cenário IRIA, expansões, Pokédex pesquisável e comparação. A cronologia é explicitamente aproximada. O protótipo não inclui artes especiais, tipos ou intervalos entre lançamentos.

Execução: python -m src.prototipo após Gold; abrir outputs/prototipo-pokemon.html. O workflow gera artefato prototipo-pokemon. Testes de renderização e escaping; validação de sintaxe JS. Ainda exige revisão visual real em desktop/mobile, teclado e leitor de tela, conferência de interações, revisão de direitos e revisão editorial antes de integração ao Astro. A primeira execução 47734238065 concluiu com sucesso e gerou o artefato 16023450933.

Revisão visual: incorpora motivos vetoriais geométricos em SVG na abertura, pódio e seções temáticas, conforme direção aprovada. A revisão 0.2.0 ainda exige validação da execução e do navegador. Não foram adicionadas artes oficiais ou chamadas a APIs de imagens.

Revisão 0.3.0: substitui símbolos genéricos por silhuetas reconhecíveis estilizadas conforme preferência expressa do autor. Mantém SVG incorporado, sem recursos externos. Nova execução e conferência visual pendentes.
