# Errors, transactions and cancellation

> 📘 **Read on the website:** [Errors, transactions and cancellation](https://lima-ricardo.github.io/TinoDB-beta/docs/en/dev-erros-transacoes.html) · [🇧🇷 Português](../pt/dev-erros-transacoes.md)

*SQLSTATE error codes, how TinoDB handles BEGIN/COMMIT/ROLLBACK, cancellation, per-query time limits and the limits the server enforces.*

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

---

← Previous: [Variables, functions and triggers](dev-funcoes-gatilhos.md) · [Docs contents](README.md) · Next: [Catalogs and sections](eng-organizacao.md) →
