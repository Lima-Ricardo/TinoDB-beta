# Visual flow builder

> 📘 **Read on the website:** [Visual flow builder](https://lima-ricardo.github.io/TinoDB-beta/docs/en/analista-construtor-fluxo.html) · [🇧🇷 Português](../pt/analista-construtor-fluxo.md)

*The builder assembles queries step by step without writing SQL and shows the generated SQL; it also turns existing SQL into a flow. Each of the 15 steps explained.*

## Open it

- **Build** on the toolbar (or **Ctrl+K → Visual builder**).
- **View as flow** turns the editor's SQL into steps.

There are two modes: **Simple** (fields, totals, filters, sort and limit on one screen) and **Flow** (chained steps on a canvas).

![The builder in flow mode: catalog, canvas and step configuration](../../site/src/assets/img/en/flow.jpg)

## How to build a flow

1. In the catalog on the left, click a table's **+** (or tick columns) to create the first step.
2. Click the **+** between boxes and pick a step.
3. Configure it in the **Configure step** panel and click **Apply**.
4. **Test flow** runs each step: those that worked get a ✓; the **Result preview** shows the rows.
5. **View generated SQL** (at the bottom) shows the SQL. The preview changes nothing in the database.

## The steps

| Step | What it does | SQL equivalent |
|---|---|---|
| **Source** | A table, view or MVW; pick columns or bring all | `FROM table` |
| **Select columns** | Picks and renames columns | `SELECT a, b AS c` |
| **Filter rows** | Conditions (equals, differs, greater, contains, starts with, one of, empty…) | `WHERE` |
| **Calculated column** | New column from an expression | `SELECT qtd * valor AS total` |
| **Join** | Links another step by keys; `INNER`, `LEFT`, `RIGHT`, `FULL OUTER`; declared cardinality | `JOIN … ON` |
| **Group and summarize** | Groups by columns and computes sum, average, count, distinct, min, max | `GROUP BY` |
| **Sort and limit** | Ascending/descending order and the first N rows | `ORDER BY … LIMIT` |
| **Ranking** | Position per group (`ROW_NUMBER`, `RANK`) | `RANK() OVER (…)` |
| **Running totals and comparisons** | Cumulative total, previous row's value, difference | `SUM() OVER`, `LAG` |
| **Conditional column** | Bands and categories by condition | `CASE WHEN` |
| **Remove duplicates** | One row per key, with order and tie-break | `ROW_NUMBER … QUALIFY` |
| **Combine sources** | Stacks the results of two steps | `UNION` |
| **Rows to columns (pivot)** | A column's values become columns | pivot with `CASE` |
| **Reusable step (CTE)** | Named step used by others | `WITH step AS (…)` |
| **Advanced SQL query** | A piece written in SQL inside the flow | Free SQL |
| **Materialized view** | Saves the flow's result as an MVW | `CREATE MVW` |

![All step types available in flow mode](../../site/src/assets/img/en/flow-menu.jpg)

## Joins by dragging

When you add a table, the builder suggests links from the keys (the same ones Power BI uses). You can link fields by **dragging one key onto another** and choose the join type and cardinality (one-to-many, many-to-one, one-to-one).

## Current limits

- Very complex SQL may not convert back to visual: parts without an equivalent step become an **Advanced SQL query**.
- Remove duplicates works on the main table, before joins.
- Visual filters are `WHERE`; `HAVING` still requires SQL mode.

---

← Previous: [Views and materialized views](analista-views.md) · [Docs contents](README.md) · Next: [Power BI](analista-power-bi.md) →
