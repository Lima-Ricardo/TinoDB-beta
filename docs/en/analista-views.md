# Views and materialized views

> 📘 **Read on the website:** [Views and materialized views](https://lima-ricardo.github.io/TinoDB-beta/docs/en/analista-views.html) · [🇧🇷 Português](../pt/analista-views.md)

*CREATE VIEW stores only the query (always over current data); CREATE MVW stores the result and recomputes itself every batch, including incrementally.*

## Which to use

| | `VIEW` | `MVW` (materialized) |
|---|---|---|
| Stores | Only the query | The ready result |
| Cost of each read | Runs the whole query | Reads the result |
| Refresh | Always current | Recomputed every batch when the source changes |
| Good for | Migrating SQL from other databases, shortcuts, simple layers | Heavy reports, Excel, dashboards with many users |

## `CREATE VIEW`

```sql
CREATE VIEW vendas.cadastro.clientes_ativos AS
  SELECT * FROM vendas.cadastro.clientes WHERE ativo
CREATE OR REPLACE VIEW vendas.cadastro.ativos_sp AS
  SELECT cod, nome FROM vendas.cadastro.clientes_ativos WHERE uf = 'SP'
DROP VIEW vendas.cadastro.clientes_ativos CASCADE     -- also drops what depends on it
UNDROP VIEW vendas.cadastro.clientes_ativos
SHOW CREATE VIEW vendas.cadastro.ativos_sp
```

- A view can use another; cycles (A uses B, B uses A) are rejected. A query that doesn't work is rejected without storing anything.
- Visible to BI tools and in `SHOW TABLES`; included in backups, `CLONE` and the recycle bin.
- **Permission:** create, whoever models the catalog; read, whoever can read the source tables.

## `CREATE MVW`

```sql
CREATE MVW vendas.gold.receita_mensal INCREMENTAL BY ano_mes AS
SELECT c.ano_mes, c.nome_mes, f.status, receita            -- measures and automatic GROUP BY work here
FROM vendas.fatos.itens f JOIN vendas.calendario.datas c ON f.data = c.data

CREATE OR REPLACE MVW vendas.gold.receita_mensal AS ...    -- replaces the query
REFRESH MVW vendas.gold.receita_mensal [FULL]              -- recompute now
DROP MVW [IF EXISTS] vendas.gold.receita_mensal [CASCADE]
UNDROP MVW vendas.gold.receita_mensal
SHOW CREATE MVW vendas.gold.receita_mensal
```

| Rule | Behavior |
|---|---|
| Recompute | In the batch, only when a source changed; an MVW can read another created earlier |
| `INCREMENTAL BY column` | Keeps rows before the column's last value and recomputes from there (ideal for facts). A late record with an earlier date goes in with `REFRESH MVW … FULL` |
| Column vs measure with same name | The column wins inside the `SELECT` that reads its table |
| `DROP TABLE` of a source | Refused if an MVW reads it; `CASCADE` drops the MVWs too |
| Rename | MVWs follow (name and query) |
| Reopen the database | MVWs are recomputed |
| Power BI and Excel | An MVW looks like a regular table |

> [!TIP]
> Many live dashboards over a large fact? Create an aggregated MVW (per day, per customer) and point the dashboards at it. The heavy query runs once per batch, not once per user.

---

← Previous: [Measures and automatic calendar](analista-medidas-calendario.md) · [Docs contents](README.md) · Next: [Visual flow builder](analista-construtor-fluxo.md) →
