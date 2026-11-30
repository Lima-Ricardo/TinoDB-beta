# O que é o TinoDB

> 📘 **Leia no site:** [O que é o TinoDB](https://lima-ricardo.github.io/TinoDB-beta/docs/pt/introducao.html) · [🇺🇸 English](../en/introducao.md)

*O TinoDB é um banco de dados que grava JSON como um NoSQL e entrega os mesmos dados ao analítico como fato e dimensão (modelo Kimball), prontos para SQL e para o Power BI.*

## Em uma frase

**Grava como NoSQL, consulta como estrela.** As aplicações mandam JSON do jeito que já mandam; o TinoDB guarda na hora, separa o cadastro (dimensões) do movimento (fatos) pelas regras que você escreve uma vez, e o Power BI, o Excel ou o SQL encontram tudo pronto e relacionado.

![Editor SQL do TinoDB com uma consulta em estrela e o resultado](../../site/src/assets/img/pt/editor.jpg)

## Para quem é

| Você é… | O TinoDB resolve |
|---|---|
| **Desenvolvedor** | Gravar JSON livre, sem migração de esquema a cada mudança da API, com idempotência (reenviar não duplica) |
| **Analista de dados** | Ter fatos e dimensões limpos, já relacionados, no Power BI e no Excel, sem esperar o ETL da madrugada |
| **Engenheiro de dados** | Declarar a modelagem uma vez (regras `PARSE`) em vez de manter pipelines, filas e jobs |
| **DBA** | Um executável só para instalar, proteger, fazer backup e monitorar |
| **Usuário de negócio** | Importar uma planilha, consultar sem escrever SQL e montar gráficos e dashboards |

## O problema que ele resolve

Hoje existem dois mundos que não se falam:

- **o desenvolvedor** quer gravar JSON livre e rápido (o mundo MongoDB/Cassandra);
- **o analista** quer tabelas limpas em estrela para o Power BI (o mundo SQL Server, warehouse, lakehouse).

No meio ficam ETL, filas, Spark, cópias, jobs agendados e remodelagem. Cada peça é mais atraso, custo e ponto de falha. O TinoDB junta as duas pontas num **warehouse operacional**: o banco onde a aplicação grava e onde o analista consulta, com uma modelagem só.

## O que ele faz

| Área | Recursos |
|---|---|
| Gravação | JSON livre com validação de tipos, `NOT NULL`, `CHECK`, `REF`; idempotência (`IDEMPOTENT BY`); `GUID AUTO` e `ID AUTO`; `DECIMAL` exato; quarentena do que for recusado |
| Do JSON à estrela | `EXPLORE` (raio-x do JSON), `PARSE DIM` e `PARSE FACT` como **regras permanentes** |
| Consulta | SQL completo (motor DataFusion), JOIN entre catálogos, medidas, calendário automático, `AS OF`, `DEDUPE`, busca textual `MATCH … AGAINST` |
| BI | Conector PostgreSQL (porta 8466) com chaves e relacionamentos; exportação do modelo TMDL (`.pbip`) com medidas em DAX |
| Integração | API HTTP com chaves (tokens); drivers Postgres (Npgsql, psycopg, node-postgres, JDBC…) |
| Interface | Console web (porta 8467): editor SQL, construtor visual em fluxo, gráficos, painel, dashboards, importação, administração e monitoramento |
| Segurança | Usuários, papéis, MFA, segurança por linha (RLS), colunas `SENSITIVE` mascaradas, auditoria em `sys.log.historico`, TLS |
| Operação | Serviço do Windows e do Linux, backup cifrado com o banco ligado, lixeira (`UNDROP`), `VACUUM`, `OPTIMIZE`, painel do DBA |

## Como o manual está organizado

O manual segue o estilo do Microsoft Learn: escolha o seu perfil no menu à esquerda. Cada página explica **o que é**, **para que serve**, **a sintaxe** e traz **exemplos**.

| Perfil | Comece por |
|---|---|
| Nunca usou um banco de dados | [Primeiros passos](usuario-primeiros-passos.md) |
| Analista (Excel, Power BI) | [Consultas SQL](analista-sql.md) e [Power BI](analista-power-bi.md) |
| Desenvolvedor | [Conectar pelo protocolo Postgres](dev-conexao.md) e [API HTTP](dev-api-http.md) |
| Engenheiro de dados | [Do JSON à estrela](eng-explore-parse.md) |
| DBA | [Serviço e configuração](dba-servico-config.md) |

> [!TIP]
> Quer ver tudo funcionando em 10 minutos? Siga o [Do JSON à estrela em 10 minutos](inicio-rapido.md).

## Sobre esta versão

Esta é a **beta pública 2.0** (`v2.0.0-beta.1`). Ela é gratuita para testar e usar. É fornecida sem garantia: faça backup e leia as [limitações conhecidas](limitacoes.md). Relate o que encontrar nas [Issues](https://github.com/Lima-Ricardo/TinoDB-beta/issues/new/choose).

---

[Índice do manual](README.md) · Próximo: [Conceitos essenciais](conceitos.md) →
