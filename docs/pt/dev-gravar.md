# Gravar dados (INSERT)

> 📘 **Leia no site:** [Gravar dados (INSERT)](https://lima-ricardo.github.io/TinoDB-beta/docs/pt/dev-gravar.html) · [🇺🇸 English](../en/dev-gravar.md)

*As formas de gravar (JSON, lista, NDJSON, INSERT padrão), o que a resposta informa, idempotência, identificadores automáticos, durabilidade e quarentena.*

## As formas de gravar

```sql
INSERT INTO ingestao.api.pedidos VALUE { "pedido_id": "PC-1", "valor": 10.5 }          -- um JSON
INSERT INTO ingestao.api.pedidos VALUES [ { "pedido_id": "PC-2" }, { "pedido_id": "PC-3" } ]  -- lista
INSERT BULK INTO ingestao.api.pedidos FROM 'C:/dados/pedidos.ndjson'                     -- um JSON por linha
INSERT INTO vendas.cadastro.produtos (produto_id, descricao, preco) VALUES ('P99', 'Fermento C', 12.50), ('P98', 'Coalho', 8)
```

| Forma | Quando usar |
|---|---|
| `VALUE {…}` | Um documento |
| `VALUES [ … ]` | Vários documentos de uma vez |
| `INSERT BULK … FROM 'arquivo'` | Arquivo NDJSON no servidor; uma linha quebrada é recusada (com o número dela) e as outras entram |
| `INSERT INTO t (a, b) VALUES (…)` | SQL padrão (drivers, ferramentas); texto entre aspas vira o tipo da coluna (`'42'` numa `INT`) |
| API HTTP | Aplicações sem driver Postgres: [API HTTP](dev-api-http.md) |
| `COPY … FROM` | Arquivos CSV, Excel, Parquet, JSON: [Importar e exportar](eng-copy.md) |

## O que a resposta informa

| Contador | Quer dizer |
|---|---|
| **gravados** | Registros novos |
| **atualizados** | Dimensões que mudaram (reenvio com dados diferentes) |
| **inalterados** | Dimensões reenviadas iguais (não regrava nem republica) |
| **repetidos** | Idempotência: o mesmo registro já existia (devolve o mesmo id da primeira gravação) |
| **recusados** | Não passaram nas regras; o motivo vem na mensagem e o registro vai para `sys.log.quarentena` |

Além disso, a resposta lista o que as **regras** geraram: `→ dimensão vendas.cadastro.clientes: 1 nova(s)`, `→ fato vendas.fatos.itens: 2 linha(s) nova(s), 1 recusada(s)`.

## Identificadores

| Declaração | Comportamento |
|---|---|
| `_id GUID AUTO` | UUIDv7 gerado pelo banco, ordenado pelo tempo |
| `id ID AUTO` (ou `INT AUTO`) | Sequência 1, 2, 3…; um valor informado faz a sequência continuar depois dele |
| `PRIMARY KEY` | O campo identifica o registro (implica `NOT NULL`) |
| Nada declarado | O banco gera um `_id` para cada registro |

## Idempotência e reenvio

```sql
CREATE FACT ingestao.api.pedidos (_id GUID AUTO, pedido_id STRING NOT NULL) IDEMPOTENT BY (pedido_id)
```

Com `IDEMPOTENT BY`, reenviar o mesmo `pedido_id` conta como **repetido** e não duplica, mesmo com envios simultâneos. Dimensões com `PRIMARY KEY` atualizam em vez de duplicar. Para fatos sem chave natural (sensores), use `DEDUPE EXACT` ([Tabelas, tipos e regras](eng-tabelas.md)).

## Durabilidade

Todo comando que grava **só responde depois de o registro estar no disco** (fsync). Se a conexão cair sem resposta, reenvie: a chave e o `IDEMPOTENT BY` evitam duplicar. Cada registro é gravado **junto** com as linhas e dimensões que as regras geram (lote atômico): numa queda de energia, ou entra tudo, ou nada.

## Quando os dados aparecem

A gravação é imediata; as consultas leem o analítico, publicado a cada **20 s**. Para ler logo depois de gravar, rode `REFRESH`.

## Boas práticas

- Lotes de **100 a 1.000 registros** por chamada rendem mais que um por um.
- Área de pouso com `IDEMPOTENT BY`; dimensões com `PRIMARY KEY`.
- Regras de qualidade (`NOT NULL`, `CHECK`, `IN`, `PATTERN`, `REF`) na tabela: o que não passa vai para a quarentena sem derrubar o lote.
- Confira `recusados` na resposta e trate `sys.log.quarentena` periodicamente.

---

← Anterior: [Conectar pelo protocolo Postgres](dev-conexao.md) · [Índice do manual](README.md) · Próximo: [API HTTP](dev-api-http.md) →
