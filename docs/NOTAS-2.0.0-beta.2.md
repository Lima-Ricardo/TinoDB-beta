# TinoDB 2.0.0-beta.2

🇧🇷 [Português](#português) · 🇺🇸 [English](#english)

## 📘 Documentação · Documentation

**https://lima-ricardo.github.io/TinoDB-beta/**

| | Português | English |
|---|---|---|
| Manual por perfil · Docs by role | [Abrir](https://lima-ricardo.github.io/TinoDB-beta/docs/pt/introducao.html) | [Open](https://lima-ricardo.github.io/TinoDB-beta/docs/en/introducao.html) |
| Instalar · Install | [Instalar e atualizar](https://lima-ricardo.github.io/TinoDB-beta/docs/pt/instalacao.html) | [Install and upgrade](https://lima-ricardo.github.io/TinoDB-beta/docs/en/instalacao.html) |
| Nunca usou um banco · Never used a database | [Primeiros passos](https://lima-ricardo.github.io/TinoDB-beta/docs/pt/usuario-primeiros-passos.html) | [First steps](https://lima-ricardo.github.io/TinoDB-beta/docs/en/usuario-primeiros-passos.html) |
| Gráficos e dashboards · Charts and dashboards | [Guia](https://lima-ricardo.github.io/TinoDB-beta/docs/pt/graficos-visao-geral.html) | [Guide](https://lima-ricardo.github.io/TinoDB-beta/docs/en/graficos-visao-geral.html) |
| Exemplo do laboratório · Lab example | [Passo a passo](https://lima-ricardo.github.io/TinoDB-beta/docs/pt/graficos-exemplo-laboratorio.html) | [Step by step](https://lima-ricardo.github.io/TinoDB-beta/docs/en/graficos-exemplo-laboratorio.html) |
| Todos os comandos · All commands | [Referência A–Z](https://lima-ricardo.github.io/TinoDB-beta/docs/pt/referencia-comandos.html) | [A–Z reference](https://lima-ricardo.github.io/TinoDB-beta/docs/en/referencia-comandos.html) |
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

**Beta pública do TinoDB 2.0.** Grava como NoSQL, consulta como estrela: as
aplicações mandam JSON, o TinoDB separa o cadastro (dimensões) do movimento
(fatos) pelas regras que você escreve uma vez, e o Power BI, o Excel, o SQL ou
os dashboards nativos encontram tudo pronto e relacionado.

> É uma **beta**: teste antes de confiar dados importantes só a ela e mantenha
> o backup ligado. Relate o que encontrar em
> [Issues](https://github.com/Lima-Ricardo/TinoDB-beta/issues/new/choose).

**Windows:** o executável ainda não tem assinatura digital. Na primeira vez o
Windows mostra *"O Windows protegeu o computador"*: clique em
**Mais informações → Executar assim mesmo**.

> Se você instalou a prévia **2.0.0-beta.1**, rode o instalador desta versão:
> ela substitui a anterior, mantém os dados e corrige o calendário automático
> (`<catálogo>.calendario.datas`), que não era recriado ao reabrir o banco sem
> dados novos.

### Novidades da 2.0

**Menos disco no motor de gravação (ZSTD).** O motor de gravação (LSM) passa a
comprimir com ZSTD os dados que já saíram da memória e foram compactados (os
mais recentes continuam em LZ4, mais rápido). Medido com 200 mil pedidos de
API: depois da compactação, as tabelas do motor de gravação ocuparam **42%
menos** (188 MB → 110 MB), com a mesma velocidade de gravação. A redução
aparece aos poucos, conforme o banco compacta; `OPTIMIZE` ou `VACUUM` antecipam.

**Mais robustez:**
- `MERGE` e `COPY … ON_ERROR stop` aplicam tudo numa transação só: ou entra
  tudo (inclusive as linhas geradas pelas regras), ou nada.
- `RESTORE` testa o backup numa cópia antes de mexer no banco e guarda um
  ponto de recuperação cifrado; uma restauração interrompida bloqueia o banco
  em vez de deixá-lo pela metade.
- Encerramento ordenado: o servidor para de aceitar conexões, espera os
  comandos em andamento e só então grava tudo e fecha.
- Arquivos do analítico em uso por uma consulta só são apagados quando ela termina.
- Memória das consultas respeita o limite do contêiner (Docker/cgroups).
- A rota de saúde responde 503 quando o banco precisa de recuperação ou está desligando.
- O calendário automático é refeito na abertura do banco, antes das MVWs que o usam.

**Documentação nova:**
- Guia completo de **gráficos e dashboards** nativos e a página **"Você escolhe"**:
  visualização nativa, a sua ferramenta de BI ou as duas.
- Exemplo completo de um **laboratório de análises** fictício, com gerador de
  dados, script de carga e dashboard pronto para importar, em
  [`exemplos/laboratorio`](https://github.com/Lima-Ricardo/TinoDB-beta/tree/main/exemplos/laboratorio).

### Atualizando da 0.1 ou 0.2

Rode o instalador (ou o pacote) da 2.0: o serviço é parado, o programa é
trocado e o serviço volta. Os dados continuam onde estavam.

- Na primeira abertura, o TinoDB faz uma **cópia de segurança** da pasta do
  motor de gravação (`pre-migracao-f1-…`, dentro da pasta de dados) e marca os
  dados como **formato 2**. Nada é convertido: os arquivos antigos continuam
  legíveis. Precisa de espaço livre do tamanho da pasta `lsm`.
- **Não dá para voltar para a 0.2 depois de abrir com a 2.0** (ela recusa a
  pasta, sem mexer em nada). Para voltar: restaure a cópia `pre-migracao-…`
  (o que foi gravado depois dela se perde) ou um `BACKUP` feito antes.
- Recomendado: `BACKUP` antes de atualizar.

### Relatar um problema

1. Rode `tino diagnostico` (gera um relatório **sem** senhas, chaves nem dados).
2. Abra uma [issue](https://github.com/Lima-Ricardo/TinoDB-beta/issues/new/choose)
   com o que você fez, o que esperava, o que aconteceu e o relatório.
   O repositório é público: não anexe dados pessoais nem confidenciais.

---

## English

**TinoDB 2.0 public beta.** Write like NoSQL, query like a star schema:
applications send JSON, TinoDB separates master data (dimensions) from
activity (facts) through rules you write once, and Power BI, Excel, SQL or the
native dashboards find everything ready and related.

> This is a **beta**: test before trusting it alone with important data and
> keep backups on. Report what you find in
> [Issues](https://github.com/Lima-Ricardo/TinoDB-beta/issues/new/choose).

**Windows:** the executable is not digitally signed yet. The first time,
Windows shows *"Windows protected your PC"*: click **More info → Run anyway**.
The installer screens are in Portuguese in this beta; the web console can
switch to English.

> If you installed the **2.0.0-beta.1** preview, run this version's installer:
> it replaces the previous one, keeps your data and fixes the automatic
> calendar (`<catalog>.calendario.datas`), which was not rebuilt when the
> database reopened with no new data.

### What's new in 2.0

**Less disk in the write engine (ZSTD).** The write engine (LSM) now
compresses data that has left memory and been compacted with ZSTD (the most
recent data stays in LZ4, which is faster). Measured with 200,000 API orders:
after compaction, the write engine's tables took **42% less** space
(188 MB → 110 MB), with the same write throughput. The reduction appears
gradually as the database compacts; `OPTIMIZE` or `VACUUM` bring it forward.

**More robustness:**
- `MERGE` and `COPY … ON_ERROR stop` apply everything in a single
  transaction: either everything goes in (including rule-generated rows), or
  nothing does.
- `RESTORE` tests the backup in a copy before touching the database and keeps
  an encrypted recovery checkpoint; an interrupted restore locks the database
  instead of leaving it half done.
- Orderly shutdown: the server stops accepting connections, waits for running
  commands, then syncs everything and exits.
- Analytics files in use by a query are only deleted once it finishes.
- Query memory respects container limits (Docker/cgroups).
- The health route answers 503 when the database needs recovery or is shutting down.
- The automatic calendar is rebuilt when the database opens, before the MVWs that use it.

**New documentation:**
- A full guide to native **charts and dashboards** and the **"Your choice"**
  page: native visualization, your BI tool, or both.
- A complete example of a fictitious **clinical lab**, with a data generator,
  a load script and a ready-to-import dashboard, in
  [`exemplos/laboratorio`](https://github.com/Lima-Ricardo/TinoDB-beta/tree/main/exemplos/laboratorio).

### Upgrading from 0.1 or 0.2

Run the 2.0 installer (or package): the service is stopped, the program
replaced and the service started again. Your data stays where it was.

- On first start, TinoDB makes a **safety copy** of the write engine folder
  (`pre-migracao-f1-…`, inside the data folder) and marks the data as
  **format 2**. Nothing is converted: old files remain readable. It needs free
  space equal to the size of the `lsm` folder.
- **You cannot go back to 0.2 after opening with 2.0** (it refuses the
  folder, touching nothing). To go back: restore the `pre-migracao-…` copy
  (anything written after it is lost) or a `BACKUP` taken before.
- Recommended: run a `BACKUP` before upgrading.

### Report a problem

1. Run `tino diagnostico` (creates a report **without** passwords, keys or data).
2. Open an [issue](https://github.com/Lima-Ricardo/TinoDB-beta/issues/new/choose)
   with what you did, what you expected, what happened, and the report.
   The repository is public: do not attach personal or confidential data.
