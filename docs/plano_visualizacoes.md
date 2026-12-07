# Plano de visualizações — v0.1.0

## Direção visual
Reportagem responsiva, editorial e minimalista. Fundo off-white #F7F6F0, texto #0F2747, azul profundo #163B6D, azul de destaque #2F6FED e âmbar #E6A15D. Âmbar é destaque, não indicador automático de valor positivo/negativo. Tipografia e espaçamento seguem a plataforma após consulta ao repositório principal. Evitar aparência de dashboard, excesso de cartões e animações gratuitas. Nenhuma imagem oficial de Pokémon ou cartas até revisão de direitos.

## Sequência e requisitos
| Módulo | Visualização | Interação | Origem Gold |
|---|---|---|---|
| 01. Abertura | 231 pontos versus 1, composição editorial | Nenhuma obrigatória | representacao.json: especies |
| 02. Ranking | Barras horizontais, top 20 inicial | Contagem/IRI, filtro geração e busca | especies |
| 03. Distribuição | Matriz de 1025 células ordenadas por incidências | Foco/seleção de espécie; legenda discreta com limites explícitos | especies |
| 04. Concentração | Lorenz e diagonal; top 1%, 5%, 10% | Cursor e leitura acessível dos pares percentuais | lorenz, resumo |
| 05. Gerações | Barras comparando parcela de espécies e incidências; IR com linha 1 | Seleção e detalhes por geração | geracoes |
| 06. Exposição (exploratório) | IR acumulado versus ajustado; ritmo nos 730 dias | Cenários IRIA com e sem coleções promocionais | temporal_exploratorio.json |
| 07. Expansões (exploratório) | Quinta geração com/sem Black Bolt e White Flare | Alternância recalcula parcela, total e Gini; composição Pikachu 2026 | temporal_exploratorio.json |
| 08. Pokédex analítica | Ficha e comparação de duas espécies | Busca por nome/id, geração, comparação; histórico opcional | representacao.json; temporal_exploratorio.json sob demanda |

## Contrato de interação
- A unidade dos pontos de abertura é associação carta–espécie; a unidade da matriz é espécie. Nunca confundir ambas.
- Ranking global é por competição (1, 1, 3), com ID como critério de ordenação visual em empate. Filtro por geração não altera o denominador do IRI global. IRG usa média da própria geração.
- Na comparação de espécies, mesma escala para contagens e índices equivalentes. Busca insensível a caixa e acentos, com estado sem resultado; mostrar nome inglês original.
- Lorenz usa os pontos calculados, incluindo extremos 0/0 e 1/1. Valores arredondados apenas na apresentação.
- Top percentual: corte arredondado para cima; mostrar número de espécies e informar quando houver empate no limite. Cenário padrão sem extensão de empates, alternativa quando disponível.
- Barras começam em zero; índices têm referência em 1. Evitar truncamentos que exagerem diferenças.
- Alternância temporal deve atualizar numerador, denominador e rótulos em conjunto. IRIA é sempre exploratório. Aviso de datas proxy precede os gráficos e permanece visível; 2026 rotulado parcial. Sem ranking anual apresentado como data individual confirmada.
- Carregar o JSON temporal somente quando necessário. Nunca consultar API externa para calcular indicadores no navegador. Renderização estática inicial e JS progressivo, preferencialmente SVG/HTML; ECharts ou D3 apenas se necessário.
- Adotar leitura responsiva, navegação por teclado, foco visível, rótulos textuais, contraste e alternativas tabulares; respeitar prefers-reduced-motion. Não depender de cor ou hover para transmitir informação.

## Critérios de aceitação
1. Totais, posições, índices e percentuais reconciliados com o manifesto Gold da versão utilizada; exemplos Pikachu 231, Kubfu 1, Charizard 112, Unown 97.
2. Layout sem rolagem horizontal em telas pequenas; gráficos legíveis com zoom e teclado.
3. Estados de busca vazia, espécie inexistente, dados temporais indisponíveis e falha de carregamento claros.
4. Fontes, data de corte, metodologia, avisos e link para o repositório visíveis.
5. Sem dependências externas desnecessárias, sem imagens não autorizadas, sem dados brutos distribuídos.
6. Antes de integrar, consultar documentação e estrutura atuais de rodrigo.eng.br. Construir protótipo isolado; revisão editorial e técnica antecede publicação.

## Fora do escopo desta versão
Taxonomia de artes especiais, análise de tipos, intervalos entre cartas, explicação comprovada das formas de Unown e auditoria individual completa de datas. Podem ser aprofundamentos futuros; não devem ser improvisados na interface.

## Direção visual aprovada — revisão 0.2.0
A proposta visual em silhuetas monocromáticas foi aprovada pelo autor. Para implementação, adotam-se motivos geométricos de referência (raio, chama, glifo, máscara abstrata e cartas genéricas) em SVG próprio, sem copiar os contornos exatos dos personagens, sprites, logotipos, embalagens ou cartas oficiais. Uso pontual na abertura, pódio, exposição e coleções. Os desenhos não são indicadores quantitativos; as contagens do pódio vêm da Gold. A Pokédex permanece centrada em dados. A opção reduz dependência de material de terceiros, mas não elimina possíveis questões de propriedade intelectual; a revisão de direitos permanece pendente. Sem imagens obtidas de APIs externas.

## Revisão 0.3.0 — preferência do autor
O autor preferiu as silhuetas reconhecíveis da referência visual à substituição por símbolos genéricos. Abertura e pódio passam a usar desenhos vetoriais estilizados de Pikachu, Charizard e Unown; a seção temporal usa máscara estilizada de Ogerpon. A seção de expansões mantém cartas genéricas. São desenhos produzidos para o protótipo, não extrações de sprites, ilustrações oficiais ou logotipos. A silhueta reconhecível pode constituir obra derivada: não se presume autorização dos titulares. Revisão de direitos antes de publicar. Gráficos e indicadores permanecem inalterados.

## Decisão final — versão 0.4.0
Por escolha do autor, a versão oficial para integração utiliza somente símbolos genéricos: raio, chama, olho geométrico, máscara teatral e cartas genéricas. Esta decisão substitui as revisões de silhuetas e partes dos personagens. A paleta, os dados e as interações são preservados. Não reaproveitar ilustrações de versões anteriores na publicação ou miniatura.
