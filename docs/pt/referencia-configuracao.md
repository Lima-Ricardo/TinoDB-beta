# Configuração e variáveis

> 📘 **Leia no site:** [Configuração e variáveis](https://lima-ricardo.github.io/TinoDB-beta/docs/pt/referencia-configuracao.html) · [🇺🇸 English](../en/referencia-configuracao.md)

*Todas as chaves do tino.toml, a variável de ambiente equivalente de cada uma e o valor padrão.*

Uma variável de ambiente vale mais que o `tino.toml`. `tino config` mostra o valor em vigor e de onde veio.

| Chave do `tino.toml` | Variável | Padrão | Para quê |
|---|---|---|---|
| `dados.pasta` | `TINO_DADOS` | Pasta do sistema | Pasta dos dados |
| `dados.bloquear_gravacao_disco_pct` | `TINO_DISCO_BLOQUEIO_PCT` | 90 | Uso do disco que bloqueia gravações (0 = nunca) |
| `rede.endereco` | `TINO_ENDERECO` | 127.0.0.1 | Onde escuta; `0.0.0.0` = rede (exige TLS e usuários) |
| `rede.porta` | `TINO_PORTA` | 8466 | Conector Postgres |
| `rede.porta_interface` | `TINO_PORTA_CONSOLE` | 8467 | Interface e API HTTP |
| `rede.permitir` | `TINO_PERMITIR` | todos | Endereços ou faixas que podem conectar |
| `rede.conexoes_maximas` | `TINO_CONEXOES_MAXIMAS` | 200 | Conexões simultâneas no conector |
| `rede.sessao_ociosa_minutos` | `TINO_SESSAO_OCIOSA_MINUTOS` | 480 | Encerra conexões paradas (0 = nunca) |
| `tls.certificado` | `TINO_TLS_CERT` | Autoridade local | Certificado da empresa (PEM) |
| `tls.chave` | `TINO_TLS_KEY` | Autoridade local | Chave do certificado (PEM) |
| `tls.nomes` | `TINO_TLS_NOMES` | localhost, 127.0.0.1 | Nomes e IPs no certificado local |
| `tls.ligado` | `TINO_TLS` | ligado | `0` desliga (não permitido no modo rede) |
| `api.requisicoes_por_minuto` | `TINO_API_REQUISICOES` | 600 | Limite por endereço (acima: 429) |
| `api.tamanho_maximo_mb` | `TINO_API_TAMANHO_MB` | 32 | Tamanho máximo de uma requisição |
| `lote.segundos` | `TINO_LOTE_SEGUNDOS` | 20 | Intervalo do lote analítico |
| `consultas.tempo_maximo_segundos` | `TINO_TIMEOUT_CONSULTA` | 300 | Tempo máximo de uma consulta (0 = sem limite) |
| `consultas.memoria_maxima_mb` | `TINO_MEMORIA_CONSULTAS_MB` | 0 (metade da RAM) | Memória das consultas, somadas |
| `lixeira.dias` | `TINO_LIXEIRA_DIAS` | 7 | Prazo da lixeira, do `UNDELETE` e do `AS OF` |
| `backup.pasta` | `TINO_BACKUP_PASTA` | `<dados>/backups` | Pasta dos backups automáticos |
| `backup.intervalo_horas` | `TINO_BACKUP_HORAS` | 2 | Intervalo do backup automático (0 desliga) |
| `backup.manter` | `TINO_BACKUP_MANTER` | 12 | Quantos backups automáticos guardar |
| `log.arquivo` | `TINO_LOG_ARQUIVO` | Tela (no serviço, `<dados>/logs`) | Arquivo de log |
| `log.tamanho_maximo_mb` | `TINO_LOG_TAMANHO_MB` | 20 | Tamanho em que o log gira (guarda 5) |
| `monitor.dias` | `TINO_MONITOR_DIAS` | 30 | Dias que o painel do DBA guarda |
| `primeiro_dba.usuario` | `TINO_DBA_USUARIO` | — | Cria este DBA se o banco não tiver usuários |
| `primeiro_dba.senha_arquivo` | `TINO_DBA_SENHA_ARQUIVO` | — | Arquivo com a senha desse DBA |
| `interface.pasta` | `TINO_UI` | Embutida | Pasta da interface (só para desenvolver) |

## Só como variável de ambiente

| Variável | Para quê |
|---|---|
| `TINO_CONFIG` | Caminho do `tino.toml` |
| `TINO_DBA_SENHA` | Senha do primeiro DBA (alternativa ao arquivo) |
| `TINO_LOG_SQL=1` | Mostra cada SQL recebido pelo conector (diagnóstico) |
| `TINO_LOG_LOTE=1` | Mostra o tempo de cada tabela em cada lote |

## Onde ficam os dados por padrão

| Instalação | Pasta |
|---|---|
| Serviço Windows | `C:\ProgramData\TinoDB\dados` |
| Serviço Linux | `/var/lib/tinodb` |
| Portátil Windows | `%LOCALAPPDATA%\TinoDB` |
| Portátil Linux | `~/.local/share/tinodb` |
| Portátil macOS | `~/Library/Application Support/TinoDB` |

Uma pasta `data` na pasta atual, se já existir, também é usada no modo portátil.

---

← Anterior: [Todos os comandos (A–Z)](referencia-comandos.md) · [Índice do manual](README.md) · Próximo: [Catálogo sys e tabelas do sistema](referencia-sys.md) →
