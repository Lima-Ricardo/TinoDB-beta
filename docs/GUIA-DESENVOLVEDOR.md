# Guia do desenvolvedor

Para quem **integra sistemas e modela os dados**: gravar pela API ou pelo
conector, e escrever as regras que transformam o JSON em estrela.

## 1. A ideia
1. Crie uma **área de pouso** (uma fato que recebe o JSON como vem).
2. Escreva as **regras** uma vez: `PARSE DIM` (cadastros) e `PARSE FACT`
   (movimento). Cada registro que chega atualiza as dimensões e gera as
   linhas da fato **no mesmo lote atômico**.
3. Grave do jeito que for mais fácil: API HTTP, conector Postgres, `COPY`.

```sql
CREATE CATALOG ingestao
CREATE SECTION ingestao.api
CREATE CATALOG vendas
CREATE SECTION vendas.cadastro
CREATE SECTION vendas.fatos

CREATE FACT ingestao.api.pedidos (_id GUID AUTO, pedido_id STRING NOT NULL)
  IDEMPOTENT BY (pedido_id)              -- reenviar o mesmo pedido não duplica

PARSE DIM vendas.cadastro.clientes FROM ingestao.api.pedidos
  KEY cliente.id AS cliente_id
  VALUE cliente.nome AS nome, cliente.cidade AS cidade
  LATEST BY data

PARSE FACT vendas.fatos.itens FROM ingestao.api.pedidos
  GRAIN itens[]
  KEYS pedido_id, data, cliente.id AS cliente_id, itens[].produto_id AS produto_id
  MEASURES itens[].qtd AS qtd, itens[].valor AS valor_unitario
```

## 2. Gravar pela API HTTP
Peça ao DBA uma chave (ou crie a sua):
```sql
CREATE TOKEN integracao FOR 'servico@empresa.com' WRITE ON CATALOG ingestao EXPIRES IN 90 DAYS
```
A chave (`tino_…`) aparece **uma vez só**. Guarde num cofre, nunca no código.

```bash
curl -H "Authorization: Bearer $CHAVE" -H "Content-Type: application/json" \
     -d '[{"pedido_id": "P1", "data": "2026-10-04", "cliente": {"id": "C1", "nome": "Ana"}, "itens": []}]' \
     http://localhost:8467/api/v1/tabelas/ingestao.api.pedidos/registros
```
```python
import requests
r = requests.post(
    "http://localhost:8467/api/v1/tabelas/ingestao.api.pedidos/registros",
    headers={"Authorization": f"Bearer {chave}"},
    json=pedidos,                       # um objeto ou uma lista
)
r.raise_for_status()
print(r.json())                         # gravados, repetidos, recusados, mensagem
```
- Quando a API responde, o registro **está no disco**. Erro de rede sem
  resposta: reenvie (o `IDEMPOTENT BY` evita duplicar).
- Lotes de 100 a 1.000 registros por requisição rendem mais.
  NDJSON (`Content-Type: application/x-ndjson`) também é aceito.
- `recusados` > 0: o motivo vem em `mensagem` e o registro fica em
  `sys.log.quarentena`.
- Consultar: `POST /api/v1/consulta` com `{"sql": "SELECT …"}` (chave com
  `READ`). Erros vêm como `{"erro": "…"}` com o código HTTP certo (400, 401,
  403, 404, 413, 429).

## 3. Pelo conector (qualquer driver PostgreSQL)
```text
host=servidor port=8466 dbname=vendas user=servico@empresa.com password=… sslmode=require
```
**Testados de verdade** (consultas, parâmetros, gravação, erros, cancelar):
Npgsql (.NET, o driver do Power BI), psycopg 3 e pg8000 (Python),
node-postgres (Node.js), tokio-postgres (Rust) e JDBC (Java, DBeaver).
**Ainda não testados:** psql, ODBC e pgAdmin: devem funcionar pelo mesmo
protocolo; se testar, conte numa issue.

Comandos que gravam respondem como no Postgres: a contagem (`INSERT 0 2`,
`UPDATE 1`, o `executeUpdate` do JDBC) e a mensagem do TinoDB (gravados,
recusados) como aviso (NOTICE): no DBeaver, na aba Output; no psql, na tela;
nos drivers, nos avisos da conexão.

