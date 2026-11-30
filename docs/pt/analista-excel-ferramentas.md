# Excel e outras ferramentas

> 📘 **Leia no site:** [Excel e outras ferramentas](https://lima-ricardo.github.io/TinoDB-beta/docs/pt/analista-excel-ferramentas.html) · [🇺🇸 English](../en/analista-excel-ferramentas.md)

*Levar dados ao Excel (exportação rápida ou conexão viva), e conectar DBeaver e outras ferramentas que falam PostgreSQL.*

## Excel: exportação rápida

Rode a consulta e clique em **Excel** (ou **CSV**) no resultado. Leva o que está na tela (até 5.000 linhas). Números decimais vêm no formato brasileiro na tela; o arquivo guarda o valor original.

## Excel ligado ao banco

*Dados → Obter dados → Do Banco de Dados → Do Banco de Dados PostgreSQL*, com o mesmo servidor e as mesmas credenciais do Power BI (servidor `localhost:8466`, banco = catálogo). O Excel recebe as medidas já calculadas se você apontar para uma MVW.

> [!NOTE]
> O driver ODBC do PostgreSQL ainda não foi testado oficialmente nesta beta. Deve funcionar pelo mesmo protocolo; se testar, conte numa issue.

## DBeaver (JDBC)

1. Nova conexão **PostgreSQL**.
2. Host `localhost`, porta `8466`, banco = o catálogo, usuário e senha do TinoDB.
3. Em *SSL*, use `require` (ou desligue em testes locais).

Testado com o pgjdbc 42.7.13: árvore com chaves e relacionamentos, abrir dados, editor, edição na grade, botão parar, sessões e metadados. As mensagens do TinoDB (gravados, recusados) aparecem na aba **Output** como avisos.

## Outras ferramentas

Qualquer ferramenta que fale PostgreSQL usa os mesmos dados de conexão. Testados: Npgsql (.NET, o driver do Power BI), psycopg 3 e pg8000 (Python), node-postgres (Node.js), tokio-postgres (Rust) e JDBC. Ainda não testados: psql, ODBC e pgAdmin. Veja [Conectar pelo protocolo Postgres](dev-conexao.md).

## Encoding de sistemas antigos

Clientes que pedem outro `client_encoding` (psql no console do Windows, ODBC "ANSI", sistemas em `LATIN1`/`WIN1252`) recebem e mandam texto nesse encoding; também com `SET client_encoding = 'WIN1252'`. Caractere que não existe no encoding do cliente sai como `?`.

---

← Anterior: [Power BI](analista-power-bi.md) · [Índice do manual](README.md) · Próximo: [Conectar pelo protocolo Postgres](dev-conexao.md) →
