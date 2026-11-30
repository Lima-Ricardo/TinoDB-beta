[🇧🇷 Português](README.md) · 🇺🇸 **English**

# TinoDB 2.0 · public beta

> **Write like NoSQL, query like a star schema.**

## 📘 Documentation: https://lima-ricardo.github.io/TinoDB-beta/en/index.html

| | English | Português |
|---|---|---|
| 🌐 Website (landing, download and searchable docs) | [Open the website](https://lima-ricardo.github.io/TinoDB-beta/en/index.html) | [Abrir o site](https://lima-ricardo.github.io/TinoDB-beta/) |
| 📖 Complete docs, by role | [Docs on the website](https://lima-ricardo.github.io/TinoDB-beta/docs/en/introducao.html) | [Manual no site](https://lima-ricardo.github.io/TinoDB-beta/docs/pt/introducao.html) |
| 📄 The same docs in this repository | [docs/en](docs/en/README.md) | [docs/pt](docs/pt/README.md) |

The docs are organized by role (**general user**, **data analyst**, **developer**, **data engineer** and **DBA**) and explain every feature: what it is, what it is for, its syntax and examples, with product screenshots.

### 📊 Native charts or your own BI tool: your choice

TinoDB **doesn't impose** a path. It ships **native charts and dashboards** (KPIs, bars, lines, pie, tables, pages, theme, TV mode and scheduling) with nothing to install and no license, **and** a PostgreSQL connector for Power BI, Excel or whatever dataviz tool you already use. Both paths read the same data, with the same measures and permissions.

![Native TinoDB dashboard with fictitious lab data](site/src/assets/img/pt/lab-visao-geral.jpg)

- [Your choice: a database that doesn't impose](https://lima-ricardo.github.io/TinoDB-beta/docs/en/voce-escolhe.html)
- [Charts and dashboards guide](https://lima-ricardo.github.io/TinoDB-beta/docs/en/graficos-visao-geral.html)
- [Complete example: clinical lab](https://lima-ricardo.github.io/TinoDB-beta/docs/en/graficos-exemplo-laboratorio.html) · files in [`exemplos/laboratorio`](exemplos/laboratorio/)

---

TinoDB is a database that takes **JSON** from your applications and APIs the
way they already send it, and serves the same data to analytics already
organized as **facts and dimensions** (Kimball model), queryable with SQL and
ready for **Power BI**, which builds the star schema by itself. A single
executable, with a web console, and no ETL pipeline in between.

This is the **2.0 public beta**. It is free, and it exists so you can try it
and **tell us what you find** in [Issues](https://github.com/Lima-Ricardo/TinoDB-beta/issues/new/choose).

## Download

Downloads are on the
**[Releases](https://github.com/Lima-Ricardo/TinoDB-beta/releases)** page
(current version: **v2.0.0-beta.2**).

| System | File |
|---|---|
| **Windows 10/11 and Server (64-bit)** | `tinodb-v…-windows-x64-instalador.exe` (recommended; "instalador" = installer) or `…-windows-x64.zip` (portable) |
| Linux Debian/Ubuntu | `tinodb_…_amd64.deb` / `_arm64.deb` |
| Linux Red Hat/Fedora/Rocky/SUSE | `tinodb-…-1.x86_64.rpm` / `.aarch64.rpm` |
| Linux portable | `tinodb-v…-linux-x64.tar.gz` / `-linux-arm64.tar.gz` |
| macOS (portable, no service, unsupported) | `tinodb-v…-macos-arm64.tar.gz` / `-macos-x64.tar.gz` |

`SHA256SUMS.txt` on the same page lets you check the download was not altered:

```powershell
Get-FileHash .\tinodb-v2.0.0-beta.2-windows-x64-instalador.exe -Algorithm SHA256
```

## Install on Windows

1. Download `tinodb-v2.0.0-beta.2-windows-x64-instalador.exe` and run it.
2. The executable is **not digitally signed** yet. Windows shows
   *"Windows protected your PC"*: click **More info → Run anyway**.
3. Tick **Install as a service** (TinoDB starts with Windows and restarts by
   itself if it crashes) and, to use the terminal, **Add to PATH**. The
   installer screens are in Portuguese in this beta.
4. Open the console: **http://localhost:8467** (it can switch to English in
   the profile menu).
5. Power BI: *Get data → PostgreSQL database*, server `localhost:8466`,
   database = the catalog.

Step by step with screenshots: [Install and upgrade](https://lima-ricardo.github.io/TinoDB-beta/docs/en/instalacao.html) · never used a database? [First steps](https://lima-ricardo.github.io/TinoDB-beta/docs/en/usuario-primeiros-passos.html).

**Linux:** `sudo apt install ./tinodb_…_amd64.deb` or `sudo dnf install ./tinodb-…x86_64.rpm`
(`tinodb` service already enabled, data in `/var/lib/tinodb`).
**Portable (Windows, Linux, macOS):** extract and run `tino servir`.

## Where to start in the docs

| You are… | Start with |
|---|---|
| Never used a database | [First steps](https://lima-ricardo.github.io/TinoDB-beta/docs/en/usuario-primeiros-passos.html) |
| Analyst (Excel, Power BI) | [SQL queries](https://lima-ricardo.github.io/TinoDB-beta/docs/en/analista-sql.html) and [Power BI](https://lima-ricardo.github.io/TinoDB-beta/docs/en/analista-power-bi.html) |
| Developer | [Connect over the Postgres protocol](https://lima-ricardo.github.io/TinoDB-beta/docs/en/dev-conexao.html) and [HTTP API](https://lima-ricardo.github.io/TinoDB-beta/docs/en/dev-api-http.html) |
| Data engineer | [From JSON to star schema](https://lima-ricardo.github.io/TinoDB-beta/docs/en/eng-explore-parse.html) |
| DBA | [Service and configuration](https://lima-ricardo.github.io/TinoDB-beta/docs/en/dba-servico-config.html) |
| Want charts and dashboards | [Charts and dashboards](https://lima-ricardo.github.io/TinoDB-beta/docs/en/graficos-visao-geral.html) and the [lab example](https://lima-ricardo.github.io/TinoDB-beta/docs/en/graficos-exemplo-laboratorio.html) |
| Want to see it all working | [From JSON to star schema in 10 minutes](https://lima-ricardo.github.io/TinoDB-beta/docs/en/inicio-rapido.html) |

Also: [all commands (A–Z)](https://lima-ricardo.github.io/TinoDB-beta/docs/en/referencia-comandos.html) · [beta limitations](https://lima-ricardo.github.io/TinoDB-beta/docs/en/limitacoes.html) · [v2.0.0-beta.2 release notes](docs/NOTAS-2.0.0-beta.2.md#english) · sample data: [`exemplos/pedidos_api.ndjson`](exemplos/pedidos_api.ndjson) and [`exemplos/laboratorio`](exemplos/laboratorio/).

## Report a problem or suggest something

1. Run **`tino diagnostico`** (creates an installation report **without**
   passwords, keys or table data).
2. Open an **[issue](https://github.com/Lima-Ricardo/TinoDB-beta/issues/new/choose)**
   and pick the type: bug, installation problem, suggestion or question.
   English or Portuguese are both fine.
3. Tell us what you did, what you expected and what happened, and paste the report.

The repository is **public**: do not attach personal data, passwords or
confidential company information.
**Security** issue? Don't open an issue: use the
[private report](https://github.com/Lima-Ricardo/TinoDB-beta/security/advisories/new)
(see [SECURITY.md](SECURITY.md)).

## About the beta

- TinoDB beta is **free** to try and use, on as many computers as you like.
  The source code is **closed** during the beta; this repository holds the
  installers, the documentation and the reports.
- It is provided **as is, with no warranty**. Betas have bugs: **keep
  backups** (`BACKUP` and the automatic backups) and test before trusting it
  alone with important data.
- TinoDB runs **on your own computer or server** and **sends no** data,
  queries, metrics or telemetry to anyone. It doesn't check for updates by
  itself either: follow new versions with **Watch → Custom → Releases** on
  this repository.
- Do not redistribute or resell the installer or the executable without
  permission.
- New beta versions may change commands, screens and behavior; changes are
  listed in each version's release notes.
