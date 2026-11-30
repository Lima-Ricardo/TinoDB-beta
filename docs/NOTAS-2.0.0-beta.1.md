# TinoDB 2.0.0-beta.1

**Beta pública do TinoDB 2.0.** Grava como NoSQL, consulta como estrela: as
aplicações mandam JSON, o TinoDB separa o cadastro (dimensões) do movimento
(fatos) pelas regras que você escreve uma vez, e o Power BI, o Excel ou o SQL
encontram tudo pronto e relacionado.

> É uma **beta**: teste antes de confiar dados importantes só a ela e mantenha
> o backup ligado. Relate o que encontrar em
> [Issues](https://github.com/Lima-Ricardo/TinoDB-beta/issues/new/choose).

## 📘 Documentação

**Site e manual completo:** https://lima-ricardo.github.io/TinoDB-beta/

| | Português | English |
|---|---|---|
| Manual (por perfil: usuário, analista, desenvolvedor, engenheiro, DBA) | [Abrir](https://lima-ricardo.github.io/TinoDB-beta/docs/pt/introducao.html) | [Open](https://lima-ricardo.github.io/TinoDB-beta/docs/en/introducao.html) |
| Instalar passo a passo | [Instalar e atualizar](https://lima-ricardo.github.io/TinoDB-beta/docs/pt/instalacao.html) | [Install and upgrade](https://lima-ricardo.github.io/TinoDB-beta/docs/en/instalacao.html) |
| Para quem nunca usou um banco | [Primeiros passos](https://lima-ricardo.github.io/TinoDB-beta/docs/pt/usuario-primeiros-passos.html) | [First steps](https://lima-ricardo.github.io/TinoDB-beta/docs/en/usuario-primeiros-passos.html) |
| Todos os comandos | [Referência A–Z](https://lima-ricardo.github.io/TinoDB-beta/docs/pt/referencia-comandos.html) | [A–Z reference](https://lima-ricardo.github.io/TinoDB-beta/docs/en/referencia-comandos.html) |

## Downloads

| Sistema | Arquivo |
|---|---|
| **Windows 10/11 e Server (64 bits)** | `tinodb-v2.0.0-beta.1-windows-x64-instalador.exe` (recomendado: instala como serviço) ou o `.zip` portátil |
| Linux Debian/Ubuntu | `tinodb_2.0.0-beta.1_amd64.deb` / `_arm64.deb` |
| Linux Red Hat/Fedora/Rocky/SUSE | `tinodb-2.0.0-beta.1-1.x86_64.rpm` / `.aarch64.rpm` |
| Linux portátil | `tinodb-v2.0.0-beta.1-linux-x64.tar.gz` / `-linux-arm64.tar.gz` |
| macOS (portátil, sem serviço) | `tinodb-v2.0.0-beta.1-macos-arm64.tar.gz` / `-macos-x64.tar.gz` |

`SHA256SUMS.txt` confere que o arquivo baixado não foi alterado.

**Windows:** o executável ainda não tem assinatura digital. Na primeira vez o
Windows mostra *"O Windows protegeu o computador"*: clique em
**Mais informações → Executar assim mesmo**.

## Novidades da 2.0

### Menos disco no motor de gravação (ZSTD)
O motor de gravação (LSM) passa a comprimir com **ZSTD** os dados que já
saíram da memória e foram compactados (os mais recentes continuam em LZ4,
mais rápido). Medido com 200 mil pedidos de API: depois da compactação, as
tabelas do motor de gravação ocuparam **42% menos** (188 MB → 110 MB), com a
mesma velocidade de gravação. A redução aparece aos poucos, conforme o banco
compacta; `OPTIMIZE` ou `VACUUM` antecipam.

### Mais robustez
- `MERGE` e `COPY … ON_ERROR stop` aplicam tudo numa transação só: ou entra
  tudo (inclusive as linhas geradas pelas regras), ou nada.
- `RESTORE` testa o backup numa cópia antes de mexer no banco e guarda um
  ponto de recuperação cifrado; uma restauração interrompida bloqueia o banco
  em vez de deixá-lo pela metade.
- Encerramento ordenado: o servidor para de aceitar conexões, espera os
  comandos em andamento e só então grava tudo e fecha.
- Arquivos do analítico em uso por uma consulta só são apagados quando ela termina.
- Memória das consultas respeita o limite do contêiner (Docker/cgroups).
- `/health` responde 503 quando o banco precisa de recuperação ou está desligando.

## Atualizando da 0.1 ou 0.2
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

## Antes de usar
- [Comece aqui](https://github.com/Lima-Ricardo/TinoDB-beta/blob/main/docs/COMECE-AQUI.md)
- [Limitações conhecidas](https://github.com/Lima-Ricardo/TinoDB-beta/blob/main/docs/LIMITACOES.md)

## Relatar um problema
1. Rode `tino diagnostico` (gera um relatório **sem** senhas, chaves nem dados).
2. Abra uma [issue](https://github.com/Lima-Ricardo/TinoDB-beta/issues/new/choose)
   com o que você fez, o que esperava, o que aconteceu e o relatório.
   O repositório é público: não anexe dados pessoais nem confidenciais.
