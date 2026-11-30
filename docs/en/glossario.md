# Glossary

> 📘 **Read on the website:** [Glossary](https://lima-ricardo.github.io/TinoDB-beta/docs/en/glossario.html) · [🇧🇷 Português](../pt/glossario.md)

*Terms used in TinoDB and in these docs, alphabetically.*

| Term | Meaning |
|---|---|
| **Analytics layer** | The columnar (Parquet) copy of the data that queries read; refreshed every batch |
| **AS OF** | Querying a table as it was at a past moment (up to 7 days) |
| **Batch** | Periodic (20 s) publication of writes into the analytics layer |
| **Bridge** | Many-to-many relationship table |
| **Catalog** | First level of a name (`vendas`); a database in Power BI |
| **Connector** | Port 8466, which speaks the PostgreSQL protocol |
| **Data format** | Version of the data folder's layout (2.0 uses format 2) |
| **DEDUPE** | Discarding duplicates, at query time (`DEDUPE BY`) or write time (`DEDUPE EXACT`) |
| **Dimension** | Master-data table (customer, product); resending with different data updates it |
| **EMIT** | Rule that generates records in another table within the same write |
| **EXPLORE** | Profiling of a table's fields, with modeling suggestions |
| **Fact** | Events and transactions table; immutable by default |
| **Grain** | What one fact row represents (e.g. one order item) |
| **Idempotency** | Resending the same record doesn't duplicate it |
| **Kimball** | Dimensional modeling methodology (facts and dimensions) |
| **Landing area** | A fact table that receives raw JSON as the application sends it |
| **LSM** | The write engine (fjall): journal, memtable and compaction; the source of truth |
| **Master key** | Key that encrypts backups, protected by the operating system |
| **Measure** | Calculation stored in the database and used as a column (`receita`) |
| **MFA** | Two-step verification with an authenticator app code |
| **MVW** | Materialized view: a stored query result recomputed every batch |
| **Parquet** | Open columnar format used by the analytics layer |
| **PARSE DIM / PARSE FACT** | Permanent rules that extract dimensions and facts from JSON |
| **Quarantine** | `sys.log.quarentena`: rejected records, with the reason |
| **Recovery key** | Code that lets you restore an encrypted backup on another machine |
| **Recycle bin** | Where dropped objects stay for 7 days |
| **RLS** | Row-level security: each user sees only the allowed rows |
| **Section** | Second level of a name (`fatos`); a schema in Power BI |
| **SENSITIVE** | Personal-data column, masked for anyone without `UNMASK` |
| **SQLSTATE** | Standard PostgreSQL error code |
| **Star schema** | A fact at the center linked to dimensions at the points |
| **TMDL** | Power BI semantic model format (`.pbip` project) |
| **Token** | HTTP API key, with scope, reach and expiry |
| **UNDROP / UNDELETE** | Undo a `DROP` / a `DELETE` (7 days) |
| **ZSTD / LZ4** | Write-engine compression algorithms |

---

← Previous: [Beta limitations](limitacoes.md) · [Docs contents](README.md)
