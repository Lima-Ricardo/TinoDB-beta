# Do JSON à estrela em 10 minutos

> 📘 **Leia no site:** [Do JSON à estrela em 10 minutos](https://lima-ricardo.github.io/TinoDB-beta/docs/pt/inicio-rapido.html) · [🇺🇸 English](../en/inicio-rapido.md)

*Um roteiro completo e curto: criar a área de pouso, gravar JSON, deixar o TinoDB sugerir a modelagem, criar as regras e consultar em estrela.*

## O que você vai construir

Pedidos chegam de uma API como JSON aninhado (cliente dentro do pedido, itens numa lista). No fim, você terá:

- `vendas.cadastro.clientes` e `vendas.cadastro.produtos` (dimensões);
- `vendas.fatos.itens` (fato: uma linha por item de pedido);
- regras permanentes: cada pedido novo atualiza tudo sozinho.

Rode os comandos no editor da interface (aba **Consultas**, **Ctrl+Enter**) ou no terminal `tino`. O `;` no fim é opcional.

## 1. Catálogos e seções

```sql
CREATE CATALOG ingestao
CREATE SECTION ingestao.api
CREATE CATALOG vendas
CREATE SECTION vendas.cadastro
CREATE SECTION vendas.fatos
```

## 2. Área de pouso: o JSON entra cru

```sql
CREATE FACT ingestao.api.pedidos (
  _id        GUID AUTO,
  pedido_id  STRING NOT NULL
) IDEMPOTENT BY (pedido_id)
```

Só os campos que você quer garantir são declarados; o resto do JSON entra como vem. `IDEMPOTENT BY` impede que o mesmo pedido seja gravado duas vezes.

## 3. Gravar alguns pedidos

```sql
INSERT INTO ingestao.api.pedidos VALUES [
  {"pedido_id": "PC-1001", "data": "2026-10-01", "status": "faturado",
   "cliente": {"id": "C01", "nome": "Fazenda Boa Vista", "cidade": "Uberaba"},
   "itens": [{"produto_id": "P33", "descricao": "Fermento Lácteo A", "qtd": 2, "valor": 90.00},
             {"produto_id": "P41", "descricao": "Fermento Lácteo B", "qtd": 1, "valor": 95.50}]},
  {"pedido_id": "PC-1002", "data": "2026-10-02", "status": "faturado",
   "cliente": {"id": "C02", "nome": "Laticínio Serra", "cidade": "Araxá"},
   "itens": [{"produto_id": "P33", "descricao": "Fermento Lácteo A", "qtd": 1, "valor": 90.00}]}
]
```

Para um arquivo com um JSON por linha: `INSERT BULK INTO ingestao.api.pedidos FROM 'C:/dados/pedidos.ndjson'`.

## 4. Raio-x: o TinoDB sugere a modelagem

```sql
EXPLORE ingestao.api.pedidos
```

![EXPLORE: cada campo com tipo, preenchimento, distintos, exemplos e a sugestão de modelagem](../../site/src/assets/img/pt/explore.jpg)

A coluna **sugestão** diz o que cada campo parece ser: chave primária, chave estrangeira para uma dimensão, atributo, medida ou data ligada ao calendário.

## 5. As regras: dimensões e fato

```sql
PARSE DIM vendas.cadastro.clientes FROM ingestao.api.pedidos
  KEY cliente.id AS cliente_id
  VALUE cliente.nome AS nome, cliente.cidade AS cidade
  LATEST BY data

PARSE DIM vendas.cadastro.produtos FROM ingestao.api.pedidos
  KEY itens[].produto_id AS produto_id
  VALUE itens[].descricao AS descricao

PARSE FACT vendas.fatos.itens FROM ingestao.api.pedidos
  GRAIN itens[]
  KEYS pedido_id, data, status, cliente.id AS cliente_id, itens[].produto_id AS produto_id
  MEASURES itens[].qtd AS qtd, itens[].valor AS valor_unitario
```

- `cliente.id` lê um campo dentro de um objeto; `itens[].produto_id` lê dentro de cada item da lista.
- `GRAIN itens[]` = uma linha na fato **por item**; as chaves do pedido valem para todos os itens.
- `LATEST BY data`: se o mesmo cliente vier com nomes diferentes, vence o pedido mais recente.

## 6. Consultar em estrela

```sql
REFRESH
SELECT c.nome AS cliente, p.descricao AS produto,
       SUM(f.qtd * f.valor_unitario) AS receita
FROM vendas.fatos.itens f
JOIN vendas.cadastro.clientes c ON f.cliente_id = c.cliente_id
JOIN vendas.cadastro.produtos p ON f.produto_id = p.produto_id
ORDER BY receita DESC
```

O `GROUP BY` é automático: o TinoDB agrupa pelas colunas que não são totais. `REFRESH` publica na hora, sem esperar o lote de 20 s.

## 7. A regra funciona sozinha

```sql
INSERT INTO ingestao.api.pedidos VALUE {
  "pedido_id": "PC-1003", "data": "2026-10-03", "status": "faturado",
  "cliente": {"id": "C05", "nome": "Laticínio Novo", "cidade": "Uberlândia"},
  "itens": [{"produto_id": "P33", "descricao": "Fermento Lácteo A", "qtd": 4, "valor": 90.00}]
}
```

A resposta mostra o que foi gerado: `→ dimensão vendas.cadastro.clientes: 1 nova(s)` e `→ fato vendas.fatos.itens: 1 linha(s) nova(s)`. Um item com quantidade inválida (por exemplo `"qtd": "três"`) é **recusado só na fato**, com o motivo, sem derrubar o resto do pedido.

## Próximos passos

- Ligar o Power BI: [Power BI](analista-power-bi.md).
- Criar medidas como `receita` e `ticket`: [Medidas e calendário](analista-medidas-calendario.md).
- Gravar pela API HTTP: [API HTTP](dev-api-http.md).
- Regras de qualidade (`CHECK`, `REF`…): [Tabelas, tipos e regras](eng-tabelas.md).

---

← Anterior: [Instalar e atualizar](instalacao.md) · [Índice do manual](README.md) · Próximo: [Primeiros passos (para quem nunca usou um banco)](usuario-primeiros-passos.md) →
