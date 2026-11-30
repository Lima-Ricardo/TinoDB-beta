# From JSON to star schema in 10 minutes

> 📘 **Read on the website:** [From JSON to star schema in 10 minutes](https://lima-ricardo.github.io/TinoDB-beta/docs/en/inicio-rapido.html) · [🇧🇷 Português](../pt/inicio-rapido.md)

*A short, complete walkthrough: create the landing area, write JSON, let TinoDB suggest the model, create the rules and query the star schema.*

## What you will build

Orders arrive from an API as nested JSON (customer inside the order, items in a list). At the end you will have:

- `vendas.cadastro.clientes` and `vendas.cadastro.produtos` (dimensions);
- `vendas.fatos.itens` (fact: one row per order item);
- permanent rules: every new order updates everything by itself.

Run the commands in the console editor (**Queries** tab, **Ctrl+Enter**) or in the `tino` terminal. The trailing `;` is optional.

## 1. Catalogs and sections

```sql
CREATE CATALOG ingestao
CREATE SECTION ingestao.api
CREATE CATALOG vendas
CREATE SECTION vendas.cadastro
CREATE SECTION vendas.fatos
```

## 2. Landing area: JSON goes in raw

```sql
CREATE FACT ingestao.api.pedidos (
  _id        GUID AUTO,
  pedido_id  STRING NOT NULL
) IDEMPOTENT BY (pedido_id)
```

Only the fields you want to guarantee are declared; the rest of the JSON comes in as is. `IDEMPOTENT BY` prevents the same order from being written twice.

## 3. Write a few orders

```sql
INSERT INTO ingestao.api.pedidos VALUES [
  {"pedido_id": "PC-1001", "data": "2026-10-01", "status": "faturado",
   "cliente": {"id": "C01", "nome": "Fazenda Boa Vista", "cidade": "Uberaba"},
   "itens": [{"produto_id": "P33", "descricao": "Fermento Lácteo A", "qtd": 2, "valor": 90.00},
             {"produto_id": "P41", "descricao": "Fermento Lácteo B", "qtd": 1, "valor": 95.50}]},
  {"pedido_id": "PC-1002", "data": "2026-10-02", "status": "faturado",
   "cliente": {"id": "C02", "nome": "Laticínio Serra", "cidade": "Araxá"},
   "itens": [{"produto_id": "P33", "descricao": "Fermento Lácteo A", "qtd": 1, "valor": 90.00}]}
]
```

For a file with one JSON per line: `INSERT BULK INTO ingestao.api.pedidos FROM 'C:/data/pedidos.ndjson'`.

## 4. Profiling: TinoDB suggests the model

```sql
EXPLORE ingestao.api.pedidos
```

![EXPLORE: each field with type, fill rate, distinct values, examples and the modeling suggestion](../../site/src/assets/img/pt/explore.jpg)

The **suggestion** column (in Portuguese in this beta) says what each field looks like: primary key, foreign key to a dimension, attribute, measure, or a date linked to the calendar.

## 5. The rules: dimensions and fact

```sql
PARSE DIM vendas.cadastro.clientes FROM ingestao.api.pedidos
  KEY cliente.id AS cliente_id
  VALUE cliente.nome AS nome, cliente.cidade AS cidade
  LATEST BY data

PARSE DIM vendas.cadastro.produtos FROM ingestao.api.pedidos
  KEY itens[].produto_id AS produto_id
  VALUE itens[].descricao AS descricao

PARSE FACT vendas.fatos.itens FROM ingestao.api.pedidos
  GRAIN itens[]
  KEYS pedido_id, data, status, cliente.id AS cliente_id, itens[].produto_id AS produto_id
  MEASURES itens[].qtd AS qtd, itens[].valor AS valor_unitario
```

- `cliente.id` reads a field inside an object; `itens[].produto_id` reads inside each item of a list.
- `GRAIN itens[]` = one fact row **per item**; the order's keys apply to all its items.
- `LATEST BY data`: if the same customer arrives with different names, the most recent order wins.

## 6. Query the star

```sql
REFRESH
SELECT c.nome AS customer, p.descricao AS product,
       SUM(f.qtd * f.valor_unitario) AS revenue
FROM vendas.fatos.itens f
JOIN vendas.cadastro.clientes c ON f.cliente_id = c.cliente_id
JOIN vendas.cadastro.produtos p ON f.produto_id = p.produto_id
ORDER BY revenue DESC
```

`GROUP BY` is automatic: TinoDB groups by the columns that are not aggregates. `REFRESH` publishes right away instead of waiting for the 20 s batch.

## 7. The rule works by itself

```sql
INSERT INTO ingestao.api.pedidos VALUE {
  "pedido_id": "PC-1003", "data": "2026-10-03", "status": "faturado",
  "cliente": {"id": "C05", "nome": "Laticínio Novo", "cidade": "Uberlândia"},
  "itens": [{"produto_id": "P33", "descricao": "Fermento Lácteo A", "qtd": 4, "valor": 90.00}]
}
```

The response shows what was generated: one new customer in the dimension and one new fact row. An item with an invalid quantity (for example `"qtd": "três"`) is **rejected only in the fact**, with the reason, without dropping the rest of the order.

## Next steps

- Connect Power BI: [Power BI](analista-power-bi.md).
- Create measures such as `receita` and `ticket`: [Measures and calendar](analista-medidas-calendario.md).
- Write through the HTTP API: [HTTP API](dev-api-http.md).
- Quality rules (`CHECK`, `REF`…): [Tables, types and rules](eng-tabelas.md).

---

← Previous: [Install and upgrade](instalacao.md) · [Docs contents](README.md) · Next: [First steps (if you have never used a database)](usuario-primeiros-passos.md) →
