# Business events: EMIT, BALANCE and CANCEL

> 📘 **Read on the website:** [Business events: EMIT, BALANCE and CANCEL](https://lima-ricardo.github.io/TinoDB-beta/docs/en/eng-eventos.html) · [🇧🇷 Português](../pt/eng-eventos.md)

*A write generates records in other tables in the same atomic batch (EMIT TO), keeps balances that never go negative (BALANCE BY) and handles reversals and partial returns (CANCEL).*

## The inventory case

```sql
CREATE FACT estoque.cadastro.movimentos (_id GUID AUTO, produto STRING NOT NULL, qtd INT NOT NULL, origem STRING)
  BALANCE BY produto INTO estoque.cadastro.saldos CHECK >= 0      -- balance per product, never negative

CREATE FACT vendas.loja.estornos (_id GUID AUTO, pedido STRING, motivo STRING, valor DECIMAL(10,2), data DATETIME)

CREATE FACT vendas.loja.pedidos (numero STRING NOT NULL)
  IDEMPOTENT BY (numero)
  EMIT TO estoque.cadastro.movimentos
    FOR EACH item IN itens (produto = item.produto, qtd = -item.qtd, origem = numero)
  ON CANCEL
    EMIT TO vendas.loja.estornos (pedido = numero, motivo = :motivo, valor = SUM(itens.valor), data = NOW())
    EMIT TO estoque.cadastro.movimentos
      FOR EACH item IN itens (produto = item.produto, qtd = +item.qtd, origem = numero)

CANCEL vendas.loja.pedidos WHERE numero = 'PC-9981' ITEMS (produto = 'P33') MOTIVO 'Damaged'   -- partial
CANCEL vendas.loja.pedidos WHERE numero = 'PC-9981' MOTIVO 'Customer gave up'                  -- the rest
```

(`MOTIVO` means "reason".)

## The pieces

| Rule | Behavior |
|---|---|
| `EMIT TO target [FOR EACH item IN list] (field = expression)` | One record in the target (or one per item), in the **same atomic batch**. `CHECK` expressions plus `:motivo`, `NOW()`, `TODAY()`, `SUM(list.field)`, `COUNT(list)`, `COALESCE(…)`. The target can have rules too (chained) |
| `BALANCE BY key [OF field] INTO balances [CHECK >= 0]` | Keeps the balance (sum of `qtd`, or of the `OF` field) per key; the balance table is created automatically (`saldo`, `atualizado_em`) |
| Sale without stock | With `CHECK >= 0`, the whole operation is **refused** (neither the order nor the movements go in) and goes to quarantine |
| `ON CANCEL` | What happens on cancellation (reversal, return) |
| `CANCEL … [ITEMS (field = value)] [MOTIVO '…']` | Runs `ON CANCEL`; partial by item; the same record (or item) can't be cancelled twice. `SUM(itens.valor)` sums only the cancelled items |

## Change later

```sql
ALTER RULES vendas.loja.pedidos ADD EMIT TO estoque.cadastro.movimentos FOR EACH item IN itens (produto = item.produto, qtd = -item.qtd)
ALTER RULES vendas.loja.pedidos DROP EMIT TO estoque.cadastro.movimentos   -- also ADD/DROP ON CANCEL EMIT TO
```

Tables with `BALANCE BY` reject `UPDATE` and `DELETE` so the balance stays correct: use `CANCEL`.

---

← Previous: [From JSON to star schema: EXPLORE and PARSE](eng-explore-parse.md) · [Docs contents](README.md) · Next: [Import and export files (COPY)](eng-copy.md) →
