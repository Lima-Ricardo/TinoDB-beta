# Import a spreadsheet or file

> 📘 **Read on the website:** [Import a spreadsheet or file](https://lima-ricardo.github.io/TinoDB-beta/docs/en/usuario-importar.html) · [🇧🇷 Português](../pt/usuario-importar.md)

*How to bring an Excel spreadsheet, a CSV, a JSON or a Parquet file into TinoDB from the screen, without commands, and how to undo a wrong import.*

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

![The Import tab: drop the file on the dashed area](../../site/src/assets/img/en/import.jpg)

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
> If you prefer commands, `COPY` does the same. See [Import and export files](eng-copy.md).

---

← Previous: [Getting to know the console](usuario-interface.md) · [Docs contents](README.md) · Next: [Query without writing SQL](usuario-consultar-sem-sql.md) →
