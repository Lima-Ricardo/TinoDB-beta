@@@ analista-sql | SQL queries | analista
:resumo: Everything TinoDB's query SQL accepts: three-level names, star and cross-catalog JOINs, automatic GROUP BY, TOP, functions, JSON, inspection commands and data freshness.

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
| `EXPLAIN [ANALYZE] SELECT …` | The query plan and warnings (see [Database as code and tuning](doc:eng-codigo-otimizacao#explain)) |

## How fresh the data is

Queries read the analytics layer, published in **batches every 20 seconds**. The footer of every result says "data from the last batch, N s ago" and warns about unpublished writes. To publish right now:

```sql
REFRESH
```

## Screen limits

The console shows up to **5,000 rows** per result, and the CSV and Excel buttons export those rows. To get everything, use Power BI, Excel connected to the database, or `COPY (SELECT …) TO` (DBA).

## PostgreSQL compatibility

A suite of 64 common analytical queries runs on every release: 60 work. Not yet: `age()`, numeric `to_char`, `WITH RECURSIVE t(n)` with column names in `WITH` (name them in the `SELECT`), and two result columns with the same name (use `AS`).

@@@ analista-busca-texto | Text: ordering, accents and search | analista
:resumo: Sort names in dictionary order (COLLATE), compare without accents (unaccent) and search by words with relevance, plurals and typo tolerance (MATCH … AGAINST).

## Dictionary order: `COLLATE`

By default, text is compared byte by byte: fast, but `Zé` comes before `ana`, and `Álvaro` after `Zuleica`. With `COLLATE`, the order is the dictionary's.

```sql
SELECT nome FROM vendas.cadastro.clientes ORDER BY nome COLLATE "pt-BR"
--  Álvaro, ana, Ana, Ângela, eduardo, Érico, João, Zuleica

SELECT nome, ROW_NUMBER() OVER (ORDER BY nome COLLATE "pt-BR") AS position
FROM vendas.cadastro.clientes

SELECT nome FROM vendas.cadastro.clientes WHERE nome COLLATE "pt-BR" < 'M'
```

| Rule | Detail |
|---|---|
| Three levels | First the letter without accent or case; on a tie, unaccented before accented (`e` < `é`); then lowercase before uppercase |
| Languages | Applies to Latin alphabets: `"pt-BR"`, `"es"`, `"en"`… (the name doesn't change the rule). `COLLATE "C"` is byte order |
| Where it applies | `ORDER BY` (including inside `OVER`) and comparisons (`<`, `>`, `=`). Ignored elsewhere |
| Console | The grid sorts in pt-BR order when you click a header |

## Without accents: `unaccent`

```sql
SELECT * FROM vendas.cadastro.clientes WHERE unaccent(lower(nome)) = 'joao'   -- finds João, JOÃO, joão
SELECT unaccent('Ação')                                                         -- Acao
```

## Full-text search: `MATCH … AGAINST`

The same syntax as MySQL, in any query (console, terminal, Power BI and tools through the connector).

### Natural mode (with relevance)

```sql
SELECT codigo, nome, MATCH (nome, descricao) AGAINST ('fermentos lacteos') AS relevance
FROM loja.cadastro.produtos
WHERE MATCH (nome, descricao) AGAINST ('fermentos lacteos')
ORDER BY relevance DESC
```

The value is the **relevance** (0 = no match). To require a minimum: `WHERE MATCH (nome) AGAINST ('fermento') > 1.2`.

### Boolean mode

```sql
SELECT * FROM loja.cadastro.produtos
WHERE estoque > 0
  AND MATCH (nome, descricao) AGAINST ('+fermento -vencido "para queijos" lact*' IN BOOLEAN MODE)
```

| Symbol | Meaning |
|---|---|
| `+word` | Required |
| `-word` | Forbidden |
| `wor*` | Word prefix |
| `"exact phrase"` | The words together, in that order |
| `~word` | Lowers the word's weight |

### What the analyzer understands

| The analyzer… | Example |
|---|---|
| ignores case and accents | `lacteo` finds `Lácteo` |
| merges singular and plural (Portuguese rules) | `fermentos` = `fermento`, `pães` = `pão`, `papéis` = `papel` |
| drops stop words | `de`, `para`, `com`, `the`… |
| in natural mode, accepts word prefixes | `queij` finds `queijo` |
| in natural mode, tolerates typos | `fremento` finds `fermento` |
| weighs phrases and short texts more | `"cultura liofilizada"` scores higher than the loose words |

In boolean mode you get exactly what you asked for (no typo tolerance). Columns can be of any type and from different tables in a `JOIN`. `WITH QUERY EXPANSION` is not supported yet. The analyzer is built for Portuguese, with basic English.

@@@ analista-passado-duplicatas | Query the past and remove duplicates | analista
:resumo: AS OF shows a table as it was at a moment in the last 7 days; DEDUPE returns one row per key, the latest or the oldest.

## `AS OF`: the table as it was

```sql
SELECT * FROM vendas.cadastro.produtos AS OF '2026-10-03 14:00'     -- date and time in UTC
SELECT SUM(qtd) FROM vendas.fatos.itens AS OF 2 HOURS AGO          -- or MINUTES AGO, DAYS AGO

-- past vs present: yesterday's and today's price
SELECT p.codigo, p.preco AS price_yesterday, hoje.preco
FROM vendas.cadastro.produtos AS OF 1 DAYS AGO p
JOIN vendas.cadastro.produtos hoje ON p.codigo = hoje.codigo
```

**What it is for:** auditing a change, checking yesterday's report, comparing before and after a load, recovering a value changed by mistake.

| Rule | Detail |
|---|---|
| Range | The last **7 days** (the change log retention, `TINO_LIXEIRA_DIAS`) |
| How it works | Starts from the current state and undoes the writes, updates and deletes made after that moment |
| Where | Any table, in the console, the terminal and BI tools; respects permissions |
| Time | In **UTC** |
| Not for | MVWs: use the source table |

## `DEDUPE` in queries

When a table has several versions of the same record (a history, an integration that resends), `DEDUPE` returns **one row per key**:

```sql
SELECT * FROM ingestao.api.clientes_hist DEDUPE                                -- exact copies
SELECT * FROM ingestao.api.clientes_hist DEDUPE BY cliente_id LATEST           -- the latest
SELECT * FROM ingestao.api.clientes_hist DEDUPE BY cliente_id OLDEST           -- the oldest
SELECT * FROM ingestao.api.clientes_hist DEDUPE BY cliente_id LATEST BY alterado_em
SELECT h.nome FROM ingestao.api.clientes_hist AS h DEDUPE BY cliente_id JOIN ...
```

| Form | Behavior |
|---|---|
| `DEDUPE` (no `BY`) | Compares all business fields (ignores `_id` and internal columns) |
| `BY key LATEST` / `OLDEST` | One row per key, by arrival order (the database `_id` is time-ordered) |
| `LATEST BY column` | Uses that column to decide which is the most recent |

To drop duplicates at **write** time, see `DEDUPE EXACT` in [Tables, types and rules](doc:eng-tabelas#dedupe-exact-duplicates-at-write-time).

@@@ analista-medidas-calendario | Measures and automatic calendar | analista
:resumo: Measures are calculations stored in the database and used like columns, with automatic GROUP BY; the automatic calendar gives every catalog a ready-made date table.

## Measures: `CREATE MEASURE`

A **measure** is a named calculation stored in the database and used as if it were a column. Everyone computes "revenue" the same way.

```sql
CREATE MEASURE vendas.fatos.receita  = SUM(qtd * valor_unitario)
CREATE MEASURE vendas.fatos.pedidos  = COUNT(DISTINCT pedido_id)
CREATE MEASURE vendas.fatos.ticket   = receita / pedidos                -- measure using measures
CREATE MEASURE vendas.fatos.part     = PERCENT OF TOTAL(receita)        -- % of total
CREATE MEASURE vendas.fatos.cancel   = PERCENT(COUNT(CASE WHEN status = 'cancelado' THEN 1 END), COUNT(*))
CREATE OR REPLACE MEASURE vendas.fatos.receita = SUM(qtd * valor_unitario * 0.95)
DROP MEASURE [IF EXISTS] vendas.fatos.part
SHOW MEASURES
```

Using them:

```sql
SELECT c.cidade, receita, ticket, part
FROM vendas.fatos.itens f
JOIN vendas.cadastro.clientes c ON f.cliente_id = c.cliente_id
ORDER BY receita DESC
```

| Rule | Behavior |
|---|---|
| Name | `catalog.section.measure`; in queries the short name is enough (or the full one if two share a name) |
| Conflict | A measure cannot have the name of a column in the catalog |
| Measure in measure | Allowed; a measure that uses itself is rejected |
| Built-in functions | `PERCENT(part, total)` and `PERCENT OF TOTAL(value)` |
| `GROUP BY` | Automatic, by the columns that are not measures |
| Rename / drop | Measures follow their section and catalog; `DROP` without `CASCADE` is refused if measures exist |
| Power BI | They become DAX measures in the TMDL export ([Power BI](doc:analista-power-bi#ready-made-model-tmdl-export)) |

## Automatic calendar

Every catalog with `DATE` columns gets the table **`catalog.calendario.datas`**: one row per day, covering whole years of the data, refreshed every batch. Column names are in Portuguese:

| Column | Example (2024-03-16) |
|---|---|
| `data` (key) | 2024-03-16 |
| `ano`, `semestre`, `trimestre`, `mes` (year, half, quarter, month) | 2024, 1, 1, 3 |
| `nome_mes`, `mes_abrev` (month name, short) | Março, Mar |
| `ano_mes` (number, for sorting), `mes_ano` | 202403, 2024-03 |
| `semana_ano`, `dia`, `dia_semana` (1 = Sunday), `nome_dia` | 11, 16, 7, Sábado |
| `fim_de_semana` (weekend) | true |

```sql
SELECT c.nome_mes, receita
FROM vendas.fatos.itens f
JOIN vendas.calendario.datas c ON f.data = c.data
ORDER BY c.ano_mes
```

In Power BI, facts with a `data` column arrive **already linked to the calendar** (one-to-many), and the table is marked as a date table in the TMDL export. The `calendario` section is reserved.

@@@ analista-views | Views and materialized views | analista
:resumo: CREATE VIEW stores only the query (always over current data); CREATE MVW stores the result and recomputes itself every batch, including incrementally.

## Which to use

| | `VIEW` | `MVW` (materialized) |
|---|---|---|
| Stores | Only the query | The ready result |
| Cost of each read | Runs the whole query | Reads the result |
| Refresh | Always current | Recomputed every batch when the source changes |
| Good for | Migrating SQL from other databases, shortcuts, simple layers | Heavy reports, Excel, dashboards with many users |

## `CREATE VIEW`

```sql
CREATE VIEW vendas.cadastro.clientes_ativos AS
  SELECT * FROM vendas.cadastro.clientes WHERE ativo
CREATE OR REPLACE VIEW vendas.cadastro.ativos_sp AS
  SELECT cod, nome FROM vendas.cadastro.clientes_ativos WHERE uf = 'SP'
DROP VIEW vendas.cadastro.clientes_ativos CASCADE     -- also drops what depends on it
UNDROP VIEW vendas.cadastro.clientes_ativos
SHOW CREATE VIEW vendas.cadastro.ativos_sp
```

- A view can use another; cycles (A uses B, B uses A) are rejected. A query that doesn't work is rejected without storing anything.
- Visible to BI tools and in `SHOW TABLES`; included in backups, `CLONE` and the recycle bin.
- **Permission:** create, whoever models the catalog; read, whoever can read the source tables.

## `CREATE MVW`

```sql
CREATE MVW vendas.gold.receita_mensal INCREMENTAL BY ano_mes AS
SELECT c.ano_mes, c.nome_mes, f.status, receita            -- measures and automatic GROUP BY work here
FROM vendas.fatos.itens f JOIN vendas.calendario.datas c ON f.data = c.data

CREATE OR REPLACE MVW vendas.gold.receita_mensal AS ...    -- replaces the query
REFRESH MVW vendas.gold.receita_mensal [FULL]              -- recompute now
DROP MVW [IF EXISTS] vendas.gold.receita_mensal [CASCADE]
UNDROP MVW vendas.gold.receita_mensal
SHOW CREATE MVW vendas.gold.receita_mensal
```

| Rule | Behavior |
|---|---|
| Recompute | In the batch, only when a source changed; an MVW can read another created earlier |
| `INCREMENTAL BY column` | Keeps rows before the column's last value and recomputes from there (ideal for facts). A late record with an earlier date goes in with `REFRESH MVW … FULL` |
| Column vs measure with same name | The column wins inside the `SELECT` that reads its table |
| `DROP TABLE` of a source | Refused if an MVW reads it; `CASCADE` drops the MVWs too |
| Rename | MVWs follow (name and query) |
| Reopen the database | MVWs are recomputed |
| Power BI and Excel | An MVW looks like a regular table |

> [!TIP]
> Many live dashboards over a large fact? Create an aggregated MVW (per day, per customer) and point the dashboards at it. The heavy query runs once per batch, not once per user.

@@@ analista-construtor-fluxo | Visual flow builder | analista
:resumo: The builder assembles queries step by step without writing SQL and shows the generated SQL; it also turns existing SQL into a flow. Each of the 15 steps explained.

## Open it

- **Build** on the toolbar (or **Ctrl+K → Visual builder**).
- **View as flow** turns the editor's SQL into steps.

There are two modes: **Simple** (fields, totals, filters, sort and limit on one screen) and **Flow** (chained steps on a canvas).

![The builder in flow mode: catalog, canvas and step configuration](img:en/flow.jpg)

## How to build a flow

1. In the catalog on the left, click a table's **+** (or tick columns) to create the first step.
2. Click the **+** between boxes and pick a step.
3. Configure it in the **Configure step** panel and click **Apply**.
4. **Test flow** runs each step: those that worked get a ✓; the **Result preview** shows the rows.
5. **View generated SQL** (at the bottom) shows the SQL. The preview changes nothing in the database.

## The steps

| Step | What it does | SQL equivalent |
|---|---|---|
| **Source** | A table, view or MVW; pick columns or bring all | `FROM table` |
| **Select columns** | Picks and renames columns | `SELECT a, b AS c` |
| **Filter rows** | Conditions (equals, differs, greater, contains, starts with, one of, empty…) | `WHERE` |
| **Calculated column** | New column from an expression | `SELECT qtd * valor AS total` |
| **Join** | Links another step by keys; `INNER`, `LEFT`, `RIGHT`, `FULL OUTER`; declared cardinality | `JOIN … ON` |
| **Group and summarize** | Groups by columns and computes sum, average, count, distinct, min, max | `GROUP BY` |
| **Sort and limit** | Ascending/descending order and the first N rows | `ORDER BY … LIMIT` |
| **Ranking** | Position per group (`ROW_NUMBER`, `RANK`) | `RANK() OVER (…)` |
| **Running totals and comparisons** | Cumulative total, previous row's value, difference | `SUM() OVER`, `LAG` |
| **Conditional column** | Bands and categories by condition | `CASE WHEN` |
| **Remove duplicates** | One row per key, with order and tie-break | `ROW_NUMBER … QUALIFY` |
| **Combine sources** | Stacks the results of two steps | `UNION` |
| **Rows to columns (pivot)** | A column's values become columns | pivot with `CASE` |
| **Reusable step (CTE)** | Named step used by others | `WITH step AS (…)` |
| **Advanced SQL query** | A piece written in SQL inside the flow | Free SQL |
| **Materialized view** | Saves the flow's result as an MVW | `CREATE MVW` |

![All step types available in flow mode](img:en/flow-menu.jpg)

## Joins by dragging

When you add a table, the builder suggests links from the keys (the same ones Power BI uses). You can link fields by **dragging one key onto another** and choose the join type and cardinality (one-to-many, many-to-one, one-to-one).

## Current limits

- Very complex SQL may not convert back to visual: parts without an equivalent step become an **Advanced SQL query**.
- Remove duplicates works on the main table, before joins.
- Visual filters are `WHERE`; `HAVING` still requires SQL mode.

@@@ analista-power-bi | Power BI | analista
:resumo: Connect Power BI to TinoDB through the native PostgreSQL connector, with the star schema built automatically, TLS, MFA and a ready-made TMDL model with DAX measures.

## Connect

1. In Power BI Desktop: **Get data → PostgreSQL database**.
2. **Server:** `localhost:8466` (or the server name your DBA gives you, e.g. `db.company.local:8466`).
3. **Database:** the **catalog** (e.g. `vendas`).
4. **Mode:** **Import** (DirectQuery has not been tested in this beta).
5. **Credentials:** *Database* (Basic) with your TinoDB username and password. With MFA on: `password:123456` (the code at the end). With no users registered, any username and password.
6. Select the tables and click **Load**.

## How TinoDB looks in Power BI

| In TinoDB | In Power BI |
|---|---|
| Catalog (`vendas`) | Database |
| Section (`cadastro`, `fatos`) | Schema |
| Dimension `PRIMARY KEY` and fact `_linha` | Primary keys |
| `REF`, or a fact field named like a dimension's key | **One-to-many relationship** |
| `DATE` / `DECIMAL` / `INT` | Date / Decimal number / Whole number |
| `COMMENT ON` | Table, column or measure description |
| MVW and VIEW | Regular tables |

**Result:** Power BI creates the relationships and builds the star in Model view **with no manual setup**.

## Encrypted connection (TLS)

The connector supports TLS: "Use encrypted connection" can stay ticked. On first start, TinoDB creates a **local certificate authority**. To make Windows trust it, once, **for your user** (no administrator needed):

```powershell
# installed as a service (installer)
certutil -user -addstore Root C:\ProgramData\TinoDB\dados\tls\ca.crt
```

In portable mode, `ca.crt` is in the `tls` folder inside the data folder (`tino config` shows which). With a company certificate, the DBA sets `tls.certificado` and `tls.chave` (see [Network and TLS](doc:dba-rede-tls)).

## Ready-made model: TMDL export

```sql
EXPORT CATALOG vendas TO POWERBI 'C:\projects\vendas.pbip'
```

Generates a Power BI project (`.pbip`) with the **semantic model in TMDL**: the catalog's tables (facts, dimensions, calendar and MVWs) reading TinoDB through the connector, column types, relationships (`REF`, names matching the key, and the calendar marked as a date table) and **DAX measures**:

| Measure in TinoDB | Generated DAX |
|---|---|
| `SUM(valor)` | `SUM('itens'[valor])` |
| `SUM(qtd * valor_unitario)` | `SUMX('itens', 'itens'[qtd] * 'itens'[valor_unitario])` |
| `COUNT(DISTINCT pedido_id)` | `DISTINCTCOUNT('itens'[pedido_id])` |
| `receita / pedidos` | `DIVIDE([receita], [pedidos])` |
| `PERCENT OF TOTAL(receita)` | `DIVIDE([receita], CALCULATE([receita], ALL('itens'))) * 100` |
| `COUNT(CASE WHEN status = 'c' THEN 1 END)` | `COUNTX('itens', IF('itens'[status] = "c", 1, BLANK()))` |

- A formula without an exact translation (e.g. `MEDIAN`) **is left out with a warning**, never turned into wrong DAX; use an MVW for it.
- Re-exporting replaces only the model: the report visuals are never overwritten.
- The catalog's modeler generates it; the analyst opens the `.pbip` in Power BI Desktop.

## Good practices

- Scheduled refresh in the Power BI service: use a **service account without MFA**, with the `LEITOR` (reader) role.
- Very large facts: point reports at aggregated MVWs.
- TinoDB's row-level security (`RLS BY`) also applies in Power BI: each user receives only their rows.

@@@ analista-excel-ferramentas | Excel and other tools | analista
:resumo: Getting data into Excel (quick export or live connection), and connecting DBeaver and other PostgreSQL-compatible tools.

## Excel: quick export

Run the query and click **Excel** (or **CSV**) on the result. It takes what is on screen (up to 5,000 rows). The screen shows Brazilian number formatting; the file keeps the original value.

## Excel connected to the database

*Data → Get Data → From Database → From PostgreSQL Database*, with the same server and credentials as Power BI (server `localhost:8466`, database = catalog). Point Excel at an MVW to receive measures already computed.

> [!NOTE]
> The PostgreSQL ODBC driver has not been officially tested in this beta. It should work over the same protocol; if you test it, tell us in an issue.

## DBeaver (JDBC)

1. New **PostgreSQL** connection.
2. Host `localhost`, port `8466`, database = the catalog, TinoDB username and password.
3. Under *SSL*, use `require` (or turn it off for local tests).

Tested with pgjdbc 42.7.13: tree with keys and relationships, open data, editor, grid editing, stop button, sessions and metadata. TinoDB's messages (written, rejected) show in the **Output** tab as notices.

## Other tools

Any PostgreSQL-compatible tool uses the same connection details. Tested: Npgsql (.NET, Power BI's driver), psycopg 3 and pg8000 (Python), node-postgres (Node.js), tokio-postgres (Rust) and JDBC. Not yet tested: psql, ODBC and pgAdmin. See [Connect over the Postgres protocol](doc:dev-conexao).

## Legacy encodings

Clients asking for another `client_encoding` (psql in the Windows console, "ANSI" ODBC, systems in `LATIN1`/`WIN1252`) send and receive text in that encoding; also with `SET client_encoding = 'WIN1252'`. Characters missing from the client's encoding come out as `?`.
