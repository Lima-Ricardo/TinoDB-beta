# Charts, board and dashboards

> 📘 **Read on the website:** [Charts, board and dashboards](https://lima-ricardo.github.io/TinoDB-beta/docs/en/usuario-graficos-dashboards.html) · [🇧🇷 Português](../pt/usuario-graficos-dashboards.md)

*How to turn a result into a chart, pin it to the Board, and build dashboards with pages, cards, indicators and automatic refresh.*

## Quick chart

1. Run a query.
2. In the result, switch from **Table** to **Chart**.
3. Pick **Bars**, **Lines** or **Pie**. TinoDB suggests the axis (date → lines; text → bars) and the values; you can change them.

![The same result as a bar chart](../../site/src/assets/img/en/chart.jpg)

Repeated values on the axis are summed. Hover to see the numbers.

## Quick board

On the chart, click **Pin to board**. The **Board** tab shows all pinned charts and re-runs their queries when opened. Under **Refresh**, choose *Manual*, *30 minutes*, *1 hour* or *2 hours*. Full guide: [Charts and dashboards](graficos-visao-geral.md). Each chart respects the viewer's permissions.

## Dashboards

For something more complete, use the **Dashboards** tab. Each dashboard is **private to your account**.

![Creating a dashboard](../../site/src/assets/img/pt/dashboard.jpg)

### Create

1. **Dashboards → New dashboard**.
2. Fill in *dashboard catalog*, *section / department* and *name* (they only organize; they do not grant data access).
3. **Add a card**: choose a saved query or write a `SELECT`.
4. **Test and configure**: choose **table**, **chart** (bars, lines or pie) or **indicator** (a big number; the query must return 1 row and 1 column).
5. **Save dashboard**. It opens in view mode; **Edit** goes back to editing.

### What you can customize

| Feature | Detail |
|---|---|
| Pages | Up to 12 per dashboard; only the open page runs queries |
| Cards | Subtitle, highlight, half or full width, four palettes, labels, legend, number/currency/percent format with 0 to 6 decimals |
| Layout | Move and resize visuals, align to a grid, undo up to 20 changes; arrow keys move them |
| Background | PNG, JPEG or WebP image (e.g. exported from Figma), up to 8 MB per page |
| Theme | Background, card, text and accent colors, four fonts, corners, shadow, transparency and company logo |
| Navigation | Transparent clickable areas that go to another page |
| Reusable measures | Sum, average, min, max, count, distinct and ratio of sums, computed per context |
| Filters | Visual and page filters (equality) |
| Presentation | TV mode (16:9); exit with the button or **Esc** |
| Refresh | Manual, or a schedule (every 30 min or more, daily, weekly, monthly) while the screen is open |
| Export / Import | Saves the definition as JSON; *Save as* creates a copy |

> [!IMPORTANT]
> In this beta, schedules only run while the page is open in the browser, and dashboards are stored by the console (they are not included in the database `BACKUP`). Use **Export** to keep a copy.

---

← Previous: [Query without writing SQL](usuario-consultar-sem-sql.md) · [Docs contents](README.md) · Next: [My account, language and help](usuario-conta-ajuda.md) →
