@@@ dev-conexao | Conectar pelo protocolo Postgres | dev
:resumo: O TinoDB fala o protocolo do PostgreSQL na porta 8466: qualquer driver Postgres conecta, consulta e grava. Cadeias de conexão e exemplos em Python, .NET, Node.js, Java e Rust.

## Dados da conexão

| Parâmetro | Valor |
|---|---|
| Host | `localhost` (ou o nome do servidor) |
| Porta | `8466` |
| Banco (`dbname`) | O **catálogo** (ex.: `vendas`) |
| Usuário / senha | Do TinoDB (`CREATE USER`); com MFA, `senha:123456` |
| SSL | `require` (o conector tem TLS); fora do `127.0.0.1` é obrigatório |

```text
host=servidor port=8466 dbname=vendas user=servico@empresa.com password=… sslmode=require
```

Conectado a `dbname=vendas`, o nome `fatos.itens` vale `vendas.fatos.itens` (em consultas e gravações). Nomes completos de outros catálogos continuam funcionando.

## Exemplos

```python
import psycopg   # psycopg 3
with psycopg.connect("host=localhost port=8466 dbname=vendas user=app password=… sslmode=require") as c:
    for linha in c.execute(
        "SELECT cidade, SUM(qtd * valor_unitario) FROM fatos.itens f "
        "JOIN cadastro.clientes c ON f.cliente_id = c.cliente_id"):
        print(linha)
    c.execute("INSERT INTO cadastro.produtos (produto_id, descricao, preco) VALUES (%s, %s, %s)",
              ("P99", "Fermento C", "12.50"))
```

```csharp
// Npgsql (.NET) — o mesmo driver do Power BI
var cs = "Host=localhost;Port=8466;Database=vendas;Username=app;Password=…;SSL Mode=Require;Trust Server Certificate=true";
await using var con = new NpgsqlConnection(cs);
await con.OpenAsync();
await using var cmd = new NpgsqlCommand("SELECT pedido_id, qtd FROM fatos.itens WHERE qtd > @q", con);
cmd.Parameters.AddWithValue("q", 2);
await using var r = await cmd.ExecuteReaderAsync();
while (await r.ReadAsync()) Console.WriteLine($"{r.GetString(0)} {r.GetInt64(1)}");
```

```js
// node-postgres
const { Client } = require('pg');
const c = new Client({ host: 'localhost', port: 8466, database: 'vendas', user: 'app', password: '…', ssl: { rejectUnauthorized: false } });
await c.connect();
const { rows } = await c.query('SELECT cliente_id, SUM(qtd) AS q FROM fatos.itens WHERE status = $1', ['faturado']);
```

```java
// JDBC (pgjdbc)
String url = "jdbc:postgresql://localhost:8466/vendas?sslmode=require";
try (Connection c = DriverManager.getConnection(url, "app", "…");
     PreparedStatement ps = c.prepareStatement("SELECT * FROM fatos.itens WHERE pedido_id = ?")) {
  ps.setString(1, "PC-1001");
  ResultSet rs = ps.executeQuery();
}
```

```rust
// tokio-postgres
let (cliente, conexao) = tokio_postgres::connect(
    "host=localhost port=8466 dbname=vendas user=app password=…", NoTls).await?;
tokio::spawn(conexao);
let linhas = cliente.query("SELECT pedido_id FROM fatos.itens WHERE qtd > $1", &[&2i64]).await?;
```

## O que funciona pelo conector

| Recurso | Situação |
|---|---|
| Protocolo simples e preparado (o que os drivers usam), com parâmetros `$1`, `%s`, `?` | Sim |
| Consultas SQL | Sim |
| `INSERT` padrão e `INSERT … VALUE {json}` | Sim, pelas mesmas regras do JSON |
| Comandos do TinoDB (`COPY`, `REFRESH`, `SHOW TABLES`, `MERGE`…) | Sim |
| Cancelar (`cancel()` do driver, botão parar) e `SET statement_timeout` | Sim |
| Erros com o código do Postgres (SQLSTATE) | Sim (veja [Erros, transações e cancelamento](doc:dev-erros-transacoes)) |
| `RETURNING`, `ON CONFLICT`, `INSERT … SELECT`, `COPY FROM STDIN` | Ainda não |

