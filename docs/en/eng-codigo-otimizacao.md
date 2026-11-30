# Database as code and tuning

> 📘 **Read on the website:** [Database as code and tuning](https://lima-ricardo.github.io/TinoDB-beta/docs/en/eng-codigo-otimizacao.html) · [🇧🇷 Português](../pt/eng-codigo-otimizacao.md)

*COMMENT ON and SHOW CREATE to document and version the model in Git; OPTIMIZE ORDER BY, incremental MVWs and EXPLAIN for fast queries.*

## Comments: `COMMENT ON`

```sql
COMMENT ON CATALOG vendas IS 'Store and online sales'
COMMENT ON TABLE vendas.fatos.itens IS 'One row per order item'
COMMENT ON COLUMN vendas.fatos.itens.qtd IS 'Quantity sold, in units'
COMMENT ON MEASURE vendas.fatos.receita IS 'Sum of qty x price, excluding reversals'   -- also SECTION, MVW, VIEW
COMMENT ON TABLE vendas.fatos.itens IS NULL                                           -- removes the comment
```

Comments appear in `DESCRIBE` and `SHOW CREATE`, follow renames, go into backups and become the **description in Power BI**.

## `SHOW CREATE`: the database as code

```sql
SHOW CREATE TABLE vendas.fatos.itens      -- the CREATE (or the PARSE rule that generates it), ordering, rules that read it, comments
SHOW CREATE MVW vendas.gold.resumo        -- also VIEW, MEASURE and FUNCTION
SHOW CREATE SECTION vendas.fatos
SHOW CREATE CATALOG vendas                -- the whole catalog's script
```

`SHOW CREATE CATALOG` generates a script that recreates everything in an empty database, **in dependency order**: sections, tables and `PARSE` rules (`REF`, `EMIT TO`, rule sources), measures, MVWs, views, `OPTIMIZE … ORDER BY` and comments. Keep it in Git to review changes and build other environments. Data travels via `BACKUP` or `CLONE`.

## `OPTIMIZE`

```sql
OPTIMIZE vendas.fatos.itens, vendas.fatos.estornos       -- merges each table's files into one
OPTIMIZE CATALOG vendas                                  -- or SECTION, or OPTIMIZE (whole database, DBA)
OPTIMIZE vendas.fatos.itens ORDER BY (data, cliente_id)  -- and sorts by these columns
OPTIMIZE vendas.fatos.itens ORDER BY NONE                -- back to arrival order
```

- Rewrites the table into one file, including what wasn't published yet, and compacts the write engine.
- `ORDER BY`: filters on those columns read less data. The order **is saved** and applies to future rewrites (like *liquid clustering*); new records go at the end until the next `OPTIMIZE`.
- The batch already does basic maintenance: facts get one file per batch and are merged once they reach 32.

## `EXPLAIN`

```sql
EXPLAIN SELECT cliente_id, SUM(valor) FROM vendas.fatos.itens GROUP BY cliente_id
EXPLAIN ANALYZE SELECT ...     -- runs it and shows time and rows per step
```

Shows the logical and physical plans and, at the end, **modeling warnings**:

| Warning | Why |
|---|---|
| Cartesian product | Unlinked tables or `CROSS JOIN`: multiplies rows |
| `JOIN` between two facts | Usually multiplies rows; join through the shared dimension |
| `SELECT *` on a large fact | Reads columns needlessly |
| Large fact without a filter | From 1 million rows |

## Recipe for fast queries

1. Aggregate what many people use into an **MVW** (`INCREMENTAL BY` on date-based facts).
2. `OPTIMIZE … ORDER BY` on the most-filtered column (date, branch).
3. Read only the columns you need and filter by period.
4. Use `EXPLAIN` to see the warnings.
5. For many live dashboards, prefer Power BI **Import** mode.

---

← Previous: [Change structure and rules (ALTER)](eng-alter.md) · [Docs contents](README.md) · Next: [Service and configuration](dba-servico-config.md) →
