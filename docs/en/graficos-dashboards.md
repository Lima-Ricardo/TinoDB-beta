# Dashboards step by step

> 📘 **Read on the website:** [Dashboards step by step](https://lima-ricardo.github.io/TinoDB-beta/docs/en/graficos-dashboards.html) · [🇧🇷 Português](../pt/graficos-dashboards.md)

*Build a dashboard with pages, KPIs, charts and tables: create, test each card, save, edit, copy, export and import.*

## Create a dashboard

1. Open **Dashboards → New dashboard**.
2. Fill in:

| Field | What for |
|---|---|
| **Dashboard catalog** and **Section / department** | They only organize the list (e.g. `lab` / `gold`). They grant no data access |
| **Dashboard name** | Shown at the top and in the list |
| **Refresh** | *Manual*, *Every 30 minutes*, *Every hour*, *Every 2 hours* or *Daily by interval* |

3. Click **+ Add card** for each visual.
4. In each card, fill in the **Title**, choose the **Visualization** and write the SQL (or **Use saved query**).
5. Click **Test and configure**: the query runs and the chart options appear (type, axis, values).
6. Click **Save dashboard**.

![Editing the dashboard: general data, pages, theme and the first card](../../site/src/assets/img/pt/lab-editar.jpg)

## Card types

| Visualization | The query must return | Example |
|---|---|---|
| **KPI (one row, one column)** | Exactly 1 row and 1 column | `SELECT faturamento FROM lab.fatos.exames f` |
| **Chart** | One axis column and one or more value columns | `SELECT e.setor, qtd_exames FROM … ORDER BY qtd_exames DESC` |
| **Table** | Any result (50 visible rows) | `SELECT e.exame, qtd_exames, faturamento FROM … LIMIT 10` |

![Tested chart card: type, axis and values, with the appearance panel open](../../site/src/assets/img/pt/lab-cartao.jpg)

> [!NOTE]
> If the KPI shows "A KPI requires one row and one column", the query returned more than one row or column. Use an aggregation (`SUM`, `COUNT`, a measure) without grouping columns.

## View, edit and rearrange

| Action | Where |
|---|---|
| Open | The **Dashboards** list at the top (shows `catalog / section / name`) |
| Switch page | Page buttons above the dashboard |
| Refresh now | **Refresh dashboard** |
| Edit | **Edit**; **Cancel editing** discards unsaved changes |
| Reorder cards | **Move up** on the card, or drag in the layout editor |
| Copy | **Save as** creates a copy with "(copy)" in the name |
| Delete | **Delete** (source queries and tables are kept) |

## Export and import

- **Export** downloads `tinodb-dashboard.json` with the whole definition (pages, cards, SQL, theme, layout and schedule). No data goes with it.
- **Import** opens that file as a **draft**: nothing runs until you review it and click **Save dashboard**.
- The file accepts up to 24 MB, 12 pages and 30 cards.

> [!TIP]
> The lab example has a ready-to-import file: see [Complete example: clinical lab](graficos-exemplo-laboratorio.md).

## Security

- Each dashboard is **private** to the account that created it.
- On save, TinoDB checks that you can read everything the cards query.
- On display, each query runs with **your** permissions: roles, `RLS BY` (row-level security) and masked `SENSITIVE` columns also apply to charts. See [Users, roles and security](dba-usuarios-seguranca.md).
- Cards accept only `SELECT`.

---

← Previous: [Quick chart and Board](graficos-rapido-painel.md) · [Docs contents](README.md) · Next: [Cards, measures and filters](graficos-cartoes.md) →
