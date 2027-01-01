<div align="center">

<img src="https://capsule-render.vercel.app/api?type=waving&height=230&color=0:061a36,50:0b3a6b,100:22d3ee&text=Dashboard%20Executivo&fontColor=ffffff&fontSize=42&fontAlignY=38&desc=Power%20BI%20%7C%20Vendas%20Superstore%20(Kaggle)%20%7C%202014%E2%80%932017&descAlignY=60&descSize=18" width="100%" alt="Dashboard Executivo em Power BI" />

<br/>

![Power BI](https://img.shields.io/badge/Power%20BI-F2C811?style=for-the-badge&logo=powerbi&logoColor=black)
![DAX](https://img.shields.io/badge/DAX-Medidas%20%26%20KPIs-0b3a6b?style=for-the-badge)
![Kaggle](https://img.shields.io/badge/Kaggle-Superstore-20BEFF?style=for-the-badge&logo=kaggle&logoColor=white)
![Status](https://img.shields.io/badge/Status-Portf%C3%B3lio-22d3ee?style=for-the-badge)

<br/><br/>

**Receita, margem, ticket médio e pedidos de uma operação de varejo em 9.994 vendas — com a pergunta central: onde a receita cresce, em qual segmento e em qual categoria?**

*Soluções industriais com análise de dados.*

<img src="images/capa-animada.gif" width="100%" alt="Capa animada do Dashboard Executivo" />

</div>

---

## 🎬 Funcionamento do dashboard

![Funcionamento do Dashboard Executivo](images/funcionamento.gif)

*Demonstração das 7 páginas: Capa, Visão geral, Vendas, Financeiro, Operações, Clientes e Produtos.*

---

## 📌 Visão geral

O **Dashboard Executivo** é um relatório em **Power BI** (projeto PBIP: relatório PBIR + modelo semântico TMDL), construído do zero sobre o **Superstore Dataset** do Kaggle, com **9.994 registros de vendas de 2014 a 2017**. A capa segue a identidade visual aprovada do autor — fundo azul-marinho escuro, ciano como cor-mãe, amarelo de destaque, foto de perto, logomarca original e botão **INICIAR só na capa**, levando à Visão geral.

São **7 páginas reais e funcionais**: Capa, Visão geral, Vendas, Financeiro, Operações, Clientes e Produtos. O menu lateral navega entre todas as seções (PageNavigation, com destaque da seção atual), o LinkedIn é clicável e os slicers **Período (ano), Região, Segmento e Categoria** são reais, sincronizados entre páginas, filtrando KPIs, gráficos e tabelas sobre a fato de vendas com 9.994 linhas.

![Visão geral do Dashboard Executivo](images/visao-geral.png)

| Vendas | Financeiro |
|---|---|
| ![Página Vendas](images/vendas.png) | ![Página Financeiro](images/financeiro.png) |
| **Operações** | **Clientes** |
| ![Página Operações](images/operacoes.png) | ![Página Clientes](images/clientes.png) |
| **Produtos** | **Capa** |
| ![Página Produtos](images/produtos.png) | ![Capa do Dashboard Executivo](images/capa.png) |

### Números de abertura (2014–2017)

| Indicador | Valor | Leitura |
|---|---|---|
| Receita | **US$ 2.297.200,86** | soma de `Sales` na base |
| Margem | **12,5%** | lucro de US$ 286.397,02 ÷ receita |
| Ticket médio | **US$ 458,61** | receita ÷ 5.009 pedidos |
| Pedidos | **5.009** | 793 clientes |
| Crescimento 2017 | **+20,4%** | receita de US$ 733.215,26 vs. 2016 |

> A base não tem visitas/leads, então **conversão não é inventada**: o 4º KPI é **Pedidos**, o equivalente real. Valores em **US$**, porque a base é americana; sem conversão para R$.

---

## 🎯 Objetivo do projeto

- Ler **receita, margem e ticket médio** numa única página executiva
- Mostrar **crescimento no tempo** (série mensal de 2017) e o salto de +20,4% vs. 2016
- Separar a receita por **segmento de cliente** (Consumidor 50,6% · Corporativo 30,7% · Home Office 18,7%)
- Comparar **categorias** (Tecnologia US$ 836.154 · Móveis US$ 742.000 · Material de escritório US$ 719.047)
- Ranquear os **top produtos** — líder: Canon imageCLASS 2200 Advanced Copier (US$ 61.599,82)
- Demonstrar em portfólio o ciclo **fonte pública → modelo → KPIs auditáveis → design → conclusão**

---

## 📁 Estrutura do repositório

```text
dashboard-executivo-powerbi/
│
├── background/      # Referências do layout e da identidade visual
├── dados/           # Base Superstore (Kaggle) + KPIs calculados
│   ├── Sample-Superstore.csv
│   └── kpis-vendas.json
├── docs/            # Dicionário de dados e de indicadores
│   ├── dicionario_dados.md
│   └── dicionario-de-indicadores.md
├── images/          # Capturas do dashboard (ver README da pasta)
├── powerbi/         # Projeto PBIP (relatório PBIR + modelo TMDL)
│   ├── Dashboard_Executivo_Anderson.pbip
│   ├── Dashboard_Executivo_Anderson.Report/
│   ├── Dashboard_Executivo_Anderson.SemanticModel/
│   ├── gerar_projeto.py
│   └── LEIA-ME.md
└── README.md        # Apresentação do projeto
```

---

## 🎨 Design e prototipação

- 🔵 **Identidade azul-marinho/ciano/amarelo** aprovada pelo autor, sem cores genéricas
- 🖼️ **Capa animada** com foto de perto, logomarca, título “Engenheiro de Produção especialista em Supply Chain” e LinkedIn clicável
- 🟡 **INICIAR só na capa** — páginas internas navegam pelo menu lateral
- 🏷️ **KPI com contexto**: valor, leitura e comparação no mesmo card
- 📐 **Conclusão no título**: cada visual declara o achado antes do gráfico

---

## 🏗️ Arquitetura da solução

### 1. Camada de dados

- **Fonte:** [Superstore Dataset — Kaggle](https://www.kaggle.com/datasets/vivek468/superstore-dataset-final) (criador: Vivek Chowdhury; licença “Other”, descrição credita a Tableau, uso educacional)
- Arquivo `Sample - Superstore.csv`: **9.994 linhas**, período **2014-01-03 a 2017-12-30**
- Campos usados: Order ID/Date, Ship Date/Mode, Customer ID/Name, Segment, City, State, Region, Category, Sub-Category, Product Name, Sales, Quantity, Discount, Profit
- KPIs calculados da base e registrados em `dados/kpis-vendas.json` — nada inventado

### 2. Camada analítica — modelagem + DAX

- Modelo semântico TMDL com tabela fato `Vendas` em granularidade de linha (**9.994 registros**), para os slicers filtrarem todos os visuais de verdade
- Dados embutidos via Power Query `#table`, sem dependência de arquivo externo
- 10 medidas DAX: Receita, Lucro, Margem %, Pedidos, Clientes, Ticket médio, Quantidade, Desconto médio, Tempo médio de envio e Receita por cliente
- Validação com o validador oficial da Microsoft: **0 erros, 0 avisos**

### 3. Camada visual — dashboard

- **Capa** com identidade aprovada e INICIAR (só na capa) → Visão geral; LinkedIn clicável
- **Visão geral**: Receita, Margem, Ticket médio, Pedidos; receita no tempo, participação por segmento, receita por categoria, top produtos
- **Vendas**: receita/pedidos no tempo, receita por região e estado, detalhe por segmento
- **Financeiro**: lucro, margem, desconto médio; receita vs lucro no tempo, lucro por categoria/subcategoria
- **Operações**: pedidos e tempo médio de envio por modo de envio, pedidos por região
- **Clientes**: clientes, receita por cliente, ticket por segmento, top clientes
- **Produtos**: receita/lucro/quantidade por categoria e subcategoria, top produtos
- **Navegação e filtros funcionais**: menu lateral clicável em todas as páginas internas; slicers de Período (ano), Região, Segmento e Categoria sincronizados entre páginas

---

## 📐 Métricas criadas

| Métrica | Definição |
|---|---|
| Receita | Σ `Sales` |
| Lucro | Σ `Profit` |
| Margem % | Lucro ÷ Receita |
| Ticket médio | Receita ÷ pedidos distintos |
| Pedidos | contagem distinta de `Order ID` |
| Participação por segmento | receita do segmento ÷ receita total |
| Crescimento anual | receita do ano ÷ receita do ano anterior − 1 |

Detalhes em [`docs/dicionario-de-indicadores.md`](docs/dicionario-de-indicadores.md).

---

## 🔍 Principais análises possibilitadas

✅ Medir **crescimento real** ano a ano (+20,4% em 2017), não só o total acumulado
✅ Separar **volume** (pedidos/ticket) de **rentabilidade** (margem)
✅ Ver **quem compra**: Consumidor concentra 50,6% da receita
✅ Comparar **categorias** e identificar onde a receita se concentra
✅ Auditar cada KPI contra a base em `dados/` e o JSON de KPIs

---

## 🔗 Acesso ao Dashboard

➡️ **[Abrir o dashboard publicado no Power BI](https://app.powerbi.com/view?r=eyJrIjoiM2U4YmEwNjgtYTY0ZC00ZjJlLTk4OWMtN2FlODI2MmJjN2UzIiwidCI6ImExNDk1MDI5LThjYjAtNGM3YS1hNWVjLWE3OTQ1NTRlODQzMCJ9)**

---

## 🚀 Como abrir e publicar

PBIP não entra pelo menu Importar do Power BI Service (que aceita PBIX). Rotas:

1. Abrir `powerbi/Dashboard_Executivo_Anderson.pbip` no **Power BI Desktop** → conferir as 7 páginas → **Publicar** no workspace oficial.
2. **Fabric Git / fabric-cicd** apontando para a pasta `powerbi/`.
3. Para PBIX: abrir no Desktop → Salvar como `.pbix` → importar no Service.


---

## 🧰 Stack

**Stack:** Power BI (PBIP/PBIR/TMDL) · DAX · Power Query · Python (gerador reprodutível) · Kaggle Superstore 2014–2017

---

## 🛠️ Tecnologias utilizadas

- **Power BI** — relatório, modelo semântico, navegação e publicação
- **Modelagem analítica** — tabelas de agregados auditáveis a partir da base
- **Python** — cálculo dos KPIs e geração reprodutível do projeto (`powerbi/gerar_projeto.py`)
- **Design de dashboards** — identidade visual aprovada, cards de KPI e storytelling
- **Git e GitHub** — versionamento e apresentação do portfólio

---

## 🚀 Roadmap

- [x] Publicar capturas/GIF da capa e da Visão geral em `images/`
- [x] Páginas internas de Vendas, Financeiro, Operações, Clientes e Produtos, com navegação e slicers funcionais
- [ ] Medidas DAX de inteligência de tempo sobre a série mensal completa

---

## 👤 Autor

**Anderson Eduardo da Silva**
Engenheiro de Produção especialista em Supply Chain

🔗 [LinkedIn](https://www.linkedin.com/in/anderson-eduardo-da-silva-prod) · 🐙 [GitHub](https://github.com/andersonsilva93-tec)

---

## 📄 Licença

Licença do autor **Anderson Eduardo da Silva**. Projeto de portfólio publicado para apresentação do trabalho do autor. Reprodução do conteúdo permitida com atribuição e autorização do autor, inclusive para uso comercial. Reprodução sem atribuição ou sem autorização do autor configura plágio e violação de direitos autorais, nos termos da Lei nº 9.610/1998.

A base Superstore segue os termos do Kaggle/Tableau original (uso educacional); ver a fonte em `docs/dicionario_dados.md`.

---

<div align="center">

<img src="https://capsule-render.vercel.app/api?type=waving&height=110&color=0:22d3ee,50:0b3a6b,100:061a36&section=footer" width="100%" alt="" />

*Soluções industriais com análise de dados.*

</div>
