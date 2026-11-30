@@@ usuario-primeiros-passos | First steps (if you have never used a database) | usuario
:resumo: Explained from scratch, without jargon: what TinoDB is, how to install it on Windows and how to sign in for the first time. Follow the steps in order, one at a time.

## First of all: what is this?

Think of TinoDB as a **very well-organized cabinet for information**. You store data in it (for example, your company's sales list) and then ask for answers: "how much did we sell per customer?", "which product sells the most?".

Some words you will see:

| Word | What it means, in plain English |
|---|---|
| **Database** | The cabinet where the information is stored |
| **Table** | A "spreadsheet" inside the cabinet, with rows and columns |
| **Catalog** | A drawer in the cabinet, holding tables about the same subject (e.g. `vendas`, "sales") |
| **Query** | A question you ask the data |
| **SQL** | The language used to write questions. You do **not** need SQL to get started |
| **Console** | The TinoDB screen, which opens in your browser (Chrome, Edge…) |

## Step 1: download

1. Open the [beta download page](release:).
2. Click the file ending in **`-windows-x64-instalador.exe`** ("instalador" means installer).
3. Wait for the download to finish (about 32 MB).

## Step 2: install

1. Double-click the downloaded file.
2. A blue window will say **"Windows protected your PC"**. This happens because the program is new and not digitally "signed" yet. Click **More info**, then **Run anyway**.
3. Windows asks whether you allow the program to make changes. Click **Yes**.
4. On the options screen, keep **Install as a service** ticked ("Instalar como serviço"). This makes TinoDB start by itself when the computer starts.
5. Click **Next** until **Finish**.

> [!NOTE]
> Not sure you are allowed to install software on your work computer? Ask your IT team first. TinoDB needs administrator permission to install.

## Step 3: open the TinoDB screen

1. Open your browser (Chrome, Edge or Firefox).
2. In the address bar, type **`localhost:8467`** and press **Enter**.

"localhost" means "this computer": the TinoDB screen is running on your own machine.

![The TinoDB sign-in screen](img:en/login.jpg)

## Step 4: sign in

- **If the sign-in screen appears** (as above): type the username and password that the person responsible for TinoDB at your company gave you, and click **Sign in**.
- **If the main screen opens directly**: the database has no users yet (test mode). That is fine for trying it out.

> [!TIP]
> If your account uses two-step verification (MFA), after the password TinoDB asks for the **6-digit code** from the authenticator app on your phone (Google or Microsoft Authenticator).

## Step 5: look around

You are in. Now:

1. Learn each part of the screen in [Getting to know the console](doc:usuario-interface).
2. Bring in your data with [Import a spreadsheet](doc:usuario-importar).
3. Ask questions without SQL in [Query without writing SQL](doc:usuario-consultar-sem-sql).

## If something goes wrong

| What happened | What to do |
|---|---|
| The browser says "this site can't be reached" | TinoDB is not running. Restart the computer or ask the person responsible to check the service |
| I forgot my password | Ask the administrator (DBA) to set a new one |
| "User locked" | After 5 wrong passwords the account is locked for 15 minutes. Wait, or ask the DBA to unlock it |
| Anything else | See [My account, language and help](doc:usuario-conta-ajuda) |

@@@ usuario-interface | Getting to know the console | usuario
:resumo: A tour of the TinoDB screen: the top menu, the toolbar, the catalog on the left, the editor, the result and the footer.

## The main screen

![The Queries screen: catalog on the left, editor in the middle and result at the bottom](img:en/editor.jpg)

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

![Quick search finding a table](img:pt/busca.jpg)

## Keyboard shortcuts

| Shortcut | Does |
|---|---|
| **Ctrl+Enter** or **F5** | Runs the query (or only the selected part) |
| **Ctrl+K** | Quick search |
| **Ctrl+S** | Saves the query |
| **Ctrl+Z** | Undo in the editor |
| Arrows + **Ctrl+C** | Move and copy in the result |

@@@ usuario-importar | Import a spreadsheet or file | usuario
:resumo: How to bring an Excel spreadsheet, a CSV, a JSON or a Parquet file into TinoDB from the screen, without commands, and how to undo a wrong import.

## What you can import

| Type | Extensions |
|---|---|
| Excel and LibreOffice | `.xlsx`, `.xlsm`, `.xls`, `.xlsb`, `.ods` |
| Delimited text | `.csv`, `.txt`, `.tsv` |
| JSON | `.json` (a list) or `.ndjson` / `.jsonl` (one per line) |
| Parquet | `.parquet` |

There is no size limit: the file goes to the server in chunks, with a progress bar.

## Step by step

1. **Drag the file** anywhere onto the TinoDB window (or open the **Import** tab and click the dashed area).

![The Import tab: drop the file on the dashed area](img:en/import.jpg)

2. **Check how it was read.** TinoDB detects by itself:
   - the **encoding** (accents). If you see `Ã§` instead of `ç`, change the encoding and the preview updates immediately;
   - the **separator** (comma, semicolon, tab);
   - whether the **first row is a header** (the column names);
   - in **Excel**: the sheets and where the table starts (it skips titles and blank rows).
3. **Brazilian-style numbers and dates.** If the sheet has `1.234,56` and `31/12/2026`, adjust *Numbers* and *Dates* if the preview got them wrong.
4. **Choose the destination:**
   - an **existing table** (it suggests the one named like the file); or
   - **create a new table** from the file. Choose **dimension** for master data (customers, products) and tell it which column identifies each row (the key), or **fact** for activity (sales, orders).
5. **Check the columns.** Each file column is already matched to a table column by name (ignoring case and accents: `Código` → `cod`). You can skip columns.
6. Click **Import**.

### Options when importing

| Option | What it is for |
|---|---|
| **Skip what already exists** | Imported the same file again? Only new rows go in (no duplicates) |
| **All or nothing** | If one row has a problem, nothing is written (for loads that must be complete) |

Without *all or nothing*, correct rows go in and problem rows go to **quarantine** with the reason.

## After importing

- **See rejected rows** opens the quarantine: rows that did not go in, and why.
- **Open the table** shows the imported data.
- If you import the **same file** again into the same table, the screen warns you and asks what to do.

## I imported the wrong thing. Now what?

Under **Recent imports**, click **Undo**. Everything that import wrote is removed, and what it changed goes back to how it was. You can undo for up to 7 days, as long as nobody changed the same records afterwards.

> [!NOTE]
> To import, you need permission to model the catalog (**ENGENHEIRO** or **DBA** role). If the button does not work, ask your administrator.

> [!TIP]
> If you prefer commands, `COPY` does the same. See [Import and export files](doc:eng-copy).

@@@ usuario-consultar-sem-sql | Query without writing SQL | usuario
:resumo: How to open a table's data, filter the result and build questions by clicking with the visual builder, without knowing SQL.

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

![The builder in flow mode, with the available steps](img:en/flow-menu.jpg)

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

![A tested flow: table, grouping and result](img:en/flow.jpg)

> [!TIP]
> Already have a written query? **View as flow** turns the SQL into steps so you can understand what it does. Each step is detailed in [Visual flow builder](doc:analista-construtor-fluxo).

## Save the question

Click **Save** (or **Ctrl+S**), give it a name and it appears in the catalog's **Saved** tab. Saved queries and history are **yours**: each user sees their own.

@@@ usuario-graficos-dashboards | Charts, board and dashboards | usuario
:resumo: How to turn a result into a chart, pin it to the Board, and build dashboards with pages, cards, indicators and automatic refresh.

## Quick chart

1. Run a query.
2. In the result, switch from **Table** to **Chart**.
3. Pick **Bars**, **Lines** or **Pie**. TinoDB suggests the axis (date → lines; text → bars) and the values; you can change them.

![The same result as a bar chart](img:en/chart.jpg)

Repeated values on the axis are summed. Hover to see the numbers.

## Quick board

On the chart, click **Pin to board**. The **Board** tab shows all pinned charts and re-runs their queries when opened. Under **Refresh**, choose *Manual*, *30 minutes*, *1 hour* or *2 hours*. Full guide: [Charts and dashboards](doc:graficos-visao-geral). Each chart respects the viewer's permissions.

## Dashboards

For something more complete, use the **Dashboards** tab. Each dashboard is **private to your account**.

![Creating a dashboard](img:pt/dashboard.jpg)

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

@@@ usuario-conta-ajuda | My account, language and help | usuario
:resumo: Change your password, turn on two-step verification, switch language and theme, sign out, and what to do when something does not work.

## Your profile menu

Click the person icon in the top-right corner.

![The profile menu: account, theme, language and sign out](img:en/menu.jpg)

| Option | What it does |
|---|---|
| **My account** | Change your password and turn on two-step verification (MFA) with a QR code |
| **Dark / light theme** | Changes the screen colors; your choice is remembered |
| **Language** | **Português** or **English**; the whole screen changes immediately |
| **Sign out** | Ends the session |

## Change your password

1. **My account**.
2. Type the new password: at least **8 characters**, mixing letters with numbers or symbols.
3. Confirm.

## Two-step verification (MFA)

An extra protection: besides the password, TinoDB asks for a 6-digit code that changes every 30 seconds.

1. Install **Google Authenticator** or **Microsoft Authenticator** on your phone.
2. In **My account**, turn MFA on. A **QR code** appears.
3. In the app, tap **+** and point the camera at the QR code.
4. Type the 6-digit code shown in the app to confirm.

From then on, sign-in asks for the code after the password. In Power BI and other tools, the password goes with the code at the end: `mypassword:123456`.

## Help inside the screen

The **?** button at the top opens the console's **guide**, explaining each part, with a template for reporting problems (without data or passwords).

## When something does not work

1. Write down what you did, what you expected and what appeared (a screenshot helps).
2. Ask the person responsible for TinoDB to run `tino diagnostico` (it creates a report **without** passwords or data).
3. Open an [issue](issues:) with that information.

> [!WARNING]
> The issues repository is public. Never paste passwords, customer data or confidential information.

## FAQ

| Question | Answer |
|---|---|
| The data I wrote doesn't show | Queries show the last batch (every 20 s). Wait a few seconds or run `REFRESH` |
| I can't see a catalog | You only see what you are allowed to. Ask the DBA for access |
| The Import button doesn't work | Importing requires permission to model the catalog |
| The result stopped at 5,000 rows | The screen shows up to 5,000. For more, use Power BI, Excel connected to the database, or ask the DBA for a `COPY` |
| I dropped a table by mistake | The DBA can bring it back for 7 days with `UNDROP` |
