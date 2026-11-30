# HTTP API

> 📘 **Read on the website:** [HTTP API](https://lima-ricardo.github.io/TinoDB-beta/docs/en/dev-api-http.html) · [🇧🇷 Português](../pt/dev-api-http.md)

*Write to and query TinoDB over HTTP with scoped, expiring keys (tokens): creating keys, routes, formats, errors, limits and examples in curl, Python and JavaScript.*

## When to use it

For applications that don't want a PostgreSQL driver: webhooks, serverless functions, IoT collectors, integrations in any language. The API lives on the **same port as the console (8467)**. From other computers, **HTTPS** only.

## Keys (tokens)

```sql
CREATE TOKEN app_vendas FOR 'service@company.com' READ WRITE ON CATALOG vendas EXPIRES IN 90 DAYS
CREATE TOKEN painel FOR 'ana@company.com'                     -- default: read-only (READ), 90 days
CREATE TOKEN coletor FOR 'iot@company.com' WRITE ON TABLE ingestao.iot.leituras EXPIRES IN 30 DAYS
SHOW TOKENS                                                    -- name, user, scope, reach, expiry, last use
DROP TOKEN app_vendas                                          -- revoke immediately
```

Also in the console: **Administration → API keys**.

![Creating an API key in the console](../../site/src/assets/img/en/apikeys.jpg)

| Rule | How it works |
|---|---|
| Shown once | `CREATE TOKEN` shows the key (`tino_<id>_<secret>`) only at that moment; the database stores only the SHA-256 digest |
| Scope | `READ` (query), `WRITE` (write) or `READ WRITE` |
| Reach | `ON CATALOG c`, `ON SECTION c.s`, `ON TABLE c.s.t` or all of the user's access |
| Never more than its owner | Each use applies the user's **current** roles, RLS and `SENSITIVE` masking |
| Expiry | 1 to 365 days (default 90). Expired, revoked, user locked or dropped: refused immediately |
| Who creates | Each user creates and revokes their own; the DBA, anyone's |
| Backup | Keys are not in backups: after restoring on another machine, create new keys |

> [!WARNING]
> Keep the key in a secrets vault (environment variable, Key Vault, Secrets Manager). Never in code or in Git.

## Routes

All take the key in the `Authorization: Bearer <key>` header (except `/saude`) and answer JSON.

| Route | Does |
|---|---|
| `GET /api/v1/saude` | `{"status":"ok","versao":"…"}`, no key (health check). Answers **503** if the database needs recovery or is shutting down |
| `POST /api/v1/consulta` | Body `{"sql": "SELECT …", "limite": 10000}` → columns and rows as typed JSON objects (`colunas`, `linhas`). `SELECT` only, up to 100,000 rows. Numbers above 15 digits come as text |
| `POST /api/v1/tabelas/{catalog.section.table}/registros` | Writes one object, a list, or NDJSON (`Content-Type: application/x-ndjson`) through the normal write path. Returns `gravados`, `atualizados`, `inalterados`, `repetidos`, `recusados` and `mensagem` |

## Examples

```bash
# Write
curl -H "Authorization: Bearer $KEY" -H "Content-Type: application/json" \
     -d '[{"pedido_id":"P1","valor":10.5},{"pedido_id":"P2","valor":20}]' \
     http://localhost:8467/api/v1/tabelas/ingestao.api.pedidos/registros

# Query
curl -H "Authorization: Bearer $KEY" \
     -d '{"sql":"SELECT cidade, receita FROM vendas.fatos.itens f JOIN vendas.cadastro.clientes c ON f.cliente_id = c.cliente_id"}' \
     http://localhost:8467/api/v1/consulta
```

```python
import os, requests
key = os.environ["TINO_KEY"]
r = requests.post("http://localhost:8467/api/v1/tabelas/ingestao.api.pedidos/registros",
                  headers={"Authorization": f"Bearer {key}"}, json=orders)   # object or list
r.raise_for_status()
print(r.json())        # {"gravados": 2, "repetidos": 0, "recusados": 0, "mensagem": "..."}

r = requests.post("http://localhost:8467/api/v1/consulta",
                  headers={"Authorization": f"Bearer {key}"},
                  json={"sql": "SELECT numero, valor FROM vendas.f.pedidos"})
for row in r.json()["linhas"]:
    print(row["numero"], row["valor"])
```

```js
const r = await fetch('http://localhost:8467/api/v1/consulta', {
  method: 'POST',
  headers: { Authorization: `Bearer ${process.env.TINO_KEY}`, 'Content-Type': 'application/json' },
  body: JSON.stringify({ sql: 'SELECT COUNT(*) AS n FROM vendas.fatos.itens' }),
});
const { linhas } = await r.json();
```

## Errors and limits

Errors come as `{"erro": "…"}` with the right HTTP status:

| Status | When |
|---|---|
| 400 | Invalid body or SQL |
| 401 | Key missing, invalid, expired or revoked |
| 403 | The key or the user cannot do that |
| 404 | Table or route does not exist |
| 413 | Body larger than the limit |
| 429 | Too many requests |

| Protection | Default (configurable in `tino.toml`) |
|---|---|
| Requests per minute per address | `[api] requisicoes_por_minuto = 600` |
| Maximum body size | `[api] tamanho_maximo_mb = 32` |
| Brute force | 10 invalid keys in 5 min block the address for 15 min |
| Secrecy | The key never appears in logs, history or error messages |

---

← Previous: [Write data (INSERT)](dev-gravar.md) · [Docs contents](README.md) · Next: [Update, delete and sync data](dev-alterar.md) →
