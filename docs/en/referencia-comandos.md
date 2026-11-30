# All commands (A–Z)

> 📘 **Read on the website:** [All commands (A–Z)](https://lima-ricardo.github.io/TinoDB-beta/docs/en/referencia-comandos.html) · [🇧🇷 Português](../pt/referencia-comandos.md)

*The complete list of TinoDB commands, alphabetically, with a short syntax, who can run them and a link to the detailed explanation.*

The trailing `;` is optional. Keywords are case-insensitive. Brackets `[ ]` mark optional parts; `|` separates alternatives.

| Command | Short syntax | Who | Details |
|---|---|---|---|
| `ALTER CATALOG` | `ALTER CATALOG c RENAME TO new` | DBA | [Catalogs and sections](eng-organizacao.md) |
| `ALTER RULES` | `ALTER RULES t ALTER COLUMN col SET\|DROP CHECK\|UNIQUE\|NOT NULL\|IN\|PATTERN\|DEFAULT\|REF\|SENSITIVE`, `ADD\|DROP [ON CANCEL] EMIT TO`, `SET\|DROP DEDUPE EXACT` | Owning engineer, DBA | [ALTER](eng-alter.md) |
| `ALTER SECTION` | `ALTER SECTION c.s RENAME TO new` | DBA | [Catalogs and sections](eng-organizacao.md) |
| `ALTER TABLE` | `ADD COLUMN`, `RENAME COLUMN`, `ALTER COLUMN … TYPE`, `DROP COLUMN`, `RENAME TO` | Owning engineer, DBA | [ALTER](eng-alter.md) |
| `ALTER USER` | `ALTER USER 'u' PASSWORD '…' \| ENABLE MFA \| DISABLE MFA \| UNLOCK` | Self (password), DBA | [Users](dba-usuarios-seguranca.md) |
| `BACKUP` | `BACKUP [CATALOG c \| SECTION c.s \| c.s.t] TO 'file.tinobak'` | DBA | [Backup](dba-backup.md) |
| `BEGIN` / `COMMIT` / `ROLLBACK` | Accepted for compatibility; `ROLLBACK` doesn't undo writes | Everyone | [Errors and transactions](dev-erros-transacoes.md) |
| `CANCEL` | `CANCEL t WHERE … [ITEMS (field = value)] [MOTIVO '…']` | Engineer | [Events](eng-eventos.md) |
| `CLONE` | `CLONE CATALOG\|SECTION\|TABLE source AS target` | DBA | [Backup](dba-backup.md) |
| `COMMENT ON` | `COMMENT ON CATALOG\|SECTION\|TABLE\|COLUMN\|MEASURE\|MVW\|VIEW obj IS '…' \| NULL` | Engineer | [Database as code](eng-codigo-otimizacao.md) |
| `COPY … FROM` | `COPY t [(cols)] FROM 'file' [WITH (…)]` | Engineer | [COPY](eng-copy.md) |
| `COPY … TO` | `COPY t \| (SELECT …) TO 'file' [WITH (…)]` | DBA | [COPY](eng-copy.md) |
| `CREATE CATALOG` | `CREATE CATALOG [IF NOT EXISTS] c` | DBA, engineer | [Catalogs and sections](eng-organizacao.md) |
| `CREATE FACT/DIMENSION/BRIDGE` | `CREATE [IF NOT EXISTS] FACT c.s.t (fields) [MUTABLE] [IDEMPOTENT BY (…)] [DEDUPE EXACT] [BALANCE BY …] [EMIT TO …] [ON CANCEL …]` | Engineer | [Tables](eng-tabelas.md) |
| `CREATE MEASURE` | `CREATE [OR REPLACE] MEASURE c.s.m = expression` | Engineer | [Measures](analista-medidas-calendario.md) |
| `CREATE MVW` | `CREATE [OR REPLACE] MVW c.s.m [INCREMENTAL BY col] AS SELECT …` | Engineer | [Views](analista-views.md) |
| `CREATE SECTION` | `CREATE SECTION [IF NOT EXISTS] c.s` | DBA, engineer | [Catalogs and sections](eng-organizacao.md) |
| `CREATE TOKEN` | `CREATE TOKEN name FOR 'u' [READ\|WRITE\|READ WRITE] [ON CATALOG\|SECTION\|TABLE …] [EXPIRES IN n DAYS]` | Self, DBA | [HTTP API](dev-api-http.md) |
| `CREATE USER` | `CREATE USER 'u' PASSWORD '…'` | DBA (the first becomes DBA) | [Users](dba-usuarios-seguranca.md) |
| `CREATE VIEW` | `CREATE [OR REPLACE] VIEW c.s.v AS SELECT …` | Engineer | [Views](analista-views.md) |
| `DECLARE` / `SET` | `DECLARE @v TYPE = value`, `SET @v = expr` | Everyone | [Functions](dev-funcoes-gatilhos.md) |
| `DECLARE FUNCTION` | `DECLARE [OR REPLACE] FUNCTION c.s.f(p TYPE, …) [RETURNS TYPE] AS … END` | Engineer | [Functions](dev-funcoes-gatilhos.md) |
| `DELETE` | `DELETE FROM t WHERE …` \| `DELETE ALL FROM t` | Engineer; `ALL`, DBA | [Update data](dev-alterar.md) |
| `DESCRIBE` | `DESCRIBE t` | Reader | [SQL](analista-sql.md) |
| `DROP …` | `DROP TABLE\|SECTION\|CATALOG\|MEASURE\|MVW\|VIEW\|FUNCTION [IF EXISTS] name [CASCADE]` | Owner, DBA | [Catalogs](eng-organizacao.md), [Recycle bin](dba-manutencao.md) |
| `DROP TOKEN` | `DROP TOKEN name` | Self, DBA | [HTTP API](dev-api-http.md) |
| `DROP TRIGGER` | `DROP TRIGGER @c.s.f ON INSERT INTO t` | Engineer | [Triggers](dev-funcoes-gatilhos.md) |
| `DROP USER` | `DROP USER [IF EXISTS] 'u'` | DBA | [Users](dba-usuarios-seguranca.md) |
| `EXPLAIN` | `EXPLAIN [ANALYZE] SELECT …` | Reader | [Tuning](eng-codigo-otimizacao.md#explain) |
| `EXPLORE` | `EXPLORE t [LIMIT n]` | Reader | [EXPLORE and PARSE](eng-explore-parse.md) |
| `EXPORT … TO POWERBI` | `EXPORT CATALOG c TO POWERBI 'folder\project.pbip'` | Engineer | [Power BI](analista-power-bi.md) |
| `GRANT` | `GRANT LEITOR\|SERVICO\|ENGENHEIRO\|DBA\|UNMASK ON ALL CATALOGS\|CATALOG\|SECTION\|TABLE … TO 'u' [RLS BY cond] [REQUIRE MFA]` | DBA | [Users](dba-usuarios-seguranca.md) |
| `INSERT` | `INSERT INTO t VALUE {…}` \| `VALUES [ … ]` \| `(cols) VALUES (…)` | Service, engineer | [Write data](dev-gravar.md) |
| `INSERT BULK` | `INSERT BULK INTO t FROM 'file.ndjson'` | Service, engineer | [Write data](dev-gravar.md) |
| `KILL` | `KILL n` \| `KILL SESSION n` | DBA | [Monitoring](dba-monitoramento.md) |
| `MATCH … AGAINST` | `MATCH (cols) AGAINST ('…' [IN BOOLEAN MODE])` | Reader | [Text and search](analista-busca-texto.md) |
| `MERGE INTO` | `MERGE INTO t USING s ON … WHEN [NOT] MATCHED … THEN UPDATE\|DELETE\|INSERT` | Engineer | [Update data](dev-alterar.md) |
| `OPTIMIZE` | `OPTIMIZE [t, … \| CATALOG c \| SECTION c.s] [ORDER BY (cols) \| ORDER BY NONE]` | Engineer; whole DB, DBA | [Tuning](eng-codigo-otimizacao.md) |
| `PARSE DIM` | `PARSE DIM target FROM source KEY … [VALUE …] [LATEST BY …]` | Engineer | [EXPLORE and PARSE](eng-explore-parse.md) |
| `PARSE FACT` | `PARSE FACT target FROM source [GRAIN list[]] KEYS … [MEASURES …]` | Engineer | [EXPLORE and PARSE](eng-explore-parse.md) |
| `REFRESH` | `REFRESH` \| `REFRESH MVW c.s.m [FULL]` | Everyone / engineer | [SQL](analista-sql.md), [Views](analista-views.md) |
| `RESTORE` | `RESTORE [CATALOG\|SECTION\|t] FROM 'file' [AS new] [KEY '…']` | DBA | [Backup](dba-backup.md) |
| `REVOKE` | `REVOKE role ON … FROM 'u'` | DBA | [Users](dba-usuarios-seguranca.md) |
| `SELECT` | Full SQL, `TOP n`, `AS OF`, `DEDUPE`, `COLLATE`, measures, `@function()` | Reader | [SQL](analista-sql.md) |
| `SET client_encoding` / `SET statement_timeout` | `SET statement_timeout = '30s'` | Everyone | [Errors and transactions](dev-erros-transacoes.md) |
| `SHOW …` | `CATALOGS`, `SECTIONS`, `TABLES`, `RULES`, `MEASURES`, `FUNCTIONS`, `TRIGGERS`, `USERS`, `GRANTS`, `TOKENS`, `SESSIONS`, `STORAGE`, `DROPPED`, `BACKUPS`, `ENCODINGS`, `RECOVERY KEY` | Depends on the item | Each topic's page |
| `SHOW BACKUP` | `SHOW BACKUP 'file' [KEY '…']` | DBA | [Backup](dba-backup.md) |
| `SHOW CREATE` | `SHOW CREATE TABLE\|MVW\|VIEW\|MEASURE\|FUNCTION\|SECTION\|CATALOG name` | Reader | [Database as code](eng-codigo-otimizacao.md) |
| `TRIGGER` | `TRIGGER @c.s.f(args) ON INSERT INTO t \| UPDATE OF t \| DELETE FROM t \| LOGIN [WHEN cond]` | Engineer; `LOGIN`, DBA | [Triggers](dev-funcoes-gatilhos.md) |
| `TRUNCATE` | `TRUNCATE [TABLE] t` | DBA | [Catalogs and sections](eng-organizacao.md) |
| `UNDELETE` | `UNDELETE FROM t [WHERE …]` | Engineer | [Update data](dev-alterar.md) |
| `UNDO IMPORT` | `UNDO IMPORT LAST` \| `UNDO IMPORT 'id'` | Importer, DBA | [COPY](eng-copy.md) |
| `UNDROP` | `UNDROP TABLE\|SECTION\|CATALOG\|MEASURE\|MVW\|VIEW\|FUNCTION name` | Whoever dropped, DBA | [Recycle bin](dba-manutencao.md) |
| `UPDATE` | `UPDATE t SET … WHERE …` \| `UPDATE ALL t SET …` | Engineer | [Update data](dev-alterar.md) |
| `VACUUM` | `VACUUM [DRY RUN] [CATALOG c \| SECTION c.s \| t] [RETAIN n DAYS]` | DBA | [Maintenance](dba-manutencao.md) |

## Interactive terminal (`tino`)

| Situation | Behavior |
|---|---|
| One-line command | Runs on **Enter**, if complete |
| Multi-line command | Runs after a blank line (or ending with `;`) |
| Pasted text | Runs as soon as it is complete |
| `limpar` / `clear`, `cancelar`, `ajuda`, `sair` | Clear, cancel, help, exit — work at any time |
| Scripts | `tino script.tsql` runs a whole file |

---

← Previous: [Upgrade and troubleshooting](dba-atualizacao-problemas.md) · [Docs contents](README.md) · Next: [Configuration and variables](referencia-configuracao.md) →
