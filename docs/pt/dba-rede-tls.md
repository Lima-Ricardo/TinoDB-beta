# Rede e TLS

> 📘 **Leia no site:** [Rede e TLS](https://lima-ricardo.github.io/TinoDB-beta/docs/pt/dba-rede-tls.html) · [🇺🇸 English](../en/dba-rede-tls.md)

*Abrir o TinoDB para a rede com segurança: modo rede, TLS obrigatório, certificado local ou da empresa, lista de endereços permitidos, primeiro DBA e firewall.*

## Padrão: só o próprio computador

Por padrão o TinoDB só aceita conexões de `127.0.0.1`. É o modo certo para uso pessoal e testes.

## Modo rede

Com `rede.endereco = "0.0.0.0"` (ou o IP da máquina), o TinoDB entra no **modo rede**, com estas exigências automáticas:

| Exigência | Por quê |
|---|---|
| TLS obrigatório (o TinoDB não abre com `tls.ligado = false`) | Senha e dados nunca passam abertos pela rede |
| Conexão de outra máquina sem TLS é recusada, com o motivo | Ferramenta mal configurada não manda senha em texto |
| Interface só por **HTTPS** (`https://servidor:8467`) | O login da interface também é cifrado |
| O banco precisa ter usuários para abrir | Sem usuários, qualquer um na rede entraria como administrador |
| `rede.permitir` (opcional) | Só as faixas listadas conectam, nas duas portas |

```toml
[rede]
endereco = "0.0.0.0"
permitir = ["10.0.0.0/8"]
[tls]
nomes = ["servidor-bi", "10.0.5.20"]   # como os clientes chamam o servidor
[primeiro_dba]
usuario = "dba@empresa.com"
senha_arquivo = "senha_dba.txt"        # ou a variável TINO_DBA_SENHA
```

O primeiro DBA da configuração só é criado se o banco ainda não tiver usuários.

## Certificados

| Opção | Como |
|---|---|
| **Autoridade local** (padrão) | Na primeira abertura, o TinoDB cria uma autoridade certificadora local e o certificado para `localhost`, `127.0.0.1` e os `tls.nomes`, na pasta `tls` dos dados. A chave da autoridade não é guardada: ninguém emite outros certificados com ela |
| **Certificado da empresa** | `tls.certificado` e `tls.chave` (PEM) no `tino.toml`, ou `TINO_TLS_CERT` / `TINO_TLS_KEY` |
| Renovar o local | Apague a pasta `tls` dos dados e reabra (e confie de novo no novo `ca.crt`) |
| Mudar `tls.nomes` | Cria uma nova autoridade, que precisa ser confiada de novo |

Para cada usuário do Windows confiar na autoridade local (sem administrador):

```powershell
certutil -user -addstore Root C:\ProgramData\TinoDB\dados\tls\ca.crt
```

Para a empresa toda, distribua o `ca.crt` por política de grupo (GPO) como autoridade raiz confiável.

## Firewall

Libere só as portas **8466** (conector) e **8467** (interface e API), de preferência só para a rede da empresa. Nunca exponha o TinoDB diretamente na internet.

---

← Anterior: [Serviço e configuração](dba-servico-config.md) · [Índice do manual](README.md) · Próximo: [Usuários, papéis e segurança](dba-usuarios-seguranca.md) →
