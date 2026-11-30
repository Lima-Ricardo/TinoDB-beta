# What is TinoDB

> 📘 **Read on the website:** [What is TinoDB](https://lima-ricardo.github.io/TinoDB-beta/docs/en/introducao.html) · [🇧🇷 Português](../pt/introducao.md)

*TinoDB is a database that writes JSON like a NoSQL store and serves the same data to analytics as facts and dimensions (Kimball model), ready for SQL and Power BI.*

## In one sentence

**Write like NoSQL, query like a star schema.** Applications send JSON the way they already do; TinoDB stores it immediately, separates master data (dimensions) from activity (facts) using rules you write once, and Power BI, Excel or SQL find everything ready and related.

![The TinoDB SQL editor with a star query and its result](../../site/src/assets/img/en/editor.jpg)

## Who it is for

| You are… | TinoDB solves |
|---|---|
| **Developer** | Writing free-form JSON without schema migrations at every API change, with idempotency (resending never duplicates) |
| **Data analyst** | Clean, related facts and dimensions in Power BI and Excel without waiting for the nightly ETL |
| **Data engineer** | Declaring the model once (`PARSE` rules) instead of maintaining pipelines, queues and jobs |
| **DBA** | A single executable to install, secure, back up and monitor |
| **Business user** | Importing a spreadsheet, querying without SQL, and building charts and dashboards |

## The problem it solves

Today there are two worlds that don't talk:

- **developers** want to write free-form JSON fast (the MongoDB/Cassandra world);
- **analysts** want clean star schemas for Power BI (the SQL Server, warehouse, lakehouse world).

In between sit ETL, queues, Spark, copies, scheduled jobs and remodeling. Every piece adds delay, cost and a failure point. TinoDB joins both ends in an **operational warehouse**: the database where the application writes and where the analyst queries, with a single model.

## What it does

| Area | Features |
|---|---|
| Writes | Free-form JSON with type validation, `NOT NULL`, `CHECK`, `REF`; idempotency (`IDEMPOTENT BY`); `GUID AUTO` and `ID AUTO`; exact `DECIMAL`; quarantine for rejected records |
| JSON to star schema | `EXPLORE` (JSON profiling), `PARSE DIM` and `PARSE FACT` as **permanent rules** |
| Queries | Full SQL (DataFusion engine), cross-catalog JOINs, measures, automatic calendar, `AS OF`, `DEDUPE`, `MATCH … AGAINST` full-text search |
| BI | PostgreSQL connector (port 8466) with keys and relationships; TMDL model export (`.pbip`) with DAX measures |
| Integration | HTTP API with keys (tokens); Postgres drivers (Npgsql, psycopg, node-postgres, JDBC…) |
| Console | Web console (port 8467): SQL editor, visual flow builder, charts, board, dashboards, import, administration and monitoring |
| Security | Users, roles, MFA, row-level security (RLS), masked `SENSITIVE` columns, audit in `sys.log.historico`, TLS |
| Operations | Windows and Linux service, encrypted online backups, recycle bin (`UNDROP`), `VACUUM`, `OPTIMIZE`, DBA dashboard |

## How these docs are organized

The docs follow the Microsoft Learn style: pick your role in the left menu. Each page explains **what it is**, **what it is for**, **the syntax**, and includes **examples**.

| Role | Start with |
|---|---|
| Never used a database | [First steps](usuario-primeiros-passos.md) |
| Analyst (Excel, Power BI) | [SQL queries](analista-sql.md) and [Power BI](analista-power-bi.md) |
| Developer | [Connect over the Postgres protocol](dev-conexao.md) and [HTTP API](dev-api-http.md) |
| Data engineer | [From JSON to star schema](eng-explore-parse.md) |
| DBA | [Service and configuration](dba-servico-config.md) |

> [!TIP]
> Want to see it all working in 10 minutes? Follow [From JSON to star schema in 10 minutes](inicio-rapido.md).

## About this version

This is the **2.0 public beta** (`v2.0.0-beta.1`). It is free to try and use. It comes with no warranty: keep backups and read the [known limitations](limitacoes.md). Report what you find in [Issues](https://github.com/Lima-Ricardo/TinoDB-beta/issues/new/choose).

> [!NOTE]
> Command and table names in TinoDB are in Portuguese (for example `sys.log.historico`, the roles `LEITOR`, `ENGENHEIRO`, the calendar columns `nome_mes`). The SQL keywords are standard English. The console itself can switch to English.

---

[Docs contents](README.md) · Next: [Core concepts](conceitos.md) →
