@@@ eng-organizacao | Catálogos e seções | engenheiro
:resumo: Como organizar o banco em catálogos e seções (inclusive em camadas bronze, silver e gold), renomear sem copiar dados, apagar com proteção e esvaziar tabelas.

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
| Desfazer | Todo `DROP` vai para a lixeira e volta com `UNDROP` por 7 dias ([Lixeira e manutenção](doc:dba-manutencao)) |

`TRUNCATE` e apagar seção ou catálogo são só do DBA; o engenheiro apaga as tabelas que ele mesmo criou.

@@@ eng-tabelas | Tabelas, tipos e regras de qualidade | engenheiro
:resumo: CREATE FACT, DIMENSION e BRIDGE; os tipos; e as regras que protegem a gravação: NOT NULL, REF, CARRY, CHECK, UNIQUE, DEFAULT, IN, PATTERN, SENSITIVE, DEDUPE EXACT e a quarentena.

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

@@@ eng-explore-parse | Do JSON à estrela: EXPLORE e PARSE | engenheiro
:resumo: O coração do TinoDB: EXPLORE analisa o JSON e sugere a modelagem; PARSE DIM e PARSE FACT extraem dimensões e fatos e viram regras permanentes, atômicas e reprocessáveis sem duplicar.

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

![EXPLORE com tipos, preenchimento, distintos, exemplos e sugestões](img:pt/explore.jpg)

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

> [!EXAMPLE] Por que isso substitui um ETL
> Em vez de um job que roda de madrugada lendo a origem e reescrevendo as tabelas, a transformação acontece **na gravação**, registro a registro, de forma atômica. O analítico publica a cada 20 s: o atraso cai de horas para segundos.

@@@ eng-eventos | Eventos de negócio: EMIT, BALANCE e CANCEL | engenheiro
:resumo: Uma gravação gera registros em outras tabelas no mesmo lote atômico (EMIT TO), mantém saldos que nunca ficam negativos (BALANCE BY) e trata estornos e devoluções parciais (CANCEL).

## O caso do estoque

```sql
CREATE FACT estoque.cadastro.movimentos (_id GUID AUTO, produto STRING NOT NULL, qtd INT NOT NULL, origem STRING)
  BALANCE BY produto INTO estoque.cadastro.saldos CHECK >= 0      -- saldo por produto, nunca negativo

CREATE FACT vendas.loja.estornos (_id GUID AUTO, pedido STRING, motivo STRING, valor DECIMAL(10,2), data DATETIME)

CREATE FACT vendas.loja.pedidos (numero STRING NOT NULL)
  IDEMPOTENT BY (numero)
  EMIT TO estoque.cadastro.movimentos
    FOR EACH item IN itens (produto = item.produto, qtd = -item.qtd, origem = numero)
  ON CANCEL
    EMIT TO vendas.loja.estornos (pedido = numero, motivo = :motivo, valor = SUM(itens.valor), data = NOW())
    EMIT TO estoque.cadastro.movimentos
      FOR EACH item IN itens (produto = item.produto, qtd = +item.qtd, origem = numero)

CANCEL vendas.loja.pedidos WHERE numero = 'PC-9981' ITEMS (produto = 'P33') MOTIVO 'Avaria'   -- parcial
CANCEL vendas.loja.pedidos WHERE numero = 'PC-9981' MOTIVO 'Desistência'                       -- o restante
```

## As peças

| Regra | Comportamento |
|---|---|
| `EMIT TO destino [FOR EACH item IN lista] (campo = expressão)` | Um registro no destino (ou um por item), no **mesmo lote atômico**. Expressões do `CHECK` mais `:motivo`, `NOW()`, `TODAY()`, `SUM(lista.campo)`, `COUNT(lista)`, `COALESCE(…)`. O destino pode ter regras também (em cadeia) |
| `BALANCE BY chave [OF campo] INTO saldos [CHECK >= 0]` | Mantém o saldo (soma do `qtd`, ou do campo do `OF`) por chave; a tabela de saldos é criada sozinha (`saldo`, `atualizado_em`) |
| Venda sem estoque | Com `CHECK >= 0`, a operação inteira é **recusada** (nem o pedido, nem os movimentos entram) e vai para a quarentena |
| `ON CANCEL` | O que acontece no cancelamento (estorno, devolução) |
| `CANCEL … [ITEMS (campo = valor)] [MOTIVO '…']` | Executa o `ON CANCEL`; parcial por item; o mesmo registro (ou item) não é cancelado duas vezes. `SUM(itens.valor)` soma só os cancelados |

## Mudar depois

