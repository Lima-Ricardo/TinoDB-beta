@@@ graficos-visao-geral | Native visualization: overview | graficos
:resumo: TinoDB has charts and dashboards inside the database itself, with nothing to install. They are optional: you decide whether to use the native visualization, your BI tool, or both.

![Native dashboard for a fictitious lab, built only with TinoDB (screens in Portuguese)](img:en/lab-visao-geral.jpg)

## What it is

The TinoDB console (at `http://localhost:8467`) ships with a **visualization engine**. Charts are drawn straight from the SQL result, in the browser, with no plugin, no license and no copy of the data elsewhere.

There are three levels, from quickest to most complete:

| Level | Where | What for | Guide |
|---|---|---|---|
| **Quick chart** | **Chart** button on any query result (**Queries** tab) | Look at a number right away | [Quick chart and Board](doc:graficos-rapido-painel) |
| **Board** | **Board** tab: the charts you pinned | Follow a few indicators day to day | [Quick chart and Board](doc:graficos-rapido-painel) |
| **Dashboards** | **Dashboards** tab | Full reports: pages, KPIs, tables, theme, TV mode and schedule | [Dashboards step by step](doc:graficos-dashboards) |

## Your choice

Native visualization is **not mandatory**. TinoDB follows the principle "the database provides the tools; the business decides":

- Want everything in one place, without another tool? Use the **native dashboards**.
- Does your company already use Power BI, Excel or another dataviz tool? Connect through the **PostgreSQL connector** (port 8466) and keep using it.
- Want both? That works too: both paths read **the same data**, with **the same permissions** and **the same measures**.

