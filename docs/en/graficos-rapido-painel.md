# Quick chart and Board

> 📘 **Read on the website:** [Quick chart and Board](https://lima-ricardo.github.io/TinoDB-beta/docs/en/graficos-rapido-painel.html) · [🇧🇷 Português](../pt/graficos-rapido-painel.md)

*Turn any result into a chart with one click and pin the important ones to the Board tab, which re-runs the queries on its own.*

## Quick chart

1. In the **Queries** tab, write a `SELECT` and press **Ctrl+Enter**.
2. In the result, click **Chart** (next to **Table**).
3. Choose **Bars**, **Lines** or **Pie**, the **Axis** column and the **Values** (click to switch each series on or off).

```sql
-- Visits per month, using the automatic calendar and a measure
SELECT c.mes_ano AS mes, atendimentos
FROM lab.fatos.exames f
JOIN lab.calendario.datas c ON f.data = c.data
ORDER BY c.mes_ano
```

![Query result as a bar chart](../../site/src/assets/img/en/lab-grafico-rapido.jpg)

> [!TIP]
> TinoDB suggests the chart by itself: with a **date** column it proposes **lines**; with a text axis, **bars**. You can change it at any time.

### How data becomes a chart

| Rule | Example |
|---|---|
| The first text or date column is usually the **axis** | `mes`, `unidade`, `setor` |
| Numeric columns become **values** (up to 3 suggested) | `faturamento`, `atendimentos` |
| Repeated axis values are **summed** | Two `2026-03` rows become a single bar |
| In lines with a date axis, points are in **date order** | |
| The pie uses only the **first** series | |

To control the order of the bars, use `ORDER BY` in SQL: the chart follows the result order.

## Board

The **Board** is a wall with the charts you pinned. It is the quickest way to follow a few numbers.

1. With the chart on screen, click **Pin to board**.
2. Give it a name (e.g. *Visits per month*) and click **Save**.
3. Open the **Board** tab.

![Board with four pinned charts](../../site/src/assets/img/en/lab-painel.jpg)

| On the Board | How |
|---|---|
| Refresh | When the tab opens, or under **Refresh**: *Manual*, *30 minutes*, *1 hour* or *2 hours* |
| Open a chart's query | The **Open …** button with its name |
| Remove from the board | The **×** button next to it; the query stays in **Saved** |
| Full screen | **Presentation / TV mode** |

A pinned chart is a **saved query** with its chart. That is why it also shows under **Queries → Saved** and can become a dashboard card (**Use saved query** option).

---

← Previous: [Native visualization: overview](graficos-visao-geral.md) · [Docs contents](README.md) · Next: [Dashboards step by step](graficos-dashboards.md) →