**Testados de verdade:** Npgsql (.NET e Power BI), psycopg 3 e pg8000 (Python), node-postgres, tokio-postgres (Rust) e JDBC/DBeaver. **Ainda não testados:** psql, ODBC e pgAdmin.

## Respostas das gravações

Comandos que gravam respondem como no Postgres, com a contagem (`INSERT 0 2`, `UPDATE 1`, o `executeUpdate` do JDBC). A mensagem do TinoDB (gravados, repetidos, recusados) chega como aviso (**NOTICE**): no DBeaver, aba Output; nos drivers, nos avisos da conexão.

@@@ dev-gravar | Gravar dados (INSERT) | dev
:resumo: As formas de gravar (JSON, lista, NDJSON, INSERT padrão), o que a resposta informa, idempotência, identificadores automáticos, durabilidade e quarentena.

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
| API HTTP | Aplicações sem driver Postgres: [API HTTP](doc:dev-api-http) |
| `COPY … FROM` | Arquivos CSV, Excel, Parquet, JSON: [Importar e exportar](doc:eng-copy) |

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

Com `IDEMPOTENT BY`, reenviar o mesmo `pedido_id` conta como **repetido** e não duplica, mesmo com envios simultâneos. Dimensões com `PRIMARY KEY` atualizam em vez de duplicar. Para fatos sem chave natural (sensores), use `DEDUPE EXACT` ([Tabelas, tipos e regras](doc:eng-tabelas)).

## Durabilidade

Todo comando que grava **só responde depois de o registro estar no disco** (fsync). Se a conexão cair sem resposta, reenvie: a chave e o `IDEMPOTENT BY` evitam duplicar. Cada registro é gravado **junto** com as linhas e dimensões que as regras geram (lote atômico): numa queda de energia, ou entra tudo, ou nada.

## Quando os dados aparecem

A gravação é imediata; as consultas leem o analítico, publicado a cada **20 s**. Para ler logo depois de gravar, rode `REFRESH`.

## Boas práticas

- Lotes de **100 a 1.000 registros** por chamada rendem mais que um por um.
- Área de pouso com `IDEMPOTENT BY`; dimensões com `PRIMARY KEY`.
- Regras de qualidade (`NOT NULL`, `CHECK`, `IN`, `PATTERN`, `REF`) na tabela: o que não passa vai para a quarentena sem derrubar o lote.
- Confira `recusados` na resposta e trate `sys.log.quarentena` periodicamente.

@@@ dev-api-http | API HTTP | dev
:resumo: Gravar e consultar o TinoDB por HTTP com chaves (tokens) com escopo, alcance e validade: criação das chaves, rotas, formatos, erros, limites e exemplos em curl, Python e JavaScript.

## Quando usar

Para aplicações que não querem um driver PostgreSQL: webhooks, funções serverless, coletores IoT, integrações em qualquer linguagem. A API fica na **mesma porta da interface (8467)**. Fora do próprio computador, só por **HTTPS**.

## Chaves (tokens)

```sql
CREATE TOKEN app_vendas FOR 'servico@empresa.com' READ WRITE ON CATALOG vendas EXPIRES IN 90 DAYS
CREATE TOKEN painel FOR 'ana@empresa.com'                     -- padrão: só leitura (READ), 90 dias
CREATE TOKEN coletor FOR 'iot@empresa.com' WRITE ON TABLE ingestao.iot.leituras EXPIRES IN 30 DAYS
SHOW TOKENS                                                    -- nome, usuário, escopo, alcance, validade, último uso
DROP TOKEN app_vendas                                          -- revoga na hora
```

