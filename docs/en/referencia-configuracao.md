# Configuration and variables

> 📘 **Read on the website:** [Configuration and variables](https://lima-ricardo.github.io/TinoDB-beta/docs/en/referencia-configuracao.html) · [🇧🇷 Português](../pt/referencia-configuracao.md)

*Every tino.toml key, the matching environment variable and the default value.*

An environment variable overrides `tino.toml`. `tino config` shows the active value and where it came from.

| `tino.toml` key | Variable | Default | Purpose |
|---|---|---|---|
| `dados.pasta` | `TINO_DADOS` | System folder | Data folder |
| `dados.bloquear_gravacao_disco_pct` | `TINO_DISCO_BLOQUEIO_PCT` | 90 | Disk usage that blocks writes (0 = never) |
| `rede.endereco` | `TINO_ENDERECO` | 127.0.0.1 | Listen address; `0.0.0.0` = network (requires TLS and users) |
| `rede.porta` | `TINO_PORTA` | 8466 | Postgres connector |
| `rede.porta_interface` | `TINO_PORTA_CONSOLE` | 8467 | Console and HTTP API |
| `rede.permitir` | `TINO_PERMITIR` | all | Addresses or ranges allowed to connect |
| `rede.conexoes_maximas` | `TINO_CONEXOES_MAXIMAS` | 200 | Concurrent connector connections |
| `rede.sessao_ociosa_minutos` | `TINO_SESSAO_OCIOSA_MINUTOS` | 480 | Closes idle connections (0 = never) |
| `tls.certificado` | `TINO_TLS_CERT` | Local authority | Company certificate (PEM) |
| `tls.chave` | `TINO_TLS_KEY` | Local authority | Certificate key (PEM) |
| `tls.nomes` | `TINO_TLS_NOMES` | localhost, 127.0.0.1 | Names and IPs in the local certificate |
| `tls.ligado` | `TINO_TLS` | on | `0` turns it off (not allowed in network mode) |
| `api.requisicoes_por_minuto` | `TINO_API_REQUISICOES` | 600 | Per-address limit (above: 429) |
| `api.tamanho_maximo_mb` | `TINO_API_TAMANHO_MB` | 32 | Maximum request size |
| `lote.segundos` | `TINO_LOTE_SEGUNDOS` | 20 | Analytics batch interval |
| `consultas.tempo_maximo_segundos` | `TINO_TIMEOUT_CONSULTA` | 300 | Query time limit (0 = no limit) |
| `consultas.memoria_maxima_mb` | `TINO_MEMORIA_CONSULTAS_MB` | 0 (half the RAM) | Combined query memory |
| `lixeira.dias` | `TINO_LIXEIRA_DIAS` | 7 | Retention for the recycle bin, `UNDELETE` and `AS OF` |
| `backup.pasta` | `TINO_BACKUP_PASTA` | `<data>/backups` | Automatic backup folder |
| `backup.intervalo_horas` | `TINO_BACKUP_HORAS` | 2 | Automatic backup interval (0 turns it off) |
| `backup.manter` | `TINO_BACKUP_MANTER` | 12 | How many automatic backups to keep |
| `log.arquivo` | `TINO_LOG_ARQUIVO` | Screen (service: `<data>/logs`) | Log file |
| `log.tamanho_maximo_mb` | `TINO_LOG_TAMANHO_MB` | 20 | Size at which the log rotates (keeps 5) |
| `monitor.dias` | `TINO_MONITOR_DIAS` | 30 | Days the DBA dashboard keeps |
| `primeiro_dba.usuario` | `TINO_DBA_USUARIO` | — | Creates this DBA if the database has no users |
| `primeiro_dba.senha_arquivo` | `TINO_DBA_SENHA_ARQUIVO` | — | File with that DBA's password |
| `interface.pasta` | `TINO_UI` | Embedded | Console folder (development only) |

## Environment-only variables

| Variable | Purpose |
|---|---|
| `TINO_CONFIG` | Path to `tino.toml` |
| `TINO_DBA_SENHA` | First DBA's password (alternative to the file) |
| `TINO_LOG_SQL=1` | Prints each SQL received by the connector (diagnostics) |
| `TINO_LOG_LOTE=1` | Prints each table's time in each batch |

## Default data locations

| Installation | Folder |
|---|---|
| Windows service | `C:\ProgramData\TinoDB\dados` |
| Linux service | `/var/lib/tinodb` |
| Windows portable | `%LOCALAPPDATA%\TinoDB` |
| Linux portable | `~/.local/share/tinodb` |
| macOS portable | `~/Library/Application Support/TinoDB` |

A `data` folder in the current directory, if it already exists, is also used in portable mode.

---

← Previous: [All commands (A–Z)](referencia-comandos.md) · [Docs contents](README.md) · Next: [The sys catalog and system tables](referencia-sys.md) →