The full comparison is in [Your choice: a database that doesn't impose](doc:voce-escolhe) and [Native or external tool?](doc:graficos-ferramentas-externas).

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
> In this beta, dashboards are **private to the account** that created them, and the schedule runs **while the page is open** in the browser. Sharing by link, a viewer role and server-side scheduling are planned (the **TinoViz** engine). Use **Export** to keep or send a dashboard definition. See [Beta limitations](doc:limitacoes).

@@@ graficos-rapido-painel | Quick chart and Board | graficos
:resumo: Turn any result into a chart with one click and pin the important ones to the Board tab, which re-runs the queries on its own.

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

![Query result as a bar chart](img:en/lab-grafico-rapido.jpg)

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

![Board with four pinned charts](img:en/lab-painel.jpg)

| On the Board | How |
|---|---|
| Refresh | When the tab opens, or under **Refresh**: *Manual*, *30 minutes*, *1 hour* or *2 hours* |
| Open a chart's query | The **Open …** button with its name |
| Remove from the board | The **×** button next to it; the query stays in **Saved** |
| Full screen | **Presentation / TV mode** |

A pinned chart is a **saved query** with its chart. That is why it also shows under **Queries → Saved** and can become a dashboard card (**Use saved query** option).

@@@ graficos-dashboards | Dashboards step by step | graficos
:resumo: Build a dashboard with pages, KPIs, charts and tables: create, test each card, save, edit, copy, export and import.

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

![Editing the dashboard: general data, pages, theme and the first card](img:en/lab-editar.jpg)

## Card types

| Visualization | The query must return | Example |
|---|---|---|
| **KPI (one row, one column)** | Exactly 1 row and 1 column | `SELECT faturamento FROM lab.fatos.exames f` |
| **Chart** | One axis column and one or more value columns | `SELECT e.setor, qtd_exames FROM … ORDER BY qtd_exames DESC` |
| **Table** | Any result (50 visible rows) | `SELECT e.exame, qtd_exames, faturamento FROM … LIMIT 10` |

![Tested chart card: type, axis and values, with the appearance panel open](img:en/lab-cartao.jpg)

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
> The lab example has a ready-to-import file: see [Complete example: clinical lab](doc:graficos-exemplo-laboratorio).

## Security

- Each dashboard is **private** to the account that created it.
- On save, TinoDB checks that you can read everything the cards query.
- On display, each query runs with **your** permissions: roles, `RLS BY` (row-level security) and masked `SENSITIVE` columns also apply to charts. See [Users, roles and security](doc:dba-usuarios-seguranca).
- Cards accept only `SELECT`.

@@@ graficos-cartoes | Cards, measures and filters | graficos
:resumo: Two ways to calculate a card: ready-made SQL (with the database measures) or context measures built in the dashboard itself; plus visual and page filters.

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

More on measures: [Measures and automatic calendar](doc:analista-medidas-calendario).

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

> [!NOTE] Ready-made SQL or context?
> Measures created in the database (`CREATE MEASURE`) work everywhere: SQL, dashboards, Power BI (they become DAX). Context measures live only in that dashboard. For official business rules, prefer the database ones.

## Filters

| Filter | Where | How it works |
|---|---|---|
| **Visual** | On a context-mode card: *Visual filter: column* and *value* | Fixed equality (e.g. `regiao` = `Capital`) |
| **Page** | At the top of the page, when viewing: **Page filter**, **Equals**, **Apply filter** | Applies to every context-mode card on the page; **Clear** removes it |
| **In SQL** | `WHERE` in the card query | The most flexible (ranges, `IN`, dates) |

@@@ graficos-aparencia | Appearance, pages, layout and TV mode | graficos
:resumo: Customize each card and the whole dashboard: format, palette, pages, free layout, theme, logo, Figma background, navigation, schedule and presentation mode.

## Card appearance

Open **Appearance and format** on the card:

| Option | What it does |
|---|---|
| Card page | Which page it appears on |
| Subtitle | Small line below the title (e.g. "July: analyzer down") |
| Palette | Ocean, Forest, Sunset or Executive |
| Accent color | Color of the card's top border |
| Format | Number, Currency (R$) or Percentage |
| Decimal places | 0 to 6 |
| No background / Background opacity | Makes the card transparent (useful with a background image) |
| Width | Half page or full page (in the grid layout) |
| Data labels | Writes the value on each bar or point |
| Show legend | Turns the legend on or off |

## Pages

Under **Pages and cover**: **+ Page** (up to 12), rename, and **Remove page** (its cards move to the first remaining page). Only the open page runs its queries, which keeps large dashboards light.

## Free layout

Under **Branding, layout, time zone and schedule**:

- **Arrange free layout** replaces the grid with a 16:9 board where you **drag** and **resize** each card (the bottom-right corner resizes).
- **Undo layout** reverts the previous change; **Use responsive grid** goes back to the automatic grid.
- On a phone, the free layout becomes a single column so it stays readable.

![Free layout editor with the first page's cards](img:en/lab-layout.jpg)

## Theme and branding

| Option | Detail |
|---|---|
| Colors | Background, panel (cards), text and main color |
| Font | Arial, Segoe UI, Georgia or Verdana |
| Corners and shadow | Radius from 0 to 40 px; shadow on/off |
| Company logo | PNG, JPEG or WebP up to 8 MB, at the top |
| Time zone | Used for the last-updated time and the schedule (default `America/Sao_Paulo`) |
| Last-updated position | Where "Updated at…" appears |

## Background and navigation (cover)

- Each page accepts a **background image** (PNG, JPEG or WebP, up to 8 MB), for example exported from **Figma**. Cards sit on top and stay editable.
- **Page navigation**: **+ Clickable area** draws an invisible rectangle over a button drawn in the background; clicking it takes the dashboard to another page. Good for covers and menus.

## Refresh schedule

| Type | How |
|---|---|
| Manual | Only with the **Refresh dashboard** button |
| By interval | Every N minutes (minimum 30) |
| Daily | At a set time |
| Weekly | At a set time, on the ticked days |
| Monthly | On a day of the month (days the month doesn't have are skipped) |

The schedule runs **while the screen is open** and uses the latest analytics publication (batch every 20 s). Coming back to the screen does not recover missed runs.

## Presentation / TV mode

The **Presentation / TV mode** button opens the dashboard full screen, without menus, with the page buttons at the top. Ideal for a TV in operations. **Exit presentation** (or **Esc**) goes back.

> [!TIP]
> For a TV, design the free layout for 16:9 and prefer a few large cards per page. On short screens (below ~900 px high), keep at most two rows of charts per page so the axes are not cramped.

@@@ graficos-exemplo-laboratorio | Complete example: clinical lab | graficos
:resumo: From JSON to a three-page dashboard: a fictitious lab with 29 thousand visits and 87 thousand tests, modeled as a star, with measures, an MVW and native visualization.

## The scenario

**Vitalis Diagnósticos** (fictitious) has 6 units in São Paulo state, 6 health plans and 18 tests. The front-desk system sends one JSON per patient visit, with the tests inside:

```json
{"atendimento_id": "AT-000001", "data": "2026-01-02", "canal": "Domiciliar",
 "unidade": {"id": "U01", "nome": "Vitalis Paulista", "cidade": "São Paulo", "regiao": "Capital"},
 "convenio": {"id": "CV2", "nome": "Saúde Mais", "tipo": "Plano"},
 "paciente": {"faixa_etaria": "18-29", "sexo": "M"},
 "exames": [{"codigo": "HBA", "nome": "Hemoglobina glicada", "setor": "Bioquímica",
             "meta_horas": 12, "valor": 29.76, "tat_horas": 18.7,
             "no_prazo": 0, "critico": 0, "recoleta": 0}]}
```

Field names are in Portuguese: `atendimento` = visit, `exame` = test, `unidade` = unit, `convenio` = health plan, `tat_horas` = turnaround time in hours, `no_prazo` = on time, `critico` = critical result, `recoleta` = sample recollected.

> [!NOTE]
> The screenshots on this page come from an English copy of the dashboard, with translated titles and labels. The files in the repository use Portuguese labels (for example *Faturamento* for revenue and *Bioquímica* for biochemistry); the numbers are the same.

The data tells three stories for the dashboard to show:

- **Seasonality**: dengue serology spikes from March to May; respiratory tests rise in winter (June–July).
- **Incident**: in July, the chemistry analyzer in **Campinas** broke down; turnaround and recollections got worse only there.
- **Mix**: health plans are most visits; chemistry is almost half of all tests.

## 1. Generate and load the data

The files are in the repository, under [`exemplos/laboratorio`](https://github.com/Lima-Ricardo/TinoDB-beta/tree/main/exemplos/laboratorio):

| File | What it is |
|---|---|
| `gerar_dados.py` | Generates the visits (plain Python, no extra libraries) |
| `carga.tsql` | Creates everything in TinoDB: landing area, star, measures and MVW |
| `tinodb-dashboard-laboratorio.json` | The ready dashboard, to **Import** |

```powershell
python gerar_dados.py C:/dados/lab_atendimentos_2026.ndjson
tino carga.tsql
```

Or paste the contents of `carga.tsql` into the **Queries** tab editor and press **Ctrl+Enter**. The load takes a few seconds.

## 2. What the script creates

```sql
-- Landing area: JSON as it comes, without duplicate visits
CREATE FACT ingestao.lab.atendimentos (_id GUID AUTO, atendimento_id STRING NOT NULL)
  IDEMPOTENT BY (atendimento_id)
INSERT BULK INTO ingestao.lab.atendimentos FROM 'C:/dados/lab_atendimentos_2026.ndjson'

-- Star: three dimensions and a fact with one test per row
PARSE DIM lab.cadastro.unidades FROM ingestao.lab.atendimentos
  KEY unidade.id AS unidade_id
  VALUE unidade.nome AS unidade, unidade.cidade AS cidade, unidade.regiao AS regiao

PARSE FACT lab.fatos.exames FROM ingestao.lab.atendimentos
  GRAIN exames[]
  KEYS atendimento_id, data, canal, unidade.id AS unidade_id, convenio.id AS convenio_id,
       paciente.faixa_etaria AS faixa_etaria, paciente.sexo AS sexo, exames[].codigo AS exame_id
  MEASURES exames[].valor AS valor, exames[].tat_horas AS tat_horas, exames[].no_prazo AS no_prazo,
           exames[].critico AS critico, exames[].recoleta AS recoleta
```

> [!WARNING] Load the data before the PARSE rules
> `PARSE` infers column types (date, integer, decimal) from the records **already** in the source. If the rule is created on an empty source, the new columns become text and the automatic calendar does not appear. Load at least a sample first, or run `EXPLORE` to check.

Result: `lab.cadastro.unidades` (6), `lab.cadastro.convenios` (6), `lab.cadastro.exames` (18), `lab.fatos.exames` (86,665 rows) and the `lab.calendario.datas` calendar, generated automatically because the fact has a `DATE` column.

## 3. Measures: business rules in the database

```sql
CREATE MEASURE lab.fatos.faturamento            = SUM(valor)
CREATE MEASURE lab.fatos.qtd_exames             = COUNT(*)
CREATE MEASURE lab.fatos.atendimentos           = COUNT(DISTINCT atendimento_id)
CREATE MEASURE lab.fatos.ticket_medio           = faturamento / atendimentos
CREATE MEASURE lab.fatos.exames_por_atendimento = CAST(qtd_exames AS DOUBLE) / atendimentos
CREATE MEASURE lab.fatos.tat_medio              = AVG(tat_horas)
CREATE MEASURE lab.fatos.pct_no_prazo           = PERCENT(SUM(no_prazo), COUNT(*))
CREATE MEASURE lab.fatos.pct_critico            = PERCENT(SUM(critico), COUNT(*))
CREATE MEASURE lab.fatos.pct_recoleta           = PERCENT(SUM(recoleta), COUNT(*))
```

> [!TIP]
> Dividing two counts is integer division in SQL (`87000 / 29000 = 2`). That is why `exames_por_atendimento` uses `CAST(… AS DOUBLE)`: the right answer is 2.94.

And an MVW with monthly performance per unit, ready for fast reads:

```sql
CREATE MVW lab.gold.desempenho_mensal AS
  SELECT c.mes_ano, u.unidade, faturamento, qtd_exames, atendimentos, tat_medio, pct_no_prazo, pct_recoleta
  FROM lab.fatos.exames f
  JOIN lab.calendario.datas c ON f.data = c.data
  JOIN lab.cadastro.unidades u ON f.unidade_id = u.unidade_id
```

## 4. The dashboard

In **Dashboards → Import**, choose `tinodb-dashboard-laboratorio.json`, review it and click **Save dashboard**. It has 22 cards on 3 pages, all in SQL using the database measures.

### Overview page

![Overview: revenue, visits, average ticket, on-time rate and mix](img:en/lab-visao-geral.jpg)

| Card | Type | SQL (summary) |
|---|---|---|
| Revenue | KPI, currency | `SELECT faturamento FROM lab.fatos.exames f` |
| Visits | KPI | `SELECT atendimentos …` |
| Average ticket | KPI, currency, 2 places | `SELECT ticket_medio …` |
| Reports on time | KPI, percentage | `SELECT pct_no_prazo / 100 AS valor …` |
| Revenue by month | Lines | calendar `mes_ano` × `faturamento` |
| Revenue by unit | Bars with labels | `unidade` × `faturamento`, sorted |
| Tests by department | Pie | `setor` × `qtd_exames` |
| Visits by payer type | Pie | `tipo_convenio` × `atendimentos` |
| Top 10 tests | Table | `exame`, `exames`, `faturamento`, `LIMIT 10` |

### Quality and turnaround page

![Quality and turnaround: the July incident in Campinas shows in the line and the table](img:en/lab-qualidade.jpg)

Here is the incident: the orange line (Campinas) drops from ~94% to 69% of on-time reports in July, while the other units stay stable. The table reads the `lab.gold.desempenho_mensal` MVW filtered to July and confirms it: Campinas at 6.5% recollection, against less than 2.5% elsewhere.

### Epidemiology page

![Epidemiology: dengue, age group, sex, respiratory tests and home collection](img:en/lab-epidemiologia.jpg)

Dengue serology grows sixfold between March and May; respiratory tests double in June and July.

## 5. In operations

- **Presentation / TV mode** on a screen in the quality room, with the schedule *by interval, every 30 minutes*.
- New visits arrive through the [HTTP API](doc:dev-api-http): the `PARSE` rules update the star in the same batch and the dashboard shows them on the next refresh. No ETL.
- The same model serves Power BI, if management prefers it: measures become DAX in the [TMDL](doc:analista-power-bi).

@@@ graficos-boas-praticas | Best practices and choosing a chart | graficos
:resumo: Which chart answers which question, how to keep dashboards fast and secure, and common mistakes.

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
- **Use MVWs** for heavy queries or dashboards many people watch: the result is precomputed and refreshed every batch. See [Views and materialized views](doc:analista-views).
- **Split into pages.** Only the open page runs its queries.
- **Refreshing every 30 min or more** is enough for almost any follow-up; for "right now", use **Refresh dashboard**.

## Consistency

- Create business rules as **measures** in the database (`CREATE MEASURE`) and use them in cards. The dashboard's "revenue", the SQL one and the Power BI one are always the same formula.
- Use the **automatic calendar** for time axes: `mes_ano`, `nome_mes`, `trimestre` and `ano` are ready. See [Measures and automatic calendar](doc:analista-medidas-calendario).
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

@@@ graficos-ferramentas-externas | Native or external tool? | graficos
:resumo: When to use TinoDB dashboards, when to use Power BI, Excel or another tool, and how to use both together.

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

- Connect Power BI: [Power BI](doc:analista-power-bi)
- Excel, DBeaver and others: [Excel and other tools](doc:analista-excel-ferramentas)
- The philosophy behind it: [Your choice: a database that doesn't impose](doc:voce-escolhe)
