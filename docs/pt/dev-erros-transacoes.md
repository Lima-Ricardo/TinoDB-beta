# Erros, transações e cancelamento

> 📘 **Leia no site:** [Erros, transações e cancelamento](https://lima-ricardo.github.io/TinoDB-beta/docs/pt/dev-erros-transacoes.html) · [🇺🇸 English](../en/dev-erros-transacoes.md)

*Códigos de erro SQLSTATE, como o TinoDB trata BEGIN/COMMIT/ROLLBACK, cancelamento, tempo máximo por consulta e limites que o servidor impõe.*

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

---

← Anterior: [Variáveis, funções e gatilhos](dev-funcoes-gatilhos.md) · [Índice do manual](README.md) · Próximo: [Catálogos e seções](eng-organizacao.md) →
