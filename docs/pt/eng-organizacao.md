# Catálogos e seções

> 📘 **Leia no site:** [Catálogos e seções](https://lima-ricardo.github.io/TinoDB-beta/docs/pt/eng-organizacao.html) · [🇺🇸 English](../en/eng-organizacao.md)

*Como organizar o banco em catálogos e seções (inclusive em camadas bronze, silver e gold), renomear sem copiar dados, apagar com proteção e esvaziar tabelas.*

## Criar

A ordem é obrigatória: **catálogo → seção → tabela**.

```sql
CREATE CATALOG [IF NOT EXISTS] bronze
CREATE SECTION [IF NOT EXISTS] bronze.vendas
SHOW CATALOGS
SHOW SECTIONS [bronze]
```

Pela interface: o botão **+** na barra de ferramentas cria catálogo ou seção.

## Padrões de organização

| Padrão | Exemplo |
|---|---|
| Por assunto | `vendas.cadastro`, `vendas.fatos`, `estoque.cadastro` |
| Medalhão | `bronze.api` (JSON cru) → `silver.vendas` (limpo) → `gold.vendas` (agregados e MVWs) |
| Por sistema | `erp.financeiro`, `crm.contatos`, `site.eventos`, cruzados por JOIN entre catálogos |
| Pouso + modelo | `ingestao.api` (áreas de pouso) e `vendas.cadastro` / `vendas.fatos` (gerados pelas regras) |

No Power BI, cada catálogo é um banco de dados e cada seção um esquema.

## Renomear

```sql
ALTER CATALOG bronze RENAME TO catalogo_bronze
ALTER SECTION catalogo_bronze.vendas RENAME TO comercial
ALTER TABLE catalogo_bronze.comercial.pedidos RENAME TO pedidos_api                     -- mesma seção
ALTER TABLE catalogo_bronze.comercial.pedidos_api RENAME TO catalogo_bronze.api.pedidos -- outra seção
```

Renomear é **instantâneo**: os registros não são copiados. As regras `PARSE`, medidas e MVWs passam a usar os nomes novos sozinhas. Renomear um catálogo muda o nome do banco de dados nas conexões do Power BI.

## Apagar e esvaziar

```sql
TRUNCATE [TABLE] bronze.vendas.pedidos            -- apaga os registros; tabela, modelagem e regras continuam
DROP TABLE [IF EXISTS] bronze.vendas.pedidos [CASCADE]
DROP SECTION [IF EXISTS] bronze.vendas [CASCADE]
DROP CATALOG [IF EXISTS] bronze [CASCADE]
```

| Situação | Comportamento |
|---|---|
| Criar seção sem catálogo, ou tabela sem seção | Recusado, dizendo o comando que falta |
| `DROP CATALOG` / `DROP SECTION` com conteúdo | Recusado com a lista; `CASCADE` apaga tudo |
| `DROP TABLE` usada por regra `PARSE` | Recusado com a lista das regras; `CASCADE` apaga a tabela e as regras (as tabelas geradas ficam) |
| `TRUNCATE` numa origem de regras | As tabelas geradas mantêm os dados |
| Interface | `DROP` e `TRUNCATE` pedem confirmação |
| Reservados | `sys`, `datafusion`, `information_schema` e `pg_catalog` não podem ser criados; a seção `calendario` é do calendário automático |
| Desfazer | Todo `DROP` vai para a lixeira e volta com `UNDROP` por 7 dias ([Lixeira e manutenção](dba-manutencao.md)) |

`TRUNCATE` e apagar seção ou catálogo são só do DBA; o engenheiro apaga as tabelas que ele mesmo criou.

---

← Anterior: [Erros, transações e cancelamento](dev-erros-transacoes.md) · [Índice do manual](README.md) · Próximo: [Tabelas, tipos e regras de qualidade](eng-tabelas.md) →