```sql
ALTER RULES vendas.loja.pedidos ADD EMIT TO estoque.cadastro.movimentos FOR EACH item IN itens (produto = item.produto, qtd = -item.qtd)
ALTER RULES vendas.loja.pedidos DROP EMIT TO estoque.cadastro.movimentos   -- também ADD/DROP ON CANCEL EMIT TO
```

Tabelas com `BALANCE BY` não aceitam `UPDATE` nem `DELETE`, para o saldo continuar certo: use `CANCEL`.

@@@ eng-copy | Importar e exportar arquivos (COPY) | engenheiro
:resumo: COPY importa CSV, TSV, Excel, JSON e Parquet pela gravação normal (com regras e quarentena) e exporta tabelas ou consultas; encodings, formatos brasileiros, reimportação sem duplicar, tudo ou nada e UNDO IMPORT.

## Importar

```sql
COPY vendas.cadastro.clientes FROM 'C:\dados\clientes.csv' WITH (HEADER, DELIMITER ';')
COPY vendas.fatos.itens FROM 'C:\dados\itens.parquet'
COPY vendas.fatos.vendas FROM 'C:\dados\Vendas 2026.xlsx' WITH (SHEET 'Março', SKIP_ROWS 3)
COPY ingestao.api.eventos FROM 'C:\dados\eventos.json'                -- lista JSON ou um JSON por linha
COPY vendas.cadastro.clientes FROM 'C:\dados\sa1.csv' WITH (DELIMITER ';', ENCODING 'latin1')
COPY vendas.cadastro.clientes (cod, nome, IGNORE, cidade) FROM 'C:\dados\sem_cabecalho.txt' WITH (HEADER FALSE, ENCODING 'CP850')
COPY vendas.fatos.itens FROM 'C:\dados\itens.csv' WITH (ON_ERROR stop)              -- tudo ou nada
COPY vendas.fatos.itens FROM 'C:\dados\itens.csv' WITH (SKIP_EXISTING)              -- só o que ainda não está na tabela
COPY vendas.fatos.itens FROM 'C:\dados\itens.csv' WITH (SKIP_EXISTING ON (pedido, item))
COPY vendas.cadastro.produtos FROM 'C:\dados\produtos.csv' WITH (DELIMITER ';', DECIMAL ',', DATEFORMAT 'DD/MM/YYYY')
SHOW ENCODINGS
```

O caminho é **no servidor** (onde o TinoDB roda). Para enviar do seu computador, use a aba **Importar** ([Importar uma planilha](doc:usuario-importar)).

## Opções

| Opção | Faz |
|---|---|
| `FORMAT csv \| tsv \| parquet \| json \| excel` | Força o formato (sem ela, vale a extensão: `.csv`/`.txt`, `.tsv`, `.parquet`, `.json`/`.ndjson`/`.jsonl`, `.xlsx`/`.xlsm`/`.xls`/`.xlsb`, `.ods`) |
| `HEADER [TRUE \| FALSE]` | Primeira linha é cabeçalho (padrão: sim) |
| `DELIMITER ';'` | Separador do CSV |
| `ENCODING '…'` | Encoding de entrada/saída (sem ele, detecta e avisa qual usou) |
| `DECIMAL ','` | Lê `1.234,56` e `R$ 10,5` |
| `DATEFORMAT 'DD/MM/YYYY'` | Lê datas no formato informado (`DD`, `MM`, `YYYY`, `YY`, `HH24`, `MI`, `SS`, qualquer separador) |
| `SHEET 'nome'` | Aba do Excel (padrão: a primeira) |
| `SKIP_ROWS n` | Pula título e linhas acima do cabeçalho do Excel |
| `ON_ERROR ignore` (padrão) | O que está certo entra; o resto vai para a quarentena com a linha e o motivo |
| `ON_ERROR stop` | Tudo ou nada: confere o arquivo inteiro e, se algo falhar, nada é gravado (até 100 mil registros e 64 MiB) |
| `SKIP_EXISTING [ON (colunas)]` | Só grava linhas que ainda não estão na tabela nem repetidas no arquivo |
| Lista de colunas e `IGNORE` | `COPY t (a, b, IGNORE, c)`: ordem das colunas do arquivo, renomeia cabeçalhos, pula colunas |

## Detalhes importantes

