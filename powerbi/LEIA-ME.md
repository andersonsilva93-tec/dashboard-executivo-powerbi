# Dashboard Executivo Anderson — projeto novo (Power BI)

Projeto **novo, do zero** (PBIP: relatório PBIR + modelo semântico TMDL), a partir do
dashboard executivo preparado por Robin, **adaptado ao tema aprovado**: fundo azul-marinho
escuro, ciano como cor-mãe, amarelo de destaque/INICIAR, foto de perto, logomarca original,
título “Engenheiro de Produção especialista em Supply Chain”, LinkedIn clicável e frase
“Soluções industriais com análise de dados”. Sem o roxo genérico da representação original;
layout executivo mantido (sidebar Visão geral/Vendas/Financeiro/Operações/Clientes/Produtos
+ filtros, 4 KPIs, receita no tempo, participação, receita por categoria, top produtos).
Não usa dados Olist/logística nem clona projeto existente.

## Fonte dos dados (vendas, Kaggle)
- **Superstore Dataset** — https://www.kaggle.com/datasets/vivek468/superstore-dataset-final
- Criador: Vivek Chowdhury. Licença no Kaggle: “Other (specified in description)” —
  descrição credita a Tableau e indica uso educacional.
- Download direto pela API pública do Kaggle (`/api/v1/datasets/download/vivek468/superstore-dataset-final`),
  sem login. Arquivo em `dados/Sample-Superstore.csv` (9.994 linhas, 2014-01-03 a 2017-12-30).
- Campos usados: Order ID, Order Date, Customer ID, Segment, Category, Product Name,
  Sales, Quantity, Discount, Profit.

## KPIs calculados da base (nada inventado)
- Receita: **US$ 2.297.200,86** · Lucro: US$ 286.397,02 · Margem: **12,5%**
- Ticket médio: **US$ 458,61** (receita ÷ 5.009 pedidos) · Pedidos: **5.009** · Clientes: 793
- Receita 2017: US$ 733.215,26 (+20,4% vs 2016); série mensal de 2017 no gráfico de área.
- Participação por segmento (a base não tem “canal”; Segment é o canal de cliente):
  Consumidor 50,6% · Corporativo 30,7% · Home Office 18,7%.
- Receita por categoria: Tecnologia US$ 836.154 · Móveis US$ 742.000 · Material de escritório US$ 719.047.
- Top produto: Canon imageCLASS 2200 Advanced Copier (US$ 61.599,82).
- **Conversão não existe na base** (sem visitas/leads); o 4º KPI é **Pedidos**, equivalente real.
- Valores em **US$** porque a base é americana; não foram convertidos para R$.

Detalhes em `dados/kpis-vendas.json`. Agregados embutidos no modelo via Power Query `#table`,
sem dependência de arquivo externo.

## Estrutura
- `Dashboard_Executivo_Anderson.pbip` — abrir no Power BI Desktop
- `Dashboard_Executivo_Anderson.Report/` — Capa (GIF v4 aprovado, INICIAR só na capa → Visão geral)
  + Visão geral (cards e gráficos nativos sobre o fundo no tema aprovado)
- `Dashboard_Executivo_Anderson.SemanticModel/` — tabelas KPIs, Mensal, Segmento, Categoria, Produto
- `gerar_projeto.py` — gerador reprodutível · `dados/` — CSV original + KPIs

## Validação
- Validador oficial Microsoft (`@microsoft/powerbi-report-authoring-cli validate`): **0 erros, 0 avisos**.
- Capa é cópia idêntica do GIF aprovado (md5 confere). INICIAR só na capa (hotspot de navegação);
  nenhum INICIAR na Visão geral. LinkedIn clicável na capa e na sidebar.
- Limitação: não aberto no Power BI Desktop (máquina Linux); conferência visual final na abertura.

## Como publicar
PBIP não entra pelo menu Importar do Power BI Service (que aceita PBIX). Rotas:
1. Extrair o zip → abrir `Dashboard_Executivo_Anderson.pbip` no Power BI Desktop → conferir
   Capa/Visão geral → Página Inicial → **Publicar** → Meu workspace (relatório novo).
2. Fabric Git / fabric-cicd apontando para esta pasta.
3. Para PBIX: abrir no Desktop → Salvar como .pbix → importar no Service.
