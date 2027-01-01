# Dashboard Executivo Anderson — completo e funcional (Power BI)

Projeto **novo, do zero** (PBIP: relatório PBIR + modelo semântico TMDL), adaptado ao tema
aprovado: azul-marinho escuro, ciano cor-mãe, amarelo de destaque/INICIAR, foto de perto,
logomarca original, título “Engenheiro de Produção especialista em Supply Chain”, LinkedIn
clicável e frase “Soluções industriais com análise de dados”.

## Páginas (7, todas reais)
1. **Capa** — GIF aprovado, INICIAR (só na capa) → Visão geral, LinkedIn clicável
2. **Visão geral** — Receita, Margem, Ticket médio, Pedidos; receita no tempo, participação
   por segmento, receita por categoria, top produtos
3. **Vendas** — receita/pedidos no tempo, receita por região e estado, detalhe por segmento
4. **Financeiro** — lucro, margem, desconto médio; receita vs lucro no tempo, lucro por
   categoria/subcategoria, tabela de margem por categoria
5. **Operações** — pedidos e tempo médio de envio por modo de envio, pedidos por região,
   tabela operacional por região
6. **Clientes** — clientes, receita por cliente, ticket por segmento, clientes por região,
   top clientes
7. **Produtos** — receita/lucro/quantidade por categoria e subcategoria, top produtos

## Navegação e filtros funcionais
- Menu lateral clicável em **todas** as páginas internas (PageNavigation para as 6 seções,
  com destaque da seção atual). LinkedIn clicável (WebUrl) na capa e nas páginas internas.
- Slicers reais em todas as páginas internas: **Período (ano), Região, Segmento, Categoria**,
  sincronizados entre páginas (syncGroup) — selecionar numa página vale nas outras.
- Modelo com tabela fato `Vendas` em granularidade de linha (**9.994 registros** embutidos via
  Power Query `#table`), então os slicers filtram KPIs, gráficos e tabelas de verdade.
- Medidas DAX: Receita, Lucro, Margem %, Pedidos, Clientes, Ticket médio, Quantidade,
  Desconto médio, Tempo médio de envio, Receita por cliente.

## Fonte dos dados (vendas, Kaggle)
- **Superstore Dataset** — https://www.kaggle.com/datasets/vivek468/superstore-dataset-final
- 9.994 linhas, 2014-01-03 a 2017-12-30. Arquivo em `dados/Sample-Superstore.csv`.
- Campos usados: Order ID/Date, Ship Date/Mode, Customer ID/Name, Segment, City, State,
  Region, Category, Sub-Category, Product Name, Sales, Quantity, Discount, Profit.
- KPIs: Receita **US$ 2.297.200,86** · Lucro US$ 286.397,02 · Margem **12,5%** ·
  Ticket médio **US$ 458,61** · Pedidos **5.009** · Clientes 793.
- A base não tem “canal” nem conversão: Segment é o canal de cliente e o 4º KPI é Pedidos.
- Valores em **US$** (base americana), sem conversão para R$.

## Estrutura
- `Dashboard_Executivo_Anderson.pbip` — abrir no Power BI Desktop
- `Dashboard_Executivo_Anderson.Report/` — 7 páginas PBIR + fundos/tema/capa
- `Dashboard_Executivo_Anderson.SemanticModel/` — fato `Vendas` + medidas DAX
- `gerar_projeto.py` / `gerar_previas.py` — geradores reprodutíveis
- `previas/` — captura PNG de cada página interna · `dados/` — CSV + KPIs

## Validação
- Validador oficial Microsoft (`@microsoft/powerbi-report-authoring-cli validate`):
  **0 erros, 0 avisos**.
- Conferência programática: 7 páginas; 6 botões de navegação + LinkedIn + 4 slicers em cada
  página interna; INICIAR só na capa; fato com 9.994 linhas; 10 medidas DAX.
- Limitação: não aberto no Power BI Desktop (máquina Linux); conferência visual final na
  abertura/publicação. Slicers sincronizados via `syncGroup` no PBIR.

## Como publicar
Extrair o zip → abrir `Dashboard_Executivo_Anderson.pbip` no Power BI Desktop → conferir as
7 páginas → Página Inicial → **Publicar** → Meu workspace (relatório oficial novo).
