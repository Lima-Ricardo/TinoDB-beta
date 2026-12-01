@@@ introducao | What is TinoDB | comecar
:resumo: TinoDB is a database that writes JSON like a NoSQL store and serves the same data to analytics as facts and dimensions (Kimball model), ready for SQL and Power BI.

## In one sentence

**Write like NoSQL, query like a star schema.** Applications send JSON the way they already do; TinoDB stores it immediately, separates master data (dimensions) from activity (facts) using rules you write once, and Power BI, Excel or SQL find everything ready and related.

![The TinoDB SQL editor with a star query and its result](img:en/editor.jpg)

## Who it is for

| You are… | TinoDB solves |
|---|---|
| **Developer** | Writing free-form JSON without schema migrations at every API change, with idempotency (resending never duplicates) |
| **Data analyst** | Clean, related facts and dimensions in Power BI and Excel without waiting for the nightly ETL |
| **Data engineer** | Declaring the model once (`PARSE` rules) instead of maintaining pipelines, queues and jobs |
| **DBA** | A single executable to install, secure, back up and monitor |
| **Business user** | Importing a spreadsheet, querying without SQL, and building charts and dashboards |

## The problem it solves

Today there are two worlds that don't talk:

- **developers** want to write free-form JSON fast (the MongoDB/Cassandra world);
- **analysts** want clean star schemas for Power BI (the SQL Server, warehouse, lakehouse world).

In between sit ETL, queues, Spark, copies, scheduled jobs and remodeling. Every piece adds delay, cost and a failure point. TinoDB joins both ends in an **operational warehouse**: the database where the application writes and where the analyst queries, with a single model.

## What it does

| Area | Features |
|---|---|
| Writes | Free-form JSON with type validation, `NOT NULL`, `CHECK`, `REF`; idempotency (`IDEMPOTENT BY`); `GUID AUTO` and `ID AUTO`; exact `DECIMAL`; quarantine for rejected records |
| JSON to star schema | `EXPLORE` (JSON profiling), `PARSE DIM` and `PARSE FACT` as **permanent rules** |
| Queries | Full SQL (DataFusion engine), cross-catalog JOINs, measures, automatic calendar, `AS OF`, `DEDUPE`, `MATCH … AGAINST` full-text search |
| BI | PostgreSQL connector (port 8466) with keys and relationships; TMDL model export (`.pbip`) with DAX measures |
| Integration | HTTP API with keys (tokens); Postgres drivers (Npgsql, psycopg, node-postgres, JDBC…) |
| Console | Web console (port 8467): SQL editor, visual flow builder, charts, board, dashboards, import, administration and monitoring |
| Security | Users, roles, MFA, row-level security (RLS), masked `SENSITIVE` columns, audit in `sys.log.historico`, TLS |
| Operations | Windows and Linux service, encrypted online backups, recycle bin (`UNDROP`), `VACUUM`, `OPTIMIZE`, DBA dashboard |

## How these docs are organized

The docs follow the Microsoft Learn style: pick your role in the left menu. Each page explains **what it is**, **what it is for**, **the syntax**, and includes **examples**.

| Role | Start with |
|---|---|
| Never used a database | [First steps](doc:usuario-primeiros-passos) |
| Analyst (Excel, Power BI) | [SQL queries](doc:analista-sql) and [Power BI](doc:analista-power-bi) |
| Developer | [Connect over the Postgres protocol](doc:dev-conexao) and [HTTP API](doc:dev-api-http) |
| Data engineer | [From JSON to star schema](doc:eng-explore-parse) |
| DBA | [Service and configuration](doc:dba-servico-config) |

> [!TIP]
> Want to see it all working in 10 minutes? Follow [From JSON to star schema in 10 minutes](doc:inicio-rapido).

## About this version

This is the **2.0 public beta** (`v2.0.0-beta.2`). It is free to try and use. It comes with no warranty: keep backups and read the [known limitations](doc:limitacoes). Report what you find in [Issues](issues:).

> [!NOTE]
> Command and table names in TinoDB are in Portuguese (for example `sys.log.historico`, the roles `LEITOR`, `ENGENHEIRO`, the calendar columns `nome_mes`). The SQL keywords are standard English. The console itself can switch to English.

@@@ conceitos | Core concepts | comecar
:resumo: The eight concepts that explain how TinoDB thinks: catalog, section and table; fact, dimension and bridge; write engine and analytics; permanent rules; idempotency; quarantine; batch; data format.

## Catalog, section and table

Every object has a **three-level** name: `catalog.section.table`.

| Level | What it is | Example | In Power BI |
|---|---|---|---|
| Catalog | A "database" per subject or project | `vendas` | Database |
| Section | A grouping inside the catalog | `cadastro`, `fatos`, `gold` | Schema |
| Table | The data | `vendas.fatos.itens` | Table |

