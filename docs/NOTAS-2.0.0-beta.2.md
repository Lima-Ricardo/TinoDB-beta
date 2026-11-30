# TinoDB 2.0.0-beta.2

🇧🇷 [Português](#português) · 🇺🇸 [English](#english)

## 📘 Documentação · Documentation

**https://lima-ricardo.github.io/TinoDB-beta/**

| | Português | English |
|---|---|---|
| Manual por perfil · Docs by role | [Abrir](https://lima-ricardo.github.io/TinoDB-beta/docs/pt/introducao.html) | [Open](https://lima-ricardo.github.io/TinoDB-beta/docs/en/introducao.html) |
| Gráficos e dashboards · Charts and dashboards | [Guia](https://lima-ricardo.github.io/TinoDB-beta/docs/pt/graficos-visao-geral.html) | [Guide](https://lima-ricardo.github.io/TinoDB-beta/docs/en/graficos-visao-geral.html) |
| Exemplo do laboratório · Lab example | [Passo a passo](https://lima-ricardo.github.io/TinoDB-beta/docs/pt/graficos-exemplo-laboratorio.html) | [Step by step](https://lima-ricardo.github.io/TinoDB-beta/docs/en/graficos-exemplo-laboratorio.html) |
| Instalar · Install | [Instalar e atualizar](https://lima-ricardo.github.io/TinoDB-beta/docs/pt/instalacao.html) | [Install and upgrade](https://lima-ricardo.github.io/TinoDB-beta/docs/en/instalacao.html) |
| Limitações · Limitations | [Limitações da beta](https://lima-ricardo.github.io/TinoDB-beta/docs/pt/limitacoes.html) | [Beta limitations](https://lima-ricardo.github.io/TinoDB-beta/docs/en/limitacoes.html) |

## Downloads

| Sistema · System | Arquivo · File |
|---|---|
| **Windows 10/11 e Server (64 bits)** | `tinodb-v2.0.0-beta.2-windows-x64-instalador.exe` (recomendado · recommended) ou/or `.zip` (portátil · portable) |
| Linux Debian/Ubuntu | `tinodb_2.0.0-beta.2_amd64.deb` / `_arm64.deb` |
| Linux Red Hat/Fedora/Rocky/SUSE | `tinodb-2.0.0-beta.2-1.x86_64.rpm` / `.aarch64.rpm` |
| Linux portátil · portable | `tinodb-v2.0.0-beta.2-linux-x64.tar.gz` / `-linux-arm64.tar.gz` |
| macOS (portátil · portable) | `tinodb-v2.0.0-beta.2-macos-arm64.tar.gz` / `-macos-x64.tar.gz` |

`SHA256SUMS.txt` confere os arquivos · verifies the files.

---

## Português

Versão de correção da beta pública 2.0. Quem está na **2.0.0-beta.1** deve atualizar.

### Correção

- **Calendário automático depois de reiniciar.** Na beta.1, ao reabrir o banco (por exemplo, reiniciar o serviço ou o computador) sem que chegassem dados novos, as tabelas `<catálogo>.calendario.datas` não eram recriadas. Consultas com o calendário davam "tabela não existe", as MVWs que usam o calendário ficavam na versão anterior e a abertura mostrava "publicação inicial incompleta". Agora o calendário é refeito já na abertura, antes das MVWs.

### Atualizar

Rode o instalador (ou o pacote) da beta.2: o serviço é parado, o programa é trocado e o serviço volta. **Os dados não mudam de formato** (continua o formato 2) e dá para voltar para a beta.1 se precisar.

### Documentação nova

- Guia completo de **gráficos e dashboards** nativos e a página **"Você escolhe"**: visualização nativa, a sua ferramenta de BI ou as duas.
- Exemplo completo de um **laboratório de análises** fictício, com gerador de dados, script de carga e dashboard pronto para importar, em [`exemplos/laboratorio`](https://github.com/Lima-Ricardo/TinoDB-beta/tree/main/exemplos/laboratorio).

### Relatar um problema

1. Rode `tino diagnostico` (gera um relatório **sem** senhas, chaves nem dados).
2. Abra uma [issue](https://github.com/Lima-Ricardo/TinoDB-beta/issues/new/choose) com o que você fez, o que esperava, o que aconteceu e o relatório. O repositório é público: não anexe dados pessoais nem confidenciais.

---

## English

Bug-fix release of the 2.0 public beta. If you are on **2.0.0-beta.1**, please upgrade.

### Fix

- **Automatic calendar after a restart.** In beta.1, when the database reopened (for example after restarting the service or the computer) with no new data, the `<catalog>.calendario.datas` tables were not rebuilt. Calendar queries failed with "table does not exist", MVWs using the calendar stayed on their previous version, and startup showed "initial publication incomplete". The calendar is now rebuilt at startup, before the MVWs.

### Upgrade

Run the beta.2 installer (or package): the service stops, the program is replaced and the service starts again. **The data format does not change** (still format 2), so you can go back to beta.1 if needed.

### New documentation

- A full guide to native **charts and dashboards** and the **"Your choice"** page: native visualization, your BI tool, or both.
- A complete example of a fictitious **clinical lab**, with a data generator, a load script and a ready-to-import dashboard, in [`exemplos/laboratorio`](https://github.com/Lima-Ricardo/TinoDB-beta/tree/main/exemplos/laboratorio).

### Report a problem

1. Run `tino diagnostico` (it creates a report **without** passwords, keys or data).
2. Open an [issue](https://github.com/Lima-Ricardo/TinoDB-beta/issues/new/choose) with what you did, what you expected, what happened and the report. The repository is public: do not attach personal or confidential data.
