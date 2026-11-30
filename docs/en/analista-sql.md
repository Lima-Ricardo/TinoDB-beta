# SQL queries

> 📘 **Read on the website:** [SQL queries](https://lima-ricardo.github.io/TinoDB-beta/docs/en/analista-sql.html) · [🇧🇷 Português](../pt/analista-sql.md)

*Everything TinoDB's query SQL accepts: three-level names, star and cross-catalog JOINs, automatic GROUP BY, TOP, functions, JSON, inspection commands and data freshness.*

## The basics

TinoDB uses the **DataFusion** engine: standard analytical SQL (PostgreSQL style), with a few extras.

```sql
SELECT c.cidade, SUM(f.qtd * f.valor_unitario) AS revenue
FROM vendas.fatos.itens f
JOIN vendas.cadastro.clientes c ON f.cliente_id = c.cliente_id
WHERE f.data >= '2026-01-01'
ORDER BY revenue DESC
```

| Rule | Detail |
|---|---|
| Names | Always `catalog.section.table`. Through the connector with `dbname=vendas`, `section.table` is enough |
| `;` | Optional at the end of each command |
| Case | Keywords are case-insensitive |
| Several commands | You can run several at once; each becomes a result tab |
| Selection | Select part of the text and **Ctrl+Enter** runs only that |

## Automatic GROUP BY

You don't need to write `GROUP BY`: TinoDB groups by the columns that are not aggregates.

```sql
SELECT cidade, SUM(valor) FROM vendas.fatos.itens f
JOIN vendas.cadastro.clientes c ON f.cliente_id = c.cliente_id
-- same as ... GROUP BY cidade
```

If you write `GROUP BY`, it is respected.

## TOP n

SQL Server's `TOP` works too (it becomes `LIMIT`):

```sql
SELECT TOP 100 * FROM vendas.fatos.itens
SELECT TOP (10) cliente_id, SUM(qtd) AS q FROM vendas.fatos.itens ORDER BY q DESC
```

## Cross-catalog JOINs

Since every table has a full name, you can combine different systems in one query:

```sql
SELECT e.produto, e.saldo, v.receita
FROM estoque.cadastro.saldos e
JOIN vendas.gold.receita_por_produto v ON e.produto = v.produto_id
```

## Useful functions

| Type | Examples |
|---|---|
| Text | `UPPER`, `LOWER`, `TRIM`, `LENGTH`, `CONCAT`, `SUBSTR`, `REPLACE`, `unaccent` |
| Number | `ROUND`, `ABS`, `CEIL`, `FLOOR`, `COALESCE` |
| Date | `current_date`, `date_trunc('month', data)`, `extract(year FROM data)`, `to_char(data, 'DD/MM/YYYY')` |
| Aggregate | `SUM`, `AVG`, `MIN`, `MAX`, `COUNT`, `COUNT(DISTINCT …)`, `MEDIAN` |
| Window | `ROW_NUMBER()`, `RANK()`, `SUM(...) OVER (PARTITION BY … ORDER BY …)` |
| Condition | `CASE WHEN … THEN … ELSE … END` |

Date difference: `current_date - data` (`age()` does not exist yet). Numeric `to_char` does not exist yet: format in your BI tool or use `ROUND`.

## JSON fields

JSON columns (or free fields that came from JSON) use PostgreSQL operators:

```sql
SELECT doc ->> 'status' AS status,            -- text
       doc -> 'itens' -> 0 AS first_item,     -- JSON
       json_extract_path_text(doc, 'cliente', 'nome') AS customer
FROM ingestao.api.eventos
```

## Commands to explore the database

| Command | Shows |
|---|---|
| `SHOW CATALOGS` | Catalogs |
| `SHOW SECTIONS [catalog]` | Sections |
| `SHOW TABLES` | Tables and their type (FACT, DIMENSION, BRIDGE, MVW, VIEW) |
| `DESCRIBE table` | Fields, types, key, idempotency and comments |
| `SHOW RULES` | Active `PARSE DIM` / `PARSE FACT` rules |
| `SHOW MEASURES` | Measures |
| `SHOW CREATE TABLE table` | The command that creates the table (or the rule that generates it) |
| `EXPLORE table [LIMIT n]` | Field profiling with modeling suggestions |
| `EXPLAIN [ANALYZE] SELECT …` | The query plan and warnings (see [Database as code and tuning](eng-codigo-otimizacao.md#explain)) |

## How fresh the data is

Queries read the analytics layer, published in **batches every 20 seconds**. The footer of every result says "data from the last batch, N s ago" and warns about unpublished writes. To publish right now:

```sql
REFRESH
```

## Screen limits

The console shows up to **5,000 rows** per result, and the CSV and Excel buttons export those rows. To get everything, use Power BI, Excel connected to the database, or `COPY (SELECT …) TO` (DBA).

## PostgreSQL compatibility

A suite of 64 common analytical queries runs on every release: 60 work. Not yet: `age()`, numeric `to_char`, `WITH RECURSIVE t(n)` with column names in `WITH` (name them in the `SELECT`), and two result columns with the same name (use `AS`).

---

← Previous: [Native or external tool?](graficos-ferramentas-externas.md) · [Docs contents](README.md) · Next: [Text: ordering, accents and search](analista-busca-texto.md) →