Também pela interface: **Administração → Chaves da API**.

![Criando uma chave da API pela interface](img:pt/chaves.jpg)

| Regra | Como funciona |
|---|---|
| Mostrada uma vez | `CREATE TOKEN` mostra a chave (`tino_<id>_<segredo>`) só naquela hora; o banco guarda apenas o resumo SHA-256 |
| Escopo | `READ` (consultar), `WRITE` (gravar) ou `READ WRITE` |
| Alcance | `ON CATALOG c`, `ON SECTION c.s`, `ON TABLE c.s.t` ou todo o acesso do usuário |
| Nunca vale mais que o dono | A cada uso valem os papéis **atuais** do usuário, o RLS e a máscara `SENSITIVE` |
| Validade | 1 a 365 dias (padrão 90). Vencida, revogada, usuário bloqueado ou apagado: recusada na hora |
| Quem cria | Cada usuário cria e revoga as suas; o DBA, as de qualquer um |
| Backup | As chaves não vão no backup: depois de restaurar em outra máquina, crie chaves novas |

> [!WARNING]
> Guarde a chave num cofre de segredos (variável de ambiente, Key Vault, Secrets Manager). Nunca no código ou no Git.

## Rotas

Todas recebem a chave no cabeçalho `Authorization: Bearer <chave>` (menos `/saude`) e respondem JSON.

| Rota | Faz |
|---|---|
| `GET /api/v1/saude` | `{"status":"ok","versao":"…"}`, sem chave (monitoramento). Responde **503** se o banco precisa de recuperação ou está desligando |
| `POST /api/v1/consulta` | Corpo `{"sql": "SELECT …", "limite": 10000}` → colunas e linhas como objetos JSON tipados. Só `SELECT`, até 100 mil linhas. Números acima de 15 dígitos vêm como texto |
| `POST /api/v1/tabelas/{catalogo.secao.tabela}/registros` | Grava um objeto, uma lista ou NDJSON (`Content-Type: application/x-ndjson`) pela gravação normal. Devolve `gravados`, `atualizados`, `inalterados`, `repetidos`, `recusados` e a `mensagem` |

## Exemplos

```bash
# Gravar
curl -H "Authorization: Bearer $CHAVE" -H "Content-Type: application/json" \
     -d '[{"pedido_id":"P1","valor":10.5},{"pedido_id":"P2","valor":20}]' \
     http://localhost:8467/api/v1/tabelas/ingestao.api.pedidos/registros

# Consultar
curl -H "Authorization: Bearer $CHAVE" \
     -d '{"sql":"SELECT cidade, receita FROM vendas.fatos.itens f JOIN vendas.cadastro.clientes c ON f.cliente_id = c.cliente_id"}' \
     http://localhost:8467/api/v1/consulta
```

```python
import os, requests
chave = os.environ["TINO_CHAVE"]
r = requests.post("http://localhost:8467/api/v1/tabelas/ingestao.api.pedidos/registros",
                  headers={"Authorization": f"Bearer {chave}"}, json=pedidos)   # objeto ou lista
r.raise_for_status()
print(r.json())        # {"gravados": 2, "repetidos": 0, "recusados": 0, "mensagem": "..."}

r = requests.post("http://localhost:8467/api/v1/consulta",
                  headers={"Authorization": f"Bearer {chave}"},
                  json={"sql": "SELECT numero, valor FROM vendas.f.pedidos"})
for linha in r.json()["linhas"]:
    print(linha["numero"], linha["valor"])
```

```js
const r = await fetch('http://localhost:8467/api/v1/consulta', {
  method: 'POST',
  headers: { Authorization: `Bearer ${process.env.TINO_CHAVE}`, 'Content-Type': 'application/json' },
  body: JSON.stringify({ sql: 'SELECT COUNT(*) AS n FROM vendas.fatos.itens' }),
});
const { linhas } = await r.json();
```

## Erros e limites

Erros vêm como `{"erro": "…"}` com o código HTTP certo:

