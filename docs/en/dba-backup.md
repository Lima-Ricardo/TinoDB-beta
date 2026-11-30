# Backup, restore and clone

> 📘 **Read on the website:** [Backup, restore and clone](https://lima-ricardo.github.io/TinoDB-beta/docs/en/dba-backup.html) · [🇧🇷 Português](../pt/dba-backup.md)

*Online BACKUP and RESTORE, encrypted with AES-256-GCM and verified end to end; automatic backups; the recovery key; restoring on another machine; CLONE.*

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

---

← Previous: [Users, roles and security](dba-usuarios-seguranca.md) · [Docs contents](README.md) · Next: [Recycle bin and maintenance](dba-manutencao.md) →
