# Eventos de negócio: EMIT, BALANCE e CANCEL

> 📘 **Leia no site:** [Eventos de negócio: EMIT, BALANCE e CANCEL](https://lima-ricardo.github.io/TinoDB-beta/docs/pt/eng-eventos.html) · [🇺🇸 English](../en/eng-eventos.md)

*Uma gravação gera registros em outras tabelas no mesmo lote atômico (EMIT TO), mantém saldos que nunca ficam negativos (BALANCE BY) e trata estornos e devoluções parciais (CANCEL).*

## O caso do estoque

```sql
CREATE FACT estoque.cadastro.movimentos (_id GUID AUTO, produto STRING NOT NULL, qtd INT NOT NULL, origem STRING)
  BALANCE BY produto INTO estoque.cadastro.saldos CHECK >= 0      -- saldo por produto, nunca negativo

CREATE FACT vendas.loja.estornos (_id GUID AUTO, pedido STRING, motivo STRING, valor DECIMAL(10,2), data DATETIME)

CREATE FACT vendas.loja.pedidos (numero STRING NOT NULL)
  IDEMPOTENT BY (numero)
  EMIT TO estoque.cadastro.movimentos
    FOR EACH item IN itens (produto = item.produto, qtd = -item.qtd, origem = numero)
  ON CANCEL
    EMIT TO vendas.loja.estornos (pedido = numero, motivo = :motivo, valor = SUM(itens.valor), data = NOW())
    EMIT TO estoque.cadastro.movimentos
      FOR EACH item IN itens (produto = item.produto, qtd = +item.qtd, origem = numero)

CANCEL vendas.loja.pedidos WHERE numero = 'PC-9981' ITEMS (produto = 'P33') MOTIVO 'Avaria'   -- parcial
CANCEL vendas.loja.pedidos WHERE numero = 'PC-9981' MOTIVO 'Desistência'                       -- o restante
```

## As peças

| Regra | Comportamento |
|---|---|
| `EMIT TO destino [FOR EACH item IN lista] (campo = expressão)` | Um registro no destino (ou um por item), no **mesmo lote atômico**. Expressões do `CHECK` mais `:motivo`, `NOW()`, `TODAY()`, `SUM(lista.campo)`, `COUNT(lista)`, `COALESCE(…)`. O destino pode ter regras também (em cadeia) |
| `BALANCE BY chave [OF campo] INTO saldos [CHECK >= 0]` | Mantém o saldo (soma do `qtd`, ou do campo do `OF`) por chave; a tabela de saldos é criada sozinha (`saldo`, `atualizado_em`) |
| Venda sem estoque | Com `CHECK >= 0`, a operação inteira é **recusada** (nem o pedido, nem os movimentos entram) e vai para a quarentena |
| `ON CANCEL` | O que acontece no cancelamento (estorno, devolução) |
| `CANCEL … [ITEMS (campo = valor)] [MOTIVO '…']` | Executa o `ON CANCEL`; parcial por item; o mesmo registro (ou item) não é cancelado duas vezes. `SUM(itens.valor)` soma só os cancelados |

## Mudar depois

```sql
ALTER RULES vendas.loja.pedidos ADD EMIT TO estoque.cadastro.movimentos FOR EACH item IN itens (produto = item.produto, qtd = -item.qtd)
ALTER RULES vendas.loja.pedidos DROP EMIT TO estoque.cadastro.movimentos   -- também ADD/DROP ON CANCEL EMIT TO
```

Tabelas com `BALANCE BY` não aceitam `UPDATE` nem `DELETE`, para o saldo continuar certo: use `CANCEL`.

---

← Anterior: [Do JSON à estrela: EXPLORE e PARSE](eng-explore-parse.md) · [Índice do manual](README.md) · Próximo: [Importar e exportar arquivos (COPY)](eng-copy.md) →
