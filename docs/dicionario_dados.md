# Dicionário de dados — Dashboard Executivo

## Fonte

- **Superstore Dataset** — https://www.kaggle.com/datasets/vivek468/superstore-dataset-final
- Criador: Vivek Chowdhury. Licença no Kaggle: “Other (specified in description)” — a descrição credita a Tableau e indica uso educacional.
- Arquivo: `Sample - Superstore.csv`, publicado aqui em `../dados/Sample-Superstore.csv` (transcodificado para UTF-8, conteúdo idêntico).
- **9.994 linhas**, período **2014-01-03 a 2017-12-30**.

## Campos usados

| Campo | Uso no dashboard |
|---|---|
| Order ID | contagem de pedidos e ticket médio |
| Order Date | série temporal e crescimento anual |
| Customer ID | contagem de clientes (793) |
| Segment | participação por segmento (Consumidor/Corporativo/Home Office) |
| Category | receita por categoria |
| Product Name | ranking de top produtos |
| Sales | receita |
| Quantity / Discount | contexto da venda |
| Profit | lucro e margem |

## Regras

- Valores em **US$** (base americana), sem conversão para R$.
- Sem visitas/leads na base: **conversão não existe** e não é inventada.
- Agregados do modelo embutidos via Power Query `#table`; KPIs auditáveis em `../dados/kpis-vendas.json`.
