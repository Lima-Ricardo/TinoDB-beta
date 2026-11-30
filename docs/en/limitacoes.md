# Beta limitations

> 📘 **Read on the website:** [Beta limitations](https://lima-ricardo.github.io/TinoDB-beta/docs/en/limitacoes.html) · [🇧🇷 Português](../pt/limitacoes.md)

*What the 2.0 beta doesn't do yet or does with restrictions, and what to do meanwhile.*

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
- Dashboards are private to each account: sharing by link and a viewer role are planned. Full guide: [Charts and dashboards](graficos-visao-geral.md).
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

Found another limitation? Tell us in [Issues](https://github.com/Lima-Ricardo/TinoDB-beta/issues/new/choose).

---

← Previous: [The sys catalog and system tables](referencia-sys.md) · [Docs contents](README.md) · Next: [Glossary](glossario.md) →