- **Colunas sem cabeçalho:** diga as colunas na ordem; sem a lista, o TinoDB recusa e mostra o comando certo (nunca adivinha).
- **Tipos:** cada valor vira o tipo declarado (`sim`/`true` → `TRUE`, datas, decimais). Coluna `STRING` continua texto (CEP com zero à esquerda). Colunas não declaradas: números e booleanos viram número e booleano.
- **Encodings:** todos os do padrão web (UTF-8, UTF-16, Windows-1250 a 1258, ISO-8859-1 a 16, KOI8, Shift_JIS, GBK, Big5…) e páginas do DOS (`CP850`, `CP437`); `latin1` = `windows-1252`.
- **Excel:** número e data vêm com o tipo da planilha; célula com erro (`#DIV/0!`) vai para a quarentena com a célula (`C7`); coluna sem nome ou nome repetido é recusada com a posição. A planilha é lida inteira na memória: arquivos de centenas de MB, prefira CSV.
- **Data inexistente** (31/02) vai para a quarentena.
- **Gravação normal:** passa por tipos, regras, idempotência, `PARSE` e `EMIT`, em lotes, sem carregar o arquivo inteiro na memória (exceto Excel).

## Registro das importações e `UNDO IMPORT`

Cada `COPY … FROM` registra em **`sys.log.importacoes`**: quem, quando, arquivo, tabela, tamanho, encoding, lidos, gravados, pulados, recusados, duração e o **SHA-256** do arquivo. Importar de novo o mesmo arquivo na mesma tabela mostra um aviso.

```sql
SELECT * FROM sys.log.importacoes ORDER BY quando DESC
UNDO IMPORT LAST                 -- desfaz a sua última importação
UNDO IMPORT '3f2a9c1e'           -- pelo id (bastam os 8 primeiros caracteres)
```

O `UNDO IMPORT` tira o que a importação gravou e devolve o que ela alterou, **inclusive nas tabelas das regras**. Recusa se outra gravação mexeu depois nesses registros. Vale por 7 dias.

## Exportar

```sql
COPY vendas.fatos.itens TO 'C:\exporta\itens.parquet'
COPY (SELECT cliente_id, SUM(valor) FROM vendas.fatos.itens GROUP BY cliente_id) TO 'C:\exporta\resumo.csv' WITH (DELIMITER ';')
COPY vendas.cadastro.clientes TO 'C:\exporta\clientes.csv' WITH (ENCODING 'windows-1252')   -- para sistemas antigos
```

Grava um arquivo só (de uma tabela ou de qualquer `SELECT`, com medidas, `DEDUPE`, `AS OF`…) e não sobrescreve arquivo existente. Caractere que não existe no encoding de destino sai como `?` e é contado.

**Permissão:** importar, quem modela o catálogo; exportar (gravar no disco do servidor), só o DBA.

@@@ eng-alter | Mudar estrutura e regras (ALTER) | engenheiro
:resumo: ALTER TABLE muda colunas (adicionar, renomear, mudar tipo, tirar); ALTER RULES muda as regras de negócio. Tudo é conferido contra os dados existentes antes de valer.

## `ALTER TABLE`: colunas

```sql
ALTER TABLE vendas.fatos.pedidos ADD COLUMN canal STRING DEFAULT 'loja'      -- quem já existe recebe o DEFAULT
ALTER TABLE vendas.fatos.pedidos RENAME COLUMN canal TO canal_venda
ALTER TABLE vendas.fatos.pedidos ALTER COLUMN valor TYPE DECIMAL(12,2)
ALTER TABLE vendas.fatos.pedidos DROP COLUMN observacao
ALTER TABLE vendas.fatos.pedidos RENAME TO pedidos_loja
```

| Operação | Comportamento |
|---|---|
| Renomear coluna | Registros, chave, ordenação do `OPTIMIZE` e regras `PARSE` passam a usar o nome novo; medidas e MVWs que citam a coluna são listadas para conferir |
| Mudar tipo | Converte todos os valores (texto ↔ número, data ↔ data e hora, `sim`/`1` → `TRUE`), respeitando as casas do `DECIMAL`. Se um valor não converte, nada muda |
| Tirar coluna | Recusado se ela é a chave ou se uma regra `PARSE`/`EMIT` usa a coluna. Os valores ficam 7 dias no registro de alterações |
| Não mudam | A chave (`PRIMARY KEY` é do `CREATE`); `IDEMPOTENT BY` e `_id` não mudam de nome nem de tipo |

## `ALTER RULES`: regras de negócio

```sql
ALTER RULES vendas.fatos.pedidos ALTER COLUMN valor SET CHECK (valor > 0) COMMENT 'sem valor zero'
ALTER RULES vendas.fatos.pedidos ALTER COLUMN valor DROP CHECK
ALTER RULES vendas.fatos.pedidos ALTER COLUMN email SET UNIQUE       -- também NOT NULL, IN (...), PATTERN '...', DEFAULT, SENSITIVE
ALTER RULES vendas.fatos.pedidos ALTER COLUMN cliente SET REF vendas.cadastro.clientes REQUIRED
ALTER RULES vendas.fatos.pedidos ADD EMIT TO estoque.cadastro.movimentos FOR EACH item IN itens (produto = item.produto, qtd = -item.qtd)
ALTER RULES vendas.fatos.pedidos DROP EMIT TO estoque.cadastro.movimentos
ALTER RULES ingestao.iot.leituras SET DEDUPE EXACT                   -- ou DROP DEDUPE
```