| Código | Quando |
|---|---|
| 400 | Corpo ou SQL inválido |
| 401 | Chave ausente, inválida, vencida ou revogada |
| 403 | A chave ou o usuário não pode fazer isso |
| 404 | Tabela ou rota não existe |
| 413 | Corpo maior que o limite |
| 429 | Requisições demais |

| Proteção | Padrão (configurável no `tino.toml`) |
|---|---|
| Requisições por minuto por endereço | `[api] requisicoes_por_minuto = 600` |
| Tamanho máximo do corpo | `[api] tamanho_maximo_mb = 32` |
| Força bruta | 10 chaves inválidas em 5 min bloqueiam o endereço por 15 min |
| Sigilo | A chave nunca aparece em log, histórico ou mensagem de erro |

@@@ dev-alterar | Alterar, apagar e sincronizar dados | dev
:resumo: UPDATE, DELETE, UNDELETE e MERGE INTO: sintaxe, regras de segurança (WHERE obrigatório, tudo ou nada), fatos imutáveis e o registro de alterações.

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

@@@ dev-funcoes-gatilhos | Variáveis, funções e gatilhos | dev
:resumo: DECLARE para variáveis de script, DECLARE FUNCTION para funções guardadas no banco e TRIGGER para disparar funções em INSERT, UPDATE, DELETE e LOGIN.

## Variáveis de script

Valem até o fim do texto executado (no terminal ou na interface):

```sql
DECLARE @inicio DATE = '2026-06-01'
DECLARE @minimo INT = 5
SET @minimo = @minimo * 2
SELECT COUNT(*) FROM vendas.fatos.itens WHERE data >= @inicio AND qtd >= @minimo
```

## Funções guardadas no banco

Uma instrução por linha, terminando em `END`:

```sql
DECLARE FUNCTION vendas.fatos.faixa(valor DECIMAL) RETURNS STRING AS
  IF valor >= 1000 THEN RETURN 'alto'
  SET @dobro = valor * 2                -- variável local
  IF @dobro >= 200 THEN RETURN 'médio'
  RETURN 'baixo'
END

SELECT pedido_id, @vendas.fatos.faixa(valor) AS faixa FROM vendas.fatos.itens
SELECT @vendas.fatos.faixa(valor) AS faixa, COUNT(*) FROM vendas.fatos.itens GROUP BY @vendas.fatos.faixa(valor)
```

| Item | Detalhe |
|---|---|
| Instruções | `IF condição THEN instrução`, `SET @local = expressão`, `INSERT INTO c.s.t (campos) VALUES (valores)`, `RETURN expressão` |
| Expressões | As do `CHECK`, com os parâmetros por nome (`valor` ou `@valor`) e chamadas a outras funções (`@c.s.outra(x)`) |
| `RETURNS` | Tipo devolvido (`STRING` se omitido) |
| Trocar | `DECLARE OR REPLACE FUNCTION …` |
| Funções com `INSERT` | Gravam dados: só rodam por gatilho (numa consulta, são recusadas) |
| Comandos | `SHOW FUNCTIONS`, `SHOW CREATE FUNCTION c.s.f`, `DROP FUNCTION c.s.f` (recusado se um gatilho usa), `UNDROP FUNCTION c.s.f` |

## Gatilhos: `TRIGGER`

A palavra `TRIGGER` liga um evento a uma função:

```sql
DECLARE FUNCTION vendas.fatos.avisar(produto STRING, qtd INT) AS
  INSERT INTO vendas.fatos.avisos (msg, qtd) VALUES (CONCAT('pedido grande de ', produto), qtd)
  RETURN 1
END
TRIGGER @vendas.fatos.avisar(produto_id, qtd) ON INSERT INTO vendas.fatos.itens WHEN qtd > 100

TRIGGER @auditoria.log.registrar(usuario, origem) ON LOGIN       -- também ON UPDATE OF t, ON DELETE FROM t
SHOW TRIGGERS
DROP TRIGGER @vendas.fatos.avisar ON INSERT INTO vendas.fatos.itens
```

