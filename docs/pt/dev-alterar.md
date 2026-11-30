# Alterar, apagar e sincronizar dados

> 📘 **Leia no site:** [Alterar, apagar e sincronizar dados](https://lima-ricardo.github.io/TinoDB-beta/docs/pt/dev-alterar.html) · [🇺🇸 English](../en/dev-alterar.md)

*UPDATE, DELETE, UNDELETE e MERGE INTO: sintaxe, regras de segurança (WHERE obrigatório, tudo ou nada), fatos imutáveis e o registro de alterações.*

## `UPDATE`

```sql
UPDATE vendas.cadastro.clientes SET cidade = UPPER(cidade), ativo = FALSE WHERE cidade LIKE 'u%'
UPDATE ALL vendas.cadastro.clientes SET ativo = TRUE        -- todos os registros: precisa do ALL
```

## `DELETE` e `UNDELETE`

```sql
DELETE FROM vendas.fatos.itens WHERE data < '2026-01-01'
DELETE ALL FROM ingestao.api.testes                         -- todos: precisa do ALL (só o DBA)

UNDELETE FROM vendas.fatos.itens                            -- devolve o que foi apagado
UNDELETE FROM vendas.fatos.itens WHERE _deleted_at >= '2026-10-02 14:58' AND _deleted_by = 'joao'
```

## Regras

| Regra | Comportamento |
|---|---|
| Sem `WHERE` | **Recusado.** Para mexer em todos, `UPDATE ALL` ou `DELETE ALL` |
| Expressões | As do `CHECK`: contas, `AND/OR/NOT`, `LIKE`, `UPPER`, `LOWER`, `TRIM`, `CONCAT`, `ROUND`, `COALESCE`…; o `SET` é calculado sobre o registro como estava |
| Tudo ou nada | Se um registro falhar numa regra (`UNIQUE`, `CHECK`, `REF`), nada daquele lote é gravado |
| `DELETE` não apaga de vez | O registro sai das consultas e fica **7 dias** para o `UNDELETE` (que filtra por campos, `_deleted_at` em UTC e `_deleted_by`) |
| Fatos | Imutáveis: `UPDATE` só em dimensões e fatos `MUTABLE`; numa fato comum, a correção é um ajuste ou `CANCEL`. `DELETE` funciona |
| Saldo | Tabelas com `BALANCE BY` não aceitam `UPDATE` nem `DELETE`: use `CANCEL` |
| Chave | `PRIMARY KEY`, `IDEMPOTENT BY` e `_id` não mudam num `UPDATE` |
| Regras `PARSE` | Alterar a origem não refaz as tabelas geradas (as regras valem para registros novos) |
| Registro de alterações | Cada gravação, alteração e exclusão guarda o "antes", com quem e quando, por 7 dias |
| Permissão | `UPDATE`, `DELETE … WHERE`, `UNDELETE`: engenheiro do catálogo. `DELETE ALL`: só o DBA |

## `MERGE INTO`: sincronizar

```sql
MERGE INTO vendas.cadastro.clientes AS t
USING ingestao.api.clientes AS s                    -- ou USING (SELECT ...) AS s
ON t.cliente_id = s.id                              -- uma ou mais igualdades, com AND
WHEN MATCHED AND s.ativo = FALSE THEN DELETE
WHEN MATCHED THEN UPDATE SET nome = s.nome, pontos = t.pontos + s.pontos   -- ou UPDATE SET *
WHEN NOT MATCHED THEN INSERT (cliente_id, nome) VALUES (s.id, s.nome)      -- ou INSERT *
```

| Regra | Comportamento |
|---|---|
| Ordem | Para cada linha da origem vale a primeira cláusula `WHEN` que servir |
| Apelidos | As expressões enxergam destino e origem pelos apelidos |
| `UPDATE SET *` / `INSERT *` | Copia as colunas de mesmo nome / grava a linha da origem como está |
| Origem duplicada | Duas linhas da origem para o mesmo registro: recusado, sem alterar nada |
| Atomicidade | Atualizações, exclusões e inserções numa transação só; se algo falhar, nada muda. Mudança no destino durante o planejamento: recusa que pode ser repetida |
| Inserções | Passam pela gravação normal (validação, idempotência, `PARSE`, `EMIT`) |
| Fatos imutáveis | Aceitam `MERGE` com `INSERT` e `DELETE`, não com `UPDATE` |
| Limite | Até 100 mil registros de origem e 64 MiB por `MERGE` |
| Resultado | Conta o que mudou de verdade; o que o `MERGE` apaga volta com `UNDELETE` |
| Permissão | Modelar no catálogo do destino e ler a origem |

> [!TIP]
> `MERGE` é o substituto de `INSERT … ON CONFLICT` e de `INSERT … SELECT`, que ainda não existem.

---

← Anterior: [API HTTP](dev-api-http.md) · [Índice do manual](README.md) · Próximo: [Variáveis, funções e gatilhos](dev-funcoes-gatilhos.md) →
