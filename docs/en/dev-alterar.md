# Update, delete and sync data

> 📘 **Read on the website:** [Update, delete and sync data](https://lima-ricardo.github.io/TinoDB-beta/docs/en/dev-alterar.html) · [🇧🇷 Português](../pt/dev-alterar.md)

*UPDATE, DELETE, UNDELETE and MERGE INTO: syntax, safety rules (mandatory WHERE, all or nothing), immutable facts and the change log.*

## `UPDATE`

```sql
UPDATE vendas.cadastro.clientes SET cidade = UPPER(cidade), ativo = FALSE WHERE cidade LIKE 'u%'
UPDATE ALL vendas.cadastro.clientes SET ativo = TRUE        -- every record: requires ALL
```

## `DELETE` and `UNDELETE`

```sql
DELETE FROM vendas.fatos.itens WHERE data < '2026-01-01'
DELETE ALL FROM ingestao.api.testes                         -- everything: requires ALL (DBA only)

UNDELETE FROM vendas.fatos.itens                            -- brings deleted rows back
UNDELETE FROM vendas.fatos.itens WHERE _deleted_at >= '2026-10-02 14:58' AND _deleted_by = 'joao'
```

## Rules

| Rule | Behavior |
|---|---|
| No `WHERE` | **Refused.** To touch everything, `UPDATE ALL` or `DELETE ALL` |
| Expressions | Those of `CHECK`: arithmetic, `AND/OR/NOT`, `LIKE`, `UPPER`, `LOWER`, `TRIM`, `CONCAT`, `ROUND`, `COALESCE`…; `SET` is computed over the record as it was |
| All or nothing | If one record fails a rule (`UNIQUE`, `CHECK`, `REF`), nothing in that batch is written |
| `DELETE` is not final | The record leaves queries and stays **7 days** for `UNDELETE` (filter by fields, `_deleted_at` in UTC and `_deleted_by`) |
| Facts | Immutable: `UPDATE` only on dimensions and `MUTABLE` facts; on a regular fact, corrections are adjustments or `CANCEL`. `DELETE` works |
| Balances | Tables with `BALANCE BY` reject `UPDATE` and `DELETE`: use `CANCEL` |
| Key | `PRIMARY KEY`, `IDEMPOTENT BY` and `_id` don't change in an `UPDATE` |
| `PARSE` rules | Changing the source does not rebuild generated tables (rules apply to new records) |
| Change log | Every write, update and delete keeps the "before", with who and when, for 7 days |
| Permission | `UPDATE`, `DELETE … WHERE`, `UNDELETE`: the catalog's engineer. `DELETE ALL`: DBA only |

## `MERGE INTO`: sync

```sql
MERGE INTO vendas.cadastro.clientes AS t
USING ingestao.api.clientes AS s                    -- or USING (SELECT ...) AS s
ON t.cliente_id = s.id                              -- one or more equalities, with AND
WHEN MATCHED AND s.ativo = FALSE THEN DELETE
WHEN MATCHED THEN UPDATE SET nome = s.nome, pontos = t.pontos + s.pontos   -- or UPDATE SET *
WHEN NOT MATCHED THEN INSERT (cliente_id, nome) VALUES (s.id, s.nome)      -- or INSERT *
```

| Rule | Behavior |
|---|---|
| Order | For each source row, the first matching `WHEN` clause applies |
| Aliases | Expressions see target and source through their aliases |
| `UPDATE SET *` / `INSERT *` | Copies same-named columns / writes the source row as is |
| Duplicate source | Two source rows for the same target record: refused, nothing changes |
| Atomicity | Updates, deletes and inserts in one transaction; if anything fails, nothing changes. Target changed during planning: a retryable refusal |
| Inserts | Go through the normal write path (validation, idempotency, `PARSE`, `EMIT`) |
| Immutable facts | Accept `MERGE` with `INSERT` and `DELETE`, not `UPDATE` |
| Limit | Up to 100,000 source records and 64 MiB per `MERGE` |
| Result | Counts what really changed; what `MERGE` deletes comes back with `UNDELETE` |
| Permission | Model the target catalog and read the source |

> [!TIP]
> `MERGE` is the replacement for `INSERT … ON CONFLICT` and `INSERT … SELECT`, which don't exist yet.

---

← Previous: [HTTP API](dev-api-http.md) · [Docs contents](README.md) · Next: [Variables, functions and triggers](dev-funcoes-gatilhos.md) →
