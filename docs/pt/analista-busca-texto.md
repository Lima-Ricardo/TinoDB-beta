# Texto: ordem, acentos e busca

> 📘 **Leia no site:** [Texto: ordem, acentos e busca](https://lima-ricardo.github.io/TinoDB-beta/docs/pt/analista-busca-texto.html) · [🇺🇸 English](../en/analista-busca-texto.md)

*Ordenar nomes como no dicionário (COLLATE), comparar sem acento (unaccent) e buscar por palavras com relevância, plural e erro de digitação (MATCH … AGAINST).*

## Ordem do dicionário: `COLLATE`

Por padrão, o texto é comparado byte a byte: rápido, mas `Zé` vem antes de `ana`, e `Álvaro` vai para depois de `Zuleica`. Com `COLLATE`, a ordem é a do dicionário.

```sql
SELECT nome FROM vendas.cadastro.clientes ORDER BY nome COLLATE "pt-BR"
--  Álvaro, ana, Ana, Ângela, eduardo, Érico, João, Zuleica

SELECT nome, ROW_NUMBER() OVER (ORDER BY nome COLLATE "pt-BR") AS posicao
FROM vendas.cadastro.clientes

SELECT nome FROM vendas.cadastro.clientes WHERE nome COLLATE "pt-BR" < 'M'
```

| Regra | Detalhe |
|---|---|
| Três níveis | Primeiro a letra sem acento e sem maiúscula; no empate, sem acento antes de com acento (`e` < `é`); depois minúscula antes de maiúscula |
| Idiomas | Vale para alfabetos latinos: `"pt-BR"`, `"es"`, `"en"`… (o nome não muda a regra). `COLLATE "C"` é byte a byte |
| Onde vale | `ORDER BY` (inclusive dentro de `OVER`) e comparações (`<`, `>`, `=`). Em outros lugares é ignorado |
| Interface | A grade ordena em pt-BR ao clicar no cabeçalho |

## Sem acento: `unaccent`

```sql
SELECT * FROM vendas.cadastro.clientes WHERE unaccent(lower(nome)) = 'joao'   -- acha João, JOÃO, joão
SELECT unaccent('Ação')                                                         -- Acao
```

## Busca textual: `MATCH … AGAINST`

A mesma sintaxe do MySQL, em qualquer consulta (interface, terminal, Power BI e ferramentas pelo conector).

### Modo natural (com relevância)

```sql
SELECT codigo, nome, MATCH (nome, descricao) AGAINST ('fermentos lacteos') AS relevancia
FROM loja.cadastro.produtos
WHERE MATCH (nome, descricao) AGAINST ('fermentos lacteos')
ORDER BY relevancia DESC
```

O valor é a **relevância** (0 = não combina). Para exigir um mínimo: `WHERE MATCH (nome) AGAINST ('fermento') > 1.2`.

### Modo booleano

```sql
SELECT * FROM loja.cadastro.produtos
WHERE estoque > 0
  AND MATCH (nome, descricao) AGAINST ('+fermento -vencido "para queijos" lact*' IN BOOLEAN MODE)
```

| Símbolo | Significado |
|---|---|
| `+palavra` | Obrigatória |
| `-palavra` | Proibida |
| `pal*` | Começo de palavra |
| `"frase exata"` | As palavras juntas, nessa ordem |
| `~palavra` | Reduz o peso da palavra |

### O que o analisador entende

| O analisador… | Exemplo |
|---|---|
| ignora maiúsculas e acentos | `lacteo` acha `Lácteo` |
| junta singular e plural (regras do português) | `fermentos` = `fermento`, `pães` = `pão`, `papéis` = `papel` |
| descarta palavras vazias | `de`, `para`, `com`, `the`… |
| no modo natural, aceita começo de palavra | `queij` acha `queijo` |
| no modo natural, tolera erro de digitação | `fremento` acha `fermento` |
| dá mais peso a frases e textos curtos | `"cultura liofilizada"` vale mais que as palavras soltas |

No modo booleano vale exatamente o que foi pedido (sem tolerância a erro). As colunas podem ser de qualquer tipo e de tabelas diferentes num `JOIN`. `WITH QUERY EXPANSION` ainda não é suportado.

---

← Anterior: [Consultas SQL](analista-sql.md) · [Índice do manual](README.md) · Próximo: [Consultar o passado e tirar duplicatas](analista-passado-duplicatas.md) →
