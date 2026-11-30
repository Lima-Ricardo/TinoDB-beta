@@@ dev-conexao | Connect over the Postgres protocol | dev
:resumo: TinoDB speaks the PostgreSQL protocol on port 8466: any Postgres driver connects, queries and writes. Connection strings and examples in Python, .NET, Node.js, Java and Rust.

## Connection details

| Parameter | Value |
|---|---|
| Host | `localhost` (or the server name) |
| Port | `8466` |
| Database (`dbname`) | The **catalog** (e.g. `vendas`) |
| User / password | TinoDB's (`CREATE USER`); with MFA, `password:123456` |
| SSL | `require` (the connector has TLS); mandatory outside `127.0.0.1` |

```text
host=server port=8466 dbname=vendas user=service@company.com password=… sslmode=require
```

Connected to `dbname=vendas`, the name `fatos.itens` means `vendas.fatos.itens` (in queries and writes). Full names from other catalogs keep working.

## Examples

```python
import psycopg   # psycopg 3
with psycopg.connect("host=localhost port=8466 dbname=vendas user=app password=… sslmode=require") as c:
    for row in c.execute(
        "SELECT cidade, SUM(qtd * valor_unitario) FROM fatos.itens f "
        "JOIN cadastro.clientes c ON f.cliente_id = c.cliente_id"):
        print(row)
    c.execute("INSERT INTO cadastro.produtos (produto_id, descricao, preco) VALUES (%s, %s, %s)",
              ("P99", "Fermento C", "12.50"))
```

```csharp
// Npgsql (.NET) — the same driver Power BI uses
var cs = "Host=localhost;Port=8466;Database=vendas;Username=app;Password=…;SSL Mode=Require;Trust Server Certificate=true";
await using var con = new NpgsqlConnection(cs);
await con.OpenAsync();
await using var cmd = new NpgsqlCommand("SELECT pedido_id, qtd FROM fatos.itens WHERE qtd > @q", con);
cmd.Parameters.AddWithValue("q", 2);
await using var r = await cmd.ExecuteReaderAsync();
while (await r.ReadAsync()) Console.WriteLine($"{r.GetString(0)} {r.GetInt64(1)}");
```

```js
// node-postgres
const { Client } = require('pg');
const c = new Client({ host: 'localhost', port: 8466, database: 'vendas', user: 'app', password: '…', ssl: { rejectUnauthorized: false } });
await c.connect();
const { rows } = await c.query('SELECT cliente_id, SUM(qtd) AS q FROM fatos.itens WHERE status = $1', ['faturado']);
```

```java
// JDBC (pgjdbc)
String url = "jdbc:postgresql://localhost:8466/vendas?sslmode=require";
try (Connection c = DriverManager.getConnection(url, "app", "…");
     PreparedStatement ps = c.prepareStatement("SELECT * FROM fatos.itens WHERE pedido_id = ?")) {
  ps.setString(1, "PC-1001");
  ResultSet rs = ps.executeQuery();
}
```

```rust
// tokio-postgres
let (client, connection) = tokio_postgres::connect(
    "host=localhost port=8466 dbname=vendas user=app password=…", NoTls).await?;
tokio::spawn(connection);
let rows = client.query("SELECT pedido_id FROM fatos.itens WHERE qtd > $1", &[&2i64]).await?;
```

## What works through the connector

| Feature | Status |
|---|---|
| Simple and extended (prepared) protocol, with `$1`, `%s`, `?` parameters | Yes |
| SQL queries | Yes |
| Standard `INSERT` and `INSERT … VALUE {json}` | Yes, through the same rules as JSON |
| TinoDB commands (`COPY`, `REFRESH`, `SHOW TABLES`, `MERGE`…) | Yes |
| Cancel (driver `cancel()`, stop button) and `SET statement_timeout` | Yes |
| PostgreSQL error codes (SQLSTATE) | Yes (see [Errors, transactions and cancellation](doc:dev-erros-transacoes)) |
| `RETURNING`, `ON CONFLICT`, `INSERT … SELECT`, `COPY FROM STDIN` | Not yet |

