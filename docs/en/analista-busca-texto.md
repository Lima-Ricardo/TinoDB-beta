# Text: ordering, accents and search

> 📘 **Read on the website:** [Text: ordering, accents and search](https://lima-ricardo.github.io/TinoDB-beta/docs/en/analista-busca-texto.html) · [🇧🇷 Português](../pt/analista-busca-texto.md)

*Sort names in dictionary order (COLLATE), compare without accents (unaccent) and search by words with relevance, plurals and typo tolerance (MATCH … AGAINST).*

## Dictionary order: `COLLATE`

By default, text is compared byte by byte: fast, but `Zé` comes before `ana`, and `Álvaro` after `Zuleica`. With `COLLATE`, the order is the dictionary's.

```sql
SELECT nome FROM vendas.cadastro.clientes ORDER BY nome COLLATE "pt-BR"
--  Álvaro, ana, Ana, Ângela, eduardo, Érico, João, Zuleica

SELECT nome, ROW_NUMBER() OVER (ORDER BY nome COLLATE "pt-BR") AS position
FROM vendas.cadastro.clientes

SELECT nome FROM vendas.cadastro.clientes WHERE nome COLLATE "pt-BR" < 'M'
```

| Rule | Detail |
|---|---|
| Three levels | First the letter without accent or case; on a tie, unaccented before accented (`e` < `é`); then lowercase before uppercase |
| Languages | Applies to Latin alphabets: `"pt-BR"`, `"es"`, `"en"`… (the name doesn't change the rule). `COLLATE "C"` is byte order |
| Where it applies | `ORDER BY` (including inside `OVER`) and comparisons (`<`, `>`, `=`). Ignored elsewhere |
| Console | The grid sorts in pt-BR order when you click a header |

## Without accents: `unaccent`

```sql
SELECT * FROM vendas.cadastro.clientes WHERE unaccent(lower(nome)) = 'joao'   -- finds João, JOÃO, joão
SELECT unaccent('Ação')                                                         -- Acao
```

## Full-text search: `MATCH … AGAINST`

The same syntax as MySQL, in any query (console, terminal, Power BI and tools through the connector).

### Natural mode (with relevance)

```sql
SELECT codigo, nome, MATCH (nome, descricao) AGAINST ('fermentos lacteos') AS relevance
FROM loja.cadastro.produtos
WHERE MATCH (nome, descricao) AGAINST ('fermentos lacteos')
ORDER BY relevance DESC
```

The value is the **relevance** (0 = no match). To require a minimum: `WHERE MATCH (nome) AGAINST ('fermento') > 1.2`.

### Boolean mode

```sql
SELECT * FROM loja.cadastro.produtos
WHERE estoque > 0
  AND MATCH (nome, descricao) AGAINST ('+fermento -vencido "para queijos" lact*' IN BOOLEAN MODE)
```

| Symbol | Meaning |
|---|---|
| `+word` | Required |
| `-word` | Forbidden |
| `wor*` | Word prefix |
| `"exact phrase"` | The words together, in that order |
| `~word` | Lowers the word's weight |

### What the analyzer understands

| The analyzer… | Example |
|---|---|
| ignores case and accents | `lacteo` finds `Lácteo` |
| merges singular and plural (Portuguese rules) | `fermentos` = `fermento`, `pães` = `pão`, `papéis` = `papel` |
| drops stop words | `de`, `para`, `com`, `the`… |
| in natural mode, accepts word prefixes | `queij` finds `queijo` |
| in natural mode, tolerates typos | `fremento` finds `fermento` |
| weighs phrases and short texts more | `"cultura liofilizada"` scores higher than the loose words |

In boolean mode you get exactly what you asked for (no typo tolerance). Columns can be of any type and from different tables in a `JOIN`. `WITH QUERY EXPANSION` is not supported yet. The analyzer is built for Portuguese, with basic English.

---

← Previous: [SQL queries](analista-sql.md) · [Docs contents](README.md) · Next: [Query the past and remove duplicates](analista-passado-duplicatas.md) →
