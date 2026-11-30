# Getting to know the console

> 📘 **Read on the website:** [Getting to know the console](https://lima-ricardo.github.io/TinoDB-beta/docs/en/usuario-interface.html) · [🇧🇷 Português](../pt/usuario-interface.md)

*A tour of the TinoDB screen: the top menu, the toolbar, the catalog on the left, the editor, the result and the footer.*

## The main screen

![The Queries screen: catalog on the left, editor in the middle and result at the bottom](../../site/src/assets/img/en/editor.jpg)

### The top menu

| Tab | What it is for |
|---|---|
| **Dashboards** | Build dashboards with several charts and indicators, with pages |
| **Queries** | Ask the data questions (the screen you will use most) |
| **Board** | The charts you "pinned" to see them always up to date |
| **Import** | Bring a spreadsheet or file into TinoDB |
| **Monitoring** | Database health (administrators only) |
| **Administration** | Users, backups and maintenance (administrators only) |

On the right are **?** (an in-app help guide) and your **profile** (account, light/dark theme, language and sign out).

### The toolbar

| Item | What it does |
|---|---|
| 🔌 **Connected** | Shows whether the screen is linked to the database. Click to connect to another server or disconnect |
| **Catalog** | Picks which "drawer" you are using. *All allowed* shows everything you can see |
| **+** | Creates a new catalog or section (if you have permission) |
| 🔍 **Ctrl+K** | Searches anything: tables, saved queries and actions |
| **File / Edit / View** | Editor menus: open, save, undo, format, show panels |
| **View as flow** | Shows your query as a diagram of steps |
| **Build** | Opens the visual builder (build the question by clicking) |
| **Save** | Keeps the query for later (**Ctrl+S**) |
| **Run** | Runs the query (**Ctrl+Enter** or **F5**) |

### The catalog (left)

The list of everything in the database, as a tree: catalog → section → table. Badges show each table's type:

| Badge | Means |
|---|---|
| **FACT** | Activity table (sales, orders, readings) |
| **DIM** | Master data table (customers, products) |
| **MVW** | Ready-made result of a query, refreshed automatically |

- Click the arrow to see a table's columns.
- **Double-click** a table to see its data.
- The **History** and **Saved** tabs list the queries you ran and the ones you saved.

### The editor (middle)

Where the question is written. You can have several **tabs** (like in a browser), each with its own text and result. Tabs are kept: closing and coming back loses nothing. Double-click a tab name to rename it; middle-click closes it.

### The result (bottom)

- **Table** shows the rows; **Chart** turns them into bars, lines or pie.
- Click a column **header** to sort. Drag its border to widen it.
- Click a **cell**: arrows move, **Ctrl+C** copies, **Enter** shows the full value.
- The result footer summarizes the selected column (sum, average, min, max).
- **Copy**, **CSV** and **Excel** take the result out (up to 5,000 rows).
- The result shows up to 5,000 rows and warns when it truncates.

### The screen footer

Shows whether you are connected, the address, the TinoDB version and **how old the data is** ("data from the last batch, 14 s ago · batch every 20 s"). New data appears in queries within 20 seconds.

## Quick search (Ctrl+K)

Press **Ctrl+K** anywhere and type. It finds tables, saved queries, open tabs and actions (run, new tab, builder, import, theme…), even without accents and with words in any order: `itens vend` finds `vendas.fatos.itens`.

![Quick search finding a table](../../site/src/assets/img/pt/busca.jpg)

## Keyboard shortcuts

| Shortcut | Does |
|---|---|
| **Ctrl+Enter** or **F5** | Runs the query (or only the selected part) |
| **Ctrl+K** | Quick search |
| **Ctrl+S** | Saves the query |
| **Ctrl+Z** | Undo in the editor |
| Arrows + **Ctrl+C** | Move and copy in the result |

---

← Previous: [First steps (if you have never used a database)](usuario-primeiros-passos.md) · [Docs contents](README.md) · Next: [Import a spreadsheet or file](usuario-importar.md) →
