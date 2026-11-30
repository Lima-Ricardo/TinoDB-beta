# Native visualization: overview

> 📘 **Read on the website:** [Native visualization: overview](https://lima-ricardo.github.io/TinoDB-beta/docs/en/graficos-visao-geral.html) · [🇧🇷 Português](../pt/graficos-visao-geral.md)

*TinoDB has charts and dashboards inside the database itself, with nothing to install. They are optional: you decide whether to use the native visualization, your BI tool, or both.*

![Native dashboard for a fictitious lab, built only with TinoDB (screens in Portuguese)](../../site/src/assets/img/pt/lab-visao-geral.jpg)

## What it is

The TinoDB console (at `http://localhost:8467`) ships with a **visualization engine**. Charts are drawn straight from the SQL result, in the browser, with no plugin, no license and no copy of the data elsewhere.

There are three levels, from quickest to most complete:

| Level | Where | What for | Guide |
|---|---|---|---|
| **Quick chart** | **Chart** button on any query result (**Queries** tab) | Look at a number right away | [Quick chart and Board](graficos-rapido-painel.md) |
| **Board** | **Board** tab: the charts you pinned | Follow a few indicators day to day | [Quick chart and Board](graficos-rapido-painel.md) |
| **Dashboards** | **Dashboards** tab | Full reports: pages, KPIs, tables, theme, TV mode and schedule | [Dashboards step by step](graficos-dashboards.md) |

## Your choice

Native visualization is **not mandatory**. TinoDB follows the principle "the database provides the tools; the business decides":

- Want everything in one place, without another tool? Use the **native dashboards**.
- Does your company already use Power BI, Excel or another dataviz tool? Connect through the **PostgreSQL connector** (port 8466) and keep using it.
- Want both? That works too: both paths read **the same data**, with **the same permissions** and **the same measures**.

The full comparison is in [Your choice: a database that doesn't impose](voce-escolhe.md) and [Native or external tool?](graficos-ferramentas-externas.md).

## What native charts do

| Feature | Detail |
|---|---|
| Types | **Bars**, **lines** and **pie**; **KPI** (one big number) and **table** in dashboards |
| Multiple series | Bars and lines accept several value columns (e.g. Campinas × other units) |
| Automatic suggestion | Date column on the axis → lines; text → bars; numbers become values |
| Formats | Number, currency (R$) or percentage, with 0 to 6 decimal places |
| Palettes | Ocean, Forest, Sunset and Executive, plus an accent color per card |
| Labels and legend | Data labels on bars/lines and a legend on/off switch |
| Hover tooltip | Shows the exact value of each point, bar or slice |
| Database measures | Use measures created with `CREATE MEASURE` as if they were columns |
| Permissions | Each card runs with the viewer's permissions (row-level security included) |

## Beta limits

| Limit | Value | What happens |
|---|---|---|
| Bars per chart | 50 | The first 50 categories show, with a notice |
| Points per line | 1,000 | The first 1,000 points show, with a notice |
| Pie slices | 7 | The 7 largest show; the rest become **Other** |
| Rows in a table | 50 visible | The total appears in the card footer |
| Pages per dashboard | 12 | |
| Cards per imported file | 30 | |
| Automatic refresh | at least 30 min | Works while the screen is open |

> [!IMPORTANT]
> In this beta, dashboards are **private to the account** that created them, and the schedule runs **while the page is open** in the browser. Sharing by link, a viewer role and server-side scheduling are planned (the **TinoViz** engine). Use **Export** to keep or send a dashboard definition. See [Beta limitations](limitacoes.md).

---

← Previous: [My account, language and help](usuario-conta-ajuda.md) · [Docs contents](README.md) · Next: [Quick chart and Board](graficos-rapido-painel.md) →
