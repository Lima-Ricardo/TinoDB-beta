# Service and configuration

> 📘 **Read on the website:** [Service and configuration](https://lima-ricardo.github.io/TinoDB-beta/docs/en/dba-servico-config.html) · [🇧🇷 Português](../pt/dba-servico-config.md)

*Running TinoDB as a service on Windows and Linux, where each file lives, and tino.toml with all of the server's protections.*

## Service

```powershell
tino servico instalar            # install · Windows: PowerShell as administrator · Linux: sudo
tino servico status
tino servico parar               # stop
tino servico iniciar             # start
tino servico remover             # remove the service; data and configuration stay
```

The Windows installer and the `.deb`/`.rpm` packages already install the service. `tino servico instalar --dados D:\TinoDB` picks the data folder on first install.

| | Windows | Linux |
|---|---|---|
| Service | `TinoDB` (Windows Services), automatic start | `tinodb.service` (systemd) |
| Account | `NT SERVICE\TinoDB` (virtual, passwordless, least privilege) | system user `tinodb`, no login |
| Configuration | `C:\ProgramData\TinoDB\tino.toml` | `/etc/tinodb/tino.toml` (root writes, the service reads) |
| Data | `C:\ProgramData\TinoDB\dados` (system, administrators and the service) | `/var/lib/tinodb` (700, user `tinodb`) |
| Log | `C:\ProgramData\TinoDB\logs\tinodb.log` (rotates at 20 MB, keeps 5) | `journalctl -u tinodb` |
| On crash | Restarts after 5 s, 30 s and 2 min | Restarts after 5 s |
| Hardening | Data folder closed to other users | Read-only file system outside data, no new privileges, `/home` hidden |

Installing over a folder that already has data hands the backup master key over to the service account.

## `tino.toml`

Everything is optional: whatever isn't in the file uses the default. An **environment variable** (e.g. `TINO_PORTA=9000`) overrides the file. Key names are in Portuguese.

```toml
[dados]                            # data
pasta = "D:\\TinoDB\\dados"
bloquear_gravacao_disco_pct = 90   # disk above this: writes refused, queries continue

[rede]                             # network
endereco = "127.0.0.1"             # this computer only; "0.0.0.0" opens to the network
porta = 8466                       # Postgres connector (Power BI)
porta_interface = 8467             # console and HTTP API
permitir = ["192.168.0.0/16"]      # who may connect; this computer always can
conexoes_maximas = 200
sessao_ociosa_minutos = 480

[tls]
nomes = ["db.company.local"]       # server names/IPs in the local certificate

[consultas]                        # queries
tempo_maximo_segundos = 300
memoria_maxima_mb = 0              # 0 = half the RAM

[backup]
pasta = "E:\\backups\\tinodb"      # preferably another disk
intervalo_horas = 2

[log]
arquivo = "logs\\tinodb.log"       # relative to this file's folder
tamanho_maximo_mb = 20

[monitor]
dias = 30

[api]
requisicoes_por_minuto = 600
tamanho_maximo_mb = 32

[primeiro_dba]                     # first DBA
usuario = "dba@company.com"
senha_arquivo = "dba_password.txt" # the password never goes in the file
```

| Command | Purpose |
|---|---|
| `tino config` | Each key's active value and where it came from (file, variable or default) |
| `tino config exemplo` | Commented template with every key |
| `tino config criar [path]` | Writes the template to a `tino.toml` (never overwrites) |
| `tino --config C:\path\tino.toml servir` | Uses a specific file |

**Search order:** `--config`, the `TINO_CONFIG` variable, the current folder, the executable's folder and the system folder (`C:\ProgramData\TinoDB` or `/etc/tinodb`). An unknown key, wrong type or out-of-range value **stops startup** with an explanation: a typo is never ignored.

The full table of keys and variables is in [Configuration and variables](referencia-configuracao.md).

## Server protections (on by default)

| Protection | Default | Prevents |
|---|---|---|
| Query time limit | 300 s | Runaway queries (each session can lower it with `SET statement_timeout`) |
| Query memory | Half the RAM (respects container limits) | Overflow spills to temporary disk; a query that doesn't fit is refused without bringing the database down |
| Connections | 200 | The next one is refused with a notice |
| Idle session | 480 min | Forgotten open connections |
| Disk | 90% | Writes refused; queries continue |
| Log | 20 MB, keeps 5 | Logs filling the disk |

---

← Previous: [Database as code and tuning](eng-codigo-otimizacao.md) · [Docs contents](README.md) · Next: [Network and TLS](dba-rede-tls.md) →
