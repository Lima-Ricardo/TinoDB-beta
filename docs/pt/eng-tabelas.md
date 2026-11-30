# Tabelas, tipos e regras de qualidade

> 📘 **Leia no site:** [Tabelas, tipos e regras de qualidade](https://lima-ricardo.github.io/TinoDB-beta/docs/pt/eng-tabelas.html) · [🇺🇸 English](../en/eng-tabelas.md)

*CREATE FACT, DIMENSION e BRIDGE; os tipos; e as regras que protegem a gravação: NOT NULL, REF, CARRY, CHECK, UNIQUE, DEFAULT, IN, PATTERN, SENSITIVE, DEDUPE EXACT e a quarentena.*

## Sintaxe

```sql
CREATE [IF NOT EXISTS] FACT | DIMENSION | BRIDGE catalogo.secao.tabela (
  campo TIPO [AUTO] [NOT NULL] [PRIMARY KEY] [restrições], ...
) [MUTABLE] [IDEMPOTENT BY (campo, ...)] [DEDUPE EXACT]
```

| Elemento | Significado |
|---|---|
| `FACT` | Eventos e transações. **Imutável por padrão** |
| `FACT … MUTABLE` | Aceita alteração direta (dados vivos, como um carrinho) |
| `DIMENSION` | Cadastros. Reenviar com dados diferentes atualiza |
| `BRIDGE` | Muitos para muitos |
| `AUTO` | Gerado pelo banco quando ausente: `GUID AUTO` (UUIDv7) ou `ID AUTO` / `INT AUTO` (sequência) |
| `PRIMARY KEY` | Identifica o registro (implica `NOT NULL`) |
| `IDEMPOTENT BY` | Campos de negócio que identificam o registro: reenvio não duplica |

Só declare os campos que você quer garantir: os demais campos do JSON entram livres (o tipo é inferido no analítico).

## Tipos

| Tipo | Guarda | Exemplo |
|---|---|---|
| `STRING` | Texto (um CEP `01234` não perde o zero) | `'Uberaba'` |
| `INT` (ou `ID`) | Inteiro | `42` |
| `DECIMAL` / `DECIMAL(p, s)` | Número exato; `DECIMAL(10,2)` recusa mais de 2 casas em vez de arredondar | `1500.50` |
| `BOOLEAN` | Verdadeiro/falso (`sim`, `true`, `1` viram `TRUE`) | `TRUE` |
| `DATE` | Data | `'2026-10-04'` |
| `DATETIME` | Data e hora (sem fuso: grave sempre no mesmo fuso) | `'2026-10-04 14:30:00'` |
| `GUID` | Identificador único | UUIDv7 |
| `JSON` | Documento livre | `{"a": 1}` |

## Regras por campo

```sql
CREATE FACT vendas.fatos.pedidos (
  numero    STRING NOT NULL,
  cliente   REF vendas.cadastro.clientes REQUIRED CARRY (nome),   -- precisa existir; copia o nome
  vendedor  REF vendas.cadastro.vendedores OPTIONAL,              -- pode ficar vazio
  valor     DECIMAL(10,2) CHECK (valor > 0 AND valor < 100000),
  desconto  DECIMAL(10,2) CHECK (desconto <= valor * 0.5),       -- pode usar outros campos
  status    STRING IN ('aberto', 'faturado', 'cancelado'),
  cep       STRING PATTERN '[0-9]{5}-[0-9]{3}',
  email     STRING UNIQUE,
  cpf       STRING SENSITIVE,
  canal     STRING DEFAULT 'loja',
  criado_em DATETIME DEFAULT NOW()
) IDEMPOTENT BY (numero)
```

| Regra | Comportamento |
|---|---|
| `NOT NULL` | O campo é obrigatório |
| `REF tabela [REQUIRED \| OPTIONAL]` | O valor precisa existir como chave na tabela referenciada; o campo assume o tipo dela. **No Power BI, vira o relacionamento** (mesmo com nomes diferentes) |
| `CARRY (campos)` | Copia campos da referenciada na gravação (`cliente_nome`): o histórico fica como era no dia |
| `CHECK (regra)` | Comparações, `AND/OR/NOT`, `BETWEEN`, `IN`, `IS NULL`, `LIKE`/`ILIKE`, contas e funções (`UPPER`, `LOWER`, `TRIM`, `LENGTH`, `CONCAT`, `ROUND`, `ABS`, `COALESCE`). Campo vazio não bloqueia (use `NOT NULL`) |
| `UNIQUE` | O valor não se repete na tabela (vazios podem) |
| `DEFAULT valor` | Valor quando o campo não vem: texto, número, `TRUE`/`FALSE`, `NOW()`, `TODAY()` |
| `IN (…)` | Lista de valores permitidos |
| `PATTERN '…'` | Formato do texto inteiro (expressão regular) |
| `SENSITIVE` | Dado pessoal: aparece mascarado (`***.***.*89-00`) para quem não tem `UNMASK` |

## Quarentena

Todo registro recusado (inclusive linha de JSON quebrada) vai para **`sys.log.quarentena`** com o motivo e o documento original, para corrigir e reenviar. Pela interface: **Administração → Qualidade dos dados**.

```sql
SELECT * FROM sys.log.quarentena ORDER BY quando DESC
```

## `DEDUPE EXACT`: duplicatas na gravação

Para fatos que recebem a mesma leitura mais de uma vez (sensores, integrações que reenviam), sem chave natural:

```sql
CREATE FACT ingestao.iot.leituras (_id GUID AUTO, sensor STRING, valor DECIMAL, lido_em DATETIME) DEDUPE EXACT
SELECT * FROM sys.log.duplicatas      -- as cópias descartadas, recuperáveis
```

A cópia exata (mesmos campos de negócio, em qualquer ordem) conta como **repetida** e é guardada em `sys.log.duplicatas` (quando, tabela, id do original e o JSON). Ligar ou desligar depois: `ALTER RULES t SET DEDUPE EXACT` / `DROP DEDUPE`.

## Ver e versionar a definição

```sql
DESCRIBE vendas.fatos.pedidos
SHOW CREATE TABLE vendas.fatos.pedidos
```

---

← Anterior: [Catálogos e seções](eng-organizacao.md) · [Índice do manual](README.md) · Próximo: [Do JSON à estrela: EXPLORE e PARSE](eng-explore-parse.md) →
