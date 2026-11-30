# Todos os comandos (A–Z)

> 📘 **Leia no site:** [Todos os comandos (A–Z)](https://lima-ricardo.github.io/TinoDB-beta/docs/pt/referencia-comandos.html) · [🇺🇸 English](../en/referencia-comandos.md)

*A lista completa dos comandos do TinoDB, em ordem alfabética, com a sintaxe resumida, quem pode usar e o link para a explicação detalhada.*

O `;` no fim é opcional. Palavras-chave não diferenciam maiúsculas de minúsculas. Colchetes `[ ]` indicam partes opcionais; `|` separa alternativas.

| Comando | Sintaxe resumida | Quem | Detalhes |
|---|---|---|---|
| `ALTER CATALOG` | `ALTER CATALOG c RENAME TO novo` | DBA | [Catálogos e seções](eng-organizacao.md) |
| `ALTER RULES` | `ALTER RULES t ALTER COLUMN col SET\|DROP CHECK\|UNIQUE\|NOT NULL\|IN\|PATTERN\|DEFAULT\|REF\|SENSITIVE`, `ADD\|DROP [ON CANCEL] EMIT TO`, `SET\|DROP DEDUPE EXACT` | Engenheiro dono, DBA | [ALTER](eng-alter.md) |
| `ALTER SECTION` | `ALTER SECTION c.s RENAME TO nova` | DBA | [Catálogos e seções](eng-organizacao.md) |
| `ALTER TABLE` | `ADD COLUMN`, `RENAME COLUMN`, `ALTER COLUMN … TYPE`, `DROP COLUMN`, `RENAME TO` | Engenheiro dono, DBA | [ALTER](eng-alter.md) |
| `ALTER USER` | `ALTER USER 'u' PASSWORD '…' \| ENABLE MFA \| DISABLE MFA \| UNLOCK` | Próprio (senha), DBA | [Usuários](dba-usuarios-seguranca.md) |
| `BACKUP` | `BACKUP [CATALOG c \| SECTION c.s \| c.s.t] TO 'arquivo.tinobak'` | DBA | [Backup](dba-backup.md) |
| `BEGIN` / `COMMIT` / `ROLLBACK` | Aceitos por compatibilidade; `ROLLBACK` não desfaz gravações | Todos | [Erros e transações](dev-erros-transacoes.md) |
| `CANCEL` | `CANCEL t WHERE … [ITEMS (campo = valor)] [MOTIVO '…']` | Engenheiro | [Eventos](eng-eventos.md) |
| `CLONE` | `CLONE CATALOG\|SECTION\|TABLE origem AS destino` | DBA | [Backup](dba-backup.md) |
| `COMMENT ON` | `COMMENT ON CATALOG\|SECTION\|TABLE\|COLUMN\|MEASURE\|MVW\|VIEW obj IS '…' \| NULL` | Engenheiro | [Banco como código](eng-codigo-otimizacao.md) |
| `COPY … FROM` | `COPY t [(cols)] FROM 'arquivo' [WITH (…)]` | Engenheiro | [COPY](eng-copy.md) |
| `COPY … TO` | `COPY t \| (SELECT …) TO 'arquivo' [WITH (…)]` | DBA | [COPY](eng-copy.md) |
| `CREATE CATALOG` | `CREATE CATALOG [IF NOT EXISTS] c` | DBA, engenheiro | [Catálogos e seções](eng-organizacao.md) |
| `CREATE FACT/DIMENSION/BRIDGE` | `CREATE [IF NOT EXISTS] FACT c.s.t (campos) [MUTABLE] [IDEMPOTENT BY (…)] [DEDUPE EXACT] [BALANCE BY …] [EMIT TO …] [ON CANCEL …]` | Engenheiro | [Tabelas](eng-tabelas.md) |
| `CREATE MEASURE` | `CREATE [OR REPLACE] MEASURE c.s.m = expressão` | Engenheiro | [Medidas](analista-medidas-calendario.md) |
| `CREATE MVW` | `CREATE [OR REPLACE] MVW c.s.m [INCREMENTAL BY col] AS SELECT …` | Engenheiro | [Views](analista-views.md) |
| `CREATE SECTION` | `CREATE SECTION [IF NOT EXISTS] c.s` | DBA, engenheiro | [Catálogos e seções](eng-organizacao.md) |
| `CREATE TOKEN` | `CREATE TOKEN nome FOR 'u' [READ\|WRITE\|READ WRITE] [ON CATALOG\|SECTION\|TABLE …] [EXPIRES IN n DAYS]` | Próprio, DBA | [API HTTP](dev-api-http.md) |
| `CREATE USER` | `CREATE USER 'u' PASSWORD '…'` | DBA (o primeiro vira DBA) | [Usuários](dba-usuarios-seguranca.md) |
| `CREATE VIEW` | `CREATE [OR REPLACE] VIEW c.s.v AS SELECT …` | Engenheiro | [Views](analista-views.md) |
| `DECLARE` / `SET` | `DECLARE @v TIPO = valor`, `SET @v = expr` | Todos | [Funções](dev-funcoes-gatilhos.md) |
| `DECLARE FUNCTION` | `DECLARE [OR REPLACE] FUNCTION c.s.f(p TIPO, …) [RETURNS TIPO] AS … END` | Engenheiro | [Funções](dev-funcoes-gatilhos.md) |
| `DELETE` | `DELETE FROM t WHERE …` \| `DELETE ALL FROM t` | Engenheiro; `ALL`, DBA | [Alterar dados](dev-alterar.md) |
| `DESCRIBE` | `DESCRIBE t` | Leitor | [SQL](analista-sql.md) |
| `DROP …` | `DROP TABLE\|SECTION\|CATALOG\|MEASURE\|MVW\|VIEW\|FUNCTION [IF EXISTS] nome [CASCADE]` | Dono, DBA | [Catálogos](eng-organizacao.md), [Lixeira](dba-manutencao.md) |
| `DROP TOKEN` | `DROP TOKEN nome` | Próprio, DBA | [API HTTP](dev-api-http.md) |
| `DROP TRIGGER` | `DROP TRIGGER @c.s.f ON INSERT INTO t` | Engenheiro | [Gatilhos](dev-funcoes-gatilhos.md) |
| `DROP USER` | `DROP USER [IF EXISTS] 'u'` | DBA | [Usuários](dba-usuarios-seguranca.md) |
| `EXPLAIN` | `EXPLAIN [ANALYZE] SELECT …` | Leitor | [Otimização](eng-codigo-otimizacao.md#explain) |
| `EXPLORE` | `EXPLORE t [LIMIT n]` | Leitor | [EXPLORE e PARSE](eng-explore-parse.md) |
| `EXPORT … TO POWERBI` | `EXPORT CATALOG c TO POWERBI 'pasta\projeto.pbip'` | Engenheiro | [Power BI](analista-power-bi.md) |
| `GRANT` | `GRANT LEITOR\|SERVICO\|ENGENHEIRO\|DBA\|UNMASK ON ALL CATALOGS\|CATALOG\|SECTION\|TABLE … TO 'u' [RLS BY cond] [REQUIRE MFA]` | DBA | [Usuários](dba-usuarios-seguranca.md) |
| `INSERT` | `INSERT INTO t VALUE {…}` \| `VALUES [ … ]` \| `(cols) VALUES (…)` | Serviço, engenheiro | [Gravar](dev-gravar.md) |
| `INSERT BULK` | `INSERT BULK INTO t FROM 'arquivo.ndjson'` | Serviço, engenheiro | [Gravar](dev-gravar.md) |
| `KILL` | `KILL n` \| `KILL SESSION n` | DBA | [Monitoramento](dba-monitoramento.md) |
| `MATCH … AGAINST` | `MATCH (cols) AGAINST ('…' [IN BOOLEAN MODE])` | Leitor | [Texto e busca](analista-busca-texto.md) |
| `MERGE INTO` | `MERGE INTO t USING s ON … WHEN [NOT] MATCHED … THEN UPDATE\|DELETE\|INSERT` | Engenheiro | [Alterar dados](dev-alterar.md) |
| `OPTIMIZE` | `OPTIMIZE [t, … \| CATALOG c \| SECTION c.s] [ORDER BY (cols) \| ORDER BY NONE]` | Engenheiro; banco inteiro, DBA | [Otimização](eng-codigo-otimizacao.md) |
| `PARSE DIM` | `PARSE DIM destino FROM origem KEY … [VALUE …] [LATEST BY …]` | Engenheiro | [EXPLORE e PARSE](eng-explore-parse.md) |
| `PARSE FACT` | `PARSE FACT destino FROM origem [GRAIN lista[]] KEYS … [MEASURES …]` | Engenheiro | [EXPLORE e PARSE](eng-explore-parse.md) |
| `REFRESH` | `REFRESH` \| `REFRESH MVW c.s.m [FULL]` | Todos / engenheiro | [SQL](analista-sql.md), [Views](analista-views.md) |
| `RESTORE` | `RESTORE [CATALOG\|SECTION\|t] FROM 'arquivo' [AS novo] [KEY '…']` | DBA | [Backup](dba-backup.md) |
| `REVOKE` | `REVOKE papel ON … FROM 'u'` | DBA | [Usuários](dba-usuarios-seguranca.md) |
| `SELECT` | SQL completo, `TOP n`, `AS OF`, `DEDUPE`, `COLLATE`, medidas, `@funcao()` | Leitor | [SQL](analista-sql.md) |
| `SET client_encoding` / `SET statement_timeout` | `SET statement_timeout = '30s'` | Todos | [Erros e transações](dev-erros-transacoes.md) |
| `SHOW …` | `CATALOGS`, `SECTIONS`, `TABLES`, `RULES`, `MEASURES`, `FUNCTIONS`, `TRIGGERS`, `USERS`, `GRANTS`, `TOKENS`, `SESSIONS`, `STORAGE`, `DROPPED`, `BACKUPS`, `ENCODINGS`, `RECOVERY KEY` | Conforme o item | Páginas de cada tema |
| `SHOW BACKUP` | `SHOW BACKUP 'arquivo' [KEY '…']` | DBA | [Backup](dba-backup.md) |
| `SHOW CREATE` | `SHOW CREATE TABLE\|MVW\|VIEW\|MEASURE\|FUNCTION\|SECTION\|CATALOG nome` | Leitor | [Banco como código](eng-codigo-otimizacao.md) |
| `TRIGGER` | `TRIGGER @c.s.f(args) ON INSERT INTO t \| UPDATE OF t \| DELETE FROM t \| LOGIN [WHEN cond]` | Engenheiro; `LOGIN`, DBA | [Gatilhos](dev-funcoes-gatilhos.md) |
| `TRUNCATE` | `TRUNCATE [TABLE] t` | DBA | [Catálogos e seções](eng-organizacao.md) |
| `UNDELETE` | `UNDELETE FROM t [WHERE …]` | Engenheiro | [Alterar dados](dev-alterar.md) |
| `UNDO IMPORT` | `UNDO IMPORT LAST` \| `UNDO IMPORT 'id'` | Quem importou, DBA | [COPY](eng-copy.md) |
| `UNDROP` | `UNDROP TABLE\|SECTION\|CATALOG\|MEASURE\|MVW\|VIEW\|FUNCTION nome` | Quem apagou, DBA | [Lixeira](dba-manutencao.md) |
| `UPDATE` | `UPDATE t SET … WHERE …` \| `UPDATE ALL t SET …` | Engenheiro | [Alterar dados](dev-alterar.md) |
| `VACUUM` | `VACUUM [DRY RUN] [CATALOG c \| SECTION c.s \| t] [RETAIN n DAYS]` | DBA | [Manutenção](dba-manutencao.md) |

## Terminal interativo (`tino`)

| Situação | Comportamento |
|---|---|
| Comando numa linha | Executa no **Enter**, se estiver completo |
| Comando em várias linhas | Executa ao deixar uma linha em branco (ou terminar com `;`) |
| Texto colado | Executa assim que estiver completo |
| `limpar` / `clear`, `cancelar`, `ajuda`, `sair` | Funcionam a qualquer momento |
| Scripts | `tino script.tsql` executa um arquivo inteiro |

---

← Anterior: [Atualizar e resolver problemas](dba-atualizacao-problemas.md) · [Índice do manual](README.md) · Próximo: [Configuração e variáveis](referencia-configuracao.md) →