The creation order is mandatory: **catalog → section → table**. It works for a single catalog, for the medallion architecture (`bronze`, `silver`, `gold`) or for one catalog per system. See [Catalogs and sections](doc:eng-organizacao).

## Fact, dimension and bridge (Kimball)

| Type | Stores | Behavior |
|---|---|---|
| `FACT` | Events and transactions: orders, items, readings, payments | **Immutable by default**: corrections become reversals or adjustments. `MUTABLE` allows updates |
| `DIMENSION` | Master data: customer, product, branch | Resending with different data **updates** the record |
| `BRIDGE` | Many-to-many relationships | Links two dimensions or a fact and a dimension |

A "star" query joins the fact (the center) with the dimensions (the points). Power BI builds that star by itself from the keys.

## Write engine and analytics

TinoDB has two layers, like a sandwich:

| Layer | Technology | Purpose |
|---|---|---|
| **Writes** (bottom bread) | LSM engine (fjall): journal + memtable + compaction, LZ4/ZSTD compression | Fast, safe writes; the **source of truth** |
| **Analytics** (the filling) | Columnar Parquet files | What queries read; derived from the write engine |
| **Queries** (top bread) | DataFusion SQL engine | Reads Parquet; star JOINs |

Writes have priority: no heavy query delays a write (queries run on their own threads).

## The batch (every 20 seconds)

What you write appears in queries at the **next batch**, which runs every 20 seconds and publishes only what changed. To see it immediately, run `REFRESH`. The footer of every result says how old the data is and warns about writes not yet published.

## Permanent rules

`PARSE DIM` and `PARSE FACT` are not one-off loads: they become **rules**. From then on, **every new record** arriving in the source table updates the dimensions and generates the fact rows **in the same atomic batch**: all or nothing. See [From JSON to star schema](doc:eng-explore-parse).

## Idempotency

**Idempotent** means sending the same thing twice has the same effect as sending it once. With `IDEMPOTENT BY (pedido_id)`, resending the same order is recognized as **repeated** and does not duplicate, even with concurrent sends. That is what makes retrying after a network error safe.

## Quarantine

Nothing is silently lost. Every rejected record (wrong type, failed `CHECK`, missing `REF`, broken JSON line) goes to **`sys.log.quarentena`**, with the reason and the original document, so you can fix and resend it. The other records in the batch go in normally.

## Data format and versions

The data folder stores the **format** it is written in. 2.0 uses format 2 (ZSTD compression in the write engine). A newer version opens and migrates older folders (with a safety copy first); an older version **refuses** to open newer data, without touching it. See [Upgrade and troubleshooting](doc:dba-atualizacao-problemas).

## Ports and addresses

| Port | Use |
|---|---|
| **8466** | PostgreSQL connector (Power BI, Excel, DBeaver, drivers) |
| **8467** | Web console and HTTP API |

By default TinoDB only accepts connections from the same computer (`127.0.0.1`). To open it to the network, see [Network and TLS](doc:dba-rede-tls).

@@@ voce-escolhe | Your choice: a database that doesn't impose | comecar
:resumo: TinoDB is not opinionated: it ships with sensible defaults, but you decide. That applies to visualizing data (native charts and dashboards, your own BI tool, or both), to writing, to modeling and to taking your data elsewhere.

## The principle

Two principles guide TinoDB's design:

- **Nothing is hard-wired.** The database has defaults, but the decision of whoever writes the SQL always wins.
- **The database provides the tools; the business decides.** Business rules, governance and privacy compliance are the user's decisions; TinoDB provides the features to carry them out.

In practice: every feature has a default that works on its own, and none of them is mandatory.

## Visualization: native, your own tool, or both

TinoDB **has built-in visualization**, and it is **optional**. You decide whether charts and dashboards live inside the database itself or in a dataviz tool your company already uses. You can also mix them: both paths read the same data, with the same permissions.

| Path | What it is | Good for |
|---|---|---|
| **Quick chart** (native) | **Chart** button on any result: bars, lines or pie | Looking at a number right away, without leaving the editor |
| **Board** (native) | The charts you pinned, refreshed on open, manually or every 30 min, 1 h or 2 h | Following a few indicators day to day |
| **Dashboards** (native) | Pages, cards, indicators, context measures, filters, theme, background, TV mode and schedule | Complete dashboards with no other tool or license |
| **Power BI** | Native PostgreSQL connector, star schema built automatically, TMDL model with DAX measures | Companies that already publish reports in Power BI |
| **Excel** | Quick export or live connection through PostgreSQL | People who work in spreadsheets |
| **Other tools** | Any PostgreSQL-compatible tool uses the same connection details | Teams that already have another BI or dataviz tool |

![Native chart right on the query result](img:en/chart.jpg)

### How to decide

