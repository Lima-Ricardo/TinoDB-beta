# Change structure and rules (ALTER)

> 📘 **Read on the website:** [Change structure and rules (ALTER)](https://lima-ricardo.github.io/TinoDB-beta/docs/en/eng-alter.html) · [🇧🇷 Português](../pt/eng-alter.md)

*ALTER TABLE changes columns (add, rename, change type, drop); ALTER RULES changes business rules. Everything is checked against existing data before it takes effect.*

## `ALTER TABLE`: columns

```sql
ALTER TABLE vendas.fatos.pedidos ADD COLUMN canal STRING DEFAULT 'loja'      -- existing rows get the DEFAULT
ALTER TABLE vendas.fatos.pedidos RENAME COLUMN canal TO canal_venda
ALTER TABLE vendas.fatos.pedidos ALTER COLUMN valor TYPE DECIMAL(12,2)
ALTER TABLE vendas.fatos.pedidos DROP COLUMN observacao
ALTER TABLE vendas.fatos.pedidos RENAME TO pedidos_loja
```

| Operation | Behavior |
|---|---|
| Rename column | Records, key, `OPTIMIZE` ordering and `PARSE` rules use the new name; measures and MVWs that mention the column are listed for review |
| Change type | Converts every value (text ↔ number, date ↔ datetime, `sim`/`1` → `TRUE`), respecting `DECIMAL` scale. If a value doesn't convert, nothing changes |
| Drop column | Refused if it's the key or a `PARSE`/`EMIT` rule uses it. Values stay 7 days in the change log |
| Unchangeable | The key (`PRIMARY KEY` is set at `CREATE`); `IDEMPOTENT BY` and `_id` don't change name or type |

## `ALTER RULES`: business rules

```sql
ALTER RULES vendas.fatos.pedidos ALTER COLUMN valor SET CHECK (valor > 0) COMMENT 'no zero value'
ALTER RULES vendas.fatos.pedidos ALTER COLUMN valor DROP CHECK
ALTER RULES vendas.fatos.pedidos ALTER COLUMN email SET UNIQUE       -- also NOT NULL, IN (...), PATTERN '...', DEFAULT, SENSITIVE
ALTER RULES vendas.fatos.pedidos ALTER COLUMN cliente SET REF vendas.cadastro.clientes REQUIRED
ALTER RULES vendas.fatos.pedidos ADD EMIT TO estoque.cadastro.movimentos FOR EACH item IN itens (produto = item.produto, qtd = -item.qtd)
ALTER RULES vendas.fatos.pedidos DROP EMIT TO estoque.cadastro.movimentos
ALTER RULES ingestao.iot.leituras SET DEDUPE EXACT                   -- or DROP DEDUPE
```

**Checked before changing:** the new rule applies to existing records. If any doesn't comply (type that won't convert, failed `CHECK`, repeated value under `UNIQUE`, `REF` to something missing), **nothing changes** and the message counts them and shows an example.

Everything goes to the history (`sys.log.historico`) with the `COMMENT`. **Permission:** the table owner (engineer) or the DBA.

---

← Previous: [Import and export files (COPY)](eng-copy.md) · [Docs contents](README.md) · Next: [Database as code and tuning](eng-codigo-otimizacao.md) →
