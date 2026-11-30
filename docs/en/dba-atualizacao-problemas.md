# Upgrade and troubleshooting

> 📘 **Read on the website:** [Upgrade and troubleshooting](https://lima-ricardo.github.io/TinoDB-beta/docs/en/dba-atualizacao-problemas.html) · [🇧🇷 Português](../pt/dba-atualizacao-problemas.md)

*Upgrading safely (data format, migration, rollback), reopening after a crash, tino diagnostico, the logs and a troubleshooting guide.*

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
| "Interrupted restore" on open | Follow [Recovering from an interrupted restore](dba-backup.md#recovering-from-an-interrupted-restore) |
| User locked | `ALTER USER '…' UNLOCK` |

Logs: Windows `C:\ProgramData\TinoDB\logs\tinodb.log`; Linux `journalctl -u tinodb -n 200`. `TINO_LOG_SQL=1` prints each SQL received by the connector; `TINO_LOG_LOTE=1`, each table's time in each batch.

Still stuck? Open an [issue](https://github.com/Lima-Ricardo/TinoDB-beta/issues/new/choose) with what you did, what you expected, what happened and the `tino diagnostico` output.

---

← Previous: [Monitoring and diagnostics](dba-monitoramento.md) · [Docs contents](README.md) · Next: [All commands (A–Z)](referencia-comandos.md) →
