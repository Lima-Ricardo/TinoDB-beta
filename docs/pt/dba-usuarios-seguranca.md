# Usuários, papéis e segurança

> 📘 **Leia no site:** [Usuários, papéis e segurança](https://lima-ricardo.github.io/TinoDB-beta/docs/pt/dba-usuarios-seguranca.html) · [🇺🇸 English](../en/dba-usuarios-seguranca.md)

*Usuários e senhas, os quatro papéis, permissões por catálogo, seção e tabela, segurança por linha (RLS), MFA, colunas sensíveis, auditoria e chaves da API.*

## Como o login começa

Enquanto não houver usuários, o banco funciona aberto (para testes). **O primeiro usuário criado vira DBA** e, a partir dele, a interface e o conector pedem usuário e senha. O terminal local (`tino` no próprio servidor) continua com acesso de administrador.

## Comandos

```sql
CREATE USER 'joao@empresa.com' PASSWORD 'senha-forte-1'   -- 8+ caracteres, letras e números/símbolos
ALTER USER 'joao@empresa.com' PASSWORD 'outra-senha-2'    -- cada um pode trocar a própria
ALTER USER 'joao@empresa.com' ENABLE MFA                  -- DISABLE MFA desliga
ALTER USER 'joao@empresa.com' UNLOCK                      -- desbloqueia (só o DBA)
DROP USER [IF EXISTS] 'joao@empresa.com'

GRANT ENGENHEIRO ON CATALOG vendas TO 'joao@empresa.com'  -- ou ON ALL CATALOGS, ON SECTION c.s, ON TABLE c.s.t
GRANT LEITOR ON CATALOG vendas TO 'gerente.f03@empresa.com' RLS BY filial = 3   -- só as linhas da filial 3
GRANT LEITOR ON CATALOG vendas TO 'diretoria@empresa.com' REQUIRE MFA          -- só vale com MFA ligado
GRANT UNMASK ON TABLE vendas.cadastro.clientes TO 'auditoria@empresa.com'       -- vê dados SENSITIVE sem máscara
REVOKE ENGENHEIRO ON CATALOG vendas FROM 'joao@empresa.com'
SHOW USERS
SHOW GRANTS ['joao@empresa.com']
```

Pela interface: **Administração → Usuários** (criar, conceder papéis com alcance, RLS e MFA, desbloquear, apagar).

![Administração de usuários e papéis](../../site/src/assets/img/pt/usuarios.jpg)

## Papéis

| Papel | Pode |
|---|---|
| `LEITOR` | Consultar (`SELECT`, `SHOW`, `DESCRIBE`, `EXPLORE`, `EXPORT`) nos catálogos liberados, com RLS e máscara |
| `SERVICO` | Só gravar (`INSERT`): aplicações e integrações |
| `ENGENHEIRO` | Ler, gravar, criar tabelas, regras, medidas e MVWs, importar, `CANCEL`; apagar só o que **ele** criou; sem `TRUNCATE` |
| `DBA` | Tudo: usuários, `TRUNCATE`, apagar seção e catálogo, catálogo `sys`, backup, manutenção, monitoramento |
| `UNMASK` | Complemento: ver colunas `SENSITIVE` sem máscara (o acesso fica registrado) |

Papéis valem por catálogo, seção ou tabela; uma tabela liberada sozinha não abre o resto do catálogo. O banco **nunca fica sem um DBA ativo**: um comando que tiraria o último DBA é recusado.

## Segurança por linha (RLS)

`RLS BY condição` no `GRANT LEITOR` filtra as linhas que o usuário vê:

- vale nas tabelas que têm a coluna;
- vale nas fatos ligadas por `REF` a uma dimensão que tem a coluna (filtra pelos registros dela);
- tabelas sem relação aparecem inteiras;
- vale em tabelas, views e MVWs, pela interface, pela API e pelas ferramentas (Power BI incluso).

## Senhas, bloqueio e MFA

| Item | Como funciona |
|---|---|
| Armazenamento | Hash **Argon2**; nunca aparecem em históricos, monitor ou logs (`PASSWORD '***'`) |
| Conector | **SCRAM-SHA-256**: a senha não passa pela conexão; o banco guarda só o verificador. Nome inexistente recebe a mesma conversa (não revela quem existe) |
| Política | Pelo menos 8 caracteres, misturando letras com números ou símbolos |
| Bloqueio | 5 tentativas erradas seguidas bloqueiam por 15 minutos (interface e conector) |
| MFA | `ENABLE MFA` mostra a chave (uma vez) para o Google/Microsoft Authenticator. Interface: pede o código. Ferramentas: `senha:123456`. Para Power BI agendado, use conta de serviço sem MFA |

## Colunas sensíveis

```sql
ALTER RULES vendas.cadastro.clientes ALTER COLUMN cpf SET SENSITIVE
GRANT UNMASK ON TABLE vendas.cadastro.clientes TO 'auditoria@empresa.com'
```

A coluna aparece mascarada (`***.***.*89-00`) para quem não tem `UNMASK`, inclusive em MVWs e views que a copiam. Quem lê sem máscara fica registrado em `sys.log.historico`.

## Auditoria

```sql
SELECT * FROM sys.log.historico ORDER BY quando DESC       -- quem fez o quê, quando e de onde
```

Todo comando que muda o banco, com usuário, origem (terminal, interface, postgres, configuração) e resultado; **tentativas negadas também** (comandos e logins). Pela interface: **Administração → Auditoria**, com filtros.

![Auditoria: logins, mudanças e tentativas negadas](../../site/src/assets/img/pt/auditoria.jpg)

## Chaves da API

O DBA vê e revoga as chaves de todos: `SHOW TOKENS`, `DROP TOKEN nome`, ou **Administração → Chaves da API**. Detalhes em [API HTTP](dev-api-http.md).

## Dados em disco

Os backups são criptografados. Para os arquivos em uso (pasta de dados), ligue a criptografia do sistema: **BitLocker** (Windows), **LUKS** (Linux) ou **FileVault** (macOS). Não há integração com Active Directory/LDAP/SSO nesta beta.

---

← Anterior: [Rede e TLS](dba-rede-tls.md) · [Índice do manual](README.md) · Próximo: [Backup, restauração e cópia](dba-backup.md) →