| Regra | Comportamento |
|---|---|
| Disparo | Um por registro; os argumentos são expressões sobre o registro (no `UPDATE`, o novo; no `DELETE`, o apagado; no `LOGIN`, `usuario`, `origem` e `quando`). `WHEN` filtra |
| Origens | Disparam também por `COPY` e `MERGE`. O que a função grava pode disparar outros gatilhos, até 16 níveis |
| Falha | Não desfaz a gravação que disparou: aparece na mensagem e vai para `sys.log.historico` |
| Gravações atômicas | `COPY … ON_ERROR stop` e `MERGE` recusam tabelas com gatilho `ON INSERT` (os efeitos do gatilho ainda não podem ser desfeitos juntos) |
| Permissão | Função: quem modela o catálogo. Gatilho de tabela: quem modela o catálogo dela. `ON LOGIN`: só o DBA |

@@@ dev-erros-transacoes | Erros, transações e cancelamento | dev
:resumo: Códigos de erro SQLSTATE, como o TinoDB trata BEGIN/COMMIT/ROLLBACK, cancelamento, tempo máximo por consulta e limites que o servidor impõe.

## Códigos de erro (SQLSTATE)

Os erros chegam com o código do PostgreSQL, para os drivers tratarem do jeito de sempre, e a mensagem explica em português o que fazer.

| Código | Significado |
|---|---|
| `42501` | Sem permissão |
| `42P01` | Tabela não existe |
| `42703` | Coluna não existe |
| `42601` | Erro de sintaxe |
| `23505` | Chave repetida (`UNIQUE`) |
| `57014` | Consulta cancelada ou tempo esgotado |
| `53100` | Disco cheio (gravações bloqueadas acima do limite) |
| `53200` | Memória insuficiente para a consulta |
| `53300` | Conexões demais |
| `0A000` | Comando não aceito |

## Transações

Cada comando é **atômico** (um registro e tudo o que as regras geram juntos) e confirmado na hora.

- `BEGIN` e `COMMIT` são aceitos, porque os drivers mandam sozinhos.
- Um `ROLLBACK` depois de gravar **não desfaz**: o TinoDB avisa com um **WARNING** em vez de fingir.
- Para voltar atrás: `UNDELETE`, `UNDO IMPORT`, `AS OF`.
- Para "tudo ou nada" numa carga: `COPY … WITH (ON_ERROR stop)` ou `MERGE`.

## Cancelar e limitar o tempo

| Recurso | Como |
|---|---|
| Cancelar | O `cancel()` do driver, o botão parar do DBeaver/Power BI ou `KILL n` (DBA) |
| Tempo máximo da sessão | `SET statement_timeout = '30s'` |
| Teto do servidor | 300 s por padrão (`[consultas] tempo_maximo_segundos`) |
| Para até a última linha | O cancelamento interrompe a consulta mesmo no meio da entrega das linhas |

`KILL` e o tempo máximo valem para consultas. Comandos que alteram dados (`OPTIMIZE`, `BACKUP`, `UPDATE`…) vão até o fim, para não deixar nada pela metade.

## Limites do servidor

| Limite | Padrão | Ao passar |
|---|---|---|
| Memória das consultas (somadas) | Metade da RAM | O excedente usa disco temporário; a consulta que não cabe é recusada (`53200`) sem derrubar o banco |
| Conexões no conector | 200 | A seguinte é recusada (`53300`) |
| Sessão ociosa | 8 h | É encerrada (a ferramenta reconecta) |
| Disco dos dados | 90% | Gravações recusadas (`53100`); consultas seguem |

## Encoding

Por dentro tudo é UTF-8. Clientes que pedem outro `client_encoding` (ex.: `LATIN1`, `WIN1252`) recebem e mandam texto nesse encoding; também com `SET client_encoding`.
