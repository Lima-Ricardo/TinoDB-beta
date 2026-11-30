# Users, roles and security

> 📘 **Read on the website:** [Users, roles and security](https://lima-ricardo.github.io/TinoDB-beta/docs/en/dba-usuarios-seguranca.html) · [🇧🇷 Português](../pt/dba-usuarios-seguranca.md)

*Users and passwords, the four roles, permissions per catalog, section and table, row-level security (RLS), MFA, sensitive columns, auditing and API keys.*

## How sign-in starts

Until there are users, the database is open (for testing). **The first user created becomes DBA** and from then on the console and the connector ask for a username and password. The local terminal (`tino` on the server itself) keeps administrator access.

## Commands

```sql
CREATE USER 'joao@company.com' PASSWORD 'strong-pass-1'   -- 8+ characters, letters and numbers/symbols
ALTER USER 'joao@company.com' PASSWORD 'another-pass-2'   -- anyone can change their own
ALTER USER 'joao@company.com' ENABLE MFA                  -- DISABLE MFA turns it off
ALTER USER 'joao@company.com' UNLOCK                      -- unlock (DBA only)
DROP USER [IF EXISTS] 'joao@company.com'

GRANT ENGENHEIRO ON CATALOG vendas TO 'joao@company.com'  -- or ON ALL CATALOGS, ON SECTION c.s, ON TABLE c.s.t
GRANT LEITOR ON CATALOG vendas TO 'manager.b03@company.com' RLS BY filial = 3   -- only branch 3 rows
GRANT LEITOR ON CATALOG vendas TO 'board@company.com' REQUIRE MFA               -- only valid with MFA on
GRANT UNMASK ON TABLE vendas.cadastro.clientes TO 'audit@company.com'            -- sees SENSITIVE data unmasked
REVOKE ENGENHEIRO ON CATALOG vendas FROM 'joao@company.com'
SHOW USERS
SHOW GRANTS ['joao@company.com']
```

In the console: **Administration → Users** (create, grant roles with reach, RLS and MFA, unlock, delete).

![User and role administration](../../site/src/assets/img/en/users.jpg)

## Roles

Role names are in Portuguese: `LEITOR` = reader, `SERVICO` = service, `ENGENHEIRO` = engineer.

| Role | Can |
|---|---|
| `LEITOR` | Query (`SELECT`, `SHOW`, `DESCRIBE`, `EXPLORE`, `EXPORT`) in granted catalogs, with RLS and masking |
| `SERVICO` | Write only (`INSERT`): applications and integrations |
| `ENGENHEIRO` | Read, write, create tables, rules, measures and MVWs, import, `CANCEL`; drop only what **they** created; no `TRUNCATE` |
| `DBA` | Everything: users, `TRUNCATE`, dropping sections and catalogs, the `sys` catalog, backup, maintenance, monitoring |
| `UNMASK` | Add-on: see `SENSITIVE` columns unmasked (access is logged) |

Roles apply per catalog, section or table; a table granted alone doesn't open the rest of the catalog. The database **never runs without an active DBA**: a command that would remove the last DBA is refused.

## Row-level security (RLS)

`RLS BY condition` on `GRANT LEITOR` filters the rows the user sees:

- applies to tables that have the column;
- applies to facts linked by `REF` to a dimension that has the column (filtered through its records);
- unrelated tables appear in full;
- works on tables, views and MVWs, through the console, the API and tools (Power BI included).

## Passwords, lockout and MFA

| Item | How it works |
|---|---|
| Storage | **Argon2** hash; never shown in history, monitor or logs (`PASSWORD '***'`) |
| Connector | **SCRAM-SHA-256**: the password doesn't travel over the connection; only the verifier is stored. Unknown names get the same exchange (no user enumeration) |
| Policy | At least 8 characters, mixing letters with numbers or symbols |
| Lockout | 5 wrong attempts in a row lock the user for 15 minutes (console and connector) |
| MFA | `ENABLE MFA` shows the key (once) for Google/Microsoft Authenticator. Console: asks for the code. Tools: `password:123456`. For scheduled Power BI refresh, use a service account without MFA |

## Sensitive columns

```sql
ALTER RULES vendas.cadastro.clientes ALTER COLUMN cpf SET SENSITIVE
GRANT UNMASK ON TABLE vendas.cadastro.clientes TO 'audit@company.com'
```

The column appears masked (`***.***.*89-00`) to anyone without `UNMASK`, including in MVWs and views that copy it. Unmasked reads are logged in `sys.log.historico`.

## Auditing

```sql
SELECT * FROM sys.log.historico ORDER BY quando DESC       -- who did what, when and from where
```

Every command that changes the database, with user, origin (terminal, console, postgres, configuration) and result; **denied attempts too** (commands and sign-ins). In the console: **Administration → Audit**, with filters.

![Audit: sign-ins, changes and denied attempts](../../site/src/assets/img/pt/auditoria.jpg)

## API keys

The DBA sees and revokes everyone's keys: `SHOW TOKENS`, `DROP TOKEN name`, or **Administration → API keys**. Details in [HTTP API](dev-api-http.md).

## Data at rest

Backups are encrypted. For the live files (data folder), turn on OS encryption: **BitLocker** (Windows), **LUKS** (Linux) or **FileVault** (macOS). There is no Active Directory/LDAP/SSO integration in this beta.

---

← Previous: [Network and TLS](dba-rede-tls.md) · [Docs contents](README.md) · Next: [Backup, restore and clone](dba-backup.md) →
