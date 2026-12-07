# Preparação da integração — Pop / análise 001

Status: candidata a integração; não publicada. Metadados em config/publicacao.json. O autor definiu a primeira investigação da categoria Pop, com símbolos genéricos originais. O repositório de plataforma foi consultado na revisão 1da34f4ea75ac936566bce6da8bd5710413e66ae. A categoria pop já existe; o catálogo src/data/catalogo.js está vazio. O workflow de deploy publica em pushes para main, portanto a integração deve ser preparada em branch separada e revisada antes do merge.

## Destino e arquitetura
- Rota: /analises/pokemon-desigualdade/ (respeitar base path do GitHub Pages).
- Página: src/pages/analises/pokemon-desigualdade.astro, usando BaseLayout, Header e Footer da plataforma.
- Registro no catálogo: tema pop, titulo, resumo, href relativo compatível com a base do site; não incluir antes da aprovação para divulgação.
- HTML do protótipo: extrair apenas o conteúdo da reportagem; não incorporar masthead, footer, noindex ou documento HTML completo no layout. Manter a página noindex em revisão.
- Estilos específicos isolados para evitar colisões com global.css; script interativo modular; nenhuma biblioteca de gráficos externa.
- Agregados da Gold: usar o contrato validado e filtrar apenas campos consumidos pela interface. Não distribuir a base bruta. JSON temporal separado, sob demanda. Preservar avisos, metodologia, data de corte e versão/commit de origem. Copiar avisos integrais das fontes de licenses/ ou incorporá-los na página.
- Miniatura: composição própria com pontos/raio geométrico genérico, sem silhuetas, partes dos personagens ou marcas oficiais.

## Porta de qualidade
1. Confirmar a execução da versão 0.4.0, hashes, 16 testes existentes e dados de origem.
2. Preparar integração isolada, build Astro e verificar links/paths sob base de produção e de projeto.
3. Retestar 320, 390 e 1440 px; teclado, leitor de tela, escala, busca por nome e Pokédex, filtros, cenário temporal, Lorenz, contraste e mensagens de erro.
4. Verificar presença de avisos, atribuições e ausência de assets oficiais. A decisão reduz risco visual mas não substitui parecer jurídico.
5. Revisar README e fontes, confirmar versão de publicação e aprovação editorial. Só então adicionar ao catálogo, remover noindex e autorizar merge/deploy.

Não reescrever histórico nem publicar automaticamente a partir do repositório da análise. A versão de publicação deverá apontar para um commit fixo do projeto de análise.
