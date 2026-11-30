# Instalar e atualizar

> 📘 **Leia no site:** [Instalar e atualizar](https://lima-ricardo.github.io/TinoDB-beta/docs/pt/instalacao.html) · [🇺🇸 English](../en/instalacao.md)

*Como baixar, instalar e atualizar o TinoDB 2.0 no Windows, no Linux e no macOS, e onde fica cada coisa depois de instalado.*

## Baixar

Todos os arquivos estão na página da [beta v2.0.0-beta.2](https://github.com/Lima-Ricardo/TinoDB-beta/releases/tag/v2.0.0-beta.2). O arquivo `SHA256SUMS.txt` confere que o download não foi alterado.

| Sistema | Arquivo | Observação |
|---|---|---|
| **Windows 10/11 e Server (64 bits)** | `tinodb-v2.0.0-beta.2-windows-x64-instalador.exe` | Recomendado: instala como serviço |
| Windows portátil | `tinodb-v2.0.0-beta.2-windows-x64.zip` | Sem instalar; roda com `tino servir` |
| Debian / Ubuntu | `tinodb_2.0.0-beta.2_amd64.deb` ou `_arm64.deb` | Com serviço do systemd |
| Red Hat / Fedora / Rocky / SUSE | `tinodb-2.0.0-beta.2-1.x86_64.rpm` ou `.aarch64.rpm` | Com serviço do systemd |
| Linux portátil | `tinodb-v2.0.0-beta.2-linux-x64.tar.gz` ou `-linux-arm64.tar.gz` | Sem instalar |
| macOS | `tinodb-v2.0.0-beta.2-macos-arm64.tar.gz` ou `-macos-x64.tar.gz` | Só portátil, sem serviço e sem suporte oficial |

Para conferir o arquivo baixado no Windows:

```powershell
Get-FileHash .\tinodb-v2.0.0-beta.2-windows-x64-instalador.exe -Algorithm SHA256
```

Compare o resultado com a linha correspondente do `SHA256SUMS.txt`.

## Windows: instalador

1. Execute `tinodb-v2.0.0-beta.2-windows-x64-instalador.exe`.
2. O executável ainda não tem assinatura digital, então o Windows mostra **"O Windows protegeu o computador"**. Clique em **Mais informações → Executar assim mesmo**.
3. Aceite o pedido de administrador.
4. Marque **Instalar como serviço** (o TinoDB inicia com o Windows e volta sozinho se cair) e, se quiser usar o terminal em qualquer pasta, **Incluir no PATH**.
5. Conclua e abra **http://localhost:8467** no navegador.

| O quê | Onde fica |
|---|---|
| Programa | `C:\Program Files\TinoDB` |
| Dados | `C:\ProgramData\TinoDB\dados` (só sistema, administradores e o serviço acessam) |
| Configuração | `C:\ProgramData\TinoDB\tino.toml` |
| Log | `C:\ProgramData\TinoDB\logs\tinodb.log` |
| Serviço | `TinoDB` (Serviços do Windows), conta `NT SERVICE\TinoDB` |

**Desinstalar** (Configurações → Aplicativos) remove o programa e o serviço e **mantém** dados e configuração.

## Windows: portátil

1. Descompacte o `.zip` numa pasta (ex.: `C:\TinoDB`).
2. Abra o PowerShell nessa pasta e rode:

```powershell
.\tino.exe servir
```

Os dados ficam em `%LOCALAPPDATA%\TinoDB` (ou na pasta da variável `TINO_DADOS`).

## Linux: pacote

```bash
sudo apt install ./tinodb_2.0.0-beta.2_amd64.deb        # Debian, Ubuntu
sudo dnf install ./tinodb-2.0.0-beta.2-1.x86_64.rpm     # Red Hat, Fedora, Rocky
systemctl status tinodb
```

O pacote instala o executável em `/usr/bin/tino`, o serviço `tinodb` (já ligado), a configuração em `/etc/tinodb/tino.toml` e os dados em `/var/lib/tinodb`. O log fica no journal: `journalctl -u tinodb`. Remover o pacote para o serviço e **mantém** dados e configuração.

## Linux e macOS: portátil

```bash
tar -xzf tinodb-v2.0.0-beta.2-linux-x64.tar.gz
cd tinodb-v2.0.0-beta.2-linux-x64
./tino servir
```

No macOS, libere o executável sem assinatura na primeira vez:

```bash
xattr -d com.apple.quarantine tino
./tino servir
```

## Depois de instalar

| Para | Use |
|---|---|
| Interface | http://localhost:8467 |
| Power BI e ferramentas | servidor `localhost:8466` |
| Ver a versão | `tino --version` |
| Ver os modos e opções | `tino --help` |
| Ver a configuração em vigor | `tino config` |

> [!IMPORTANT]
> Enquanto não houver usuários cadastrados, o banco funciona aberto (como para testes). **O primeiro usuário criado vira DBA** e, a partir dele, a interface e o conector passam a pedir usuário e senha. Veja [Usuários, papéis e segurança](dba-usuarios-seguranca.md).

## Modos do executável

| Comando | O que faz |
|---|---|
| `tino` | Terminal interativo (`tino>`) + conector + interface |
| `tino servir` | Conector + interface, sem terminal (para deixar rodando) |
| `tino script.tsql` | Executa um script e sai |
| `tino config` / `tino config exemplo` / `tino config criar [caminho]` | Mostra a configuração, o modelo comentado ou grava um `tino.toml` |
| `tino servico instalar \| remover \| iniciar \| parar \| status` | Gerencia o serviço |
| `tino diagnostico` | Relatório da instalação para anexar a um problema |
| `tino --config <arquivo>` | Usa um `tino.toml` específico |

## Atualizar

Rode o instalador (ou o pacote) da versão nova: o serviço é parado, o programa trocado e o serviço volta. Os dados continuam.

- Na primeira abertura de uma pasta de versão anterior, o TinoDB faz uma **cópia de segurança** (`pre-migracao-f<n>-<data>` dentro da pasta de dados) e migra o formato.
- **Da 0.x para a 2.0:** a pasta passa ao formato 2 e a 0.2 deixa de abri-la. Faça um `BACKUP` antes. Detalhes em [Atualizar e resolver problemas](dba-atualizacao-problemas.md).

---

← Anterior: [Você escolhe: um banco que não impõe](voce-escolhe.md) · [Índice do manual](README.md) · Próximo: [Do JSON à estrela em 10 minutos](inicio-rapido.md) →
