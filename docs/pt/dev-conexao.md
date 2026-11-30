# Conectar pelo protocolo Postgres

> 📘 **Leia no site:** [Conectar pelo protocolo Postgres](https://lima-ricardo.github.io/TinoDB-beta/docs/pt/dev-conexao.html) · [🇺🇸 English](../en/dev-conexao.md)

*O TinoDB fala o protocolo do PostgreSQL na porta 8466: qualquer driver Postgres conecta, consulta e grava. Cadeias de conexão e exemplos em Python, .NET, Node.js, Java e Rust.*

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
| Erros com o código do Postgres (SQLSTATE) | Sim (veja [Erros, transações e cancelamento](dev-erros-transacoes.md)) |
| `RETURNING`, `ON CONFLICT`, `INSERT … SELECT`, `COPY FROM STDIN` | Ainda não |

**Testados de verdade:** Npgsql (.NET e Power BI), psycopg 3 e pg8000 (Python), node-postgres, tokio-postgres (Rust) e JDBC/DBeaver. **Ainda não testados:** psql, ODBC e pgAdmin.

## Respostas das gravações

Comandos que gravam respondem como no Postgres, com a contagem (`INSERT 0 2`, `UPDATE 1`, o `executeUpdate` do JDBC). A mensagem do TinoDB (gravados, repetidos, recusados) chega como aviso (**NOTICE**): no DBeaver, aba Output; nos drivers, nos avisos da conexão.

---

← Anterior: [Excel e outras ferramentas](analista-excel-ferramentas.md) · [Índice do manual](README.md) · Próximo: [Gravar dados (INSERT)](dev-gravar.md) →
