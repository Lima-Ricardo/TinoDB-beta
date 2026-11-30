# Import and export files (COPY)

> 📘 **Read on the website:** [Import and export files (COPY)](https://lima-ricardo.github.io/TinoDB-beta/docs/en/eng-copy.html) · [🇧🇷 Português](../pt/eng-copy.md)

*COPY imports CSV, TSV, Excel, JSON and Parquet through the normal write path (with rules and quarantine) and exports tables or queries; encodings, Brazilian formats, re-import without duplicates, all-or-nothing and UNDO IMPORT.*

## Import

```sql
COPY vendas.cadastro.clientes FROM 'C:\data\clientes.csv' WITH (HEADER, DELIMITER ';')
COPY vendas.fatos.itens FROM 'C:\data\itens.parquet'
COPY vendas.fatos.vendas FROM 'C:\data\Sales 2026.xlsx' WITH (SHEET 'March', SKIP_ROWS 3)
COPY ingestao.api.eventos FROM 'C:\data\eventos.json'                -- JSON list or one JSON per line
COPY vendas.cadastro.clientes FROM 'C:\data\sa1.csv' WITH (DELIMITER ';', ENCODING 'latin1')
COPY vendas.cadastro.clientes (cod, nome, IGNORE, cidade) FROM 'C:\data\no_header.txt' WITH (HEADER FALSE, ENCODING 'CP850')
COPY vendas.fatos.itens FROM 'C:\data\itens.csv' WITH (ON_ERROR stop)              -- all or nothing
COPY vendas.fatos.itens FROM 'C:\data\itens.csv' WITH (SKIP_EXISTING)              -- only what isn't in the table yet
COPY vendas.fatos.itens FROM 'C:\data\itens.csv' WITH (SKIP_EXISTING ON (pedido, item))
COPY vendas.cadastro.produtos FROM 'C:\data\produtos.csv' WITH (DELIMITER ';', DECIMAL ',', DATEFORMAT 'DD/MM/YYYY')
SHOW ENCODINGS
```

The path is **on the server** (where TinoDB runs). To send a file from your computer, use the **Import** tab ([Import a spreadsheet](usuario-importar.md)).

## Options

| Option | Does |
|---|---|
| `FORMAT csv \| tsv \| parquet \| json \| excel` | Forces the format (otherwise the extension decides: `.csv`/`.txt`, `.tsv`, `.parquet`, `.json`/`.ndjson`/`.jsonl`, `.xlsx`/`.xlsm`/`.xls`/`.xlsb`, `.ods`) |
| `HEADER [TRUE \| FALSE]` | First row is a header (default: yes) |
| `DELIMITER ';'` | CSV separator |
| `ENCODING '…'` | Input/output encoding (without it, detected and reported) |
| `DECIMAL ','` | Reads `1.234,56` and `R$ 10,5` |
| `DATEFORMAT 'DD/MM/YYYY'` | Reads dates in that format (`DD`, `MM`, `YYYY`, `YY`, `HH24`, `MI`, `SS`, any separator) |
| `SHEET 'name'` | Excel sheet (default: the first) |
| `SKIP_ROWS n` | Skips titles and rows above the Excel header |
| `ON_ERROR ignore` (default) | Valid rows go in; the rest go to quarantine with the line and the reason |
| `ON_ERROR stop` | All or nothing: checks the whole file and, if anything fails, nothing is written (up to 100,000 records and 64 MiB) |
| `SKIP_EXISTING [ON (columns)]` | Writes only rows not already in the table nor repeated in the file |
| Column list and `IGNORE` | `COPY t (a, b, IGNORE, c)`: file column order, renames headers, skips columns |

## Important details

- **No header:** list the columns in order; without the list, TinoDB refuses and shows the right command (it never guesses).
- **Types:** each value becomes the declared type (`sim`/`true` → `TRUE`, dates, decimals). A `STRING` column stays text (leading zeros kept). Undeclared columns: numbers and booleans become number and boolean.
- **Encodings:** all web-standard ones (UTF-8, UTF-16, Windows-1250 to 1258, ISO-8859-1 to 16, KOI8, Shift_JIS, GBK, Big5…) and DOS code pages (`CP850`, `CP437`); `latin1` = `windows-1252`.
- **Excel:** numbers and dates keep the sheet's type; an error cell (`#DIV/0!`) goes to quarantine with the cell (`C7`); a column with no name or a repeated name is refused with its position. The sheet is read fully into memory: for hundreds of MB, prefer CSV.
- **Impossible dates** (Feb 31) go to quarantine.
- **Normal write path:** types, rules, idempotency, `PARSE` and `EMIT`, in batches, without loading the whole file into memory (except Excel).

## Import log and `UNDO IMPORT`

Every `COPY … FROM` is logged in **`sys.log.importacoes`**: who, when, file, table, size, encoding, read, written, skipped, rejected, duration and the file's **SHA-256**. Importing the same file into the same table again shows a warning.

```sql
SELECT * FROM sys.log.importacoes ORDER BY quando DESC
UNDO IMPORT LAST                 -- undoes your last import
UNDO IMPORT '3f2a9c1e'           -- by id (the first 8 characters are enough)
```

`UNDO IMPORT` removes what the import wrote and restores what it changed, **including in rule-generated tables**. It refuses if another write touched those records afterwards. Valid for 7 days.

## Export

```sql
COPY vendas.fatos.itens TO 'C:\export\itens.parquet'
COPY (SELECT cliente_id, SUM(valor) FROM vendas.fatos.itens GROUP BY cliente_id) TO 'C:\export\summary.csv' WITH (DELIMITER ';')
COPY vendas.cadastro.clientes TO 'C:\export\clientes.csv' WITH (ENCODING 'windows-1252')   -- for legacy systems
```

Writes a single file (from a table or any `SELECT`, with measures, `DEDUPE`, `AS OF`…) and never overwrites an existing file. Characters missing from the target encoding come out as `?` and are counted.

**Permission:** import, whoever models the catalog; export (writing to the server's disk), DBA only.

---

← Previous: [Business events: EMIT, BALANCE and CANCEL](eng-eventos.md) · [Docs contents](README.md) · Next: [Change structure and rules (ALTER)](eng-alter.md) →
