@@@ referencia-comandos | All commands (A–Z) | referencia
:resumo: The complete list of TinoDB commands, alphabetically, with a short syntax, who can run them and a link to the detailed explanation.

The trailing `;` is optional. Keywords are case-insensitive. Brackets `[ ]` mark optional parts; `|` separates alternatives.

| Command | Short syntax | Who | Details |
|---|---|---|---|
| `ALTER CATALOG` | `ALTER CATALOG c RENAME TO new` | DBA | [Catalogs and sections](doc:eng-organizacao) |
| `ALTER RULES` | `ALTER RULES t ALTER COLUMN col SET\|DROP CHECK\|UNIQUE\|NOT NULL\|IN\|PATTERN\|DEFAULT\|REF\|SENSITIVE`, `ADD\|DROP [ON CANCEL] EMIT TO`, `SET\|DROP DEDUPE EXACT` | Owning engineer, DBA | [ALTER](doc:eng-alter) |
| `ALTER SECTION` | `ALTER SECTION c.s RENAME TO new` | DBA | [Catalogs and sections](doc:eng-organizacao) |
| `ALTER TABLE` | `ADD COLUMN`, `RENAME COLUMN`, `ALTER COLUMN … TYPE`, `DROP COLUMN`, `RENAME TO` | Owning engineer, DBA | [ALTER](doc:eng-alter) |
| `ALTER USER` | `ALTER USER 'u' PASSWORD '…' \| ENABLE MFA \| DISABLE MFA \| UNLOCK` | Self (password), DBA | [Users](doc:dba-usuarios-seguranca) |
| `BACKUP` | `BACKUP [CATALOG c \| SECTION c.s \| c.s.t] TO 'file.tinobak'` | DBA | [Backup](doc:dba-backup) |
| `BEGIN` / `COMMIT` / `ROLLBACK` | Accepted for compatibility; `ROLLBACK` doesn't undo writes | Everyone | [Errors and transactions](doc:dev-erros-transacoes) |
| `CANCEL` | `CANCEL t WHERE … [ITEMS (field = value)] [MOTIVO '…']` | Engineer | [Events](doc:eng-eventos) |
| `CLONE` | `CLONE CATALOG\|SECTION\|TABLE source AS target` | DBA | [Backup](doc:dba-backup) |
| `COMMENT ON` | `COMMENT ON CATALOG\|SECTION\|TABLE\|COLUMN\|MEASURE\|MVW\|VIEW obj IS '…' \| NULL` | Engineer | [Database as code](doc:eng-codigo-otimizacao) |
| `COPY … FROM` | `COPY t [(cols)] FROM 'file' [WITH (…)]` | Engineer | [COPY](doc:eng-copy) |
| `COPY … TO` | `COPY t \| (SELECT …) TO 'file' [WITH (…)]` | DBA | [COPY](doc:eng-copy) |
| `CREATE CATALOG` | `CREATE CATALOG [IF NOT EXISTS] c` | DBA, engineer | [Catalogs and sections](doc:eng-organizacao) |
| `CREATE FACT/DIMENSION/BRIDGE` | `CREATE [IF NOT EXISTS] FACT c.s.t (fields) [MUTABLE] [IDEMPOTENT BY (…)] [DEDUPE EXACT] [BALANCE BY …] [EMIT TO …] [ON CANCEL …]` | Engineer | [Tables](doc:eng-tabelas) |
| `CREATE MEASURE` | `CREATE [OR REPLACE] MEASURE c.s.m = expression` | Engineer | [Measures](doc:analista-medidas-calendario) |
| `CREATE MVW` | `CREATE [OR REPLACE] MVW c.s.m [INCREMENTAL BY col] AS SELECT …` | Engineer | [Views](doc:analista-views) |
| `CREATE SECTION` | `CREATE SECTION [IF NOT EXISTS] c.s` | DBA, engineer | [Catalogs and sections](doc:eng-organizacao) |
| `CREATE TOKEN` | `CREATE TOKEN name FOR 'u' [READ\|WRITE\|READ WRITE] [ON CATALOG\|SECTION\|TABLE …] [EXPIRES IN n DAYS]` | Self, DBA | [HTTP API](doc:dev-api-http) |
| `CREATE USER` | `CREATE USER 'u' PASSWORD '…'` | DBA (the first becomes DBA) | [Users](doc:dba-usuarios-seguranca) |
| `CREATE VIEW` | `CREATE [OR REPLACE] VIEW c.s.v AS SELECT …` | Engineer | [Views](doc:analista-views) |
| `DECLARE` / `SET` | `DECLARE @v TYPE = value`, `SET @v = expr` | Everyone | [Functions](doc:dev-funcoes-gatilhos) |
| `DECLARE FUNCTION` | `DECLARE [OR REPLACE] FUNCTION c.s.f(p TYPE, …) [RETURNS TYPE] AS … END` | Engineer | [Functions](doc:dev-funcoes-gatilhos) |
| `DELETE` | `DELETE FROM t WHERE …` \| `DELETE ALL FROM t` | Engineer; `ALL`, DBA | [Update data](doc:dev-alterar) |
| `DESCRIBE` | `DESCRIBE t` | Reader | [SQL](doc:analista-sql) |
| `DROP …` | `DROP TABLE\|SECTION\|CATALOG\|MEASURE\|MVW\|VIEW\|FUNCTION [IF EXISTS] name [CASCADE]` | Owner, DBA | [Catalogs](doc:eng-organizacao), [Recycle bin](doc:dba-manutencao) |
| `DROP TOKEN` | `DROP TOKEN name` | Self, DBA | [HTTP API](doc:dev-api-http) |
| `DROP TRIGGER` | `DROP TRIGGER @c.s.f ON INSERT INTO t` | Engineer | [Triggers](doc:dev-funcoes-gatilhos) |
| `DROP USER` | `DROP USER [IF EXISTS] 'u'` | DBA | [Users](doc:dba-usuarios-seguranca) |
| `EXPLAIN` | `EXPLAIN [ANALYZE] SELECT …` | Reader | [Tuning](doc:eng-codigo-otimizacao#explain) |
| `EXPLORE` | `EXPLORE t [LIMIT n]` | Reader | [EXPLORE and PARSE](doc:eng-explore-parse) |
| `EXPORT … TO POWERBI` | `EXPORT CATALOG c TO POWERBI 'folder\project.pbip'` | Engineer | [Power BI](doc:analista-power-bi) |
| `GRANT` | `GRANT LEITOR\|SERVICO\|ENGENHEIRO\|DBA\|UNMASK ON ALL CATALOGS\|CATALOG\|SECTION\|TABLE … TO 'u' [RLS BY cond] [REQUIRE MFA]` | DBA | [Users](doc:dba-usuarios-seguranca) |
| `INSERT` | `INSERT INTO t VALUE {…}` \| `VALUES [ … ]` \| `(cols) VALUES (…)` | Service, engineer | [Write data](doc:dev-gravar) |
| `INSERT BULK` | `INSERT BULK INTO t FROM 'file.ndjson'` | Service, engineer | [Write data](doc:dev-gravar) |
| `KILL` | `KILL n` \| `KILL SESSION n` | DBA | [Monitoring](doc:dba-monitoramento) |
| `MATCH … AGAINST` | `MATCH (cols) AGAINST ('…' [IN BOOLEAN MODE])` | Reader | [Text and search](doc:analista-busca-texto) |
| `MERGE INTO` | `MERGE INTO t USING s ON … WHEN [NOT] MATCHED … THEN UPDATE\|DELETE\|INSERT` | Engineer | [Update data](doc:dev-alterar) |
| `OPTIMIZE` | `OPTIMIZE [t, … \| CATALOG c \| SECTION c.s] [ORDER BY (cols) \| ORDER BY NONE]` | Engineer; whole DB, DBA | [Tuning](doc:eng-codigo-otimizacao) |
| `PARSE DIM` | `PARSE DIM target FROM source KEY … [VALUE …] [LATEST BY …]` | Engineer | [EXPLORE and PARSE](doc:eng-explore-parse) |
| `PARSE FACT` | `PARSE FACT target FROM source [GRAIN list[]] KEYS … [MEASURES …]` | Engineer | [EXPLORE and PARSE](doc:eng-explore-parse) |
| `REFRESH` | `REFRESH` \| `REFRESH MVW c.s.m [FULL]` | Everyone / engineer | [SQL](doc:analista-sql), [Views](doc:analista-views) |
| `RESTORE` | `RESTORE [CATALOG\|SECTION\|t] FROM 'file' [AS new] [KEY '…']` | DBA | [Backup](doc:dba-backup) |
| `REVOKE` | `REVOKE role ON … FROM 'u'` | DBA | [Users](doc:dba-usuarios-seguranca) |
| `SELECT` | Full SQL, `TOP n`, `AS OF`, `DEDUPE`, `COLLATE`, measures, `@function()` | Reader | [SQL](doc:analista-sql) |
| `SET client_encoding` / `SET statement_timeout` | `SET statement_timeout = '30s'` | Everyone | [Errors and transactions](doc:dev-erros-transacoes) |
| `SHOW …` | `CATALOGS`, `SECTIONS`, `TABLES`, `RULES`, `MEASURES`, `FUNCTIONS`, `TRIGGERS`, `USERS`, `GRANTS`, `TOKENS`, `SESSIONS`, `STORAGE`, `DROPPED`, `BACKUPS`, `ENCODINGS`, `RECOVERY KEY` | Depends on the item | Each topic's page |
| `SHOW BACKUP` | `SHOW BACKUP 'file' [KEY '…']` | DBA | [Backup](doc:dba-backup) |
| `SHOW CREATE` | `SHOW CREATE TABLE\|MVW\|VIEW\|MEASURE\|FUNCTION\|SECTION\|CATALOG name` | Reader | [Database as code](doc:eng-codigo-otimizacao) |
| `TRIGGER` | `TRIGGER @c.s.f(args) ON INSERT INTO t \| UPDATE OF t \| DELETE FROM t \| LOGIN [WHEN cond]` | Engineer; `LOGIN`, DBA | [Triggers](doc:dev-funcoes-gatilhos) |
| `TRUNCATE` | `TRUNCATE [TABLE] t` | DBA | [Catalogs and sections](doc:eng-organizacao) |
| `UNDELETE` | `UNDELETE FROM t [WHERE …]` | Engineer | [Update data](doc:dev-alterar) |
| `UNDO IMPORT` | `UNDO IMPORT LAST` \| `UNDO IMPORT 'id'` | Importer, DBA | [COPY](doc:eng-copy) |
| `UNDROP` | `UNDROP TABLE\|SECTION\|CATALOG\|MEASURE\|MVW\|VIEW\|FUNCTION name` | Whoever dropped, DBA | [Recycle bin](doc:dba-manutencao) |
| `UPDATE` | `UPDATE t SET … WHERE …` \| `UPDATE ALL t SET …` | Engineer | [Update data](doc:dev-alterar) |
| `VACUUM` | `VACUUM [DRY RUN] [CATALOG c \| SECTION c.s \| t] [RETAIN n DAYS]` | DBA | [Maintenance](doc:dba-manutencao) |

## Interactive terminal (`tino`)

| Situation | Behavior |
|---|---|
| One-line command | Runs on **Enter**, if complete |
| Multi-line command | Runs after a blank line (or ending with `;`) |
| Pasted text | Runs as soon as it is complete |
| `limpar` / `clear`, `cancelar`, `ajuda`, `sair` | Clear, cancel, help, exit — work at any time |
| Scripts | `tino script.tsql` runs a whole file |

@@@ referencia-configuracao | Configuration and variables | referencia
:resumo: Every tino.toml key, the matching environment variable and the default value.

An environment variable overrides `tino.toml`. `tino config` shows the active value and where it came from.

| `tino.toml` key | Variable | Default | Purpose |
|---|---|---|---|
| `dados.pasta` | `TINO_DADOS` | System folder | Data folder |
| `dados.bloquear_gravacao_disco_pct` | `TINO_DISCO_BLOQUEIO_PCT` | 90 | Disk usage that blocks writes (0 = never) |
| `rede.endereco` | `TINO_ENDERECO` | 127.0.0.1 | Listen address; `0.0.0.0` = network (requires TLS and users) |
| `rede.porta` | `TINO_PORTA` | 8466 | Postgres connector |
| `rede.porta_interface` | `TINO_PORTA_CONSOLE` | 8467 | Console and HTTP API |
| `rede.permitir` | `TINO_PERMITIR` | all | Addresses or ranges allowed to connect |
| `rede.conexoes_maximas` | `TINO_CONEXOES_MAXIMAS` | 200 | Concurrent connector connections |
| `rede.sessao_ociosa_minutos` | `TINO_SESSAO_OCIOSA_MINUTOS` | 480 | Closes idle connections (0 = never) |
| `tls.certificado` | `TINO_TLS_CERT` | Local authority | Company certificate (PEM) |
| `tls.chave` | `TINO_TLS_KEY` | Local authority | Certificate key (PEM) |
| `tls.nomes` | `TINO_TLS_NOMES` | localhost, 127.0.0.1 | Names and IPs in the local certificate |
| `tls.ligado` | `TINO_TLS` | on | `0` turns it off (not allowed in network mode) |
| `api.requisicoes_por_minuto` | `TINO_API_REQUISICOES` | 600 | Per-address limit (above: 429) |
| `api.tamanho_maximo_mb` | `TINO_API_TAMANHO_MB` | 32 | Maximum request size |
| `lote.segundos` | `TINO_LOTE_SEGUNDOS` | 20 | Analytics batch interval |
| `consultas.tempo_maximo_segundos` | `TINO_TIMEOUT_CONSULTA` | 300 | Query time limit (0 = no limit) |
| `consultas.memoria_maxima_mb` | `TINO_MEMORIA_CONSULTAS_MB` | 0 (half the RAM) | Combined query memory |
| `lixeira.dias` | `TINO_LIXEIRA_DIAS` | 7 | Retention for the recycle bin, `UNDELETE` and `AS OF` |
| `backup.pasta` | `TINO_BACKUP_PASTA` | `<data>/backups` | Automatic backup folder |
| `backup.intervalo_horas` | `TINO_BACKUP_HORAS` | 2 | Automatic backup interval (0 turns it off) |
| `backup.manter` | `TINO_BACKUP_MANTER` | 12 | How many automatic backups to keep |
| `log.arquivo` | `TINO_LOG_ARQUIVO` | Screen (service: `<data>/logs`) | Log file |
| `log.tamanho_maximo_mb` | `TINO_LOG_TAMANHO_MB` | 20 | Size at which the log rotates (keeps 5) |
| `monitor.dias` | `TINO_MONITOR_DIAS` | 30 | Days the DBA dashboard keeps |
| `primeiro_dba.usuario` | `TINO_DBA_USUARIO` | — | Creates this DBA if the database has no users |
| `primeiro_dba.senha_arquivo` | `TINO_DBA_SENHA_ARQUIVO` | — | File with that DBA's password |
| `interface.pasta` | `TINO_UI` | Embedded | Console folder (development only) |

## Environment-only variables

| Variable | Purpose |
|---|---|
| `TINO_CONFIG` | Path to `tino.toml` |
| `TINO_DBA_SENHA` | First DBA's password (alternative to the file) |
| `TINO_LOG_SQL=1` | Prints each SQL received by the connector (diagnostics) |
| `TINO_LOG_LOTE=1` | Prints each table's time in each batch |

## Default data locations

| Installation | Folder |
|---|---|
| Windows service | `C:\ProgramData\TinoDB\dados` |
| Linux service | `/var/lib/tinodb` |
| Windows portable | `%LOCALAPPDATA%\TinoDB` |
| Linux portable | `~/.local/share/tinodb` |
| macOS portable | `~/Library/Application Support/TinoDB` |

A `data` folder in the current directory, if it already exists, is also used in portable mode.

@@@ referencia-sys | The sys catalog and system tables | referencia
:resumo: The tables TinoDB maintains itself (history, quarantine, duplicates, imports, monitoring) and the automatic calendar.

| Table | Content | Who reads |
|---|---|---|
| `sys.log.historico` | Every command that changes the database, accepted and refused sign-ins, denied attempts, unmasked reads, trigger failures; with user, origin and result | DBA |
| `sys.log.quarentena` | Records rejected by the rules, with the reason and the original document | DBA (and the *Data quality* screen) |
| `sys.log.duplicatas` | Copies discarded by `DEDUPE EXACT` (when, table, original id, JSON) | DBA |
| `sys.log.importacoes` | Each `COPY … FROM`: who, when, file, table, size, encoding, read, written, skipped, rejected, duration, SHA-256 | DBA |
| `sys.monitor.metricas` | Samples every 5 s: memory, CPU, disk, writes, queries, lag | DBA |
| `sys.monitor.consultas` | Recent queries with time, user, origin and error | DBA |
| `<catalog>.calendario.datas` | Automatic calendar (one row per day) | Catalog readers |
| `information_schema.*`, `pg_catalog.*` | Metadata for tools (tables, columns, keys, relationships) | Tools |

```sql
SELECT quando, usuario, origem, comando, resultado FROM sys.log.historico ORDER BY quando DESC LIMIT 50
SELECT * FROM sys.log.quarentena WHERE tabela = 'vendas.fatos.itens'
TRUNCATE sys.log.importacoes                                   -- DBA only
DELETE FROM sys.log.importacoes WHERE quando < '2026-01-01'
```

The names `sys`, `datafusion`, `information_schema` and `pg_catalog` are reserved.

@@@ limitacoes | Beta limitations | referencia
:resumo: What the 2.0 beta doesn't do yet or does with restrictions, and what to do meanwhile.

## Platforms

- **Windows and Linux** supported (installer, service, `.deb`/`.rpm`). macOS: portable only, no service, not officially supported.
- The executable is **not digitally signed**: Windows shows "Windows protected your PC" (More info → Run anyway).
- One server per data folder. **No replicas, clustering or high availability**: use automatic backups and restore on another machine.
- **No going back to 0.2** after opening with 2.0 (format 2). Use the `pre-migracao-…` copy or a `BACKUP`.
- The Docker image is not distributed in this beta.
- Messages, command names and some screens (installer, `EXPLORE` suggestions) are in Portuguese; the console can switch to English.

## Writes and queries

- **Analytics lag:** writes show up at the next batch (20 s); `REFRESH` publishes immediately.
- **No multi-statement transactions:** `ROLLBACK` after writing doesn't undo (TinoDB warns). Use `UNDO IMPORT`, `UNDELETE`, `AS OF`; for loads, `ON_ERROR stop` or `MERGE`.
- The console shows up to **5,000 rows** per result.
- `MATCH … AGAINST`: no `WITH QUERY EXPANSION`; Portuguese analyzer with basic English.
- MVWs are fully recomputed when the database reopens.
- **Automatic calendar after a restart:** when the database reopens (service restart), the `…calendario.datas` tables only come back with the first batch that has new data; until then, queries and MVWs that use the calendar fail with "table does not exist". To rebuild it right away, write any record (or run a load) and then `REFRESH`. Fix planned for the next beta.
- A failing trigger doesn't undo the write that fired it.

## SQL

- 60 of 64 common PostgreSQL queries work. Not yet: `age()`, numeric `to_char`, `WITH RECURSIVE t(n)` with names in `WITH`, two result columns with the same name.
- No `RETURNING`, `ON CONFLICT`, `INSERT … SELECT` (use `MERGE`) or `COPY FROM STDIN` yet.
- No free-form `CREATE TABLE` (tables are `FACT`, `DIMENSION` or `BRIDGE`) and no indexes (use `OPTIMIZE … ORDER BY`).
- **Dates without time zones** (no `TIMESTAMPTZ`): always write in the same zone. No `INTERVAL`, `TIME` or `bytea` column types.

## Dashboards

- Schedules run only while the page is open; no global filters, cross-filtering or DAX.
- Dashboards are private to each account: sharing by link and a viewer role are planned. Full guide: [Charts and dashboards](doc:graficos-visao-geral).
- Definitions are stored by the console and **not included in `BACKUP`**: export them.

## Import

- Excel is read fully into memory: for spreadsheets of hundreds of MB, prefer CSV.
- `UNDO IMPORT` only for imports from 0.2 on and within 7 days.

## Security

- No Active Directory/LDAP/SSO integration.
- No encryption of live data at rest (backups are encrypted): use BitLocker, LUKS or FileVault.
- `DELETE` is not immediate erasure: `DELETE` + `VACUUM RETAIN 0 DAYS`, and mind old backups.
- No password expiration or custom roles.

## Integrations

- Power BI tested in **Import** mode; DirectQuery not tested yet.
- Tested drivers: Npgsql, psycopg 3, pg8000, node-postgres, tokio-postgres, JDBC/DBeaver. Not tested: psql, ODBC, pgAdmin.
- The HTTP API writes and queries (`SELECT`); modeling and administration stay in SQL.

## Measured performance (reference)

On a 16-core machine with an SSD (Windows 11):

| Scenario | Result |
|---|---|
| Writes through the API (with dimensions and fact generated) | ~11,000 orders/s; 2.3 ms per single order |
| Star query over 500,000 rows | ~0.3 s |
| 10 million rows via `COPY` | ~42,000 rows/s; 1.5 GB on disk; BI queries 0.2–1 s; reopen in 1.7 s |
| 50 connections querying 10 million rows | ~40 s per heavy query (CPU is the limit); writes continue (~490/s) |
| Write engine with ZSTD (2.0), after compaction | −42% space |

For many live dashboards over large facts: aggregated MVWs, Power BI Import mode or `OPTIMIZE … ORDER BY`.

Found another limitation? Tell us in [Issues](issues:).

@@@ glossario | Glossary | referencia
:resumo: Terms used in TinoDB and in these docs, alphabetically.

| Term | Meaning |
|---|---|
| **Analytics layer** | The columnar (Parquet) copy of the data that queries read; refreshed every batch |
| **AS OF** | Querying a table as it was at a past moment (up to 7 days) |
| **Batch** | Periodic (20 s) publication of writes into the analytics layer |
| **Bridge** | Many-to-many relationship table |
| **Catalog** | First level of a name (`vendas`); a database in Power BI |
| **Connector** | Port 8466, which speaks the PostgreSQL protocol |
| **Data format** | Version of the data folder's layout (2.0 uses format 2) |
| **DEDUPE** | Discarding duplicates, at query time (`DEDUPE BY`) or write time (`DEDUPE EXACT`) |
| **Dimension** | Master-data table (customer, product); resending with different data updates it |
| **EMIT** | Rule that generates records in another table within the same write |
| **EXPLORE** | Profiling of a table's fields, with modeling suggestions |
| **Fact** | Events and transactions table; immutable by default |
| **Grain** | What one fact row represents (e.g. one order item) |
| **Idempotency** | Resending the same record doesn't duplicate it |
| **Kimball** | Dimensional modeling methodology (facts and dimensions) |
| **Landing area** | A fact table that receives raw JSON as the application sends it |
| **LSM** | The write engine (fjall): journal, memtable and compaction; the source of truth |
| **Master key** | Key that encrypts backups, protected by the operating system |
| **Measure** | Calculation stored in the database and used as a column (`receita`) |
| **MFA** | Two-step verification with an authenticator app code |
| **MVW** | Materialized view: a stored query result recomputed every batch |
| **Parquet** | Open columnar format used by the analytics layer |
| **PARSE DIM / PARSE FACT** | Permanent rules that extract dimensions and facts from JSON |
| **Quarantine** | `sys.log.quarentena`: rejected records, with the reason |
| **Recovery key** | Code that lets you restore an encrypted backup on another machine |
| **Recycle bin** | Where dropped objects stay for 7 days |
| **RLS** | Row-level security: each user sees only the allowed rows |
| **Section** | Second level of a name (`fatos`); a schema in Power BI |
| **SENSITIVE** | Personal-data column, masked for anyone without `UNMASK` |
| **SQLSTATE** | Standard PostgreSQL error code |
| **Star schema** | A fact at the center linked to dimensions at the points |
| **TMDL** | Power BI semantic model format (`.pbip` project) |
| **Token** | HTTP API key, with scope, reach and expiry |
| **UNDROP / UNDELETE** | Undo a `DROP` / a `DELETE` (7 days) |
| **ZSTD / LZ4** | Write-engine compression algorithms |
