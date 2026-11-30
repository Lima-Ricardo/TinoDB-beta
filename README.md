🇧🇷 **Português** · [🇺🇸 English](README.en.md)

# TinoDB 2.0 · beta pública

> **Grava como NoSQL, consulta como estrela.**

## 📘 Documentação: https://lima-ricardo.github.io/TinoDB-beta/

| | Português | English |
|---|---|---|
| 🌐 Site (landing, download e manual com busca) | [Abrir o site](https://lima-ricardo.github.io/TinoDB-beta/) | [Open the website](https://lima-ricardo.github.io/TinoDB-beta/en/index.html) |
| 📖 Manual completo, por perfil | [Manual no site](https://lima-ricardo.github.io/TinoDB-beta/docs/pt/introducao.html) | [Docs on the website](https://lima-ricardo.github.io/TinoDB-beta/docs/en/introducao.html) |
| 📄 O mesmo manual aqui no repositório | [docs/pt](docs/pt/README.md) | [docs/en](docs/en/README.md) |

O manual é organizado por perfil (**usuário geral**, **analista de dados**, **desenvolvedor**, **engenheiro de dados** e **DBA**) e explica cada funcionalidade com o que ela é, para que serve, a sintaxe e exemplos, com telas do produto.

### 📊 Gráficos nativos ou a sua ferramenta de BI: você escolhe

O TinoDB **não impõe** um caminho. Ele traz **gráficos e dashboards nativos** (indicadores, barras, linhas, pizza, tabelas, páginas, tema, modo TV e agenda), sem instalar nada e sem licença, **e** um conector PostgreSQL para o Power BI, o Excel ou a ferramenta de dataviz que você já usa. Os dois caminhos leem os mesmos dados, com as mesmas medidas e permissões.

![Dashboard nativo do TinoDB com dados fictícios de um laboratório](site/src/assets/img/pt/lab-visao-geral.jpg)

- [Você escolhe: um banco que não impõe](https://lima-ricardo.github.io/TinoDB-beta/docs/pt/voce-escolhe.html)
- [Guia de gráficos e dashboards](https://lima-ricardo.github.io/TinoDB-beta/docs/pt/graficos-visao-geral.html)
- [Exemplo completo: laboratório de análises](https://lima-ricardo.github.io/TinoDB-beta/docs/pt/graficos-exemplo-laboratorio.html) · arquivos em [`exemplos/laboratorio`](exemplos/laboratorio/)

---

O TinoDB é um banco de dados que recebe **JSON** das suas aplicações e APIs do
jeito que elas já mandam, e entrega os mesmos dados ao analítico já
organizados em **fato e dimensão** (modelo Kimball), consultáveis com SQL e
prontos para o **Power BI**, que monta a estrela sozinho. Um executável só,
com interface web, sem pipeline de ETL no meio.

Esta é a **beta pública da versão 2.0**. Ela é gratuita e existe para você
testar e **nos contar o que encontrar** nas [Issues](https://github.com/Lima-Ricardo/TinoDB-beta/issues/new/choose).

## Baixar

Os downloads ficam na página
**[Releases](https://github.com/Lima-Ricardo/TinoDB-beta/releases)**
(versão atual: **v2.0.0-beta.2**).

| Sistema | Arquivo |
|---|---|
| **Windows 10/11 e Server (64 bits)** | `tinodb-v…-windows-x64-instalador.exe` (recomendado) ou `…-windows-x64.zip` (portátil) |
| Linux Debian/Ubuntu | `tinodb_…_amd64.deb` / `_arm64.deb` |
| Linux Red Hat/Fedora/Rocky/SUSE | `tinodb-…-1.x86_64.rpm` / `.aarch64.rpm` |
| Linux portátil | `tinodb-v…-linux-x64.tar.gz` / `-linux-arm64.tar.gz` |
| macOS (portátil, sem serviço, sem suporte) | `tinodb-v…-macos-arm64.tar.gz` / `-macos-x64.tar.gz` |

O arquivo `SHA256SUMS.txt` da mesma página confere que o download não foi alterado:

```powershell
Get-FileHash .\tinodb-v2.0.0-beta.2-windows-x64-instalador.exe -Algorithm SHA256
```

## Instalar no Windows

1. Baixe `tinodb-v2.0.0-beta.2-windows-x64-instalador.exe` e execute.
2. O executável ainda **não tem assinatura digital**. O Windows mostra
   *"O Windows protegeu o computador"*: clique em **Mais informações →
   Executar assim mesmo**.
3. Marque **Instalar como serviço** (o TinoDB inicia com o Windows e volta
   sozinho se cair) e, se quiser usar o terminal, **Incluir no PATH**.
4. Abra a interface: **http://localhost:8467**
5. Power BI: *Obter dados → Banco de dados PostgreSQL*, servidor
   `localhost:8466`, banco = o catálogo.

Passo a passo com telas: [Instalar e atualizar](https://lima-ricardo.github.io/TinoDB-beta/docs/pt/instalacao.html) · para quem nunca usou um banco: [Primeiros passos](https://lima-ricardo.github.io/TinoDB-beta/docs/pt/usuario-primeiros-passos.html).

**Linux:** `sudo apt install ./tinodb_…_amd64.deb` ou `sudo dnf install ./tinodb-…x86_64.rpm`
(serviço `tinodb` já ligado, dados em `/var/lib/tinodb`).
**Portátil (Windows, Linux, macOS):** descompacte e rode `tino servir`.

## Por onde começar no manual

| Você é… | Comece por |
|---|---|
| Nunca usou um banco de dados | [Primeiros passos](https://lima-ricardo.github.io/TinoDB-beta/docs/pt/usuario-primeiros-passos.html) |
| Analista (Excel, Power BI) | [Consultas SQL](https://lima-ricardo.github.io/TinoDB-beta/docs/pt/analista-sql.html) e [Power BI](https://lima-ricardo.github.io/TinoDB-beta/docs/pt/analista-power-bi.html) |
| Desenvolvedor | [Conectar pelo protocolo Postgres](https://lima-ricardo.github.io/TinoDB-beta/docs/pt/dev-conexao.html) e [API HTTP](https://lima-ricardo.github.io/TinoDB-beta/docs/pt/dev-api-http.html) |
| Engenheiro de dados | [Do JSON à estrela](https://lima-ricardo.github.io/TinoDB-beta/docs/pt/eng-explore-parse.html) |
| DBA | [Serviço e configuração](https://lima-ricardo.github.io/TinoDB-beta/docs/pt/dba-servico-config.html) |
| Quer gráficos e dashboards | [Gráficos e dashboards](https://lima-ricardo.github.io/TinoDB-beta/docs/pt/graficos-visao-geral.html) e o [exemplo do laboratório](https://lima-ricardo.github.io/TinoDB-beta/docs/pt/graficos-exemplo-laboratorio.html) |
| Quer ver tudo funcionando | [Do JSON à estrela em 10 minutos](https://lima-ricardo.github.io/TinoDB-beta/docs/pt/inicio-rapido.html) |

Também: [todos os comandos (A–Z)](https://lima-ricardo.github.io/TinoDB-beta/docs/pt/referencia-comandos.html) · [limitações da beta](https://lima-ricardo.github.io/TinoDB-beta/docs/pt/limitacoes.html) · [notas da v2.0.0-beta.2](docs/NOTAS-2.0.0-beta.2.md) · dados de exemplo: [`exemplos/pedidos_api.ndjson`](exemplos/pedidos_api.ndjson) e [`exemplos/laboratorio`](exemplos/laboratorio/).

## Relatar um problema ou sugerir

1. Rode **`tino diagnostico`** (gera um relatório da instalação **sem**
   senhas, chaves nem dados das tabelas).
2. Abra uma **[issue](https://github.com/Lima-Ricardo/TinoDB-beta/issues/new/choose)**
   e escolha o tipo: problema, problema na instalação, sugestão ou dúvida.
   Pode escrever em português ou em inglês.
3. Conte o que fez, o que esperava e o que aconteceu, e cole o relatório.

O repositório é **público**: não anexe dados pessoais, senhas nem
informações confidenciais da sua empresa.
Falha de **segurança**? Não abra issue: use o
[relato privado](https://github.com/Lima-Ricardo/TinoDB-beta/security/advisories/new)
(veja [SECURITY.md](SECURITY.md)).

## Aviso da beta

- O TinoDB beta é **gratuito** para testar e usar, em quantos computadores
  você quiser. O código é **fechado** durante a beta; este repositório tem
  os instaladores, a documentação e os relatos.
- É fornecido **no estado em que se encontra, sem garantia**. Betas têm
  defeitos: **faça backup** (`BACKUP` e os backups automáticos) e teste antes
  de confiar dados importantes só a ele.
- O TinoDB roda **no seu computador ou servidor** e **não envia** dados,
  consultas, métricas nem telemetria para ninguém. Ele também não procura
  atualizações sozinho: acompanhe as versões novas pelo botão **Watch →
  Custom → Releases** deste repositório.
- Não redistribua nem revenda o instalador ou o executável sem autorização.
- Versões novas da beta podem mudar comandos, telas e comportamentos; as
  mudanças ficam nas notas de cada versão.
