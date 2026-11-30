# Consultas SQL

> 📘 **Leia no site:** [Consultas SQL](https://lima-ricardo.github.io/TinoDB-beta/docs/pt/analista-sql.html) · [🇺🇸 English](../en/analista-sql.md)

*Tudo o que o SQL de consulta do TinoDB aceita: nomes em três níveis, JOIN em estrela e entre catálogos, GROUP BY automático, TOP, funções, JSON, comandos de inspeção e o momento dos dados.*

## O básico

O TinoDB usa o motor **DataFusion**: SQL padrão de análise (o mesmo estilo do PostgreSQL), com algumas facilidades a mais.

```sql
SELECT c.cidade, SUM(f.qtd * f.valor_unitario) AS receita
FROM vendas.fatos.itens f
JOIN vendas.cadastro.clientes c ON f.cliente_id = c.cliente_id
WHERE f.data >= '2026-01-01'
ORDER BY receita DESC
```

| Regra | Detalhe |
|---|---|
| Nomes | Sempre `catalogo.secao.tabela`. Pelo conector com `dbname=vendas`, basta `secao.tabela` |
| `;` | Opcional no fim de cada comando |
| Maiúsculas | Palavras-chave não diferenciam maiúsculas de minúsculas |
| Vários comandos | Pode rodar vários de uma vez; cada um vira uma aba de resultado |
| Trecho | Selecione um pedaço do texto e **Ctrl+Enter** roda só ele |

## GROUP BY automático

Você não precisa escrever o `GROUP BY`: o TinoDB agrupa pelas colunas que não são totais.

```sql
SELECT cidade, SUM(valor) FROM vendas.fatos.itens f
JOIN vendas.cadastro.clientes c ON f.cliente_id = c.cliente_id
-- equivale a ... GROUP BY cidade
```

Se escrever o `GROUP BY`, ele é respeitado.

## TOP n

O `TOP` do SQL Server também funciona (vira `LIMIT`):

```sql
SELECT TOP 100 * FROM vendas.fatos.itens
SELECT TOP (10) cliente_id, SUM(qtd) AS q FROM vendas.fatos.itens ORDER BY q DESC
```

## JOIN entre catálogos

Como cada tabela tem o nome completo, dá para cruzar sistemas diferentes numa consulta só:

```sql
SELECT e.produto, e.saldo, v.receita
FROM estoque.cadastro.saldos e
JOIN vendas.gold.receita_por_produto v ON e.produto = v.produto_id
```

## Funções úteis

| Tipo | Exemplos |
|---|---|
| Texto | `UPPER`, `LOWER`, `TRIM`, `LENGTH`, `CONCAT`, `SUBSTR`, `REPLACE`, `unaccent` |
| Número | `ROUND`, `ABS`, `CEIL`, `FLOOR`, `COALESCE` |
| Data | `current_date`, `date_trunc('month', data)`, `extract(year FROM data)`, `to_char(data, 'DD/MM/YYYY')` |
| Agregação | `SUM`, `AVG`, `MIN`, `MAX`, `COUNT`, `COUNT(DISTINCT …)`, `MEDIAN` |
| Janela | `ROW_NUMBER()`, `RANK()`, `SUM(...) OVER (PARTITION BY … ORDER BY …)` |
| Condição | `CASE WHEN … THEN … ELSE … END` |

Diferença de datas: `current_date - data` (a função `age()` ainda não existe). `to_char` de número ainda não existe: formate na ferramenta de BI ou use `ROUND`.

## Campos JSON

Colunas JSON (ou campos livres que vieram de JSON) usam os operadores do PostgreSQL:

```sql
SELECT doc ->> 'status' AS status,            -- texto
       doc -> 'itens' -> 0 AS primeiro_item,  -- JSON
       json_extract_path_text(doc, 'cliente', 'nome') AS cliente
FROM ingestao.api.eventos
```

## Comandos para conhecer o banco

| Comando | Mostra |
|---|---|
| `SHOW CATALOGS` | Os catálogos |
| `SHOW SECTIONS [catalogo]` | As seções |
| `SHOW TABLES` | As tabelas e o tipo (FACT, DIMENSION, BRIDGE, MVW, VIEW) |
| `DESCRIBE tabela` | Campos, tipos, chave, idempotência e comentários |
| `SHOW RULES` | As regras `PARSE DIM` / `PARSE FACT` ativas |
| `SHOW MEASURES` | As medidas |
| `SHOW CREATE TABLE tabela` | O comando que cria a tabela (ou a regra que a gera) |
| `EXPLORE tabela [LIMIT n]` | Raio-x dos campos com sugestões de modelagem |
| `EXPLAIN [ANALYZE] SELECT …` | O plano da consulta e os avisos (veja [Banco como código e otimização](eng-codigo-otimizacao.md#explain)) |

## De quando são os dados

As consultas leem o analítico, publicado em **lotes a cada 20 segundos**. O rodapé de cada resultado diz "dados do último lote, há N s" e avisa se há gravações ainda não publicadas. Para publicar na hora:

```sql
REFRESH
```

## Limites da tela

A interface mostra até **5.000 linhas** por resultado, e os botões CSV e Excel exportam essas linhas. Para trazer tudo, use o Power BI, o Excel ligado ao banco ou `COPY (SELECT …) TO` (DBA).

## Compatibilidade com o PostgreSQL

Uma bateria de 64 consultas comuns de análise roda a cada versão: 60 funcionam. Ainda não: `age()`, `to_char` de número, `WITH RECURSIVE t(n)` com nomes no `WITH` (dê os nomes no `SELECT`) e duas colunas com o mesmo nome no resultado (use `AS`).

---

← Anterior: [Nativo ou ferramenta externa?](graficos-ferramentas-externas.md) · [Índice do manual](README.md) · Próximo: [Texto: ordem, acentos e busca](analista-busca-texto.md) →
