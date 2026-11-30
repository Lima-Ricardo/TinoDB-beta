# Query without writing SQL

> 📘 **Read on the website:** [Query without writing SQL](https://lima-ricardo.github.io/TinoDB-beta/docs/en/usuario-consultar-sem-sql.html) · [🇧🇷 Português](../pt/usuario-consultar-sem-sql.md)

*How to open a table's data, filter the result and build questions by clicking with the visual builder, without knowing SQL.*

## See a table's data

1. In the catalog on the left, open the drawer (for example `vendas` → `fatos`).
2. **Double-click** the table (for example `itens`).
3. TinoDB writes the query for you and shows the result.
4. Use the result's **Filter rows** box to find something fast.

## Build a question by clicking: the builder

The **Build** button opens the visual builder. It has two modes: **Simple** (pick fields and totals) and **Flow** (draw steps).

### Simple mode

1. Click **Build**.
2. Choose the activity table (for example `vendas.fatos.itens`).
3. Click the fields you want to see. Fields from **linked master data** (the customer's city, the product description…) appear too, because TinoDB knows the links.
4. Click **Σ** on a value field to turn it into a total: sum, average, count, distinct, minimum or maximum.
5. Optionally add **filters** (equals, contains, starts with, one of, empty…), the **sort order** and a row **limit**.
6. Click **Run**. The generated SQL appears in a new tab, to run again or to learn from.

### Flow mode

In **Flow** mode you draw the question as a sequence of steps from top to bottom: start from a table, click the **+** between boxes and pick what to do.

![The builder in flow mode, with the available steps](../../site/src/assets/img/en/flow-menu.jpg)

| Step | What it does, in plain English |
|---|---|
| Select columns | Chooses which columns appear |
| Filter rows | Keeps only rows that meet a condition |
| Calculated column | Creates a new column from a formula (e.g. qty × price) |
| Join | Combines with another table (e.g. items + customers) |
| Group and summarize | Totals per group (e.g. quantity per customer) |
| Sort and limit | Sorts and keeps only the first rows |
| Ranking | Numbers the rows (1st, 2nd, 3rd…) |
| Running totals and comparisons | Cumulative totals and comparison with the previous row |
| Conditional column | "If this, then that" (e.g. value bands) |
| Remove duplicates | Drops repeated rows |
| Combine sources | Stacks the results of two steps |
| Rows to columns (pivot) | Turns the values of a column into columns |
| Reusable step (CTE) | A step that other steps can use |
| Advanced SQL query | A piece written in SQL |
| Materialized view | Stores the result in the database, refreshed automatically |

Configure each step in the panel on the right, click **Apply**, then **Test flow**. Steps that worked get a green ✓ and the **Result preview** shows the rows.

![A tested flow: table, grouping and result](../../site/src/assets/img/en/flow.jpg)

> [!TIP]
> Already have a written query? **View as flow** turns the SQL into steps so you can understand what it does. Each step is detailed in [Visual flow builder](analista-construtor-fluxo.md).

## Save the question

Click **Save** (or **Ctrl+S**), give it a name and it appears in the catalog's **Saved** tab. Saved queries and history are **yours**: each user sees their own.

---

← Previous: [Import a spreadsheet or file](usuario-importar.md) · [Docs contents](README.md) · Next: [Charts, board and dashboards](usuario-graficos-dashboards.md) →