**Tested for real:** Npgsql (.NET and Power BI), psycopg 3 and pg8000 (Python), node-postgres, tokio-postgres (Rust) and JDBC/DBeaver. **Not tested yet:** psql, ODBC and pgAdmin.

## Write responses

Write commands answer like Postgres, with the count (`INSERT 0 2`, `UPDATE 1`, JDBC's `executeUpdate`). TinoDB's message (written, repeated, rejected) arrives as a **NOTICE**: in DBeaver, the Output tab; in drivers, the connection notices.

@@@ dev-gravar | Write data (INSERT) | dev
:resumo: The ways to write (JSON, list, NDJSON, standard INSERT), what the response reports, idempotency, automatic identifiers, durability and quarantine.

## Ways to write

```sql
INSERT INTO ingestao.api.pedidos VALUE { "pedido_id": "PC-1", "valor": 10.5 }          -- one JSON
INSERT INTO ingestao.api.pedidos VALUES [ { "pedido_id": "PC-2" }, { "pedido_id": "PC-3" } ]  -- list
INSERT BULK INTO ingestao.api.pedidos FROM 'C:/data/pedidos.ndjson'                      -- one JSON per line
INSERT INTO vendas.cadastro.produtos (produto_id, descricao, preco) VALUES ('P99', 'Fermento C', 12.50), ('P98', 'Coalho', 8)
```

| Form | When |
|---|---|
| `VALUE {…}` | One document |
| `VALUES [ … ]` | Several documents at once |
| `INSERT BULK … FROM 'file'` | NDJSON file on the server; a broken line is rejected (with its number) and the rest go in |
| `INSERT INTO t (a, b) VALUES (…)` | Standard SQL (drivers, tools); quoted text becomes the column type (`'42'` in an `INT`) |
| HTTP API | Applications without a Postgres driver: [HTTP API](doc:dev-api-http) |
| `COPY … FROM` | CSV, Excel, Parquet, JSON files: [Import and export](doc:eng-copy) |

## What the response reports

| Counter | Meaning |
|---|---|
| **written** (*gravados*) | New records |
| **updated** (*atualizados*) | Dimensions that changed (resent with different data) |
| **unchanged** (*inalterados*) | Dimensions resent identical (not rewritten or republished) |
| **repeated** (*repetidos*) | Idempotency: the same record already existed (returns the id of the first write) |
| **rejected** (*recusados*) | Failed the rules; the reason is in the message and the record goes to `sys.log.quarentena` |

The response also lists what the **rules** generated: new dimension rows and new fact rows (and rejected fact rows, with the reason).

## Identifiers

| Declaration | Behavior |
|---|---|
| `_id GUID AUTO` | UUIDv7 generated by the database, time-ordered |
| `id ID AUTO` (or `INT AUTO`) | Sequence 1, 2, 3…; a supplied value makes the sequence continue after it |
| `PRIMARY KEY` | The field identifies the record (implies `NOT NULL`) |
| Nothing declared | The database generates an `_id` for each record |

## Idempotency and resending

```sql
CREATE FACT ingestao.api.pedidos (_id GUID AUTO, pedido_id STRING NOT NULL) IDEMPOTENT BY (pedido_id)
```

With `IDEMPOTENT BY`, resending the same `pedido_id` counts as **repeated** and does not duplicate, even with concurrent sends. Dimensions with a `PRIMARY KEY` update instead of duplicating. For facts with no natural key (sensors), use `DEDUPE EXACT` ([Tables, types and rules](doc:eng-tabelas)).

## Durability

Every write command **only replies after the record is on disk** (fsync). If the connection drops with no reply, resend: the key and `IDEMPOTENT BY` prevent duplicates. Each record is written **together** with the rows and dimensions its rules generate (atomic batch): in a power loss, either everything is in or nothing is.

## When data becomes visible

The write is immediate; queries read the analytics layer, published every **20 s**. To read right after writing, run `REFRESH`.

## Good practices

- Batches of **100 to 1,000 records** per call beat one by one.
- Landing area with `IDEMPOTENT BY`; dimensions with a `PRIMARY KEY`.
- Quality rules (`NOT NULL`, `CHECK`, `IN`, `PATTERN`, `REF`) on the table: failures go to quarantine without dropping the batch.
- Check `rejected` in the response and review `sys.log.quarentena` regularly.

@@@ dev-api-http | HTTP API | dev
:resumo: Write to and query TinoDB over HTTP with scoped, expiring keys (tokens): creating keys, routes, formats, errors, limits and examples in curl, Python and JavaScript.

## When to use it

For applications that don't want a PostgreSQL driver: webhooks, serverless functions, IoT collectors, integrations in any language. The API lives on the **same port as the console (8467)**. From other computers, **HTTPS** only.

## Keys (tokens)

```sql
CREATE TOKEN app_vendas FOR 'service@company.com' READ WRITE ON CATALOG vendas EXPIRES IN 90 DAYS
CREATE TOKEN painel FOR 'ana@company.com'                     -- default: read-only (READ), 90 days
CREATE TOKEN coletor FOR 'iot@company.com' WRITE ON TABLE ingestao.iot.leituras EXPIRES IN 30 DAYS
SHOW TOKENS                                                    -- name, user, scope, reach, expiry, last use
DROP TOKEN app_vendas                                          -- revoke immediately
```

Also in the console: **Administration → API keys**.

![Creating an API key in the console](img:en/apikeys.jpg)

| Rule | How it works |
|---|---|
| Shown once | `CREATE TOKEN` shows the key (`tino_<id>_<secret>`) only at that moment; the database stores only the SHA-256 digest |
| Scope | `READ` (query), `WRITE` (write) or `READ WRITE` |
| Reach | `ON CATALOG c`, `ON SECTION c.s`, `ON TABLE c.s.t` or all of the user's access |
| Never more than its owner | Each use applies the user's **current** roles, RLS and `SENSITIVE` masking |
| Expiry | 1 to 365 days (default 90). Expired, revoked, user locked or dropped: refused immediately |
| Who creates | Each user creates and revokes their own; the DBA, anyone's |
| Backup | Keys are not in backups: after restoring on another machine, create new keys |

> [!WARNING]
> Keep the key in a secrets vault (environment variable, Key Vault, Secrets Manager). Never in code or in Git.

## Routes

All take the key in the `Authorization: Bearer <key>` header (except `/saude`) and answer JSON.

| Route | Does |
|---|---|
| `GET /api/v1/saude` | `{"status":"ok","versao":"…"}`, no key (health check). Answers **503** if the database needs recovery or is shutting down |
| `POST /api/v1/consulta` | Body `{"sql": "SELECT …", "limite": 10000}` → columns and rows as typed JSON objects (`colunas`, `linhas`). `SELECT` only, up to 100,000 rows. Numbers above 15 digits come as text |
| `POST /api/v1/tabelas/{catalog.section.table}/registros` | Writes one object, a list, or NDJSON (`Content-Type: application/x-ndjson`) through the normal write path. Returns `gravados`, `atualizados`, `inalterados`, `repetidos`, `recusados` and `mensagem` |

## Examples

```bash
# Write
curl -H "Authorization: Bearer $KEY" -H "Content-Type: application/json" \
     -d '[{"pedido_id":"P1","valor":10.5},{"pedido_id":"P2","valor":20}]' \
     http://localhost:8467/api/v1/tabelas/ingestao.api.pedidos/registros

# Query
curl -H "Authorization: Bearer $KEY" \
     -d '{"sql":"SELECT cidade, receita FROM vendas.fatos.itens f JOIN vendas.cadastro.clientes c ON f.cliente_id = c.cliente_id"}' \
     http://localhost:8467/api/v1/consulta
```

```python
import os, requests
key = os.environ["TINO_KEY"]
r = requests.post("http://localhost:8467/api/v1/tabelas/ingestao.api.pedidos/registros",
                  headers={"Authorization": f"Bearer {key}"}, json=orders)   # object or list
r.raise_for_status()
print(r.json())        # {"gravados": 2, "repetidos": 0, "recusados": 0, "mensagem": "..."}

r = requests.post("http://localhost:8467/api/v1/consulta",
                  headers={"Authorization": f"Bearer {key}"},
                  json={"sql": "SELECT numero, valor FROM vendas.f.pedidos"})
for row in r.json()["linhas"]:
    print(row["numero"], row["valor"])
```

```js
const r = await fetch('http://localhost:8467/api/v1/consulta', {
  method: 'POST',
  headers: { Authorization: `Bearer ${process.env.TINO_KEY}`, 'Content-Type': 'application/json' },
  body: JSON.stringify({ sql: 'SELECT COUNT(*) AS n FROM vendas.fatos.itens' }),
});
const { linhas } = await r.json();
```

## Errors and limits

Errors come as `{"erro": "…"}` with the right HTTP status:

| Status | When |
|---|---|
| 400 | Invalid body or SQL |
| 401 | Key missing, invalid, expired or revoked |
| 403 | The key or the user cannot do that |
| 404 | Table or route does not exist |
| 413 | Body larger than the limit |
| 429 | Too many requests |

| Protection | Default (configurable in `tino.toml`) |
|---|---|
| Requests per minute per address | `[api] requisicoes_por_minuto = 600` |
| Maximum body size | `[api] tamanho_maximo_mb = 32` |
| Brute force | 10 invalid keys in 5 min block the address for 15 min |
| Secrecy | The key never appears in logs, history or error messages |

@@@ dev-alterar | Update, delete and sync data | dev
:resumo: UPDATE, DELETE, UNDELETE and MERGE INTO: syntax, safety rules (mandatory WHERE, all or nothing), immutable facts and the change log.

## `UPDATE`

```sql
UPDATE vendas.cadastro.clientes SET cidade = UPPER(cidade), ativo = FALSE WHERE cidade LIKE 'u%'
UPDATE ALL vendas.cadastro.clientes SET ativo = TRUE        -- every record: requires ALL
```

## `DELETE` and `UNDELETE`

```sql
DELETE FROM vendas.fatos.itens WHERE data < '2026-01-01'
DELETE ALL FROM ingestao.api.testes                         -- everything: requires ALL (DBA only)

UNDELETE FROM vendas.fatos.itens                            -- brings deleted rows back
UNDELETE FROM vendas.fatos.itens WHERE _deleted_at >= '2026-10-02 14:58' AND _deleted_by = 'joao'
```

## Rules

| Rule | Behavior |
|---|---|
| No `WHERE` | **Refused.** To touch everything, `UPDATE ALL` or `DELETE ALL` |
| Expressions | Those of `CHECK`: arithmetic, `AND/OR/NOT`, `LIKE`, `UPPER`, `LOWER`, `TRIM`, `CONCAT`, `ROUND`, `COALESCE`…; `SET` is computed over the record as it was |
| All or nothing | If one record fails a rule (`UNIQUE`, `CHECK`, `REF`), nothing in that batch is written |
| `DELETE` is not final | The record leaves queries and stays **7 days** for `UNDELETE` (filter by fields, `_deleted_at` in UTC and `_deleted_by`) |
| Facts | Immutable: `UPDATE` only on dimensions and `MUTABLE` facts; on a regular fact, corrections are adjustments or `CANCEL`. `DELETE` works |
| Balances | Tables with `BALANCE BY` reject `UPDATE` and `DELETE`: use `CANCEL` |
| Key | `PRIMARY KEY`, `IDEMPOTENT BY` and `_id` don't change in an `UPDATE` |
| `PARSE` rules | Changing the source does not rebuild generated tables (rules apply to new records) |
| Change log | Every write, update and delete keeps the "before", with who and when, for 7 days |
| Permission | `UPDATE`, `DELETE … WHERE`, `UNDELETE`: the catalog's engineer. `DELETE ALL`: DBA only |

## `MERGE INTO`: sync

```sql
MERGE INTO vendas.cadastro.clientes AS t
USING ingestao.api.clientes AS s                    -- or USING (SELECT ...) AS s
ON t.cliente_id = s.id                              -- one or more equalities, with AND
WHEN MATCHED AND s.ativo = FALSE THEN DELETE
WHEN MATCHED THEN UPDATE SET nome = s.nome, pontos = t.pontos + s.pontos   -- or UPDATE SET *
WHEN NOT MATCHED THEN INSERT (cliente_id, nome) VALUES (s.id, s.nome)      -- or INSERT *
```

| Rule | Behavior |
|---|---|
| Order | For each source row, the first matching `WHEN` clause applies |
| Aliases | Expressions see target and source through their aliases |
| `UPDATE SET *` / `INSERT *` | Copies same-named columns / writes the source row as is |
| Duplicate source | Two source rows for the same target record: refused, nothing changes |
| Atomicity | Updates, deletes and inserts in one transaction; if anything fails, nothing changes. Target changed during planning: a retryable refusal |
| Inserts | Go through the normal write path (validation, idempotency, `PARSE`, `EMIT`) |
| Immutable facts | Accept `MERGE` with `INSERT` and `DELETE`, not `UPDATE` |
| Limit | Up to 100,000 source records and 64 MiB per `MERGE` |
| Result | Counts what really changed; what `MERGE` deletes comes back with `UNDELETE` |
| Permission | Model the target catalog and read the source |

> [!TIP]
> `MERGE` is the replacement for `INSERT … ON CONFLICT` and `INSERT … SELECT`, which don't exist yet.

@@@ dev-funcoes-gatilhos | Variables, functions and triggers | dev
:resumo: DECLARE for script variables, DECLARE FUNCTION for functions stored in the database, and TRIGGER to fire functions on INSERT, UPDATE, DELETE and LOGIN.

## Script variables

Valid until the end of the executed text (terminal or console):

```sql
DECLARE @inicio DATE = '2026-06-01'
DECLARE @minimo INT = 5
SET @minimo = @minimo * 2
SELECT COUNT(*) FROM vendas.fatos.itens WHERE data >= @inicio AND qtd >= @minimo
```

## Functions stored in the database

One statement per line, ending in `END`:

```sql
DECLARE FUNCTION vendas.fatos.faixa(valor DECIMAL) RETURNS STRING AS
  IF valor >= 1000 THEN RETURN 'high'
  SET @dobro = valor * 2                -- local variable
  IF @dobro >= 200 THEN RETURN 'medium'
  RETURN 'low'
END

SELECT pedido_id, @vendas.fatos.faixa(valor) AS band FROM vendas.fatos.itens
SELECT @vendas.fatos.faixa(valor) AS band, COUNT(*) FROM vendas.fatos.itens GROUP BY @vendas.fatos.faixa(valor)
```

| Item | Detail |
|---|---|
| Statements | `IF condition THEN statement`, `SET @local = expression`, `INSERT INTO c.s.t (fields) VALUES (values)`, `RETURN expression` |
| Expressions | Those of `CHECK`, with parameters by name (`valor` or `@valor`) and calls to other functions (`@c.s.other(x)`) |
| `RETURNS` | Return type (`STRING` if omitted) |
| Replace | `DECLARE OR REPLACE FUNCTION …` |
| Functions with `INSERT` | They write data: they only run from triggers (in a query, they are refused) |
| Commands | `SHOW FUNCTIONS`, `SHOW CREATE FUNCTION c.s.f`, `DROP FUNCTION c.s.f` (refused if a trigger uses it), `UNDROP FUNCTION c.s.f` |

## Triggers: `TRIGGER`

The word `TRIGGER` links an event to a function:

```sql
DECLARE FUNCTION vendas.fatos.avisar(produto STRING, qtd INT) AS
  INSERT INTO vendas.fatos.avisos (msg, qtd) VALUES (CONCAT('large order of ', produto), qtd)
  RETURN 1
END
TRIGGER @vendas.fatos.avisar(produto_id, qtd) ON INSERT INTO vendas.fatos.itens WHEN qtd > 100

TRIGGER @auditoria.log.registrar(usuario, origem) ON LOGIN       -- also ON UPDATE OF t, ON DELETE FROM t
SHOW TRIGGERS
DROP TRIGGER @vendas.fatos.avisar ON INSERT INTO vendas.fatos.itens
```

| Rule | Behavior |
|---|---|
| Firing | Once per record; arguments are expressions over the record (on `UPDATE`, the new one; on `DELETE`, the deleted one; on `LOGIN`, `usuario`, `origem` and `quando`). `WHEN` filters |
| Sources | Also fire from `COPY` and `MERGE`. What the function writes can fire other triggers, up to 16 levels |
| Failure | Does not undo the write that fired it: shows in the message and goes to `sys.log.historico` |
| Atomic writes | `COPY … ON_ERROR stop` and `MERGE` refuse tables with an `ON INSERT` trigger (trigger effects can't be rolled back together yet) |
| Permission | Function: whoever models the catalog. Table trigger: whoever models its catalog. `ON LOGIN`: DBA only |

@@@ dev-erros-transacoes | Errors, transactions and cancellation | dev
:resumo: SQLSTATE error codes, how TinoDB handles BEGIN/COMMIT/ROLLBACK, cancellation, per-query time limits and the limits the server enforces.

## Error codes (SQLSTATE)

Errors carry the PostgreSQL code, so drivers handle them as usual; the message explains what to do (in Portuguese in this beta).

| Code | Meaning |
|---|---|
| `42501` | No permission |
| `42P01` | Table does not exist |
| `42703` | Column does not exist |
| `42601` | Syntax error |
| `23505` | Duplicate key (`UNIQUE`) |
| `57014` | Query cancelled or timed out |
| `53100` | Disk full (writes blocked above the limit) |
| `53200` | Not enough memory for the query |
| `53300` | Too many connections |
| `0A000` | Command not supported |

## Transactions

Each command is **atomic** (one record and everything its rules generate) and committed immediately.

- `BEGIN` and `COMMIT` are accepted, because drivers send them automatically.
- A `ROLLBACK` after writing **does not undo**: TinoDB warns with a **WARNING** instead of pretending.
- To go back: `UNDELETE`, `UNDO IMPORT`, `AS OF`.
- For "all or nothing" loads: `COPY … WITH (ON_ERROR stop)` or `MERGE`.

## Cancel and time limits

| Feature | How |
|---|---|
| Cancel | The driver's `cancel()`, the stop button in DBeaver/Power BI, or `KILL n` (DBA) |
| Session limit | `SET statement_timeout = '30s'` |
| Server ceiling | 300 s by default (`[consultas] tempo_maximo_segundos`) |
| Mid-stream | Cancellation stops the query even while rows are being delivered |

`KILL` and the time limit apply to queries. Commands that change data (`OPTIMIZE`, `BACKUP`, `UPDATE`…) run to completion, to leave nothing half done.

## Server limits

| Limit | Default | When exceeded |
|---|---|---|
| Query memory (combined) | Half the RAM | Overflow spills to temporary disk; a query that doesn't fit is refused (`53200`) without bringing the database down |
| Connector connections | 200 | The next one is refused (`53300`) |
| Idle session | 8 h | It is closed (the tool reconnects) |
| Data disk | 90% | Writes refused (`53100`); queries continue |

## Encoding

Internally everything is UTF-8. Clients asking for another `client_encoding` (e.g. `LATIN1`, `WIN1252`) send and receive text in that encoding; also with `SET client_encoding`.
