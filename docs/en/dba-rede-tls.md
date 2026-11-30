# Network and TLS

> 📘 **Read on the website:** [Network and TLS](https://lima-ricardo.github.io/TinoDB-beta/docs/en/dba-rede-tls.html) · [🇧🇷 Português](../pt/dba-rede-tls.md)

*Opening TinoDB to the network safely: network mode, mandatory TLS, local or company certificate, allow-list, first DBA and firewall.*

## Default: this computer only

By default TinoDB only accepts connections from `127.0.0.1`. That's the right mode for personal use and testing.

## Network mode

With `rede.endereco = "0.0.0.0"` (or the machine's IP), TinoDB enters **network mode**, with these automatic requirements:

| Requirement | Why |
|---|---|
| TLS is mandatory (TinoDB won't start with `tls.ligado = false`) | Passwords and data never travel in clear text |
| A connection from another machine without TLS is refused, with the reason | A misconfigured tool can't send a password in clear text |
| Console over **HTTPS** only (`https://server:8467`) | Console sign-in is encrypted too |
| The database must have users to start | Without users, anyone on the network would be an administrator |
| `rede.permitir` (optional) | Only the listed ranges can connect, on both ports |

```toml
[rede]
endereco = "0.0.0.0"
permitir = ["10.0.0.0/8"]
[tls]
nomes = ["bi-server", "10.0.5.20"]     # how clients reach the server
[primeiro_dba]
usuario = "dba@company.com"
senha_arquivo = "dba_password.txt"     # or the TINO_DBA_SENHA variable
```

The first DBA from the configuration is only created if the database has no users yet.

## Certificates

| Option | How |
|---|---|
| **Local authority** (default) | On first start, TinoDB creates a local certificate authority and the certificate for `localhost`, `127.0.0.1` and the `tls.nomes`, in the data folder's `tls` directory. The authority's key is not kept: nobody can issue other certificates with it |
| **Company certificate** | `tls.certificado` and `tls.chave` (PEM) in `tino.toml`, or `TINO_TLS_CERT` / `TINO_TLS_KEY` |
| Renew the local one | Delete the data folder's `tls` directory and restart (and trust the new `ca.crt` again) |
| Change `tls.nomes` | Creates a new authority, which must be trusted again |

For each Windows user to trust the local authority (no administrator needed):

```powershell
certutil -user -addstore Root C:\ProgramData\TinoDB\dados\tls\ca.crt
```

For the whole company, distribute `ca.crt` through Group Policy (GPO) as a trusted root authority.

## Firewall

Open only ports **8466** (connector) and **8467** (console and API), preferably only to the company network. Never expose TinoDB directly to the internet.

---

← Previous: [Service and configuration](dba-servico-config.md) · [Docs contents](README.md) · Next: [Users, roles and security](dba-usuarios-seguranca.md) →