| Situation | Suggestion |
|---|---|
| Small team, wants fast results with no license cost | **Native** visualization |
| The company already runs Power BI, with published reports and governance | **Power BI** through the connector (and the ready-made TMDL model) |
| Analyst who lives in Excel | **Excel** connected to the database |
| Operational dashboard next to the SQL, for the data team | **Native** |
| Executive reports in a corporate tool | **Your tool**, pointed at aggregated MVWs |
| Not sure yet | Start **native** and connect a tool when you need one; the data and the model are the same |

### What applies to both paths

- **The same permissions:** roles, row-level security (`RLS BY`) and masked `SENSITIVE` columns apply to native charts **and** to Power BI.
- **The same model:** the keys and relationships Power BI receives are the same ones the visual builder uses; measures (`CREATE MEASURE`) work in SQL and in dashboards, and become DAX in the TMDL export.
- **The same care for performance:** for many users, point either one at aggregated materialized views.

> [!NOTE] What is beta and what is planned
> Today native dashboards are **private to each user**, and schedules run while the page is open. The full visualization engine (**TinoViz**) is planned for after the beta: sharing dashboards by link, a viewer role (`VIZ`) and server-side scheduled refresh. The goal is not to compete with Power BI feature by feature, but to offer a complete option for those who don't want another tool.

![Native dashboard for a fictitious lab, built only with TinoDB](img:en/lab-visao-geral.jpg)

Details: the [Charts and dashboards](doc:graficos-visao-geral) guide (with a [complete lab example](doc:graficos-exemplo-laboratorio)) · [Power BI](doc:analista-power-bi) · [Excel and other tools](doc:analista-excel-ferramentas).

## Writing: whichever way is easiest

| Method | When |
|---|---|
| HTTP API | Applications, webhooks, collectors |
| PostgreSQL connector (`INSERT`) | Systems that already have a Postgres driver |
| `COPY` and the Import tab | CSV, Excel, JSON and Parquet files |
| `INSERT … VALUE {json}` | Scripts and tests |

All of them go through the same validation, idempotency and modeling rules.

## Modeling: you choose how much the database does

| Choice | Options |
|---|---|
| How you get to the star schema | `PARSE DIM` / `PARSE FACT` rules from raw JSON, **or** create facts and dimensions directly with `CREATE FACT` / `CREATE DIMENSION` and write to them |
| Organization | One catalog, one per system, or the medallion architecture (`bronze`, `silver`, `gold`): none is mandatory |
| Strictness | Only the fields you declare are checked (`NOT NULL`, `CHECK`, `REF`…); the rest of the JSON comes in free |
| Duplicates | `IDEMPOTENT BY`, `DEDUPE EXACT` at write time, `DEDUPE` at query time, or none |
| Freshness | The default 20 s batch, another interval (`lote.segundos`) or `REFRESH` whenever you want |

## Querying: defaults don't rule

| Default | How you decide |
|---|---|
| Automatic `GROUP BY` | Write the `GROUP BY` and it is respected |
| Byte-order text sorting | `ORDER BY … COLLATE "pt-BR"` when you want dictionary order |
| SQL Server's `TOP n` | Or `LIMIT n`, whichever you prefer |
| Regular or materialized view | `CREATE VIEW` always current, or `CREATE MVW` with the result stored |

## Your data, no lock-in

- Analytics is stored in **Parquet**, an open format.
- `COPY … TO` exports any table or query to CSV, Parquet or JSON.
- `SHOW CREATE CATALOG` generates the script that recreates the whole model.
- TinoDB runs **on your own computer or server** and sends data to no one.

If you ever want to take your data to another tool, nothing stands in the way.

@@@ instalacao | Install and upgrade | comecar
:resumo: How to download, install and upgrade TinoDB 2.0 on Windows, Linux and macOS, and where everything lives after installation.

## Download

All files are on the [v2.0.0-beta.2 beta page](release:). The `SHA256SUMS.txt` file lets you check the download was not altered.

| System | File | Notes |
|---|---|---|
| **Windows 10/11 and Server (64-bit)** | `tinodb-v2.0.0-beta.2-windows-x64-instalador.exe` | Recommended: installs as a service |
| Windows portable | `tinodb-v2.0.0-beta.2-windows-x64.zip` | No install; run `tino servir` |
| Debian / Ubuntu | `tinodb_2.0.0-beta.2_amd64.deb` or `_arm64.deb` | With a systemd service |
| Red Hat / Fedora / Rocky / SUSE | `tinodb-2.0.0-beta.2-1.x86_64.rpm` or `.aarch64.rpm` | With a systemd service |
| Linux portable | `tinodb-v2.0.0-beta.2-linux-x64.tar.gz` or `-linux-arm64.tar.gz` | No install |
| macOS | `tinodb-v2.0.0-beta.2-macos-arm64.tar.gz` or `-macos-x64.tar.gz` | Portable only, no service, not officially supported |

