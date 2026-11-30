# Recycle bin and maintenance

> 📘 **Read on the website:** [Recycle bin and maintenance](https://lima-ricardo.github.io/TinoDB-beta/docs/en/dba-manutencao.html) · [🇧🇷 Português](../pt/dba-manutencao.md)

*The recycle bin with UNDROP, VACUUM, OPTIMIZE and SHOW STORAGE, and how to permanently erase personal data (GDPR/LGPD requests).*

## Recycle bin: `UNDROP`

No `DROP` deletes immediately: the object goes to the recycle bin, with its records.

```sql
DROP TABLE vendas.fatos.itens CASCADE
-- table dropped; 1 PARSE rule removed; 1 MVW dropped (can be undone with UNDROP for 7 days)

SHOW DROPPED
UNDROP TABLE vendas.fatos.itens      -- comes back with the rule and MVW that left with it
UNDROP SECTION vendas.fatos
UNDROP CATALOG vendas
UNDROP MEASURE vendas.fatos.receita
UNDROP MVW vendas.fatos.resumo
UNDROP VIEW vendas.cadastro.ativos
UNDROP FUNCTION vendas.fatos.faixa
```

| Rule | Behavior |
|---|---|
| Group | Undoing a `DROP … CASCADE` brings back everything that left in that command |
| Nothing half done | If another object already has the name, it refuses and explains |
| Latest | If the same name was dropped more than once, the latest comes back |
| Retention | 7 days (`TINO_LIXEIRA_DIAS`); afterwards the batch (hourly) or `VACUUM` deletes permanently |
| Permission | Whoever could drop can undo; sections and catalogs, DBA only |

In the console: **Administration → Recycle bin** (**Undo** button).

## `SHOW STORAGE`, `VACUUM`, `OPTIMIZE`

```sql
SHOW STORAGE                                   -- all tables (DBA)
SHOW STORAGE CATALOG vendas                    -- or SECTION vendas.loja, or a table

VACUUM DRY RUN                                 -- only lists what would be deleted
VACUUM                                         -- whole database
VACUUM CATALOG vendas                          -- or SECTION, or a table
VACUUM RETAIN 2 DAYS                           -- different retention for the bin and history
VACUUM RETAIN 0 DAYS                           -- empties bin and history of ALL tables

OPTIMIZE vendas.fatos.itens ORDER BY (data)    -- see Database as code and tuning
```

| Command | What it does | Who |
|---|---|---|
| `SHOW STORAGE` | Per table and MVW: type, rows, files, size in analytics and in the write engine, ordering | Catalog reader; without reach, DBA |
| `VACUUM` | Removes unused analytics files (old versions, leftovers, temp files), compacts the write engine and removes ownerless table spaces. Locks the batch while it runs | DBA |
| `OPTIMIZE` | Merges a table's files into one and compacts the write engine | Engineer; whole database, DBA |

![Storage per table, with VACUUM and OPTIMIZE](../../site/src/assets/img/en/storage.jpg)

In 2.0, the write engine compresses compacted data with **ZSTD**: after a `VACUUM` or `OPTIMIZE`, the write engine's space drops considerably (−42% measured on API orders).

## Personal data: permanent erasure

`DELETE` removes the record from queries, but it stays 7 days in the change log (for `AS OF` and `UNDELETE`) and in backups. For an erasure request:

```sql
DELETE FROM vendas.cadastro.clientes WHERE cpf = '…'
VACUUM RETAIN 0 DAYS     -- permanently deletes history, deleted rows and the bin (of all tables)
```

Old backups still contain the person until they rotate out (12 backups every 2 hours = 1 day, by default); delete them earlier if the request requires it. Compliance decisions belong to the data controller; the database provides the tools.

---

← Previous: [Backup, restore and clone](dba-backup.md) · [Docs contents](README.md) · Next: [Monitoring and diagnostics](dba-monitoramento.md) →
