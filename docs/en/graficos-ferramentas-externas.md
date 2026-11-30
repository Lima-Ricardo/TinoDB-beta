# Native or external tool?

> 📘 **Read on the website:** [Native or external tool?](https://lima-ricardo.github.io/TinoDB-beta/docs/en/graficos-ferramentas-externas.html) · [🇧🇷 Português](../pt/graficos-ferramentas-externas.md)

*When to use TinoDB dashboards, when to use Power BI, Excel or another tool, and how to use both together.*

## The decision is yours

TinoDB does not force any path. Native visualization exists for those who want everything in one place; the PostgreSQL connector exists for those who already have their tool.

| Criterion | Native | External tool (Power BI, Excel…) |
|---|---|---|
| Installation | Nothing: it's already in the console | Install and configure the tool |
| License | None | The tool's |
| Data | Read live from the database, no copy | Import or DirectQuery, depending on the tool |
| Permissions | TinoDB's, per user | TinoDB's on the connection + the tool's |
| Sharing | In this beta, export the file only (link planned) | The tool's features |
| Chart types | Bars, lines, pie, KPI, table | Many more |
| Modeling | The database's (star, measures, calendar) | The database's, plus whatever the tool adds |

## Using both

The most common scenario: the data team uses **native dashboards** day to day (operations, quality, TV) and management gets reports in **Power BI**. Both read:

- the **same tables** (facts, dimensions, MVWs);
- the **same measures** (`CREATE MEASURE` becomes DAX in the TMDL export);
- with the **same permissions** and the same row-level security.

## Next steps

- Connect Power BI: [Power BI](analista-power-bi.md)
- Excel, DBeaver and others: [Excel and other tools](analista-excel-ferramentas.md)
- The philosophy behind it: [Your choice: a database that doesn't impose](voce-escolhe.md)

---

← Previous: [Best practices and choosing a chart](graficos-boas-praticas.md) · [Docs contents](README.md) · Next: [SQL queries](analista-sql.md) →
