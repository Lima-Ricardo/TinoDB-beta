# Connect over the Postgres protocol

> 📘 **Read on the website:** [Connect over the Postgres protocol](https://lima-ricardo.github.io/TinoDB-beta/docs/en/dev-conexao.html) · [🇧🇷 Português](../pt/dev-conexao.md)

*TinoDB speaks the PostgreSQL protocol on port 8466: any Postgres driver connects, queries and writes. Connection strings and examples in Python, .NET, Node.js, Java and Rust.*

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
| PostgreSQL error codes (SQLSTATE) | Yes (see [Errors, transactions and cancellation](dev-erros-transacoes.md)) |
| `RETURNING`, `ON CONFLICT`, `INSERT … SELECT`, `COPY FROM STDIN` | Not yet |

**Tested for real:** Npgsql (.NET and Power BI), psycopg 3 and pg8000 (Python), node-postgres, tokio-postgres (Rust) and JDBC/DBeaver. **Not tested yet:** psql, ODBC and pgAdmin.

## Write responses

Write commands answer like Postgres, with the count (`INSERT 0 2`, `UPDATE 1`, JDBC's `executeUpdate`). TinoDB's message (written, repeated, rejected) arrives as a **NOTICE**: in DBeaver, the Output tab; in drivers, the connection notices.

---

← Previous: [Excel and other tools](analista-excel-ferramentas.md) · [Docs contents](README.md) · Next: [Write data (INSERT)](dev-gravar.md) →
