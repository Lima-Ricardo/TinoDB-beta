# Excel and other tools

> 📘 **Read on the website:** [Excel and other tools](https://lima-ricardo.github.io/TinoDB-beta/docs/en/analista-excel-ferramentas.html) · [🇧🇷 Português](../pt/analista-excel-ferramentas.md)

*Getting data into Excel (quick export or live connection), and connecting DBeaver and other PostgreSQL-compatible tools.*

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

Any PostgreSQL-compatible tool uses the same connection details. Tested: Npgsql (.NET, Power BI's driver), psycopg 3 and pg8000 (Python), node-postgres (Node.js), tokio-postgres (Rust) and JDBC. Not yet tested: psql, ODBC and pgAdmin. See [Connect over the Postgres protocol](dev-conexao.md).

## Legacy encodings

Clients asking for another `client_encoding` (psql in the Windows console, "ANSI" ODBC, systems in `LATIN1`/`WIN1252`) send and receive text in that encoding; also with `SET client_encoding = 'WIN1252'`. Characters missing from the client's encoding come out as `?`.

---

← Previous: [Power BI](analista-power-bi.md) · [Docs contents](README.md) · Next: [Connect over the Postgres protocol](dev-conexao.md) →
