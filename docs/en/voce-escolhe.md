# Your choice: a database that doesn't impose

> 📘 **Read on the website:** [Your choice: a database that doesn't impose](https://lima-ricardo.github.io/TinoDB-beta/docs/en/voce-escolhe.html) · [🇧🇷 Português](../pt/voce-escolhe.md)

*TinoDB is not opinionated: it ships with sensible defaults, but you decide. That applies to visualizing data (native charts and dashboards, your own BI tool, or both), to writing, to modeling and to taking your data elsewhere.*

## The principle

Two principles guide TinoDB's design:

- **Nothing is hard-wired.** The database has defaults, but the decision of whoever writes the SQL always wins.
- **The database provides the tools; the business decides.** Business rules, governance and privacy compliance are the user's decisions; TinoDB provides the features to carry them out.

In practice: every feature has a default that works on its own, and none of them is mandatory.

## Visualization: native, your own tool, or both

TinoDB **has built-in visualization**, and it is **optional**. You decide whether charts and dashboards live inside the database itself or in a dataviz tool your company already uses. You can also mix them: both paths read the same data, with the same permissions.

| Path | What it is | Good for |
|---|---|---|
| **Quick chart** (native) | **Chart** button on any result: bars, lines or pie | Looking at a number right away, without leaving the editor |
| **Board** (native) | The charts you pinned, refreshed on open, manually or every 30 min, 1 h or 2 h | Following a few indicators day to day |
| **Dashboards** (native) | Pages, cards, indicators, context measures, filters, theme, background, TV mode and schedule | Complete dashboards with no other tool or license |
| **Power BI** | Native PostgreSQL connector, star schema built automatically, TMDL model with DAX measures | Companies that already publish reports in Power BI |
| **Excel** | Quick export or live connection through PostgreSQL | People who work in spreadsheets |
| **Other tools** | Any PostgreSQL-compatible tool uses the same connection details | Teams that already have another BI or dataviz tool |

![Native chart right on the query result](../../site/src/assets/img/en/chart.jpg)

### How to decide

| Situation | Suggestion |
|---|---|
| Small team, wants fast results with no license cost | **Native** visualization |
| The company already runs Power BI, with published reports and governance | **Power BI** through the connector (and the ready-made TMDL model) |
| Analyst who lives in Excel | **Excel** connected to the database |
| Operational dashboard next to the SQL, for the data team | **Native** |
| Executive reports in a corporate tool | **Your tool**, pointed at aggregated MVWs |
| Not sure yet | Start **native** and connect a tool when you need one; the data and the model are the same |

### What applies to both paths

- **The same permissions:** roles, row-level security (`RLS BY`) and masked `SENSITIVE` columns apply to native charts **and** to Power BI.
- **The same model:** the keys and relationships Power BI receives are the same ones the visual builder uses; measures (`CREATE MEASURE`) work in SQL and in dashboards, and become DAX in the TMDL export.
- **The same care for performance:** for many users, point either one at aggregated materialized views.

> [!NOTE]
> **What is beta and what is planned**
> Today native dashboards are **private to each user**, and schedules run while the page is open. The full visualization engine (**TinoViz**) is planned for after the beta: sharing dashboards by link, a viewer role (`VIZ`) and server-side scheduled refresh. The goal is not to compete with Power BI feature by feature, but to offer a complete option for those who don't want another tool.

![Native dashboard for a fictitious lab, built only with TinoDB](../../site/src/assets/img/pt/lab-visao-geral.jpg)

Details: the [Charts and dashboards](graficos-visao-geral.md) guide (with a [complete lab example](graficos-exemplo-laboratorio.md)) · [Power BI](analista-power-bi.md) · [Excel and other tools](analista-excel-ferramentas.md).

## Writing: whichever way is easiest

| Method | When |
|---|---|
| HTTP API | Applications, webhooks, collectors |
| PostgreSQL connector (`INSERT`) | Systems that already have a Postgres driver |
| `COPY` and the Import tab | CSV, Excel, JSON and Parquet files |
| `INSERT … VALUE {json}` | Scripts and tests |

All of them go through the same validation, idempotency and modeling rules.

## Modeling: you choose how much the database does

| Choice | Options |
|---|---|
| How you get to the star schema | `PARSE DIM` / `PARSE FACT` rules from raw JSON, **or** create facts and dimensions directly with `CREATE FACT` / `CREATE DIMENSION` and write to them |
| Organization | One catalog, one per system, or the medallion architecture (`bronze`, `silver`, `gold`): none is mandatory |
| Strictness | Only the fields you declare are checked (`NOT NULL`, `CHECK`, `REF`…); the rest of the JSON comes in free |
| Duplicates | `IDEMPOTENT BY`, `DEDUPE EXACT` at write time, `DEDUPE` at query time, or none |
| Freshness | The default 20 s batch, another interval (`lote.segundos`) or `REFRESH` whenever you want |

## Querying: defaults don't rule

| Default | How you decide |
|---|---|
| Automatic `GROUP BY` | Write the `GROUP BY` and it is respected |
| Byte-order text sorting | `ORDER BY … COLLATE "pt-BR"` when you want dictionary order |
| SQL Server's `TOP n` | Or `LIMIT n`, whichever you prefer |
| Regular or materialized view | `CREATE VIEW` always current, or `CREATE MVW` with the result stored |

## Your data, no lock-in

- Analytics is stored in **Parquet**, an open format.
- `COPY … TO` exports any table or query to CSV, Parquet or JSON.
- `SHOW CREATE CATALOG` generates the script that recreates the whole model.
- TinoDB runs **on your own computer or server** and sends data to no one.

If you ever want to take your data to another tool, nothing stands in the way.

---

← Previous: [Core concepts](conceitos.md) · [Docs contents](README.md) · Next: [Install and upgrade](instalacao.md) →
