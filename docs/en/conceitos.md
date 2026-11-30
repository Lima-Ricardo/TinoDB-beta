# Core concepts

> 📘 **Read on the website:** [Core concepts](https://lima-ricardo.github.io/TinoDB-beta/docs/en/conceitos.html) · [🇧🇷 Português](../pt/conceitos.md)

*The eight concepts that explain how TinoDB thinks: catalog, section and table; fact, dimension and bridge; write engine and analytics; permanent rules; idempotency; quarantine; batch; data format.*

## Catalog, section and table

Every object has a **three-level** name: `catalog.section.table`.

| Level | What it is | Example | In Power BI |
|---|---|---|---|
| Catalog | A "database" per subject or project | `vendas` | Database |
| Section | A grouping inside the catalog | `cadastro`, `fatos`, `gold` | Schema |
| Table | The data | `vendas.fatos.itens` | Table |

The creation order is mandatory: **catalog → section → table**. It works for a single catalog, for the medallion architecture (`bronze`, `silver`, `gold`) or for one catalog per system. See [Catalogs and sections](eng-organizacao.md).

## Fact, dimension and bridge (Kimball)

| Type | Stores | Behavior |
|---|---|---|
| `FACT` | Events and transactions: orders, items, readings, payments | **Immutable by default**: corrections become reversals or adjustments. `MUTABLE` allows updates |
| `DIMENSION` | Master data: customer, product, branch | Resending with different data **updates** the record |
| `BRIDGE` | Many-to-many relationships | Links two dimensions or a fact and a dimension |

A "star" query joins the fact (the center) with the dimensions (the points). Power BI builds that star by itself from the keys.

## Write engine and analytics

TinoDB has two layers, like a sandwich:

| Layer | Technology | Purpose |
|---|---|---|
| **Writes** (bottom bread) | LSM engine (fjall): journal + memtable + compaction, LZ4/ZSTD compression | Fast, safe writes; the **source of truth** |
| **Analytics** (the filling) | Columnar Parquet files | What queries read; derived from the write engine |
| **Queries** (top bread) | DataFusion SQL engine | Reads Parquet; star JOINs |

Writes have priority: no heavy query delays a write (queries run on their own threads).

## The batch (every 20 seconds)

What you write appears in queries at the **next batch**, which runs every 20 seconds and publishes only what changed. To see it immediately, run `REFRESH`. The footer of every result says how old the data is and warns about writes not yet published.

## Permanent rules

`PARSE DIM` and `PARSE FACT` are not one-off loads: they become **rules**. From then on, **every new record** arriving in the source table updates the dimensions and generates the fact rows **in the same atomic batch**: all or nothing. See [From JSON to star schema](eng-explore-parse.md).

## Idempotency

**Idempotent** means sending the same thing twice has the same effect as sending it once. With `IDEMPOTENT BY (pedido_id)`, resending the same order is recognized as **repeated** and does not duplicate, even with concurrent sends. That is what makes retrying after a network error safe.

## Quarantine

Nothing is silently lost. Every rejected record (wrong type, failed `CHECK`, missing `REF`, broken JSON line) goes to **`sys.log.quarentena`**, with the reason and the original document, so you can fix and resend it. The other records in the batch go in normally.

## Data format and versions

The data folder stores the **format** it is written in. 2.0 uses format 2 (ZSTD compression in the write engine). A newer version opens and migrates older folders (with a safety copy first); an older version **refuses** to open newer data, without touching it. See [Upgrade and troubleshooting](dba-atualizacao-problemas.md).

## Ports and addresses

| Port | Use |
|---|---|
| **8466** | PostgreSQL connector (Power BI, Excel, DBeaver, drivers) |
| **8467** | Web console and HTTP API |

By default TinoDB only accepts connections from the same computer (`127.0.0.1`). To open it to the network, see [Network and TLS](dba-rede-tls.md).

---

← Previous: [What is TinoDB](introducao.md) · [Docs contents](README.md) · Next: [Your choice: a database that doesn't impose](voce-escolhe.md) →
