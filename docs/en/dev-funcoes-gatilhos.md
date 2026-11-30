# Variables, functions and triggers

> 📘 **Read on the website:** [Variables, functions and triggers](https://lima-ricardo.github.io/TinoDB-beta/docs/en/dev-funcoes-gatilhos.html) · [🇧🇷 Português](../pt/dev-funcoes-gatilhos.md)

*DECLARE for script variables, DECLARE FUNCTION for functions stored in the database, and TRIGGER to fire functions on INSERT, UPDATE, DELETE and LOGIN.*

## Script variables

Valid until the end of the executed text (terminal or console):

```sql
DECLARE @inicio DATE = '2026-06-01'
DECLARE @minimo INT = 5
SET @minimo = @minimo * 2
SELECT COUNT(*) FROM vendas.fatos.itens WHERE data >= @inicio AND qtd >= @minimo
```

## Functions stored in the database

One statement per line, ending in `END`:

```sql
DECLARE FUNCTION vendas.fatos.faixa(valor DECIMAL) RETURNS STRING AS
  IF valor >= 1000 THEN RETURN 'high'
  SET @dobro = valor * 2                -- local variable
  IF @dobro >= 200 THEN RETURN 'medium'
  RETURN 'low'
END

SELECT pedido_id, @vendas.fatos.faixa(valor) AS band FROM vendas.fatos.itens
SELECT @vendas.fatos.faixa(valor) AS band, COUNT(*) FROM vendas.fatos.itens GROUP BY @vendas.fatos.faixa(valor)
```

| Item | Detail |
|---|---|
| Statements | `IF condition THEN statement`, `SET @local = expression`, `INSERT INTO c.s.t (fields) VALUES (values)`, `RETURN expression` |
| Expressions | Those of `CHECK`, with parameters by name (`valor` or `@valor`) and calls to other functions (`@c.s.other(x)`) |
| `RETURNS` | Return type (`STRING` if omitted) |
| Replace | `DECLARE OR REPLACE FUNCTION …` |
| Functions with `INSERT` | They write data: they only run from triggers (in a query, they are refused) |
| Commands | `SHOW FUNCTIONS`, `SHOW CREATE FUNCTION c.s.f`, `DROP FUNCTION c.s.f` (refused if a trigger uses it), `UNDROP FUNCTION c.s.f` |

## Triggers: `TRIGGER`

The word `TRIGGER` links an event to a function:

```sql
DECLARE FUNCTION vendas.fatos.avisar(produto STRING, qtd INT) AS
  INSERT INTO vendas.fatos.avisos (msg, qtd) VALUES (CONCAT('large order of ', produto), qtd)
  RETURN 1
END
TRIGGER @vendas.fatos.avisar(produto_id, qtd) ON INSERT INTO vendas.fatos.itens WHEN qtd > 100

TRIGGER @auditoria.log.registrar(usuario, origem) ON LOGIN       -- also ON UPDATE OF t, ON DELETE FROM t
SHOW TRIGGERS
DROP TRIGGER @vendas.fatos.avisar ON INSERT INTO vendas.fatos.itens
```

| Rule | Behavior |
|---|---|
| Firing | Once per record; arguments are expressions over the record (on `UPDATE`, the new one; on `DELETE`, the deleted one; on `LOGIN`, `usuario`, `origem` and `quando`). `WHEN` filters |
| Sources | Also fire from `COPY` and `MERGE`. What the function writes can fire other triggers, up to 16 levels |
| Failure | Does not undo the write that fired it: shows in the message and goes to `sys.log.historico` |
| Atomic writes | `COPY … ON_ERROR stop` and `MERGE` refuse tables with an `ON INSERT` trigger (trigger effects can't be rolled back together yet) |
| Permission | Function: whoever models the catalog. Table trigger: whoever models its catalog. `ON LOGIN`: DBA only |

---

← Previous: [Update, delete and sync data](dev-alterar.md) · [Docs contents](README.md) · Next: [Errors, transactions and cancellation](dev-erros-transacoes.md) →
