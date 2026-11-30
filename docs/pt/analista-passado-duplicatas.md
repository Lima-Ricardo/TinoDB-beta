# Consultar o passado e tirar duplicatas

> 📘 **Leia no site:** [Consultar o passado e tirar duplicatas](https://lima-ricardo.github.io/TinoDB-beta/docs/pt/analista-passado-duplicatas.html) · [🇺🇸 English](../en/analista-passado-duplicatas.md)

*AS OF mostra uma tabela como ela estava num momento dos últimos 7 dias; DEDUPE devolve uma linha por chave, a mais recente ou a mais antiga.*

## `AS OF`: a tabela como estava

```sql
SELECT * FROM vendas.cadastro.produtos AS OF '2026-10-03 14:00'     -- data e hora em UTC
SELECT SUM(qtd) FROM vendas.fatos.itens AS OF 2 HOURS AGO          -- ou MINUTES AGO, DAYS AGO

-- passado x presente: preço de ontem e de hoje
SELECT p.codigo, p.preco AS preco_ontem, hoje.preco
FROM vendas.cadastro.produtos AS OF 1 DAYS AGO p
JOIN vendas.cadastro.produtos hoje ON p.codigo = hoje.codigo
```

**Para que serve:** auditar uma mudança, conferir um relatório de ontem, comparar antes e depois de uma carga, recuperar um valor alterado por engano.

| Regra | Detalhe |
|---|---|
| Alcance | Os últimos **7 dias** (o prazo do registro de alterações, `TINO_LIXEIRA_DIAS`) |
| Como funciona | Parte do estado atual e desfaz as gravações, alterações e exclusões feitas depois daquele momento |
| Onde vale | Em qualquer tabela, na interface, no terminal e nas ferramentas de BI; respeita as permissões |
| Hora | Em **UTC** (horário de Brasília + 3 h) |
| Não vale | Em MVWs: use a tabela de origem |

## `DEDUPE` na consulta

Quando a tabela tem várias versões do mesmo registro (um histórico, uma integração que reenvia), `DEDUPE` devolve **uma linha por chave**:

```sql
SELECT * FROM ingestao.api.clientes_hist DEDUPE                                -- cópias exatas
SELECT * FROM ingestao.api.clientes_hist DEDUPE BY cliente_id LATEST           -- a mais recente
SELECT * FROM ingestao.api.clientes_hist DEDUPE BY cliente_id OLDEST           -- a mais antiga
SELECT * FROM ingestao.api.clientes_hist DEDUPE BY cliente_id LATEST BY alterado_em
SELECT h.nome FROM ingestao.api.clientes_hist AS h DEDUPE BY cliente_id JOIN ...
```

| Forma | Comportamento |
|---|---|
| `DEDUPE` (sem `BY`) | Compara todos os campos de negócio (ignora `_id` e colunas internas) |
| `BY chave LATEST` / `OLDEST` | Uma linha por chave, pela ordem de chegada (o `_id` do banco é ordenado pelo tempo) |
| `LATEST BY coluna` | Usa a coluna informada para decidir qual é a mais recente |

Para descartar duplicatas já na **gravação**, veja `DEDUPE EXACT` em [Tabelas, tipos e regras](eng-tabelas.md#dedupe-exact-duplicatas-na-gravação).

---

← Anterior: [Texto: ordem, acentos e busca](analista-busca-texto.md) · [Índice do manual](README.md) · Próximo: [Medidas e calendário automático](analista-medidas-calendario.md) →
