# Do JSON à estrela: EXPLORE e PARSE

> 📘 **Leia no site:** [Do JSON à estrela: EXPLORE e PARSE](https://lima-ricardo.github.io/TinoDB-beta/docs/pt/eng-explore-parse.html) · [🇺🇸 English](../en/eng-explore-parse.md)

*O coração do TinoDB: EXPLORE analisa o JSON e sugere a modelagem; PARSE DIM e PARSE FACT extraem dimensões e fatos e viram regras permanentes, atômicas e reprocessáveis sem duplicar.*

## O fluxo

1. **Área de pouso**: uma `FACT` que recebe o JSON como vem, com `IDEMPOTENT BY`.
2. **`EXPLORE`**: raio-x dos campos e sugestões.
3. **`PARSE DIM`**: uma regra por cadastro.
4. **`PARSE FACT`**: a regra da fato, com o grão.
5. A partir daí, cada registro novo gera tudo sozinho.

## `EXPLORE`

```sql
EXPLORE ingestao.api.pedidos [LIMIT n]
```

![EXPLORE com tipos, preenchimento, distintos, exemplos e sugestões](../../site/src/assets/img/pt/explore.jpg)

Para cada campo (inclusive aninhados, como `cliente.nome` e `itens[].qtd`): tipo, % preenchido, valores distintos, exemplos e a **sugestão**: chave primária, chave estrangeira (e para qual dimensão), medida, data (liga ao calendário), atributo de qual entidade, ou "valores se repetem: candidato a dimensão".

## Caminhos

| Caminho | Lê |
|---|---|
| `pedido_id` | Campo do documento |
| `cliente.id` | Campo de um objeto aninhado |
| `itens[].produto_id` | Campo de cada item de uma lista |

## `PARSE DIM`

```sql
PARSE DIM destino FROM origem
  KEY caminho [AS nome]
  [VALUE caminho [AS nome], ...]
  [LATEST BY caminho]
```

```sql
PARSE DIM vendas.cadastro.clientes FROM ingestao.api.pedidos
  KEY cliente.id AS cliente_id
  VALUE cliente.nome AS nome, cliente.cidade AS cidade
  LATEST BY data

PARSE DIM vendas.cadastro.produtos FROM ingestao.api.pedidos
  KEY itens[].produto_id AS produto_id
  VALUE itens[].descricao AS descricao
```

- Um registro por chave distinta (a dimensão é criada sozinha).
- Com dados diferentes para a mesma chave, vence o maior `LATEST BY` (ou, sem ele, a ordem de chegada). Um registro atrasado não desfaz a versão atual.
- Reenviar igual conta como **inalterado** (não regrava nem republica).

## `PARSE FACT`

```sql
PARSE FACT destino FROM origem
  [GRAIN lista[]]
  KEYS caminho [AS nome], ...
  [MEASURES caminho [AS nome], ...]
```

```sql
PARSE FACT vendas.fatos.itens FROM ingestao.api.pedidos
  GRAIN itens[]
  KEYS pedido_id, data, status, cliente.id AS cliente_id, itens[].produto_id AS produto_id
  MEASURES itens[].qtd AS qtd, itens[].valor AS valor_unitario
```

| Elemento | Comportamento |
|---|---|
| Sem `GRAIN` | Uma linha por documento (APIs que já mandam a visão consolidada) |
| `GRAIN itens[]` | Uma linha por item; as chaves do documento "pai" valem para todos os itens |
| `KEYS` | Dimensões (chaves estrangeiras) e atributos da linha |
| `MEASURES` | Precisam ser numéricas; senão a linha é recusada com explicação (só ela) |
| `_linha` e `_origem` | Cada linha guarda o documento e o item de origem: reprocessar **nunca duplica** |

## Regras permanentes

```sql
SHOW RULES                    -- lista as regras ativas
SHOW CREATE TABLE vendas.fatos.itens   -- mostra a regra que gera a tabela
```

- Os dois `PARSE` ficam ativos: cada registro novo da origem atualiza as dimensões e gera as linhas da fato **no mesmo lote atômico**.
- Rodar o mesmo `PARSE` de novo **reprocessa** a origem inteira sem duplicar (útil depois de corrigir dados).
- Valem para gravações por `INSERT`, API, `COPY` e `MERGE`.
- Alterar ou apagar registros da origem não refaz as tabelas geradas (as regras valem para registros novos).
- `ALTER TABLE … RENAME COLUMN` atualiza as regras que leem a coluna.

> [!NOTE]
> **Por que isso substitui um ETL**
> Em vez de um job que roda de madrugada lendo a origem e reescrevendo as tabelas, a transformação acontece **na gravação**, registro a registro, de forma atômica. O analítico publica a cada 20 s: o atraso cai de horas para segundos.

---

← Anterior: [Tabelas, tipos e regras de qualidade](eng-tabelas.md) · [Índice do manual](README.md) · Próximo: [Eventos de negócio: EMIT, BALANCE e CANCEL](eng-eventos.md) →
