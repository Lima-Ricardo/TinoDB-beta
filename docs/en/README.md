# TinoDB 2.0 documentation (beta)

> 📘 The complete documentation, organized by role. Also on the website, with search: **[https://lima-ricardo.github.io/TinoDB-beta/docs/en/introducao.html](https://lima-ricardo.github.io/TinoDB-beta/docs/en/introducao.html)**

[🇧🇷 Português](../pt/README.md)

## Get started

| | |
|---|---|
| [What is TinoDB](introducao.md) | TinoDB is a database that writes JSON like a NoSQL store and serves the same data to analytics as facts and dimensions (Kimball model), ready for SQL and Power BI. |
| [Core concepts](conceitos.md) | The eight concepts that explain how TinoDB thinks: catalog, section and table; fact, dimension and bridge; write engine and analytics; permanent rules; idempotency; quarantine; batch; data format. |
| [Your choice: a database that doesn't impose](voce-escolhe.md) | TinoDB is not opinionated: it ships with sensible defaults, but you decide. That applies to visualizing data (native charts and dashboards, your own BI tool, or both), to writing, to modeling and to taking your data elsewhere. |
| [Install and upgrade](instalacao.md) | How to download, install and upgrade TinoDB 2.0 on Windows, Linux and macOS, and where everything lives after installation. |
| [From JSON to star schema in 10 minutes](inicio-rapido.md) | A short, complete walkthrough: create the landing area, write JSON, let TinoDB suggest the model, create the rules and query the star schema. |

## General user

| | |
|---|---|
| [First steps (if you have never used a database)](usuario-primeiros-passos.md) | Explained from scratch, without jargon: what TinoDB is, how to install it on Windows and how to sign in for the first time. Follow the steps in order, one at a time. |
| [Getting to know the console](usuario-interface.md) | A tour of the TinoDB screen: the top menu, the toolbar, the catalog on the left, the editor, the result and the footer. |
| [Import a spreadsheet or file](usuario-importar.md) | How to bring an Excel spreadsheet, a CSV, a JSON or a Parquet file into TinoDB from the screen, without commands, and how to undo a wrong import. |
| [Query without writing SQL](usuario-consultar-sem-sql.md) | How to open a table's data, filter the result and build questions by clicking with the visual builder, without knowing SQL. |
| [Charts, board and dashboards](usuario-graficos-dashboards.md) | How to turn a result into a chart, pin it to the Board, and build dashboards with pages, cards, indicators and automatic refresh. |
| [My account, language and help](usuario-conta-ajuda.md) | Change your password, turn on two-step verification, switch language and theme, sign out, and what to do when something does not work. |

## Charts and dashboards

| | |
|---|---|
| [Native visualization: overview](graficos-visao-geral.md) | TinoDB has charts and dashboards inside the database itself, with nothing to install. They are optional: you decide whether to use the native visualization, your BI tool, or both. |
| [Quick chart and Board](graficos-rapido-painel.md) | Turn any result into a chart with one click and pin the important ones to the Board tab, which re-runs the queries on its own. |
| [Dashboards step by step](graficos-dashboards.md) | Build a dashboard with pages, KPIs, charts and tables: create, test each card, save, edit, copy, export and import. |
| [Cards, measures and filters](graficos-cartoes.md) | Two ways to calculate a card: ready-made SQL (with the database measures) or context measures built in the dashboard itself; plus visual and page filters. |
| [Appearance, pages, layout and TV mode](graficos-aparencia.md) | Customize each card and the whole dashboard: format, palette, pages, free layout, theme, logo, Figma background, navigation, schedule and presentation mode. |
| [Complete example: clinical lab](graficos-exemplo-laboratorio.md) | From JSON to a three-page dashboard: a fictitious lab with 29 thousand visits and 87 thousand tests, modeled as a star, with measures, an MVW and native visualization. |
| [Best practices and choosing a chart](graficos-boas-praticas.md) | Which chart answers which question, how to keep dashboards fast and secure, and common mistakes. |
| [Native or external tool?](graficos-ferramentas-externas.md) | When to use TinoDB dashboards, when to use Power BI, Excel or another tool, and how to use both together. |

## Data analyst

| | |
|---|---|
| [SQL queries](analista-sql.md) | Everything TinoDB's query SQL accepts: three-level names, star and cross-catalog JOINs, automatic GROUP BY, TOP, functions, JSON, inspection commands and data freshness. |
| [Text: ordering, accents and search](analista-busca-texto.md) | Sort names in dictionary order (COLLATE), compare without accents (unaccent) and search by words with relevance, plurals and typo tolerance (MATCH … AGAINST). |
| [Query the past and remove duplicates](analista-passado-duplicatas.md) | AS OF shows a table as it was at a moment in the last 7 days; DEDUPE returns one row per key, the latest or the oldest. |
| [Measures and automatic calendar](analista-medidas-calendario.md) | Measures are calculations stored in the database and used like columns, with automatic GROUP BY; the automatic calendar gives every catalog a ready-made date table. |
| [Views and materialized views](analista-views.md) | CREATE VIEW stores only the query (always over current data); CREATE MVW stores the result and recomputes itself every batch, including incrementally. |
| [Visual flow builder](analista-construtor-fluxo.md) | The builder assembles queries step by step without writing SQL and shows the generated SQL; it also turns existing SQL into a flow. Each of the 15 steps explained. |
| [Power BI](analista-power-bi.md) | Connect Power BI to TinoDB through the native PostgreSQL connector, with the star schema built automatically, TLS, MFA and a ready-made TMDL model with DAX measures. |
| [Excel and other tools](analista-excel-ferramentas.md) | Getting data into Excel (quick export or live connection), and connecting DBeaver and other PostgreSQL-compatible tools. |

## Developer

| | |
|---|---|
| [Connect over the Postgres protocol](dev-conexao.md) | TinoDB speaks the PostgreSQL protocol on port 8466: any Postgres driver connects, queries and writes. Connection strings and examples in Python, .NET, Node.js, Java and Rust. |
| [Write data (INSERT)](dev-gravar.md) | The ways to write (JSON, list, NDJSON, standard INSERT), what the response reports, idempotency, automatic identifiers, durability and quarantine. |
| [HTTP API](dev-api-http.md) | Write to and query TinoDB over HTTP with scoped, expiring keys (tokens): creating keys, routes, formats, errors, limits and examples in curl, Python and JavaScript. |
| [Update, delete and sync data](dev-alterar.md) | UPDATE, DELETE, UNDELETE and MERGE INTO: syntax, safety rules (mandatory WHERE, all or nothing), immutable facts and the change log. |
| [Variables, functions and triggers](dev-funcoes-gatilhos.md) | DECLARE for script variables, DECLARE FUNCTION for functions stored in the database, and TRIGGER to fire functions on INSERT, UPDATE, DELETE and LOGIN. |
| [Errors, transactions and cancellation](dev-erros-transacoes.md) | SQLSTATE error codes, how TinoDB handles BEGIN/COMMIT/ROLLBACK, cancellation, per-query time limits and the limits the server enforces. |

## Data engineer

| | |
|---|---|
| [Catalogs and sections](eng-organizacao.md) | How to organize the database in catalogs and sections (including bronze, silver and gold layers), rename without copying data, drop with safeguards and empty tables. |
| [Tables, types and quality rules](eng-tabelas.md) | CREATE FACT, DIMENSION and BRIDGE; the data types; and the rules that protect writes: NOT NULL, REF, CARRY, CHECK, UNIQUE, DEFAULT, IN, PATTERN, SENSITIVE, DEDUPE EXACT and quarantine. |
| [From JSON to star schema: EXPLORE and PARSE](eng-explore-parse.md) | The heart of TinoDB: EXPLORE profiles the JSON and suggests the model; PARSE DIM and PARSE FACT extract dimensions and facts and become permanent, atomic rules that can be reprocessed without duplicates. |
| [Business events: EMIT, BALANCE and CANCEL](eng-eventos.md) | A write generates records in other tables in the same atomic batch (EMIT TO), keeps balances that never go negative (BALANCE BY) and handles reversals and partial returns (CANCEL). |
| [Import and export files (COPY)](eng-copy.md) | COPY imports CSV, TSV, Excel, JSON and Parquet through the normal write path (with rules and quarantine) and exports tables or queries; encodings, Brazilian formats, re-import without duplicates, all-or-nothing and UNDO IMPORT. |
| [Change structure and rules (ALTER)](eng-alter.md) | ALTER TABLE changes columns (add, rename, change type, drop); ALTER RULES changes business rules. Everything is checked against existing data before it takes effect. |
| [Database as code and tuning](eng-codigo-otimizacao.md) | COMMENT ON and SHOW CREATE to document and version the model in Git; OPTIMIZE ORDER BY, incremental MVWs and EXPLAIN for fast queries. |

## DBA

| | |
|---|---|
| [Service and configuration](dba-servico-config.md) | Running TinoDB as a service on Windows and Linux, where each file lives, and tino.toml with all of the server's protections. |
| [Network and TLS](dba-rede-tls.md) | Opening TinoDB to the network safely: network mode, mandatory TLS, local or company certificate, allow-list, first DBA and firewall. |
| [Users, roles and security](dba-usuarios-seguranca.md) | Users and passwords, the four roles, permissions per catalog, section and table, row-level security (RLS), MFA, sensitive columns, auditing and API keys. |
| [Backup, restore and clone](dba-backup.md) | Online BACKUP and RESTORE, encrypted with AES-256-GCM and verified end to end; automatic backups; the recovery key; restoring on another machine; CLONE. |
| [Recycle bin and maintenance](dba-manutencao.md) | The recycle bin with UNDROP, VACUUM, OPTIMIZE and SHOW STORAGE, and how to permanently erase personal data (GDPR/LGPD requests). |
| [Monitoring and diagnostics](dba-monitoramento.md) | The DBA dashboard (resources and heaviest queries), the sys.monitor tables, sessions and KILL, EXPLAIN and the health route. |
| [Upgrade and troubleshooting](dba-atualizacao-problemas.md) | Upgrading safely (data format, migration, rollback), reopening after a crash, tino diagnostico, the logs and a troubleshooting guide. |

## Reference

| | |
|---|---|
| [All commands (A–Z)](referencia-comandos.md) | The complete list of TinoDB commands, alphabetically, with a short syntax, who can run them and a link to the detailed explanation. |
| [Configuration and variables](referencia-configuracao.md) | Every tino.toml key, the matching environment variable and the default value. |
| [The sys catalog and system tables](referencia-sys.md) | The tables TinoDB maintains itself (history, quarantine, duplicates, imports, monitoring) and the automatic calendar. |
| [Beta limitations](limitacoes.md) | What the 2.0 beta doesn't do yet or does with restrictions, and what to do meanwhile. |
| [Glossary](glossario.md) | Terms used in TinoDB and in these docs, alphabetically. |
