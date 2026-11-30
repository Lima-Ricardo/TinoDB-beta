# Query the past and remove duplicates

> 📘 **Read on the website:** [Query the past and remove duplicates](https://lima-ricardo.github.io/TinoDB-beta/docs/en/analista-passado-duplicatas.html) · [🇧🇷 Português](../pt/analista-passado-duplicatas.md)

*AS OF shows a table as it was at a moment in the last 7 days; DEDUPE returns one row per key, the latest or the oldest.*

## `AS OF`: the table as it was

```sql
SELECT * FROM vendas.cadastro.produtos AS OF '2026-10-03 14:00'     -- date and time in UTC
SELECT SUM(qtd) FROM vendas.fatos.itens AS OF 2 HOURS AGO          -- or MINUTES AGO, DAYS AGO

-- past vs present: yesterday's and today's price
SELECT p.codigo, p.preco AS price_yesterday, hoje.preco
FROM vendas.cadastro.produtos AS OF 1 DAYS AGO p
JOIN vendas.cadastro.produtos hoje ON p.codigo = hoje.codigo
```

**What it is for:** auditing a change, checking yesterday's report, comparing before and after a load, recovering a value changed by mistake.

| Rule | Detail |
|---|---|
| Range | The last **7 days** (the change log retention, `TINO_LIXEIRA_DIAS`) |
| How it works | Starts from the current state and undoes the writes, updates and deletes made after that moment |
| Where | Any table, in the console, the terminal and BI tools; respects permissions |
| Time | In **UTC** |
| Not for | MVWs: use the source table |

## `DEDUPE` in queries

When a table has several versions of the same record (a history, an integration that resends), `DEDUPE` returns **one row per key**:

```sql
SELECT * FROM ingestao.api.clientes_hist DEDUPE                                -- exact copies
SELECT * FROM ingestao.api.clientes_hist DEDUPE BY cliente_id LATEST           -- the latest
SELECT * FROM ingestao.api.clientes_hist DEDUPE BY cliente_id OLDEST           -- the oldest
SELECT * FROM ingestao.api.clientes_hist DEDUPE BY cliente_id LATEST BY alterado_em
SELECT h.nome FROM ingestao.api.clientes_hist AS h DEDUPE BY cliente_id JOIN ...
```

| Form | Behavior |
|---|---|
| `DEDUPE` (no `BY`) | Compares all business fields (ignores `_id` and internal columns) |
| `BY key LATEST` / `OLDEST` | One row per key, by arrival order (the database `_id` is time-ordered) |
| `LATEST BY column` | Uses that column to decide which is the most recent |

To drop duplicates at **write** time, see `DEDUPE EXACT` in [Tables, types and rules](eng-tabelas.md#dedupe-exact-duplicates-at-write-time).

---

← Previous: [Text: ordering, accents and search](analista-busca-texto.md) · [Docs contents](README.md) · Next: [Measures and automatic calendar](analista-medidas-calendario.md) →
