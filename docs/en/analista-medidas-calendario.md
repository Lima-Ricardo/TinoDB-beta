# Measures and automatic calendar

> 📘 **Read on the website:** [Measures and automatic calendar](https://lima-ricardo.github.io/TinoDB-beta/docs/en/analista-medidas-calendario.html) · [🇧🇷 Português](../pt/analista-medidas-calendario.md)

*Measures are calculations stored in the database and used like columns, with automatic GROUP BY; the automatic calendar gives every catalog a ready-made date table.*

## Measures: `CREATE MEASURE`

A **measure** is a named calculation stored in the database and used as if it were a column. Everyone computes "revenue" the same way.

```sql
CREATE MEASURE vendas.fatos.receita  = SUM(qtd * valor_unitario)
CREATE MEASURE vendas.fatos.pedidos  = COUNT(DISTINCT pedido_id)
CREATE MEASURE vendas.fatos.ticket   = receita / pedidos                -- measure using measures
CREATE MEASURE vendas.fatos.part     = PERCENT OF TOTAL(receita)        -- % of total
CREATE MEASURE vendas.fatos.cancel   = PERCENT(COUNT(CASE WHEN status = 'cancelado' THEN 1 END), COUNT(*))
CREATE OR REPLACE MEASURE vendas.fatos.receita = SUM(qtd * valor_unitario * 0.95)
DROP MEASURE [IF EXISTS] vendas.fatos.part
SHOW MEASURES
```

Using them:

```sql
SELECT c.cidade, receita, ticket, part
FROM vendas.fatos.itens f
JOIN vendas.cadastro.clientes c ON f.cliente_id = c.cliente_id
ORDER BY receita DESC
```

| Rule | Behavior |
|---|---|
| Name | `catalog.section.measure`; in queries the short name is enough (or the full one if two share a name) |
| Conflict | A measure cannot have the name of a column in the catalog |
| Measure in measure | Allowed; a measure that uses itself is rejected |
| Built-in functions | `PERCENT(part, total)` and `PERCENT OF TOTAL(value)` |
| `GROUP BY` | Automatic, by the columns that are not measures |
| Rename / drop | Measures follow their section and catalog; `DROP` without `CASCADE` is refused if measures exist |
| Power BI | They become DAX measures in the TMDL export ([Power BI](analista-power-bi.md#ready-made-model-tmdl-export)) |

## Automatic calendar

Every catalog with `DATE` columns gets the table **`catalog.calendario.datas`**: one row per day, covering whole years of the data, refreshed every batch. Column names are in Portuguese:

| Column | Example (2024-03-16) |
|---|---|
| `data` (key) | 2024-03-16 |
| `ano`, `semestre`, `trimestre`, `mes` (year, half, quarter, month) | 2024, 1, 1, 3 |
| `nome_mes`, `mes_abrev` (month name, short) | Março, Mar |
| `ano_mes` (number, for sorting), `mes_ano` | 202403, 2024-03 |
| `semana_ano`, `dia`, `dia_semana` (1 = Sunday), `nome_dia` | 11, 16, 7, Sábado |
| `fim_de_semana` (weekend) | true |

```sql
SELECT c.nome_mes, receita
FROM vendas.fatos.itens f
JOIN vendas.calendario.datas c ON f.data = c.data
ORDER BY c.ano_mes
```

In Power BI, facts with a `data` column arrive **already linked to the calendar** (one-to-many), and the table is marked as a date table in the TMDL export. The `calendario` section is reserved.

---

← Previous: [Query the past and remove duplicates](analista-passado-duplicatas.md) · [Docs contents](README.md) · Next: [Views and materialized views](analista-views.md) →
