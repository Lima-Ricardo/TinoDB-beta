# API HTTP

> 📘 **Leia no site:** [API HTTP](https://lima-ricardo.github.io/TinoDB-beta/docs/pt/dev-api-http.html) · [🇺🇸 English](../en/dev-api-http.md)

*Gravar e consultar o TinoDB por HTTP com chaves (tokens) com escopo, alcance e validade: criação das chaves, rotas, formatos, erros, limites e exemplos em curl, Python e JavaScript.*

## Quando usar

Para aplicações que não querem um driver PostgreSQL: webhooks, funções serverless, coletores IoT, integrações em qualquer linguagem. A API fica na **mesma porta da interface (8467)**. Fora do próprio computador, só por **HTTPS**.

## Chaves (tokens)

```sql
CREATE TOKEN app_vendas FOR 'servico@empresa.com' READ WRITE ON CATALOG vendas EXPIRES IN 90 DAYS
CREATE TOKEN painel FOR 'ana@empresa.com'                     -- padrão: só leitura (READ), 90 dias
CREATE TOKEN coletor FOR 'iot@empresa.com' WRITE ON TABLE ingestao.iot.leituras EXPIRES IN 30 DAYS
SHOW TOKENS                                                    -- nome, usuário, escopo, alcance, validade, último uso
DROP TOKEN app_vendas                                          -- revoga na hora
```

Também pela interface: **Administração → Chaves da API**.

![Criando uma chave da API pela interface](../../site/src/assets/img/pt/chaves.jpg)

| Regra | Como funciona |
|---|---|
| Mostrada uma vez | `CREATE TOKEN` mostra a chave (`tino_<id>_<segredo>`) só naquela hora; o banco guarda apenas o resumo SHA-256 |
| Escopo | `READ` (consultar), `WRITE` (gravar) ou `READ WRITE` |
| Alcance | `ON CATALOG c`, `ON SECTION c.s`, `ON TABLE c.s.t` ou todo o acesso do usuário |
| Nunca vale mais que o dono | A cada uso valem os papéis **atuais** do usuário, o RLS e a máscara `SENSITIVE` |
| Validade | 1 a 365 dias (padrão 90). Vencida, revogada, usuário bloqueado ou apagado: recusada na hora |
| Quem cria | Cada usuário cria e revoga as suas; o DBA, as de qualquer um |
| Backup | As chaves não vão no backup: depois de restaurar em outra máquina, crie chaves novas |

> [!WARNING]
> Guarde a chave num cofre de segredos (variável de ambiente, Key Vault, Secrets Manager). Nunca no código ou no Git.

## Rotas

Todas recebem a chave no cabeçalho `Authorization: Bearer <chave>` (menos `/saude`) e respondem JSON.

| Rota | Faz |
|---|---|
| `GET /api/v1/saude` | `{"status":"ok","versao":"…"}`, sem chave (monitoramento). Responde **503** se o banco precisa de recuperação ou está desligando |
| `POST /api/v1/consulta` | Corpo `{"sql": "SELECT …", "limite": 10000}` → colunas e linhas como objetos JSON tipados. Só `SELECT`, até 100 mil linhas. Números acima de 15 dígitos vêm como texto |
| `POST /api/v1/tabelas/{catalogo.secao.tabela}/registros` | Grava um objeto, uma lista ou NDJSON (`Content-Type: application/x-ndjson`) pela gravação normal. Devolve `gravados`, `atualizados`, `inalterados`, `repetidos`, `recusados` e a `mensagem` |

## Exemplos

```bash
# Gravar
curl -H "Authorization: Bearer $CHAVE" -H "Content-Type: application/json" \
     -d '[{"pedido_id":"P1","valor":10.5},{"pedido_id":"P2","valor":20}]' \
     http://localhost:8467/api/v1/tabelas/ingestao.api.pedidos/registros

# Consultar
curl -H "Authorization: Bearer $CHAVE" \
     -d '{"sql":"SELECT cidade, receita FROM vendas.fatos.itens f JOIN vendas.cadastro.clientes c ON f.cliente_id = c.cliente_id"}' \
     http://localhost:8467/api/v1/consulta
```

```python
import os, requests
chave = os.environ["TINO_CHAVE"]
r = requests.post("http://localhost:8467/api/v1/tabelas/ingestao.api.pedidos/registros",
                  headers={"Authorization": f"Bearer {chave}"}, json=pedidos)   # objeto ou lista
r.raise_for_status()
print(r.json())        # {"gravados": 2, "repetidos": 0, "recusados": 0, "mensagem": "..."}

r = requests.post("http://localhost:8467/api/v1/consulta",
                  headers={"Authorization": f"Bearer {chave}"},
                  json={"sql": "SELECT numero, valor FROM vendas.f.pedidos"})
for linha in r.json()["linhas"]:
    print(linha["numero"], linha["valor"])
```

```js
const r = await fetch('http://localhost:8467/api/v1/consulta', {
  method: 'POST',
  headers: { Authorization: `Bearer ${process.env.TINO_CHAVE}`, 'Content-Type': 'application/json' },
  body: JSON.stringify({ sql: 'SELECT COUNT(*) AS n FROM vendas.fatos.itens' }),
});
const { linhas } = await r.json();
```

## Erros e limites

Erros vêm como `{"erro": "…"}` com o código HTTP certo:

| Código | Quando |
|---|---|
| 400 | Corpo ou SQL inválido |
| 401 | Chave ausente, inválida, vencida ou revogada |
| 403 | A chave ou o usuário não pode fazer isso |
| 404 | Tabela ou rota não existe |
| 413 | Corpo maior que o limite |
| 429 | Requisições demais |

| Proteção | Padrão (configurável no `tino.toml`) |
|---|---|
| Requisições por minuto por endereço | `[api] requisicoes_por_minuto = 600` |
| Tamanho máximo do corpo | `[api] tamanho_maximo_mb = 32` |
| Força bruta | 10 chaves inválidas em 5 min bloqueiam o endereço por 15 min |
| Sigilo | A chave nunca aparece em log, histórico ou mensagem de erro |

---

← Anterior: [Gravar dados (INSERT)](dev-gravar.md) · [Índice do manual](README.md) · Próximo: [Alterar, apagar e sincronizar dados](dev-alterar.md) →
