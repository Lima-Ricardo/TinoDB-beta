@@@ dba-servico-config | Service and configuration | dba
:resumo: Running TinoDB as a service on Windows and Linux, where each file lives, and tino.toml with all of the server's protections.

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

The full table of keys and variables is in [Configuration and variables](doc:referencia-configuracao).

## Server protections (on by default)

| Protection | Default | Prevents |
|---|---|---|
| Query time limit | 300 s | Runaway queries (each session can lower it with `SET statement_timeout`) |
| Query memory | Half the RAM (respects container limits) | Overflow spills to temporary disk; a query that doesn't fit is refused without bringing the database down |
| Connections | 200 | The next one is refused with a notice |
| Idle session | 480 min | Forgotten open connections |
| Disk | 90% | Writes refused; queries continue |
| Log | 20 MB, keeps 5 | Logs filling the disk |

@@@ dba-rede-tls | Network and TLS | dba
:resumo: Opening TinoDB to the network safely: network mode, mandatory TLS, local or company certificate, allow-list, first DBA and firewall.

## Default: this computer only

By default TinoDB only accepts connections from `127.0.0.1`. That's the right mode for personal use and testing.

## Network mode

With `rede.endereco = "0.0.0.0"` (or the machine's IP), TinoDB enters **network mode**, with these automatic requirements:

| Requirement | Why |
|---|---|
| TLS is mandatory (TinoDB won't start with `tls.ligado = false`) | Passwords and data never travel in clear text |
| A connection from another machine without TLS is refused, with the reason | A misconfigured tool can't send a password in clear text |
| Console over **HTTPS** only (`https://server:8467`) | Console sign-in is encrypted too |
| The database must have users to start | Without users, anyone on the network would be an administrator |
| `rede.permitir` (optional) | Only the listed ranges can connect, on both ports |

```toml
[rede]
endereco = "0.0.0.0"
permitir = ["10.0.0.0/8"]
[tls]
nomes = ["bi-server", "10.0.5.20"]     # how clients reach the server
[primeiro_dba]
usuario = "dba@company.com"
senha_arquivo = "dba_password.txt"     # or the TINO_DBA_SENHA variable
```

The first DBA from the configuration is only created if the database has no users yet.

## Certificates

| Option | How |
|---|---|
| **Local authority** (default) | On first start, TinoDB creates a local certificate authority and the certificate for `localhost`, `127.0.0.1` and the `tls.nomes`, in the data folder's `tls` directory. The authority's key is not kept: nobody can issue other certificates with it |
| **Company certificate** | `tls.certificado` and `tls.chave` (PEM) in `tino.toml`, or `TINO_TLS_CERT` / `TINO_TLS_KEY` |
| Renew the local one | Delete the data folder's `tls` directory and restart (and trust the new `ca.crt` again) |
| Change `tls.nomes` | Creates a new authority, which must be trusted again |

For each Windows user to trust the local authority (no administrator needed):

```powershell
certutil -user -addstore Root C:\ProgramData\TinoDB\dados\tls\ca.crt
```

For the whole company, distribute `ca.crt` through Group Policy (GPO) as a trusted root authority.

## Firewall

Open only ports **8466** (connector) and **8467** (console and API), preferably only to the company network. Never expose TinoDB directly to the internet.

@@@ dba-usuarios-seguranca | Users, roles and security | dba
:resumo: Users and passwords, the four roles, permissions per catalog, section and table, row-level security (RLS), MFA, sensitive columns, auditing and API keys.

## How sign-in starts

Until there are users, the database is open (for testing). **The first user created becomes DBA** and from then on the console and the connector ask for a username and password. The local terminal (`tino` on the server itself) keeps administrator access.

## Commands

```sql
CREATE USER 'joao@company.com' PASSWORD 'strong-pass-1'   -- 8+ characters, letters and numbers/symbols
ALTER USER 'joao@company.com' PASSWORD 'another-pass-2'   -- anyone can change their own
ALTER USER 'joao@company.com' ENABLE MFA                  -- DISABLE MFA turns it off
ALTER USER 'joao@company.com' UNLOCK                      -- unlock (DBA only)
DROP USER [IF EXISTS] 'joao@company.com'

GRANT ENGENHEIRO ON CATALOG vendas TO 'joao@company.com'  -- or ON ALL CATALOGS, ON SECTION c.s, ON TABLE c.s.t
GRANT LEITOR ON CATALOG vendas TO 'manager.b03@company.com' RLS BY filial = 3   -- only branch 3 rows
GRANT LEITOR ON CATALOG vendas TO 'board@company.com' REQUIRE MFA               -- only valid with MFA on
GRANT UNMASK ON TABLE vendas.cadastro.clientes TO 'audit@company.com'            -- sees SENSITIVE data unmasked
REVOKE ENGENHEIRO ON CATALOG vendas FROM 'joao@company.com'
SHOW USERS
SHOW GRANTS ['joao@company.com']
```

In the console: **Administration → Users** (create, grant roles with reach, RLS and MFA, unlock, delete).

![User and role administration](img:en/users.jpg)

## Roles

Role names are in Portuguese: `LEITOR` = reader, `SERVICO` = service, `ENGENHEIRO` = engineer.

| Role | Can |
|---|---|
| `LEITOR` | Query (`SELECT`, `SHOW`, `DESCRIBE`, `EXPLORE`, `EXPORT`) in granted catalogs, with RLS and masking |
| `SERVICO` | Write only (`INSERT`): applications and integrations |
| `ENGENHEIRO` | Read, write, create tables, rules, measures and MVWs, import, `CANCEL`; drop only what **they** created; no `TRUNCATE` |
| `DBA` | Everything: users, `TRUNCATE`, dropping sections and catalogs, the `sys` catalog, backup, maintenance, monitoring |
| `UNMASK` | Add-on: see `SENSITIVE` columns unmasked (access is logged) |

Roles apply per catalog, section or table; a table granted alone doesn't open the rest of the catalog. The database **never runs without an active DBA**: a command that would remove the last DBA is refused.

## Row-level security (RLS)

`RLS BY condition` on `GRANT LEITOR` filters the rows the user sees:

- applies to tables that have the column;
- applies to facts linked by `REF` to a dimension that has the column (filtered through its records);
- unrelated tables appear in full;
- works on tables, views and MVWs, through the console, the API and tools (Power BI included).

## Passwords, lockout and MFA

| Item | How it works |
|---|---|
| Storage | **Argon2** hash; never shown in history, monitor or logs (`PASSWORD '***'`) |
| Connector | **SCRAM-SHA-256**: the password doesn't travel over the connection; only the verifier is stored. Unknown names get the same exchange (no user enumeration) |
| Policy | At least 8 characters, mixing letters with numbers or symbols |
| Lockout | 5 wrong attempts in a row lock the user for 15 minutes (console and connector) |
| MFA | `ENABLE MFA` shows the key (once) for Google/Microsoft Authenticator. Console: asks for the code. Tools: `password:123456`. For scheduled Power BI refresh, use a service account without MFA |

## Sensitive columns

```sql
ALTER RULES vendas.cadastro.clientes ALTER COLUMN cpf SET SENSITIVE
GRANT UNMASK ON TABLE vendas.cadastro.clientes TO 'audit@company.com'
```

The column appears masked (`***.***.*89-00`) to anyone without `UNMASK`, including in MVWs and views that copy it. Unmasked reads are logged in `sys.log.historico`.

## Auditing

```sql
SELECT * FROM sys.log.historico ORDER BY quando DESC       -- who did what, when and from where
```

Every command that changes the database, with user, origin (terminal, console, postgres, configuration) and result; **denied attempts too** (commands and sign-ins). In the console: **Administration → Audit**, with filters.

![Audit: sign-ins, changes and denied attempts](img:pt/auditoria.jpg)

## API keys

The DBA sees and revokes everyone's keys: `SHOW TOKENS`, `DROP TOKEN name`, or **Administration → API keys**. Details in [HTTP API](doc:dev-api-http).

## Data at rest

Backups are encrypted. For the live files (data folder), turn on OS encryption: **BitLocker** (Windows), **LUKS** (Linux) or **FileVault** (macOS). There is no Active Directory/LDAP/SSO integration in this beta.

@@@ dba-backup | Backup, restore and clone | dba
:resumo: Online BACKUP and RESTORE, encrypted with AES-256-GCM and verified end to end; automatic backups; the recovery key; restoring on another machine; CLONE.

## Commands

```sql
BACKUP TO 'D:\backups\all.tinobak'                       -- whole database (includes users and history)
BACKUP CATALOG vendas TO 'D:\backups\vendas.tinobak'     -- or SECTION vendas.loja, or a table
SHOW BACKUP 'D:\backups\vendas.tinobak'                  -- verifies the file and lists its content

RESTORE FROM 'D:\backups\all.tinobak'                    -- everything in the file
RESTORE CATALOG vendas FROM 'D:\backups\all.tinobak'     -- only part of it
RESTORE vendas.fatos.itens FROM 'D:\backups\vendas.tinobak' AS vendas.fatos.itens_yesterday   -- under another name
RESTORE FROM 'D:\backups\all.tinobak' KEY 'XXXX-XXXX-…'  -- on another machine, with the recovery key

CLONE CATALOG vendas AS vendas_dev                       -- independent copy (also SECTION and TABLE)
SHOW BACKUPS                                             -- automatic backups
SHOW RECOVERY KEY                                        -- shows the recovery key (DBA)
```

## How it works

| Item | Detail |
|---|---|
| Online | Reads a snapshot of the whole database at one instant; writes during the backup continue and go into the next one |
| Content | Catalogs, sections, tables with records, idempotency and `DEDUPE` indexes, cancellations, rules, measures and MVWs; for the whole database, also users (hash only) and the `sys` logs |
| Not included | API keys (create new ones after restoring elsewhere) and console dashboards (export them) |
| Format | Compressed `.tinobak` file, works on any system |
| Encryption | AES-256-GCM with the database **master key**: on Windows protected by the OS vault (DPAPI); on Linux with the service, sealed by systemd (`systemd-creds`, TPM if present); in portable mode, a file only the owner can read |
| Recovery key | Shown on the first backup: **keep it off the server**. It is what lets you restore on another machine |
| Verification | The last line checks the item count: a truncated or corrupted file is refused **before** any change. TinoDB never overwrites a backup |
| Restoring over | Whatever exists today under the same name goes to the recycle bin first: the `RESTORE` itself can be undone with `UNDROP` |
| Safe restore | The backup is tested in a temporary copy before touching the database; an encrypted recovery checkpoint is kept. An interrupted restore locks the database (`restore-incomplete.json`) instead of leaving it half done |
| `AS` | Restores under another name; rules and MVWs point to the new names |
| Permission | DBA only |

## Automatic backup

Every **2 hours**, of the whole database, into the data folder's `backups` (or `[backup] pasta`), keeping the **12** most recent. If nothing changed, it skips. Each file is **read back in full** right after being written; a failing one becomes `.tinobak.falhou` and is logged.

| Variable | Default |
|---|---|
| `TINO_BACKUP_PASTA` | `backups` inside the data folder (prefer another disk) |
| `TINO_BACKUP_HORAS` | `2` (`0` turns it off) |
| `TINO_BACKUP_MANTER` | `12` |

## Recovering from an interrupted restore

1. Stop the instance and preserve the whole data folder and `restore-incomplete.json`.
2. Read the checkpoint path from it; have the recovery key at hand.
3. Start another instance with a **new, empty data folder** and private ports, and run `RESTORE FROM '<checkpoint>' KEY '<key>'`.
4. Check tables, counts, permissions and publication before redirecting applications.
5. Keep the affected folder for investigation. Never delete the marker just to "unlock" it.

> [!TIP]
> Test restoring now and then on a separate machine, with the recovery key. A backup that was never restored is just a hope.

@@@ dba-manutencao | Recycle bin and maintenance | dba
:resumo: The recycle bin with UNDROP, VACUUM, OPTIMIZE and SHOW STORAGE, and how to permanently erase personal data (GDPR/LGPD requests).

## Recycle bin: `UNDROP`

No `DROP` deletes immediately: the object goes to the recycle bin, with its records.

```sql
DROP TABLE vendas.fatos.itens CASCADE
-- table dropped; 1 PARSE rule removed; 1 MVW dropped (can be undone with UNDROP for 7 days)

SHOW DROPPED
UNDROP TABLE vendas.fatos.itens      -- comes back with the rule and MVW that left with it
UNDROP SECTION vendas.fatos
UNDROP CATALOG vendas
UNDROP MEASURE vendas.fatos.receita
UNDROP MVW vendas.fatos.resumo
UNDROP VIEW vendas.cadastro.ativos
UNDROP FUNCTION vendas.fatos.faixa
```

| Rule | Behavior |
|---|---|
| Group | Undoing a `DROP … CASCADE` brings back everything that left in that command |
| Nothing half done | If another object already has the name, it refuses and explains |
| Latest | If the same name was dropped more than once, the latest comes back |
| Retention | 7 days (`TINO_LIXEIRA_DIAS`); afterwards the batch (hourly) or `VACUUM` deletes permanently |
| Permission | Whoever could drop can undo; sections and catalogs, DBA only |

In the console: **Administration → Recycle bin** (**Undo** button).

## `SHOW STORAGE`, `VACUUM`, `OPTIMIZE`

```sql
SHOW STORAGE                                   -- all tables (DBA)
SHOW STORAGE CATALOG vendas                    -- or SECTION vendas.loja, or a table

VACUUM DRY RUN                                 -- only lists what would be deleted
VACUUM                                         -- whole database
VACUUM CATALOG vendas                          -- or SECTION, or a table
VACUUM RETAIN 2 DAYS                           -- different retention for the bin and history
VACUUM RETAIN 0 DAYS                           -- empties bin and history of ALL tables

OPTIMIZE vendas.fatos.itens ORDER BY (data)    -- see Database as code and tuning
```

| Command | What it does | Who |
|---|---|---|
| `SHOW STORAGE` | Per table and MVW: type, rows, files, size in analytics and in the write engine, ordering | Catalog reader; without reach, DBA |
| `VACUUM` | Removes unused analytics files (old versions, leftovers, temp files), compacts the write engine and removes ownerless table spaces. Locks the batch while it runs | DBA |
| `OPTIMIZE` | Merges a table's files into one and compacts the write engine | Engineer; whole database, DBA |

![Storage per table, with VACUUM and OPTIMIZE](img:en/storage.jpg)

In 2.0, the write engine compresses compacted data with **ZSTD**: after a `VACUUM` or `OPTIMIZE`, the write engine's space drops considerably (−42% measured on API orders).

## Personal data: permanent erasure

`DELETE` removes the record from queries, but it stays 7 days in the change log (for `AS OF` and `UNDELETE`) and in backups. For an erasure request:

```sql
DELETE FROM vendas.cadastro.clientes WHERE cpf = '…'
VACUUM RETAIN 0 DAYS     -- permanently deletes history, deleted rows and the bin (of all tables)
```

Old backups still contain the person until they rotate out (12 backups every 2 hours = 1 day, by default); delete them earlier if the request requires it. Compliance decisions belong to the data controller; the database provides the tools.

@@@ dba-monitoramento | Monitoring and diagnostics | dba
:resumo: The DBA dashboard (resources and heaviest queries), the sys.monitor tables, sessions and KILL, EXPLAIN and the health route.

## Monitoring dashboard

**Monitoring** tab (DBA only), refreshed every 5 s, with 15 min, 1 h, 6 h or 24 h periods.

![Monitoring: memory, CPU, disk, writes, queries and analytics lag](img:en/monitor.jpg)

| Part | Content |
|---|---|
| Indicators | TinoDB memory, CPU, disk (warning 10 points before blocking), writes/s, queries/min and average time, analytics lag and tables waiting, connections |
| Charts | Memory, CPU, writes (written × rejected), queries per minute, average time, analytics lag; **Show table** shows the numbers |
| Totals | Written, updated, repeated, rejected, queries and errors since startup |

### Queries tab

The ranking from heaviest to lightest query: total, average and maximum time, executions, rows, errors, user, program (Power BI, DBeaver, console…) and the **full SQL** on click. The same query with different values counts together. Filter by period (up to 30 days) and user.

![The heaviest queries in the period](img:pt/monitor-consultas.jpg)

## In SQL

```sql
SELECT * FROM sys.monitor.metricas ORDER BY quando DESC LIMIT 20   -- samples every 5 s
SELECT * FROM sys.monitor.consultas WHERE erro IS NOT NULL         -- recent queries with errors
```

The dashboard keeps queries and resources on disk for `[monitor] dias` (default 30), surviving restarts.

## Sessions and `KILL`

```sql
SHOW SESSIONS          -- who is connected, from where, since when and what is running
KILL 12                -- cancels session 12's running query
KILL SESSION 12        -- ends the session (its next action is refused)
```

Each console sign-in and each tool connection appears with number, user, origin, address, time connected, time idle and the running query. `KILL` stops a query even mid-delivery. In the console: **Administration → Sessions**.

## `EXPLAIN`

`EXPLAIN [ANALYZE]` shows the plan and modeling warnings (Cartesian product, JOIN between facts, `SELECT *` and large fact without a filter). See [Database as code and tuning](doc:eng-codigo-otimizacao#explain).

## Health

`GET http://server:8467/api/v1/saude` returns `{"status":"ok","versao":"…"}` without a key, for your external monitoring (Zabbix, Prometheus blackbox, Uptime Kuma). It returns **503** when the database needs recovery, is shutting down or publication failed.

@@@ dba-atualizacao-problemas | Upgrade and troubleshooting | dba
:resumo: Upgrading safely (data format, migration, rollback), reopening after a crash, tino diagnostico, the logs and a troubleshooting guide.

## Upgrade

Run the new version's installer or package (or replace the executable in portable mode). The data folder stores its format in `tinodb.formato`:

| Situation | What happens |
|---|---|
| New version, old format | On open, makes a **safety copy** (`pre-migracao-f<n>-<date>` inside the data folder) and migrates step by step. If something fails, it stops and tells you how to go back |
| Old version, new format | **Refuses to open**, touching nothing, and says which version to install |
| Backups | Also store the format; a backup from a newer version is refused with an explanation |

### From 0.x to 2.0

- The folder moves to **format 2**: the write engine uses ZSTD for new files. Nothing is converted up front; compaction converts gradually.
- The safety copy needs free space equal to the `lsm` folder's size.
- **0.2 can no longer open the folder.** To go back: restore the `pre-migracao-…` copy (losing what was written after it) or a `BACKUP` taken before.
- Take a `BACKUP` before upgrading.

## Reopening after a stop or crash

The analytics layer keeps a manifest at every batch. On reopen, including after a power loss, tables come back immediately with the already published files, and only what was written after the last batch is republished. Everything that was **acknowledged** is there (TinoDB only acknowledges after writing to disk). MVWs are recomputed.

## `tino diagnostico`

```bash
tino diagnostico
```

Prints and saves to a file (`tino-diagnostico-<n>.txt`, in the current folder) a snapshot of the installation: version, system, active configuration, data folder (size, format, free space, master key protection), ports, service state and the end of the log. Works with the database running or stopped and **contains no passwords, keys or data**. Attach it to your issue.

## Troubleshooting guide

| Symptom | Check |
|---|---|
| Console doesn't open | `tino servico status`; the log; another application on port 8467 |
| Power BI can't connect | Port 8466 open; credentials; with TLS, `ca.crt` trusted; outside `127.0.0.1`, network mode configured |
| "Writes refused: disk" | Disk usage above `bloquear_gravacao_disco_pct`: free space, run `VACUUM` |
| Slow queries with many users | Monitoring's Queries tab; aggregated MVWs; `OPTIMIZE … ORDER BY` |
| Data doesn't show | Analytics lag on the dashboard; `REFRESH` |
| "Interrupted restore" on open | Follow [Recovering from an interrupted restore](doc:dba-backup#recovering-from-an-interrupted-restore) |
| User locked | `ALTER USER '…' UNLOCK` |

Logs: Windows `C:\ProgramData\TinoDB\logs\tinodb.log`; Linux `journalctl -u tinodb -n 200`. `TINO_LOG_SQL=1` prints each SQL received by the connector; `TINO_LOG_LOTE=1`, each table's time in each batch.

Still stuck? Open an [issue](issues:) with what you did, what you expected, what happened and the `tino diagnostico` output.
