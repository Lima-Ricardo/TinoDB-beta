# The sys catalog and system tables

> 📘 **Read on the website:** [The sys catalog and system tables](https://lima-ricardo.github.io/TinoDB-beta/docs/en/referencia-sys.html) · [🇧🇷 Português](../pt/referencia-sys.md)

*The tables TinoDB maintains itself (history, quarantine, duplicates, imports, monitoring) and the automatic calendar.*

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

---

← Previous: [Configuration and variables](referencia-configuracao.md) · [Docs contents](README.md) · Next: [Beta limitations](limitacoes.md) →
