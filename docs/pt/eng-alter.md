# Mudar estrutura e regras (ALTER)

> 📘 **Leia no site:** [Mudar estrutura e regras (ALTER)](https://lima-ricardo.github.io/TinoDB-beta/docs/pt/eng-alter.html) · [🇺🇸 English](../en/eng-alter.md)

*ALTER TABLE muda colunas (adicionar, renomear, mudar tipo, tirar); ALTER RULES muda as regras de negócio. Tudo é conferido contra os dados existentes antes de valer.*

## `ALTER TABLE`: colunas

```sql
ALTER TABLE vendas.fatos.pedidos ADD COLUMN canal STRING DEFAULT 'loja'      -- quem já existe recebe o DEFAULT
ALTER TABLE vendas.fatos.pedidos RENAME COLUMN canal TO canal_venda
ALTER TABLE vendas.fatos.pedidos ALTER COLUMN valor TYPE DECIMAL(12,2)
ALTER TABLE vendas.fatos.pedidos DROP COLUMN observacao
ALTER TABLE vendas.fatos.pedidos RENAME TO pedidos_loja
```

| Operação | Comportamento |
|---|---|
| Renomear coluna | Registros, chave, ordenação do `OPTIMIZE` e regras `PARSE` passam a usar o nome novo; medidas e MVWs que citam a coluna são listadas para conferir |
| Mudar tipo | Converte todos os valores (texto ↔ número, data ↔ data e hora, `sim`/`1` → `TRUE`), respeitando as casas do `DECIMAL`. Se um valor não converte, nada muda |
| Tirar coluna | Recusado se ela é a chave ou se uma regra `PARSE`/`EMIT` usa a coluna. Os valores ficam 7 dias no registro de alterações |
| Não mudam | A chave (`PRIMARY KEY` é do `CREATE`); `IDEMPOTENT BY` e `_id` não mudam de nome nem de tipo |

## `ALTER RULES`: regras de negócio

```sql
ALTER RULES vendas.fatos.pedidos ALTER COLUMN valor SET CHECK (valor > 0) COMMENT 'sem valor zero'
ALTER RULES vendas.fatos.pedidos ALTER COLUMN valor DROP CHECK
ALTER RULES vendas.fatos.pedidos ALTER COLUMN email SET UNIQUE       -- também NOT NULL, IN (...), PATTERN '...', DEFAULT, SENSITIVE
ALTER RULES vendas.fatos.pedidos ALTER COLUMN cliente SET REF vendas.cadastro.clientes REQUIRED
ALTER RULES vendas.fatos.pedidos ADD EMIT TO estoque.cadastro.movimentos FOR EACH item IN itens (produto = item.produto, qtd = -item.qtd)
ALTER RULES vendas.fatos.pedidos DROP EMIT TO estoque.cadastro.movimentos
ALTER RULES ingestao.iot.leituras SET DEDUPE EXACT                   -- ou DROP DEDUPE
```

**Conferido antes de mudar:** a regra nova vale para os registros que já existem. Se algum não atende (tipo que não converte, `CHECK` quebrado, valor repetido num `UNIQUE`, `REF` para algo inexistente), **nada muda** e a mensagem conta quantos e mostra um exemplo.

Tudo vai para o histórico (`sys.log.historico`) com o `COMMENT`. **Permissão:** o dono da tabela (engenheiro) ou o DBA.

---

← Anterior: [Importar e exportar arquivos (COPY)](eng-copy.md) · [Índice do manual](README.md) · Próximo: [Banco como código e otimização](eng-codigo-otimizacao.md) →
