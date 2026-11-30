# Cards, measures and filters

> 📘 **Read on the website:** [Cards, measures and filters](https://lima-ricardo.github.io/TinoDB-beta/docs/en/graficos-cartoes.html) · [🇧🇷 Português](../pt/graficos-cartoes.md)

*Two ways to calculate a card: ready-made SQL (with the database measures) or context measures built in the dashboard itself; plus visual and page filters.*

## Mode 1: ready-made SQL query

This is the default mode: the card shows the result of the `SELECT` you wrote. The best combination is **SQL + database measures** (`CREATE MEASURE`): the formula is stored once, and each card only chooses how to group.

```sql
-- Measures are created once (see "Measures and automatic calendar")
CREATE MEASURE lab.fatos.faturamento  = SUM(valor)
CREATE MEASURE lab.fatos.atendimentos = COUNT(DISTINCT atendimento_id)
CREATE MEASURE lab.fatos.ticket_medio = faturamento / atendimentos
CREATE MEASURE lab.fatos.pct_no_prazo = PERCENT(SUM(no_prazo), COUNT(*))

-- KPI
SELECT ticket_medio FROM lab.fatos.exames f

-- Chart (GROUP BY is automatic)
SELECT u.unidade, faturamento
FROM lab.fatos.exames f JOIN lab.cadastro.unidades u ON f.unidade_id = u.unidade_id
ORDER BY faturamento DESC
```

More on measures: [Measures and automatic calendar](analista-medidas-calendario.md).

> [!IMPORTANT]
> The **Percentage** format expects fractions: `0.25` shows as `25%`. If your measure already returns 0 to 100 (like `PERCENT(...)`), divide by 100 in SQL: `SELECT pct_no_prazo / 100 AS valor FROM …`. Or use the **Number** format with 1 decimal place.

### Several series in the same chart

Each numeric column in the result can be a series. To compare groups, turn them into columns:

```sql
SELECT c.mes_ano AS mes,
       100.0 * SUM(CASE WHEN f.unidade_id = 'U04' THEN f.no_prazo END)
             / SUM(CASE WHEN f.unidade_id = 'U04' THEN 1 END) AS campinas,
       100.0 * SUM(CASE WHEN f.unidade_id <> 'U04' THEN f.no_prazo END)
             / SUM(CASE WHEN f.unidade_id <> 'U04' THEN 1 END) AS demais_unidades
FROM lab.fatos.exames f JOIN lab.calendario.datas c ON f.data = c.data
GROUP BY c.mes_ano ORDER BY c.mes_ano
```

## Mode 2: context measures

For those who prefer not to write the `GROUP BY`: the dashboard stores **reusable measures** and each card chooses the fields.

1. Under **Reusable measures**, click **+ Measure** and set the name, **calculation** and column.
2. On the card, switch **Calculation mode** to **Context measures**.
3. In **Source SELECT**, write the rows *before* aggregation (e.g. `SELECT u.regiao, f.valor, f.atendimento_id FROM …`).
4. In **Context / row / axis fields**, enter the axis (e.g. `regiao`) and tick the measures.
5. **View generated SQL** shows the query TinoDB will run.

| Calculation | Generated SQL |
|---|---|
| Sum, Average, Minimum, Maximum | `SUM`, `AVG`, `MIN`, `MAX` of the column |
| Row count | `COUNT(*)` |
| Distinct count | `COUNT(DISTINCT column)` |
| Ratio | Sum of one column ÷ sum of the denominator (a zero denominator returns empty) |

Context mode rules:

- **KPI**: leave the fields empty and choose one measure.
- **Chart**: exactly one field on the axis. Types: *Comparison bars*, *Lines* or *Pie (first measure)*.
- **Table**: several fields; each combination becomes a row, with a recalculated **total** (averages and ratios included).
- Up to 40 measures per dashboard.

> [!NOTE]
> **Ready-made SQL or context?**
> Measures created in the database (`CREATE MEASURE`) work everywhere: SQL, dashboards, Power BI (they become DAX). Context measures live only in that dashboard. For official business rules, prefer the database ones.

## Filters

| Filter | Where | How it works |
|---|---|---|
| **Visual** | On a context-mode card: *Visual filter: column* and *value* | Fixed equality (e.g. `regiao` = `Capital`) |
| **Page** | At the top of the page, when viewing: **Page filter**, **Equals**, **Apply filter** | Applies to every context-mode card on the page; **Clear** removes it |
| **In SQL** | `WHERE` in the card query | The most flexible (ranges, `IN`, dates) |

---

← Previous: [Dashboards step by step](graficos-dashboards.md) · [Docs contents](README.md) · Next: [Appearance, pages, layout and TV mode](graficos-aparencia.md) →
