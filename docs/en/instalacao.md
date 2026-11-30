# Install and upgrade

> 📘 **Read on the website:** [Install and upgrade](https://lima-ricardo.github.io/TinoDB-beta/docs/en/instalacao.html) · [🇧🇷 Português](../pt/instalacao.md)

*How to download, install and upgrade TinoDB 2.0 on Windows, Linux and macOS, and where everything lives after installation.*

## Download

All files are on the [v2.0.0-beta.2 beta page](https://github.com/Lima-Ricardo/TinoDB-beta/releases/tag/v2.0.0-beta.2). The `SHA256SUMS.txt` file lets you check the download was not altered.

| System | File | Notes |
|---|---|---|
| **Windows 10/11 and Server (64-bit)** | `tinodb-v2.0.0-beta.2-windows-x64-instalador.exe` | Recommended: installs as a service |
| Windows portable | `tinodb-v2.0.0-beta.2-windows-x64.zip` | No install; run `tino servir` |
| Debian / Ubuntu | `tinodb_2.0.0-beta.2_amd64.deb` or `_arm64.deb` | With a systemd service |
| Red Hat / Fedora / Rocky / SUSE | `tinodb-2.0.0-beta.2-1.x86_64.rpm` or `.aarch64.rpm` | With a systemd service |
| Linux portable | `tinodb-v2.0.0-beta.2-linux-x64.tar.gz` or `-linux-arm64.tar.gz` | No install |
| macOS | `tinodb-v2.0.0-beta.2-macos-arm64.tar.gz` or `-macos-x64.tar.gz` | Portable only, no service, not officially supported |

To check the downloaded file on Windows:

```powershell
Get-FileHash .\tinodb-v2.0.0-beta.2-windows-x64-instalador.exe -Algorithm SHA256
```

Compare the result with the matching line in `SHA256SUMS.txt`.

## Windows: installer

1. Run `tinodb-v2.0.0-beta.2-windows-x64-instalador.exe`.
2. The executable is not digitally signed yet, so Windows shows **"Windows protected your PC"**. Click **More info → Run anyway**.
3. Accept the administrator prompt.
4. Tick **Install as a service** (TinoDB starts with Windows and restarts itself if it crashes) and, to use the terminal from any folder, **Add to PATH**.
5. Finish and open **http://localhost:8467** in your browser.

| What | Where |
|---|---|
| Program | `C:\Program Files\TinoDB` |
| Data | `C:\ProgramData\TinoDB\dados` (only system, administrators and the service can access it) |
| Configuration | `C:\ProgramData\TinoDB\tino.toml` |
| Log | `C:\ProgramData\TinoDB\logs\tinodb.log` |
| Service | `TinoDB` (Windows Services), account `NT SERVICE\TinoDB` |

**Uninstalling** (Settings → Apps) removes the program and the service and **keeps** data and configuration. The installer screens are in Portuguese in this beta.

## Windows: portable

1. Extract the `.zip` into a folder (e.g. `C:\TinoDB`).
2. Open PowerShell in that folder and run:

```powershell
.\tino.exe servir
```

Data goes to `%LOCALAPPDATA%\TinoDB` (or the folder in the `TINO_DADOS` variable).

## Linux: package

```bash
sudo apt install ./tinodb_2.0.0-beta.2_amd64.deb        # Debian, Ubuntu
sudo dnf install ./tinodb-2.0.0-beta.2-1.x86_64.rpm     # Red Hat, Fedora, Rocky
systemctl status tinodb
```

The package installs the executable at `/usr/bin/tino`, the `tinodb` service (already enabled), the configuration at `/etc/tinodb/tino.toml` and the data at `/var/lib/tinodb`. Logs go to the journal: `journalctl -u tinodb`. Removing the package stops the service and **keeps** data and configuration.

## Linux and macOS: portable

```bash
tar -xzf tinodb-v2.0.0-beta.2-linux-x64.tar.gz
cd tinodb-v2.0.0-beta.2-linux-x64
./tino servir
```

On macOS, allow the unsigned executable the first time:

```bash
xattr -d com.apple.quarantine tino
./tino servir
```

## After installing

| For | Use |
|---|---|
| Console | http://localhost:8467 |
| Power BI and tools | server `localhost:8466` |
| Show the version | `tino --version` |
| Show modes and options | `tino --help` |
| Show the active configuration | `tino config` |

> [!IMPORTANT]
> Until there are users, the database is open (as for testing). **The first user created becomes DBA** and from then on the console and the connector ask for a username and password. See [Users, roles and security](dba-usuarios-seguranca.md).

## Executable modes

| Command | What it does |
|---|---|
| `tino` | Interactive terminal (`tino>`) + connector + console |
| `tino servir` | Connector + console, no terminal (to leave running) |
| `tino script.tsql` | Runs a script and exits |
| `tino config` / `tino config exemplo` / `tino config criar [path]` | Shows the configuration, the commented template, or writes a `tino.toml` |
| `tino servico instalar \| remover \| iniciar \| parar \| status` | Manages the service (install, remove, start, stop, status) |
| `tino diagnostico` | Installation report to attach to an issue |
| `tino --config <file>` | Uses a specific `tino.toml` |

## Upgrade

Run the new version's installer (or package): the service is stopped, the program replaced and the service started again. Data stays.

- The first time it opens a folder from an older version, TinoDB makes a **safety copy** (`pre-migracao-f<n>-<date>` inside the data folder) and migrates the format.
- **From 0.x to 2.0:** the folder moves to format 2 and 0.2 can no longer open it. Run a `BACKUP` first. Details in [Upgrade and troubleshooting](dba-atualizacao-problemas.md).

---

← Previous: [Your choice: a database that doesn't impose](voce-escolhe.md) · [Docs contents](README.md) · Next: [From JSON to star schema in 10 minutes](inicio-rapido.md) →