Além do SQL de consulta, aceita os comandos do TinoDB (`COPY`, `REFRESH`,
`SHOW TABLES`…), pelos dois modos do protocolo (simples e preparado, o que
os drivers usam), com parâmetros (`$1`, `%s`, `?`).
```python
import psycopg
with psycopg.connect("host=localhost port=8466 dbname=vendas user=… password=…") as c:
    for linha in c.execute("SELECT cidade, SUM(qtd * valor_unitario) FROM fatos.itens f "
                           "JOIN cadastro.clientes c ON f.cliente_id = c.cliente_id"):
        print(linha)
    # INSERT padrão: passa pelas regras, quarentena e permissões, como o JSON.
    c.execute("INSERT INTO cadastro.produtos (produto_id, descricao, preco) VALUES (%s, %s, %s)",
              ("P99", "Fermento C", "12.50"))
```
- **Nome das tabelas:** conectado a `dbname=vendas`, `fatos.itens` vale
  `vendas.fatos.itens` (em consultas e gravações).
- **INSERT:** o padrão `INSERT INTO t (a, b) VALUES (…), (…)` ou o JSON
  `INSERT INTO t VALUE {…}`. Texto entre aspas vira o tipo da coluna
  (`'42'` numa INT). Ainda **não** há `RETURNING`, `ON CONFLICT` (a chave e o
  `IDEMPOTENT BY` já reconhecem o repetido; para atualizar, `MERGE`) nem
  `INSERT … SELECT` (use `MERGE`). Registro com problema não derruba o
  comando: vai para a quarentena e a resposta diz quantos foram recusados.
- **Transação:** cada comando é confirmado na hora. `BEGIN`/`COMMIT` são
  aceitos (os drivers mandam sozinhos), mas um `ROLLBACK` depois de gravar
  **não desfaz** e avisa com um WARNING. Para voltar atrás: `UNDO IMPORT`,
  `UNDELETE`, `AS OF`.
- **Erros com o código do Postgres** (SQLSTATE): `42501` sem permissão,
  `42P01` tabela não existe, `42703` coluna, `42601` sintaxe, `23505` chave
  repetida, `57014` cancelada ou tempo esgotado, `53100` disco cheio,
  `53200` memória, `53300` conexões demais, `0A000` comando não aceito.
- **Cancelar** (o `cancel()` do driver, o botão parar das ferramentas) e
  `SET statement_timeout = '30s'` funcionam; o tempo máximo do servidor é o
  teto.
- **JSON:** `doc ->> 'campo'`, `doc -> 'lista' -> 0`,
  `json_extract_path_text(doc, 'a', 'b')`, como no Postgres.

## 4. Arquivos
```sql
COPY ingestao.api.pedidos FROM '/dados/pedidos.ndjson'
COPY vendas.cadastro.produtos FROM '/dados/produtos.csv' WITH (DELIMITER ';', DECIMAL ',')
COPY vendas.fatos.metas FROM '/dados/metas.xlsx' WITH (SHEET 'Março', SKIP_ROWS 2)
UNDO IMPORT LAST                         -- desfaz a última importação inteira
```

## 5. Boas práticas
- **Chaves e idempotência:** dimensão com `PRIMARY KEY`; área de pouso com
  `IDEMPOTENT BY` (ou `DEDUPE EXACT`). Assim reenviar nunca duplica.
- **Regras de qualidade na tabela:** `NOT NULL`, `CHECK`, `IN (…)`,
  `PATTERN`, `REF` (o valor precisa existir na dimensão). O que não passa vai
  para a quarentena com o motivo, sem derrubar o resto do lote.
- **Dados sensíveis:** `SENSITIVE` mascara para quem não tem `UNMASK`.
- **Versionar o modelo:** `SHOW CREATE CATALOG vendas` gera o script que
  recria tudo (tabelas, regras, medidas), para guardar no Git.
- **Leituras logo depois de gravar:** o analítico atualiza a cada lote
  (20 s); para ver na hora, `REFRESH`.
