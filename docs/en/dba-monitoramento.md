# Monitoring and diagnostics

> 📘 **Read on the website:** [Monitoring and diagnostics](https://lima-ricardo.github.io/TinoDB-beta/docs/en/dba-monitoramento.html) · [🇧🇷 Português](../pt/dba-monitoramento.md)

*The DBA dashboard (resources and heaviest queries), the sys.monitor tables, sessions and KILL, EXPLAIN and the health route.*

## Monitoring dashboard

**Monitoring** tab (DBA only), refreshed every 5 s, with 15 min, 1 h, 6 h or 24 h periods.

![Monitoring: memory, CPU, disk, writes, queries and analytics lag](../../site/src/assets/img/en/monitor.jpg)

| Part | Content |
|---|---|
| Indicators | TinoDB memory, CPU, disk (warning 10 points before blocking), writes/s, queries/min and average time, analytics lag and tables waiting, connections |
| Charts | Memory, CPU, writes (written × rejected), queries per minute, average time, analytics lag; **Show table** shows the numbers |
| Totals | Written, updated, repeated, rejected, queries and errors since startup |

### Queries tab

The ranking from heaviest to lightest query: total, average and maximum time, executions, rows, errors, user, program (Power BI, DBeaver, console…) and the **full SQL** on click. The same query with different values counts together. Filter by period (up to 30 days) and user.

![The heaviest queries in the period](../../site/src/assets/img/pt/monitor-consultas.jpg)

## In SQL

```sql
SELECT * FROM sys.monitor.metricas ORDER BY quando DESC LIMIT 20   -- samples every 5 s
SELECT * FROM sys.monitor.consultas WHERE erro IS NOT NULL         -- recent queries with errors
```

The dashboard keeps queries and resources on disk for `[monitor] dias` (default 30), surviving restarts.

## Sessions and `KILL`

```sql
SHOW SESSIONS          -- who is connected, from where, since when and what is running
KILL 12                -- cancels session 12's running query
KILL SESSION 12        -- ends the session (its next action is refused)
```

Each console sign-in and each tool connection appears with number, user, origin, address, time connected, time idle and the running query. `KILL` stops a query even mid-delivery. In the console: **Administration → Sessions**.

## `EXPLAIN`

`EXPLAIN [ANALYZE]` shows the plan and modeling warnings (Cartesian product, JOIN between facts, `SELECT *` and large fact without a filter). See [Database as code and tuning](eng-codigo-otimizacao.md#explain).

## Health

`GET http://server:8467/api/v1/saude` returns `{"status":"ok","versao":"…"}` without a key, for your external monitoring (Zabbix, Prometheus blackbox, Uptime Kuma). It returns **503** when the database needs recovery, is shutting down or publication failed.

---

← Previous: [Recycle bin and maintenance](dba-manutencao.md) · [Docs contents](README.md) · Next: [Upgrade and troubleshooting](dba-atualizacao-problemas.md) →
