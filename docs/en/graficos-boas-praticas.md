# Best practices and choosing a chart

> 📘 **Read on the website:** [Best practices and choosing a chart](https://lima-ricardo.github.io/TinoDB-beta/docs/en/graficos-boas-praticas.html) · [🇧🇷 Português](../pt/graficos-boas-praticas.md)

*Which chart answers which question, how to keep dashboards fast and secure, and common mistakes.*

## Which chart to use

| Question | Use | Avoid |
|---|---|---|
| How did it change over time? | **Lines** with a date or `mes_ano` axis | Pie |
| Who is biggest? | Sorted **bars** (`ORDER BY value DESC`) | Lines (suggest continuity) |
| What is the share of the total? | **Pie** with up to 7 slices | Pie with dozens of categories |
| What is the number? | **KPI** | A one-cell table |
| I need the details | **Table** with `LIMIT` | A chart with 50 bars |
| Two groups over time | **Lines** with two series | Two separate charts with different scales |

## Performance

- **Aggregate in the database.** Ask SQL only for what the chart shows (12 months, 6 units), not raw rows.
- **Use MVWs** for heavy queries or dashboards many people watch: the result is precomputed and refreshed every batch. See [Views and materialized views](analista-views.md).
- **Split into pages.** Only the open page runs its queries.
- **Refreshing every 30 min or more** is enough for almost any follow-up; for "right now", use **Refresh dashboard**.

## Consistency

- Create business rules as **measures** in the database (`CREATE MEASURE`) and use them in cards. The dashboard's "revenue", the SQL one and the Power BI one are always the same formula.
- Use the **automatic calendar** for time axes: `mes_ano`, `nome_mes`, `trimestre` and `ano` are ready. See [Measures and automatic calendar](analista-medidas-calendario.md).
- For **percentages**, pick a standard: a 0–100 measure with the Number format, or a fraction with the Percentage format.

## Security and privacy

- Cards run with the viewer's permissions: a user under `RLS BY` sees only the allowed rows, totals included.
- `SENSITIVE` columns are masked in charts and tables too.
- In the lab example, patients appear only as age group and sex: **aggregate personal data** before it reaches a dashboard.

## Common mistakes

| Symptom | Cause | Fix |
|---|---|---|
| "A KPI requires one row and one column" | The query returns more than one value | Aggregate (`SUM`, a measure) and drop the group columns |
| Percentage shows 9,423% | A 0–100 value with the Percentage format | Divide by 100 in SQL or use the Number format |
| Average tests = 2 (expected 2.94) | Integer division | `CAST(… AS DOUBLE)` |
| No date axis, only "text" | The date column was stored as text | Load data before `PARSE`, or use the calendar |
| "table does not exist: …calendario.datas" | The catalog has no published `DATE` column | Check the `data` column type with `DESCRIBE` |
| Bars without names on the axis | Card too short for the chart | Make the card taller or remove the subtitle |

---

← Previous: [Complete example: clinical lab](graficos-exemplo-laboratorio.md) · [Docs contents](README.md) · Next: [Native or external tool?](graficos-ferramentas-externas.md) →
