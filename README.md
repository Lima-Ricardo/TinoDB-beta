# TinoDB 2.0 · beta pública

> **Grava como NoSQL, consulta como estrela.**

O TinoDB é um banco de dados que recebe **JSON** das suas aplicações e APIs do
jeito que elas já mandam, e entrega os mesmos dados ao analítico já
organizados em **fato e dimensão** (modelo Kimball), consultáveis com SQL e
prontos para o **Power BI**, que monta a estrela sozinho. Um executável só,
com interface web, sem pipeline de ETL no meio.

Esta é a **beta pública da versão 2.0**. Ela é gratuita e existe para você
testar e **nos contar o que encontrar** nas [Issues](https://github.com/Lima-Ricardo/TinoDB-beta/issues/new/choose).

📘 **Site e manual completo (português e inglês):** https://lima-ricardo.github.io/TinoDB-beta/
— guias por perfil (usuário, analista, desenvolvedor, engenheiro de dados e DBA), todos os comandos com sintaxe e exemplos.

## Baixar

Os downloads ficam na página
**[Releases](https://github.com/Lima-Ricardo/TinoDB-beta/releases)**
(versão atual: **v2.0.0-beta.1**).

| Sistema | Arquivo |
|---|---|
| **Windows 10/11 e Server (64 bits)** | `tinodb-v…-windows-x64-instalador.exe` (recomendado) ou `…-windows-x64.zip` (portátil) |
| Linux Debian/Ubuntu | `tinodb_…_amd64.deb` / `_arm64.deb` |
| Linux Red Hat/Fedora/Rocky/SUSE | `tinodb-…-1.x86_64.rpm` / `.aarch64.rpm` |
| Linux portátil | `tinodb-v…-linux-x64.tar.gz` / `-linux-arm64.tar.gz` |
| macOS (portátil, sem serviço, sem suporte) | `tinodb-v…-macos-arm64.tar.gz` / `-macos-x64.tar.gz` |

O arquivo `SHA256SUMS.txt` da mesma página confere que o download não foi alterado:

```powershell
Get-FileHash .\tinodb-v2.0.0-beta.1-windows-x64-instalador.exe -Algorithm SHA256
```

## Instalar no Windows

1. Baixe `tinodb-v2.0.0-beta.1-windows-x64-instalador.exe` e execute.
2. O executável ainda **não tem assinatura digital**. O Windows mostra
   *"O Windows protegeu o computador"*: clique em **Mais informações →
   Executar assim mesmo**.
3. Marque **Instalar como serviço** (o TinoDB inicia com o Windows e volta
   sozinho se cair) e, se quiser usar o terminal, **Incluir no PATH**.
4. Abra a interface: **http://localhost:8467**
5. Power BI: *Obter dados → Banco de dados PostgreSQL*, servidor
   `localhost:8466`, banco = o catálogo.

Onde fica cada coisa: programa em `C:\Program Files\TinoDB`; dados,
configuração e logs em `C:\ProgramData\TinoDB`. **Atualizar** = rodar o
instalador da versão nova (os dados ficam). **Desinstalar** (Configurações →
Aplicativos) remove o programa e o serviço e mantém os dados.

**Linux:** `sudo apt install ./tinodb_…_amd64.deb` ou `sudo dnf install ./tinodb-…x86_64.rpm`
(serviço `tinodb` já ligado, dados em `/var/lib/tinodb`).
**Portátil (Windows, Linux, macOS):** descompacte e rode `tino servir`.

## Primeiros passos

- **[Manual completo no site](https://lima-ricardo.github.io/TinoDB-beta/docs/pt/introducao.html)** ([English](https://lima-ricardo.github.io/TinoDB-beta/docs/en/introducao.html)): o guia com tudo, por perfil, com telas e exemplos.
- **[Comece aqui](docs/COMECE-AQUI.md)**: do JSON à estrela em 5 minutos.
- Guias: [analista](docs/GUIA-ANALISTA.md) (Excel, Power BI) ·
  [DBA](docs/GUIA-DBA.md) (instalar, proteger, backup) ·
  [desenvolvedor](docs/GUIA-DESENVOLVEDOR.md) (API, regras de modelagem).
- [Referência completa](docs/REFERENCIA.md): comandos, configuração, API, Power BI.
- [Limitações conhecidas](docs/LIMITACOES.md): leia antes de pôr dados importantes.
- [Notas da v2.0.0-beta.1](docs/NOTAS-2.0.0-beta.1.md): novidades e como atualizar da 0.x.
- Dados de exemplo: [`exemplos/pedidos_api.ndjson`](exemplos/pedidos_api.ndjson).

## Relatar um problema ou sugerir

1. Rode **`tino diagnostico`** (gera um relatório da instalação **sem**
   senhas, chaves nem dados das tabelas).
2. Abra uma **[issue](https://github.com/Lima-Ricardo/TinoDB-beta/issues/new/choose)**
   e escolha o tipo: problema, problema na instalação, sugestão ou dúvida.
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