**Conferido antes de mudar:** a regra nova vale para os registros que já existem. Se algum não atende (tipo que não converte, `CHECK` quebrado, valor repetido num `UNIQUE`, `REF` para algo inexistente), **nada muda** e a mensagem conta quantos e mostra um exemplo.

Tudo vai para o histórico (`sys.log.historico`) com o `COMMENT`. **Permissão:** o dono da tabela (engenheiro) ou o DBA.

@@@ eng-codigo-otimizacao | Banco como código e otimização | engenheiro
:resumo: COMMENT ON e SHOW CREATE para documentar e versionar o modelo no Git; OPTIMIZE ORDER BY, MVW incremental e EXPLAIN para consultas rápidas.

## Comentários: `COMMENT ON`

```sql
COMMENT ON CATALOG vendas IS 'Vendas da loja física e online'
COMMENT ON TABLE vendas.fatos.itens IS 'Uma linha por item do pedido'
COMMENT ON COLUMN vendas.fatos.itens.qtd IS 'Quantidade vendida, em unidades'
COMMENT ON MEASURE vendas.fatos.receita IS 'Soma de qtd x valor, sem estornos'   -- também SECTION, MVW, VIEW
COMMENT ON TABLE vendas.fatos.itens IS NULL                                     -- tira o comentário
```

Os comentários aparecem no `DESCRIBE` e no `SHOW CREATE`, acompanham renomeações, entram no backup e viram a **descrição no Power BI**.

## `SHOW CREATE`: o banco como código

```sql
SHOW CREATE TABLE vendas.fatos.itens      -- o CREATE (ou a regra PARSE que a gera), ordenação, regras que a leem, comentários
SHOW CREATE MVW vendas.gold.resumo        -- também VIEW, MEASURE e FUNCTION
SHOW CREATE SECTION vendas.fatos
SHOW CREATE CATALOG vendas                -- o script do catálogo inteiro
```

`SHOW CREATE CATALOG` gera um script que recria tudo num banco vazio, **na ordem das dependências**: seções, tabelas e regras `PARSE` (`REF`, `EMIT TO`, origem das regras), medidas, MVWs, views, `OPTIMIZE … ORDER BY` e comentários. Guarde no Git para revisar mudanças e montar outros ambientes. Os dados vão pelo `BACKUP` ou pelo `CLONE`.

## `OPTIMIZE`

```sql
OPTIMIZE vendas.fatos.itens, vendas.fatos.estornos       -- junta os arquivos de cada tabela num só
OPTIMIZE CATALOG vendas                                  -- ou SECTION, ou OPTIMIZE (banco inteiro, DBA)
OPTIMIZE vendas.fatos.itens ORDER BY (data, cliente_id)  -- e organiza por essas colunas
OPTIMIZE vendas.fatos.itens ORDER BY NONE                -- volta à ordem de chegada
```

- Reescreve a tabela num arquivo, já com o que não tinha sido publicado, e compacta o motor de gravação.
- `ORDER BY`: filtros por essas colunas leem menos dados. A ordem **fica salva** e vale nas próximas reescritas (como o *liquid clustering*); registros novos entram no fim até o próximo `OPTIMIZE`.
- O lote já faz a manutenção básica: fatos ganham um arquivo por lote e são juntadas ao chegar a 32.

## `EXPLAIN`

```sql
EXPLAIN SELECT cliente_id, SUM(valor) FROM vendas.fatos.itens GROUP BY cliente_id
EXPLAIN ANALYZE SELECT ...     -- roda e mostra o tempo e as linhas de cada etapa
```

Mostra o plano lógico e o físico e, no fim, **avisos de modelagem**:

| Aviso | Por quê |
|---|---|
| Produto cartesiano | Tabelas sem ligação ou `CROSS JOIN`: multiplica linhas |
| `JOIN` entre duas fatos | Costuma multiplicar linhas; junte pela dimensão comum |
| `SELECT *` numa fato grande | Lê colunas sem necessidade |
| Fato grande sem filtro | A partir de 1 milhão de linhas |

## Receita para consultas rápidas

1. Agregue o que muitos usam numa **MVW** (`INCREMENTAL BY` em fatos por data).
2. `OPTIMIZE … ORDER BY` na coluna mais filtrada (data, filial).
3. Leia só as colunas necessárias e filtre por período.
4. Use `EXPLAIN` para ver os avisos.
5. Para muitos painéis ao vivo, prefira o modo **Importar** do Power BI.
