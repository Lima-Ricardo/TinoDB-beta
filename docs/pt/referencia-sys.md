# Catálogo sys e tabelas do sistema

> 📘 **Leia no site:** [Catálogo sys e tabelas do sistema](https://lima-ricardo.github.io/TinoDB-beta/docs/pt/referencia-sys.html) · [🇺🇸 English](../en/referencia-sys.md)

*As tabelas que o próprio TinoDB mantém (histórico, quarentena, duplicatas, importações, monitoramento) e o calendário automático.*

| Tabela | Conteúdo | Quem lê |
|---|---|---|
| `sys.log.historico` | Todo comando que muda o banco, logins aceitos e recusados, tentativas negadas, leituras sem máscara, falhas de gatilho; com usuário, origem e resultado | DBA |
| `sys.log.quarentena` | Registros recusados pelas regras, com o motivo e o documento original | DBA (e pela tela *Qualidade dos dados*) |
| `sys.log.duplicatas` | Cópias descartadas pelo `DEDUPE EXACT` (quando, tabela, id do original, JSON) | DBA |
| `sys.log.importacoes` | Cada `COPY … FROM`: quem, quando, arquivo, tabela, tamanho, encoding, lidos, gravados, pulados, recusados, duração, SHA-256 | DBA |
| `sys.monitor.metricas` | Amostras a cada 5 s: memória, CPU, disco, gravações, consultas, atraso | DBA |
| `sys.monitor.consultas` | Consultas recentes com tempo, usuário, origem e erro | DBA |
| `<catalogo>.calendario.datas` | Calendário automático (um dia por linha) | Quem lê o catálogo |
| `information_schema.*`, `pg_catalog.*` | Metadados para as ferramentas (tabelas, colunas, chaves, relacionamentos) | Ferramentas |

```sql
SELECT quando, usuario, origem, comando, resultado FROM sys.log.historico ORDER BY quando DESC LIMIT 50
SELECT * FROM sys.log.quarentena WHERE tabela = 'vendas.fatos.itens'
TRUNCATE sys.log.importacoes                                   -- só o DBA
DELETE FROM sys.log.importacoes WHERE quando < '2026-01-01'
```

Os nomes `sys`, `datafusion`, `information_schema` e `pg_catalog` são reservados.

---

← Anterior: [Configuração e variáveis](referencia-configuracao.md) · [Índice do manual](README.md) · Próximo: [Limitações da beta](limitacoes.md) →
