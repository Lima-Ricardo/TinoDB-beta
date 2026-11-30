# Banco como código e otimização

> 📘 **Leia no site:** [Banco como código e otimização](https://lima-ricardo.github.io/TinoDB-beta/docs/pt/eng-codigo-otimizacao.html) · [🇺🇸 English](../en/eng-codigo-otimizacao.md)

*COMMENT ON e SHOW CREATE para documentar e versionar o modelo no Git; OPTIMIZE ORDER BY, MVW incremental e EXPLAIN para consultas rápidas.*

## Comentários: `COMMENT ON`

```sql
COMMENT ON CATALOG vendas IS 'Vendas da loja física e online'
COMMENT ON TABLE vendas.fatos.itens IS 'Uma linha por item do pedido'
COMMENT ON COLUMN vendas.fatos.itens.qtd IS 'Quantidade vendida, em unidades'
COMMENT ON MEASURE vendas.fatos.receita IS 'Soma de qtd x valor, sem estornos'   -- também SECTION, MVW, VIEW
COMMENT ON TABLE vendas.fatos.itens IS NULL                                     -- tira o comentário
```

Os comentários aparecem no `DESCRIBE` e no `SHOW CREATE`, acompanham renomeações, entram no backup e viram a **descrição no Power BI**.

## `SHOW CREATE`: o banco como código

```sql
SHOW CREATE TABLE vendas.fatos.itens      -- o CREATE (ou a regra PARSE que a gera), ordenação, regras que a leem, comentários
SHOW CREATE MVW vendas.gold.resumo        -- também VIEW, MEASURE e FUNCTION
SHOW CREATE SECTION vendas.fatos
SHOW CREATE CATALOG vendas                -- o script do catálogo inteiro
```

`SHOW CREATE CATALOG` gera um script que recria tudo num banco vazio, **na ordem das dependências**: seções, tabelas e regras `PARSE` (`REF`, `EMIT TO`, origem das regras), medidas, MVWs, views, `OPTIMIZE … ORDER BY` e comentários. Guarde no Git para revisar mudanças e montar outros ambientes. Os dados vão pelo `BACKUP` ou pelo `CLONE`.

## `OPTIMIZE`

```sql
OPTIMIZE vendas.fatos.itens, vendas.fatos.estornos       -- junta os arquivos de cada tabela num só
OPTIMIZE CATALOG vendas                                  -- ou SECTION, ou OPTIMIZE (banco inteiro, DBA)
OPTIMIZE vendas.fatos.itens ORDER BY (data, cliente_id)  -- e organiza por essas colunas
OPTIMIZE vendas.fatos.itens ORDER BY NONE                -- volta à ordem de chegada
```

- Reescreve a tabela num arquivo, já com o que não tinha sido publicado, e compacta o motor de gravação.
- `ORDER BY`: filtros por essas colunas leem menos dados. A ordem **fica salva** e vale nas próximas reescritas (como o *liquid clustering*); registros novos entram no fim até o próximo `OPTIMIZE`.
- O lote já faz a manutenção básica: fatos ganham um arquivo por lote e são juntadas ao chegar a 32.

## `EXPLAIN`

```sql
EXPLAIN SELECT cliente_id, SUM(valor) FROM vendas.fatos.itens GROUP BY cliente_id
EXPLAIN ANALYZE SELECT ...     -- roda e mostra o tempo e as linhas de cada etapa
```

Mostra o plano lógico e o físico e, no fim, **avisos de modelagem**:

| Aviso | Por quê |
|---|---|
| Produto cartesiano | Tabelas sem ligação ou `CROSS JOIN`: multiplica linhas |
| `JOIN` entre duas fatos | Costuma multiplicar linhas; junte pela dimensão comum |
| `SELECT *` numa fato grande | Lê colunas sem necessidade |
| Fato grande sem filtro | A partir de 1 milhão de linhas |

## Receita para consultas rápidas

1. Agregue o que muitos usam numa **MVW** (`INCREMENTAL BY` em fatos por data).
2. `OPTIMIZE … ORDER BY` na coluna mais filtrada (data, filial).
3. Leia só as colunas necessárias e filtre por período.
4. Use `EXPLAIN` para ver os avisos.
5. Para muitos painéis ao vivo, prefira o modo **Importar** do Power BI.

---

← Anterior: [Mudar estrutura e regras (ALTER)](eng-alter.md) · [Índice do manual](README.md) · Próximo: [Serviço e configuração](dba-servico-config.md) →
