# From JSON to star schema: EXPLORE and PARSE

> 📘 **Read on the website:** [From JSON to star schema: EXPLORE and PARSE](https://lima-ricardo.github.io/TinoDB-beta/docs/en/eng-explore-parse.html) · [🇧🇷 Português](../pt/eng-explore-parse.md)

*The heart of TinoDB: EXPLORE profiles the JSON and suggests the model; PARSE DIM and PARSE FACT extract dimensions and facts and become permanent, atomic rules that can be reprocessed without duplicates.*

## The flow

1. **Landing area**: a `FACT` that receives the JSON as is, with `IDEMPOTENT BY`.
2. **`EXPLORE`**: field profiling and suggestions.
3. **`PARSE DIM`**: one rule per master-data entity.
4. **`PARSE FACT`**: the fact rule, with its grain.
5. From then on, every new record generates everything by itself.

## `EXPLORE`

```sql
EXPLORE ingestao.api.pedidos [LIMIT n]
```

![EXPLORE with types, fill rate, distinct values, examples and suggestions](../../site/src/assets/img/pt/explore.jpg)

For each field (including nested ones like `cliente.nome` and `itens[].qtd`): type, % filled, distinct values, examples and the **suggestion** (in Portuguese in this beta): primary key, foreign key (and to which dimension), measure, date (links to the calendar), attribute of which entity, or "values repeat: dimension candidate".

## Paths

| Path | Reads |
|---|---|
| `pedido_id` | Document field |
| `cliente.id` | Field of a nested object |
| `itens[].produto_id` | Field of each item of a list |

## `PARSE DIM`

```sql
PARSE DIM target FROM source
  KEY path [AS name]
  [VALUE path [AS name], ...]
  [LATEST BY path]
```

```sql
PARSE DIM vendas.cadastro.clientes FROM ingestao.api.pedidos
  KEY cliente.id AS cliente_id
  VALUE cliente.nome AS nome, cliente.cidade AS cidade
  LATEST BY data

PARSE DIM vendas.cadastro.produtos FROM ingestao.api.pedidos
  KEY itens[].produto_id AS produto_id
  VALUE itens[].descricao AS descricao
```

- One record per distinct key (the dimension is created automatically).
- With different data for the same key, the highest `LATEST BY` wins (or, without it, arrival order). A late record doesn't overwrite the current version.
- Resending identical data counts as **unchanged** (not rewritten or republished).

## `PARSE FACT`

```sql
PARSE FACT target FROM source
  [GRAIN list[]]
  KEYS path [AS name], ...
  [MEASURES path [AS name], ...]
```

```sql
PARSE FACT vendas.fatos.itens FROM ingestao.api.pedidos
  GRAIN itens[]
  KEYS pedido_id, data, status, cliente.id AS cliente_id, itens[].produto_id AS produto_id
  MEASURES itens[].qtd AS qtd, itens[].valor AS valor_unitario
```

| Element | Behavior |
|---|---|
| No `GRAIN` | One row per document (APIs that already send the consolidated view) |
| `GRAIN itens[]` | One row per item; the parent document's keys apply to all items |
| `KEYS` | Dimensions (foreign keys) and row attributes |
| `MEASURES` | Must be numeric; otherwise the row is rejected with an explanation (only that row) |
| `_linha` and `_origem` | Each row stores its source document and item: reprocessing **never duplicates** |

## Permanent rules

```sql
SHOW RULES                              -- lists active rules
SHOW CREATE TABLE vendas.fatos.itens    -- shows the rule that generates the table
```

- Both `PARSE` rules stay active: every new source record updates the dimensions and generates the fact rows **in the same atomic batch**.
- Running the same `PARSE` again **reprocesses** the whole source without duplicates (useful after fixing data).
- They apply to writes through `INSERT`, the API, `COPY` and `MERGE`.
- Updating or deleting source records doesn't rebuild generated tables (rules apply to new records).
- `ALTER TABLE … RENAME COLUMN` updates rules that read the column.

> [!NOTE]
> **Why this replaces an ETL**
> Instead of a job that runs overnight reading the source and rewriting tables, the transformation happens **at write time**, record by record, atomically. Analytics publishes every 20 s: the delay drops from hours to seconds.

---

← Previous: [Tables, types and quality rules](eng-tabelas.md) · [Docs contents](README.md) · Next: [Business events: EMIT, BALANCE and CANCEL](eng-eventos.md) →
