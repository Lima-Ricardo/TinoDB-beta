# Monitoramento e diagnóstico

> 📘 **Leia no site:** [Monitoramento e diagnóstico](https://lima-ricardo.github.io/TinoDB-beta/docs/pt/dba-monitoramento.html) · [🇺🇸 English](../en/dba-monitoramento.md)

*O painel do DBA (recursos e consultas mais pesadas), as tabelas sys.monitor, sessões e KILL, EXPLAIN e a rota de saúde.*

## Painel de monitoramento

Aba **Monitoramento** (só o DBA), atualizada a cada 5 s, com período de 15 min, 1 h, 6 h ou 24 h.

![Monitoramento: memória, CPU, disco, gravações, consultas e atraso do analítico](../../site/src/assets/img/pt/monitor.jpg)

| Parte | Conteúdo |
|---|---|
| Indicadores | Memória do TinoDB, CPU, disco (aviso 10 pontos antes do bloqueio), gravações/s, consultas/min e tempo médio, atraso do analítico e tabelas aguardando, conexões |
| Gráficos | Memória, CPU, gravações (gravados × recusados), consultas por minuto, tempo médio, atraso do analítico; **Ver tabela** mostra os números |
| Totais | Gravados, atualizados, repetidos, recusados, consultas e erros desde a abertura |

### Aba Consultas

O ranking da consulta mais pesada para a mais leve: tempo total, médio, máximo, execuções, linhas, erros, usuário, programa (Power BI, DBeaver, interface…) e o **SQL inteiro** ao clicar. A mesma consulta com valores diferentes conta junto. Filtro por período (até 30 dias) e usuário.

![As consultas mais pesadas do período](../../site/src/assets/img/pt/monitor-consultas.jpg)

## Em SQL

```sql
SELECT * FROM sys.monitor.metricas ORDER BY quando DESC LIMIT 20   -- amostras a cada 5 s
SELECT * FROM sys.monitor.consultas WHERE erro IS NOT NULL         -- consultas recentes com erro
```

O painel guarda consultas e recursos em disco por `[monitor] dias` (padrão 30), sobrevivendo a reinícios.

## Sessões e `KILL`

```sql
SHOW SESSIONS          -- quem está conectado, de onde, desde quando e o que está rodando
KILL 12                -- cancela a consulta em andamento da sessão 12
KILL SESSION 12        -- encerra a sessão (a próxima ação dela é recusada)
```

Cada login na interface e cada conexão de ferramenta aparece com número, usuário, origem, endereço, tempo conectado, tempo parado e a consulta em andamento. `KILL` para a consulta mesmo no meio da entrega das linhas. Pela interface: **Administração → Sessões**.

## `EXPLAIN`

`EXPLAIN [ANALYZE]` mostra o plano e os avisos de modelagem (cartesiano, JOIN entre fatos, `SELECT *` e fato grande sem filtro). Veja [Banco como código e otimização](eng-codigo-otimizacao.md#explain).

## Saúde

`GET http://servidor:8467/api/v1/saude` responde `{"status":"ok","versao":"…"}` sem chave, para o seu monitoramento externo (Zabbix, Prometheus blackbox, Uptime Kuma). Responde **503** quando o banco precisa de recuperação, está desligando ou a publicação falhou.

---

← Anterior: [Lixeira e manutenção](dba-manutencao.md) · [Índice do manual](README.md) · Próximo: [Atualizar e resolver problemas](dba-atualizacao-problemas.md) →