To check the downloaded file on Windows:

```powershell
Get-FileHash .\tinodb-v2.0.0-beta.2-windows-x64-instalador.exe -Algorithm SHA256
```

Compare the result with the matching line in `SHA256SUMS.txt`.

## Windows: installer

1. Run `tinodb-v2.0.0-beta.2-windows-x64-instalador.exe`.
2. The executable is not digitally signed yet, so Windows shows **"Windows protected your PC"**. Click **More info → Run anyway**.
3. Accept the administrator prompt.
4. Tick **Install as a service** (TinoDB starts with Windows and restarts itself if it crashes) and, to use the terminal from any folder, **Add to PATH**.
5. Finish and open **http://localhost:8467** in your browser.

| What | Where |
|---|---|
| Program | `C:\Program Files\TinoDB` |
| Data | `C:\ProgramData\TinoDB\dados` (only system, administrators and the service can access it) |
| Configuration | `C:\ProgramData\TinoDB\tino.toml` |
| Log | `C:\ProgramData\TinoDB\logs\tinodb.log` |
| Service | `TinoDB` (Windows Services), account `NT SERVICE\TinoDB` |

**Uninstalling** (Settings → Apps) removes the program and the service and **keeps** data and configuration. The installer screens are in Portuguese in this beta.

## Windows: portable

1. Extract the `.zip` into a folder (e.g. `C:\TinoDB`).
2. Open PowerShell in that folder and run:

```powershell
.\tino.exe servir
```

Data goes to `%LOCALAPPDATA%\TinoDB` (or the folder in the `TINO_DADOS` variable).

## Linux: package

```bash
sudo apt install ./tinodb_2.0.0-beta.2_amd64.deb        # Debian, Ubuntu
sudo dnf install ./tinodb-2.0.0-beta.2-1.x86_64.rpm     # Red Hat, Fedora, Rocky
systemctl status tinodb
```

The package installs the executable at `/usr/bin/tino`, the `tinodb` service (already enabled), the configuration at `/etc/tinodb/tino.toml` and the data at `/var/lib/tinodb`. Logs go to the journal: `journalctl -u tinodb`. Removing the package stops the service and **keeps** data and configuration.

## Linux and macOS: portable

```bash
tar -xzf tinodb-v2.0.0-beta.2-linux-x64.tar.gz
cd tinodb-v2.0.0-beta.2-linux-x64
./tino servir
```

On macOS, allow the unsigned executable the first time:

```bash
xattr -d com.apple.quarantine tino
./tino servir
```

## After installing

| For | Use |
|---|---|
| Console | http://localhost:8467 |
| Power BI and tools | server `localhost:8466` |
| Show the version | `tino --version` |
| Show modes and options | `tino --help` |
| Show the active configuration | `tino config` |

> [!IMPORTANT]
> Until there are users, the database is open (as for testing). **The first user created becomes DBA** and from then on the console and the connector ask for a username and password. See [Users, roles and security](doc:dba-usuarios-seguranca).

## Executable modes

| Command | What it does |
|---|---|
| `tino` | Interactive terminal (`tino>`) + connector + console |
| `tino servir` | Connector + console, no terminal (to leave running) |
| `tino script.tsql` | Runs a script and exits |
| `tino config` / `tino config exemplo` / `tino config criar [path]` | Shows the configuration, the commented template, or writes a `tino.toml` |
| `tino servico instalar \| remover \| iniciar \| parar \| status` | Manages the service (install, remove, start, stop, status) |
| `tino diagnostico` | Installation report to attach to an issue |
| `tino --config <file>` | Uses a specific `tino.toml` |

## Upgrade

Run the new version's installer (or package): the service is stopped, the program replaced and the service started again. Data stays.

- The first time it opens a folder from an older version, TinoDB makes a **safety copy** (`pre-migracao-f<n>-<date>` inside the data folder) and migrates the format.
- **From 0.x to 2.0:** the folder moves to format 2 and 0.2 can no longer open it. Run a `BACKUP` first. Details in [Upgrade and troubleshooting](doc:dba-atualizacao-problemas).

@@@ inicio-rapido | From JSON to star schema in 10 minutes | comecar
:resumo: A short, complete walkthrough: create the landing area, write JSON, let TinoDB suggest the model, create the rules and query the star schema.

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

![EXPLORE: each field with type, fill rate, distinct values, examples and the modeling suggestion](img:pt/explore.jpg)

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

- Connect Power BI: [Power BI](doc:analista-power-bi).
- Create measures such as `receita` and `ticket`: [Measures and calendar](doc:analista-medidas-calendario).
- Write through the HTTP API: [HTTP API](doc:dev-api-http).
- Quality rules (`CHECK`, `REF`…): [Tables, types and rules](doc:eng-tabelas).
