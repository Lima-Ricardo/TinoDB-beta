# Referência do TinoDB 2.0 (beta)

Instalação em detalhe, configuração, todos os comandos, a interface, a API HTTP e a conexão com o Power BI. Para começar rápido, veja o [Comece aqui](COMECE-AQUI.md).

## Instalação e operação

### Depois de instalar
- **Interface:** http://localhost:8467
- **Power BI:** servidor `localhost:8466`
- `tino --help` mostra os modos e as variáveis; `tino --version`, a versão.
- **Onde ficam os dados:** Windows `%LOCALAPPDATA%\TinoDB`, macOS `~/Library/Application Support/TinoDB`, Linux `~/.local/share/tinodb`, Docker `/data` (ou `TINO_DADOS` para escolher outro lugar).

### Configuração: `tino.toml`
Tudo é opcional: o que não estiver no arquivo usa o padrão. Uma variável de ambiente (`TINO_PORTA=9000`) vale mais que o arquivo, para ajustes pontuais.

```toml
[dados]
pasta = "D:\\TinoDB\\dados"

[rede]
endereco = "127.0.0.1"          # só este computador; "0.0.0.0" abre para a rede (veja abaixo)
porta = 8466                    # conector Postgres (Power BI)
porta_interface = 8467
permitir = ["192.168.0.0/16"]   # quem pode conectar; o próprio computador sempre pode

[tls]
nomes = ["bd.empresa.local"]    # nomes/IPs do servidor no certificado local

[backup]
pasta = "E:\\backups\\tinodb"   # de preferência outro disco
intervalo_horas = 2

[log]
arquivo = "logs\\tinodb.log"    # relativo à pasta deste arquivo
```

| Comando | Para quê |
|---|---|
| `tino config` | Mostra o valor em vigor de cada chave e de onde veio (arquivo, variável ou padrão) |
| `tino config exemplo` | Modelo comentado com todas as chaves |
| `tino --config C:\caminho\tino.toml servir` | Usa um arquivo específico |

**Onde o arquivo é procurado:** `--config`, a variável `TINO_CONFIG`, a pasta atual, a pasta do executável e a pasta do sistema (Windows `C:\ProgramData\TinoDB`, Linux `/etc/tinodb`). Chave desconhecida, tipo errado ou valor fora do limite param a abertura com a explicação (um erro de digitação nunca é ignorado). **Senha nunca vai no arquivo**: o primeiro DBA usa `senha_arquivo`, o caminho de um arquivo com a senha.

### Rodar como serviço
O TinoDB inicia com o computador, reinicia sozinho se cair e roda numa conta própria, de privilégio mínimo.

```powershell
tino servico instalar            # Windows: PowerShell como administrador · Linux: sudo
tino servico status
tino servico parar | iniciar
tino servico remover             # remove o serviço; dados e configuração ficam
```

| | Windows | Linux |
|---|---|---|
| Serviço | `TinoDB` (Serviços do Windows), início automático | `tinodb.service` (systemd) |
| Conta | `NT SERVICE\TinoDB` (conta virtual, sem senha, privilégio mínimo) | usuário de sistema `tinodb`, sem login |
| Configuração | `C:\ProgramData\TinoDB\tino.toml` | `/etc/tinodb/tino.toml` (root escreve, o serviço lê) |
| Dados | `C:\ProgramData\TinoDB\dados` (só sistema, administradores e o serviço acessam) | `/var/lib/tinodb` (700, do usuário `tinodb`) |
| Log | `C:\ProgramData\TinoDB\logs\tinodb.log` (gira a cada 20 MB) | `journalctl -u tinodb` |
| Se cair | Reinicia após 5 s, 30 s e 2 min | Reinicia após 5 s |
| Proteções | Pasta de dados fechada aos demais usuários | Sistema de arquivos só leitura fora dos dados, sem novos privilégios, `/home` invisível |

A configuração é criada na primeira instalação (`--dados D:\TinoDB` escolhe a pasta). Instalar sobre uma pasta que já tem dados repassa a chave mestra dos backups para a conta do serviço.

### Acesso pela rede (com segurança)
Por padrão o TinoDB só aceita conexões do próprio computador. Com `rede.endereco = "0.0.0.0"` (ou o IP da máquina), ele entra no **modo rede**, com estas exigências automáticas:

| Exigência | Por quê |
|---|---|
| TLS obrigatório: o TinoDB não abre com `tls.ligado = false` | Senha e dados nunca passam abertos pela rede |
| Conexão de outra máquina sem TLS é recusada, com o motivo | Ferramenta mal configurada não manda a senha em texto |
| Interface só por **HTTPS** (`https://servidor:8467`) | O login da interface também é cifrado |
| O banco precisa ter usuários para abrir | Sem usuários, qualquer um na rede entraria como administrador |
| `rede.permitir` (opcional) | Só as faixas de endereço listadas conectam, nas duas portas |

O primeiro DBA pode vir da configuração, criado só se o banco ainda não tiver usuários:
```toml
[primeiro_dba]
usuario = "dba@empresa.com"
senha_arquivo = "senha_dba.txt"     # ou a variável TINO_DBA_SENHA
```

Coloque em `tls.nomes` o nome e o IP que os clientes usam para chegar ao servidor (o certificado local passa a valer para eles; ao mudar os nomes, uma nova autoridade é criada e precisa ser confiada de novo). Com certificado da empresa, use `tls.certificado` e `tls.chave`. No firewall, libere só as portas 8466 e 8467, e de preferência só para a rede da empresa.

### Atualizar o TinoDB
Basta trocar o executável (ou rodar o instalador / `apt install` da versão nova). A pasta de dados guarda o formato em que está gravada (`tinodb.formato`):

- **Versão nova, formato antigo:** ao abrir, o TinoDB faz uma cópia de segurança (`pre-migracao-f<n>-<data>` dentro da pasta dos dados) e migra, passo a passo. Se algo falhar, ele para e diz como voltar.
- **Versão antiga, formato novo** (voltou de versão): o TinoDB **recusa abrir**, sem mexer em nada, e diz qual versão instalar.
- Os backups (`.tinobak`) também guardam o formato; um backup de versão mais nova é recusado com a explicação.

### Reabrir depois de parar ou cair
O analítico (Parquet) é guardado com um manifesto (`parquet/publicado.json`) a cada lote. Ao reabrir, inclusive depois de uma queda de energia, as tabelas voltam na hora com os arquivos que já estavam publicados, e só o que foi gravado depois do último lote é publicado de novo. Tabela restaurada (`RESTORE`), esvaziada (`TRUNCATE`), com a modelagem alterada ou com o registro de alterações vencido é publicada do zero, como antes. As views materializadas (MVW) são recalculadas ao abrir.

### Relatar um problema: `tino diagnostico`
```bash
tino diagnostico
```
Mostra e grava num arquivo (`tino-diagnostico-<n>.txt`, na pasta atual) o retrato da instalação: versão, sistema, configuração em vigor, pasta dos dados (tamanho, formato, espaço livre, proteção da chave mestra), portas, estado do serviço e o fim do log. Não abre o banco (funciona com ele rodando ou parado) e **não leva senhas, chaves nem dados das tabelas**. Anexe o arquivo ao relato do problema.


## Exemplo completo: do JSON à estrela

```sql
-- 0. Catálogos e seções vêm antes das tabelas
CREATE CATALOG ingestao
CREATE SECTION ingestao.api
CREATE CATALOG vendas
CREATE SECTION vendas.cadastro
CREATE SECTION vendas.fatos

-- 1. Área de pouso: o JSON entra cru, do jeito que a API manda
CREATE FACT IF NOT EXISTS ingestao.api.pedidos (
  _id        GUID AUTO,
  pedido_id  STRING NOT NULL
) IDEMPOTENT BY (pedido_id)

-- arquivo de exemplo: exemplos/pedidos_api.ndjson deste repositório (ajuste o caminho)
INSERT BULK INTO ingestao.api.pedidos FROM 'C:/exemplos/pedidos_api.ndjson'

-- 2. Raio-x: tipos, % preenchido, valores distintos e sugestões de modelagem
EXPLORE ingestao.api.pedidos

-- 3. Dimensões extraídas de dentro do JSON (regras permanentes)
PARSE DIM vendas.cadastro.clientes FROM ingestao.api.pedidos
  KEY cliente.id AS cliente_id
  VALUE cliente.nome AS nome, cliente.cidade AS cidade
  LATEST BY data

PARSE DIM vendas.cadastro.produtos FROM ingestao.api.pedidos
  KEY itens[].produto_id AS produto_id
  VALUE itens[].descricao AS descricao

-- 4. Fato: uma linha por item do pedido
PARSE FACT vendas.fatos.itens FROM ingestao.api.pedidos
  GRAIN itens[]
  KEYS pedido_id, data, cliente.id AS cliente_id, itens[].produto_id AS produto_id
  MEASURES itens[].qtd AS qtd, itens[].valor AS valor_unitario

-- 5. Consulta em estrela
REFRESH
SELECT c.nome, p.descricao, SUM(f.qtd * f.valor_unitario) AS receita
FROM vendas.fatos.itens f
JOIN vendas.cadastro.clientes c ON f.cliente_id = c.cliente_id
JOIN vendas.cadastro.produtos p ON f.produto_id = p.produto_id
GROUP BY c.nome, p.descricao
ORDER BY receita DESC
```

A partir daí, cada pedido novo gravado em `ingestao.api.pedidos` atualiza as dimensões e gera suas linhas na fato automaticamente.

---

## Referência dos comandos

O `;` no final é **opcional**. Palavras-chave não diferenciam maiúsculas de minúsculas.

### Catálogos e seções
A ordem é obrigatória: **catálogo → seção → tabela**. Num script, basta criar tudo em sequência.

```sql
CREATE CATALOG [IF NOT EXISTS] bronze
CREATE SECTION [IF NOT EXISTS] bronze.vendas

ALTER CATALOG bronze RENAME TO catalogo_bronze
ALTER SECTION catalogo_bronze.vendas RENAME TO comercial
ALTER TABLE catalogo_bronze.comercial.pedidos RENAME TO pedidos_api            -- mesma seção
ALTER TABLE catalogo_bronze.comercial.pedidos_api RENAME TO catalogo_bronze.api.pedidos   -- outra seção

TRUNCATE [TABLE] bronze.vendas.pedidos              -- apaga os registros; tabela, modelagem e regras continuam
DROP TABLE [IF EXISTS] bronze.vendas.pedidos [CASCADE]
DROP SECTION [IF EXISTS] bronze.vendas [CASCADE]
DROP CATALOG [IF EXISTS] bronze [CASCADE]

SHOW CATALOGS
SHOW SECTIONS [catalogo]
```

| Situação | Comportamento |
|---|---|
| Criar seção sem o catálogo, ou tabela sem a seção | Recusado, dizendo o comando que falta (`crie antes com CREATE CATALOG bronze`) |
| Renomear | Instantâneo: os registros não são copiados. As regras `PARSE` passam a usar os nomes novos sozinhas. Renomear um catálogo muda o nome do banco de dados nas conexões do Power BI |
| `DROP CATALOG` / `DROP SECTION` com conteúdo | Recusado, com a lista do que existe lá; `CASCADE` apaga tudo |
| `DROP TABLE` de tabela usada por regra `PARSE` (origem ou destino) | Recusado, com a lista das regras; `CASCADE` apaga a tabela e as regras (as tabelas geradas continuam) |
| `TRUNCATE` numa origem de regras | As tabelas geradas mantêm os dados (o aviso diz quais são) |
| `DROP` e `TRUNCATE` pela interface | Pedem confirmação antes de executar |
| Catálogos reservados | `sys`, `datafusion`, `information_schema` e `pg_catalog` não podem ser criados |

Bancos criados antes desta versão continuam funcionando: os catálogos e as seções das tabelas existentes são reconhecidos sozinhos.

### Criar tabelas
```sql
CREATE [IF NOT EXISTS] FACT | DIMENSION | BRIDGE catalogo.secao.tabela (
  campo TIPO [AUTO] [NOT NULL] [PRIMARY KEY], ...
) [MUTABLE] [IDEMPOTENT BY (campo, ...)]
```

| Elemento | Significado |
|---|---|
| `FACT` | Eventos e transações. **Imutável por padrão** |
| `FACT ... MUTABLE` | Aceita alteração direta (dados vivos da aplicação, como um carrinho) |
| `DIMENSION` | Cadastros (cliente, produto). Reenviar com dados diferentes atualiza |
| `BRIDGE` | Muitos para muitos |
| `AUTO` | Gerado pelo banco quando ausente: `GUID AUTO` (UUIDv7) ou `ID AUTO` / `INT AUTO` (sequência 1, 2, 3...; um valor informado faz a sequência continuar depois dele) |
| `PRIMARY KEY` | Campo que identifica o registro (implica `NOT NULL`) |
| `IDEMPOTENT BY` | Campos de negócio que identificam o registro: reenvio não duplica |

**Tipos:** `STRING`, `INT` (ou `ID`), `DECIMAL` ou `DECIMAL(p, s)`, `BOOLEAN`, `DATE`, `DATETIME`, `GUID`, `JSON`.

**Restrições por campo:**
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
  canal     STRING DEFAULT 'loja',
  criado_em DATETIME DEFAULT NOW()
) IDEMPOTENT BY (numero)
```

| Restrição | Comportamento |
|---|---|
| `REF tabela [REQUIRED\|OPTIONAL]` | O valor precisa existir como chave na tabela referenciada; o campo assume o tipo dessa chave. No Power BI, vira o relacionamento (mesmo com nomes diferentes) |
| `CARRY (campos)` | Copia campos da tabela referenciada na gravação (`cliente_nome`): o histórico fica como era no dia |
| `CHECK (regra)` | Comparações, `AND/OR/NOT`, `BETWEEN`, `IN`, `IS NULL`, `LIKE`/`ILIKE`, contas e funções (`UPPER`, `LOWER`, `TRIM`, `LENGTH`, `CONCAT`, `ROUND`, `ABS`, `COALESCE`); campo vazio não bloqueia (use `NOT NULL`) |
| `UNIQUE` | O valor não pode se repetir na tabela (vazios podem) |
| `DEFAULT valor` | Valor quando o campo não vem: texto, número, `TRUE`/`FALSE`, `NOW()`, `TODAY()` |
| `IN (...)`, `PATTERN '...'` | Lista de valores permitidos; formato do texto inteiro (expressão regular) |
| Quarentena | Todo registro recusado (inclusive linha de JSON quebrada) vai para **`sys.log.quarentena`**, com o motivo, para corrigir e reenviar |
`DECIMAL(10,2)` recusa valores com mais de 2 casas (em vez de arredondar em silêncio). Sem `PRIMARY KEY` nem `AUTO`, o banco gera um `_id` para cada registro.

### Gravar
```sql
INSERT INTO tabela VALUE { "campo": "valor", ... }
INSERT INTO tabela VALUES [ { ... }, { ... } ]
INSERT BULK INTO tabela FROM 'arquivo.ndjson'      -- um JSON por linha
```
O resultado informa quantos registros foram **gravados**, **atualizados**, **inalterados**, **repetidos** (idempotência) e **recusados** (com o motivo).

### Importar e exportar arquivos: `COPY`
```sql
COPY vendas.cadastro.clientes FROM 'C:\dados\clientes.csv' WITH (HEADER, DELIMITER ';')
COPY vendas.fatos.itens FROM 'C:\dados\itens.parquet'
COPY vendas.fatos.vendas FROM 'C:\dados\Vendas 2026.xlsx' WITH (SHEET 'Março', SKIP_ROWS 3)   -- Excel: aba e linhas de título
COPY ingestao.api.eventos FROM 'C:\dados\eventos.json'          -- lista JSON ou um JSON por linha
COPY vendas.cadastro.clientes FROM 'C:\dados\sa1.csv' WITH (DELIMITER ';', ENCODING 'latin1')
COPY vendas.cadastro.clientes (cod, nome, IGNORE, cidade) FROM 'C:\dados\sem_cabecalho.txt' WITH (HEADER FALSE, ENCODING 'CP850')
COPY vendas.fatos.itens FROM 'C:\dados\itens.csv' WITH (ON_ERROR stop)   -- tudo ou nada
COPY vendas.fatos.itens FROM 'C:\dados\itens.csv' WITH (SKIP_EXISTING)            -- só o que ainda não está na tabela
COPY vendas.fatos.itens FROM 'C:\dados\itens.csv' WITH (SKIP_EXISTING ON (pedido, item))
SHOW ENCODINGS

COPY vendas.fatos.itens TO 'C:\exporta\itens.parquet'
COPY (SELECT cliente_id, SUM(valor) FROM vendas.fatos.itens GROUP BY cliente_id) TO 'C:\exporta\resumo.csv' WITH (DELIMITER ';')
COPY vendas.cadastro.clientes TO 'C:\exporta\clientes.csv' WITH (ENCODING 'windows-1252')   -- para sistemas antigos
```
- **Formato pela extensão:** `.csv`/`.txt`, `.tsv`, `.parquet`, `.json`/`.ndjson`/`.jsonl`, Excel `.xlsx`/`.xlsm`/`.xls`/`.xlsb` e `.ods` (ou `WITH (FORMAT csv|tsv|parquet|json|excel)`). Opções do CSV: `HEADER [TRUE|FALSE]` (padrão: com cabeçalho) e `DELIMITER ';'`.
- **Colunas (padrão do PostgreSQL):** com cabeçalho, os nomes vêm dele. Sem cabeçalho, diga as colunas do arquivo na ordem: `COPY t (a, b, c) FROM ... WITH (HEADER FALSE)`; sem a lista, o TinoDB recusa e mostra o comando certo (nunca adivinha a ordem). A lista também renomeia um cabeçalho com outros nomes (`Código` → `cod`; o cabeçalho é pulado), e `IGNORE` pula uma coluna do arquivo.
- **Encoding:** por dentro tudo é UTF-8; `ENCODING` converte na entrada e na saída. Aceita todos os encodings do padrão da web (UTF-8, UTF-16, Windows-1250 a 1258, ISO-8859-1 a 16, KOI8, Shift_JIS, GBK, Big5, EUC-KR...) e as páginas de código do DOS (`CP850`, `CP437`, de sistemas antigos); `latin1`/`iso-8859-1` = `windows-1252`. Sem `ENCODING`, detecta (BOM, UTF-8 válido ou palpite pelo conteúdo) e avisa qual usou. Na exportação, caractere que não existe no destino sai como `?` e é contado. `SHOW ENCODINGS` lista todos.
- **Reimportação sem duplicar:** `SKIP_EXISTING` (como o `drop_duplicates` do pandas) só grava as linhas que ainda não estão na tabela, nem repetidas no próprio arquivo (fica a primeira). Sem lista, compara a linha inteira (sem os campos gerados, como `_id`); com `ON (pedido, item)`, só essas colunas. O resumo informa os **pulados**. Sem índice, lê a tabela uma vez e guarda só os hashes das linhas do arquivo (memória proporcional ao arquivo, não à tabela); com `DEDUPE EXACT` na tabela, o índice de hashes já descarta as cópias na gravação (bom para fatos grandes reimportadas sempre). Tabelas com chave (`PRIMARY KEY`, `IDEMPOTENT BY`) já não duplicam de qualquer jeito.
- **Registro das importações (`sys.log.importacoes`):** cada `COPY ... FROM` registra quem, quando, arquivo, tabela, tamanho, encoding, lidos, gravados, pulados, recusados, duração e a **impressão digital** (SHA-256) do arquivo. Importar de novo o mesmo arquivo na mesma tabela mostra um aviso (e a interface pergunta: pular o que já existe, importar mesmo assim ou cancelar). Gravado no LSM (~200 bytes por importação) e publicado em Parquet para consultar com SQL. Só o DBA limpa: `TRUNCATE sys.log.importacoes` (a tabela continua, vazia) ou `DELETE FROM sys.log.importacoes WHERE quando < '2026-01-01'`; o que for apagado deixa de ser reconhecido na reimportação.
- **Formatos brasileiros:** `DECIMAL ','` lê números como `1.234,56` e `R$ 10,5`; `DATEFORMAT 'DD/MM/YYYY'` lê datas como `04/10/2026` (aceita `DD`, `MM`, `YYYY`, `YY`, `HH24`, `MI`, `SS` e qualquer separador, ex.: `'DD/MM/YYYY HH24:MI:SS'`, `'MM/DD/YYYY'`; a hora é opcional no valor). Data inexistente (31/02) vai para a quarentena. Valem para as colunas declaradas e para as livres (que viram número ou data AAAA-MM-DD). Na interface, os dois são detectados pela prévia.
- **Encoding no conector Postgres:** o cliente que pede outro `client_encoding` (psql no console do Windows, driver ODBC "ANSI", sistemas antigos em `LATIN1`/`WIN1252`) recebe e manda texto nesse encoding: consultas, parâmetros, resultados, nomes de colunas e erros são convertidos na hora (também com `SET client_encoding`). Caractere que não existe no encoding do cliente sai como `?`. Cliente em UTF-8 (o comum) não passa por conversão nenhuma.
- **Bulk, tudo o que houver no arquivo:** padrão `ON_ERROR ignore`, o que está certo entra e o resto vai para a quarentena com a linha e o motivo. `ON_ERROR stop` é tudo ou nada: confere o arquivo inteiro antes e, se um registro tiver problema, nada é gravado (e a mensagem mostra as linhas). Reimportar o mesmo arquivo é seguro: a chave primária não duplica.
- **Importar** passa pela gravação normal: tipos, regras, idempotência, `PARSE`, `EMIT`; o que não passa vai para `sys.log.quarentena` com o motivo. É feito em lotes, sem carregar o arquivo inteiro na memória.
- **Excel:** `SHEET 'nome'` escolhe a aba (padrão: a primeira; aba errada mostra a lista); `SKIP_ROWS n` pula título e linhas acima do cabeçalho (o cabeçalho é a primeira linha com algo a partir dali; linhas vazias no meio são puladas). Números e datas vêm com o tipo da planilha; o que foi digitado como texto segue `DECIMAL ','` e `DATEFORMAT`. Célula com erro (`#DIV/0!`, `#N/D`) vai para a quarentena com a célula (`C7`). Coluna com dados e sem nome, ou nome repetido no cabeçalho, é recusada com a posição. A lista de colunas e `IGNORE` valem como no CSV. A planilha é lida inteira na memória (o formato do Excel é compactado); a exportação é para CSV (`DELIMITER ';'`, que o Excel abre). Na interface, a prévia mostra as abas e acha o cabeçalho sozinha.
- **Desfazer uma importação:** `UNDO IMPORT LAST` (a sua última) ou `UNDO IMPORT 'id'` (o `id` de `sys.log.importacoes`; bastam os 8 primeiros caracteres). O que a importação gravou sai (fica entre os apagados, como num `DELETE`) e o que ela alterou volta a ser como era, **inclusive nas tabelas das regras** (`PARSE DIM`/`PARSE FACT`, `EMIT`). Se outra gravação mexeu depois num desses registros, recusa e mostra quais (para não apagar o trabalho de ninguém). Precisa poder alterar todas as tabelas tocadas; a importação fica como `desfeito por ...` no registro. Vale pelo prazo do registro de alterações (`TINO_LIXEIRA_DIAS`, padrão 7 dias). Na interface: botão **Desfazer** nas importações recentes.
- **Tipos no CSV:** cada valor vira o tipo declarado da coluna (`sim`/`true` → `TRUE`, `1500.50` → decimal, datas). Coluna `STRING` continua texto, então um CEP `01234` não perde o zero. Colunas não declaradas: números e `TRUE`/`FALSE` viram número e booleano (com zero à esquerda, continuam texto). Campo vazio fica nulo.
- **Exportar** grava um arquivo só, a partir de uma tabela ou de qualquer `SELECT` (com medidas, `DEDUPE`, `AS OF`...). Não sobrescreve arquivo existente.
- **Permissão:** importar, quem modela no catálogo; exportar (gravar arquivos no disco do servidor), só o DBA, como no Postgres. Para exportar resultados no seu computador, use a interface (CSV/Excel) ou o Power BI.

### Alterar e apagar: `UPDATE`, `DELETE`, `UNDELETE`
```sql
UPDATE vendas.cadastro.clientes SET cidade = UPPER(cidade), ativo = FALSE WHERE cidade LIKE 'u%'
UPDATE ALL vendas.cadastro.clientes SET ativo = TRUE      -- todos os registros: precisa do ALL

DELETE FROM vendas.fatos.itens WHERE data < '2026-01-01'
DELETE ALL FROM ingestao.api.testes                      -- todos: precisa do ALL (só o DBA)

UNDELETE FROM vendas.fatos.itens                         -- devolve o que foi apagado
UNDELETE FROM vendas.fatos.itens WHERE _deleted_at >= '2026-10-02 14:58' AND _deleted_by = 'joao'
```

- `WHERE` e `SET` usam as expressões do `CHECK`. Os valores do `SET` são calculados sobre o registro como estava (como no SQL).
- **Sem `WHERE` é recusado.** Para mexer em todos os registros, escreva `UPDATE ALL` ou `DELETE ALL`.
- **Tudo ou nada por lote:** se um registro falhar numa regra (`UNIQUE`, `CHECK`, `REF`...), nada daquele lote é gravado, e a mensagem diz por quê.
- **`DELETE` não apaga de vez:** o registro sai das consultas e fica guardado por 7 dias (o prazo da lixeira) para o `UNDELETE`, que aceita condição sobre os campos e sobre `_deleted_at` (UTC) e `_deleted_by`. Se outro registro já ocupa a mesma chave, ele não volta (e a mensagem conta quantos).
- **Fatos:** imutáveis por padrão. `UPDATE` só em dimensões e em fatos `MUTABLE`; numa fato comum, a correção é um ajuste (linha nova) ou `CANCEL`. `DELETE` funciona em fatos. Tabelas com saldo (`BALANCE BY`) não aceitam `UPDATE` nem `DELETE`, para o saldo continuar certo: use `CANCEL`.
- A chave do registro (`PRIMARY KEY`, `IDEMPOTENT BY`, `_id`) não muda num `UPDATE`.
- O resultado aparece na hora (a tabela é publicada no analítico em seguida). Alterar uma tabela de origem não refaz as tabelas geradas por regras `PARSE`: elas valem para registros novos.
- **Registro de alterações:** cada gravação, alteração e exclusão guarda o "antes", com quem e quando, por 7 dias.
- **Permissão:** engenheiro do catálogo (`UPDATE`, `DELETE ... WHERE`, `UNDELETE`); `DELETE ALL`, só o DBA.

### Mudar a estrutura e as regras: `ALTER TABLE` e `ALTER RULES`
```sql
-- Estrutura (colunas)
ALTER TABLE vendas.fatos.pedidos ADD COLUMN canal STRING DEFAULT 'loja'      -- quem já existe recebe o DEFAULT
ALTER TABLE vendas.fatos.pedidos RENAME COLUMN canal TO canal_venda
ALTER TABLE vendas.fatos.pedidos ALTER COLUMN valor TYPE DECIMAL(12,2)
ALTER TABLE vendas.fatos.pedidos DROP COLUMN observacao
ALTER TABLE vendas.fatos.pedidos RENAME TO pedidos_loja                      -- (já existia)

-- Regras de negócio
ALTER RULES vendas.fatos.pedidos ALTER COLUMN valor SET CHECK (valor > 0) COMMENT 'sem valor zero'
ALTER RULES vendas.fatos.pedidos ALTER COLUMN valor DROP CHECK
ALTER RULES vendas.fatos.pedidos ALTER COLUMN email SET UNIQUE               -- também NOT NULL, IN (...), PATTERN '...', DEFAULT, REF tabela
ALTER RULES vendas.fatos.pedidos ALTER COLUMN cliente SET REF vendas.cadastro.clientes REQUIRED
ALTER RULES vendas.fatos.pedidos ADD EMIT TO estoque.cadastro.movimentos FOR EACH item IN itens (produto = item.produto, qtd = -item.qtd)
ALTER RULES vendas.fatos.pedidos DROP EMIT TO estoque.cadastro.movimentos   -- também ADD/DROP ON CANCEL EMIT TO
ALTER RULES ingestao.iot.leituras SET DEDUPE EXACT                           -- ou DROP DEDUPE
```
- **Conferido antes de mudar:** a regra nova vale para os registros que já existem. Se algum não atende (tipo que não converte, `CHECK` quebrado, valor repetido num `UNIQUE`, `REF` para algo que não existe), **nada muda** e a mensagem conta quantos e mostra um exemplo.
- **Renomear coluna:** os registros, a chave, a ordenação do `OPTIMIZE` e as regras `PARSE` (as colunas que elas geram e os caminhos que leem) passam a usar o nome novo. Medidas e MVWs que citam a coluna são listadas para conferir.
- **Mudar tipo:** converte todos os valores (texto ↔ número, data ↔ data e hora, `sim`/`1` → `TRUE`...), respeitando as casas do `DECIMAL`. Se um valor não converte, nada muda.
- **Tirar coluna:** recusado se ela é a chave ou se uma regra `PARSE`/`EMIT` usa a coluna. Os valores continuam no registro de alterações por 7 dias.
- Não mudam: a chave (`PRIMARY KEY` é definida no `CREATE`; `IDEMPOTENT BY` e `_id` não mudam de nome nem de tipo).
- Tudo vai para o histórico (`sys.log.historico`), com o `COMMENT`. **Permissão:** o dono da tabela (engenheiro) ou o DBA.

### Sincronizar: `MERGE INTO`
```sql
MERGE INTO vendas.cadastro.clientes AS t
USING ingestao.api.clientes AS s                    -- ou USING (SELECT ...) AS s
ON t.cliente_id = s.id                              -- uma ou mais igualdades, com AND
WHEN MATCHED AND s.ativo = FALSE THEN DELETE
WHEN MATCHED THEN UPDATE SET nome = s.nome, pontos = t.pontos + s.pontos   -- ou UPDATE SET *
WHEN NOT MATCHED THEN INSERT (cliente_id, nome) VALUES (s.id, s.nome)      -- ou INSERT *
```
- Para cada linha da origem vale a primeira cláusula `WHEN` que servir. As expressões enxergam o destino e a origem pelos apelidos (sem apelido, o nome curto da tabela).
- `UPDATE SET *` copia as colunas da origem com o mesmo nome; `INSERT *` grava a linha da origem como está.
- Duas linhas da origem para o mesmo registro do destino: recusado, sem alterar nada.
- Inserções passam pela gravação normal (validação, idempotência, regras `PARSE`, `EMIT`). Alterações e exclusões vão em lotes atômicos, com o "antes" guardado; o que o `MERGE` apaga volta com `UNDELETE`.
- Fatos imutáveis aceitam `MERGE` com `INSERT` e `DELETE`, não com `UPDATE`. O resultado conta o que mudou de verdade (registro já igual à origem não conta).
- **Permissão:** modelar no catálogo do destino e ler a origem.

### Consultar o passado: `AS OF`
```sql
SELECT * FROM vendas.cadastro.produtos AS OF '2026-10-03 14:00'          -- data e hora em UTC
SELECT SUM(qtd) FROM vendas.fatos.itens AS OF 2 HOURS AGO                -- ou MINUTES, DAYS
SELECT p.codigo, p.preco AS preco_ontem, hoje.preco
FROM vendas.cadastro.produtos AS OF 1 DAYS AGO p
JOIN vendas.cadastro.produtos hoje ON p.codigo = hoje.codigo             -- passado x presente
```
A tabela aparece exatamente como estava naquele momento: o TinoDB parte do estado atual e desfaz, da mais nova para a mais antiga, as gravações, alterações e exclusões feitas depois. Vale para qualquer tabela, no console, no terminal e pelas ferramentas de BI conectadas, e respeita as permissões de leitura. Alcança os últimos 7 dias, o tempo que o registro de alterações guarda (`TINO_LIXEIRA_DIAS`). Não vale para MVWs: use a tabela de origem.

### Modelagem dimensional
```sql
EXPLORE tabela [LIMIT n]

PARSE DIM destino FROM origem
  KEY caminho [AS nome]
  [VALUE caminho [AS nome], ...]
  [LATEST BY caminho]

PARSE FACT destino FROM origem
  [GRAIN lista[]]
  KEYS caminho [AS nome], ...
  [MEASURES caminho [AS nome], ...]
```

| Elemento | Significado |
|---|---|
| Caminhos | `cliente.id` (objeto aninhado), `itens[].produto_id` (dentro de uma lista) |
| `EXPLORE` | Cada campo com tipo, % preenchido, distintos, exemplos e sugestão: chave primária, chave estrangeira (e para qual dimensão), medida, data, atributo de qual entidade |
| `PARSE DIM` | Um registro por chave distinta. Com dados diferentes para a mesma chave, vence o maior `LATEST BY` (ou, sem ele, a ordem de chegada). Um registro atrasado não desfaz a versão atual |
| `PARSE FACT` | Sem `GRAIN`: uma linha por documento (para APIs que já mandam a visão consolidada). Com `GRAIN itens[]`: uma linha por item, e as chaves do documento "pai" valem para todos os itens. Medidas precisam ser numéricas, senão a linha é recusada com explicação |
| Regra permanente | Os dois `PARSE` ficam ativos: cada registro novo da origem atualiza a dimensão e gera as linhas da fato. Reprocessar nunca duplica (cada linha da fato guarda o documento e o item de origem em `_linha` e `_origem`) |

### Eventos de negócio: `EMIT TO`, `BALANCE BY` e `CANCEL` (o caso do estoque)
Uma gravação gera registros em outras tabelas **no mesmo lote atômico**: ou entra tudo, ou nada.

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

| Regra | Comportamento |
|---|---|
| `EMIT TO destino [FOR EACH item IN lista] (campo = expressão)` | Um registro no destino (ou um por item), calculado com as mesmas expressões do `CHECK`, mais `:motivo`, `NOW()`, `TODAY()`, `SUM(lista.campo)`, `COUNT(lista)`, `COALESCE(...)`. O destino pode ter regras também (em cadeia) |
| `BALANCE BY chave [OF campo] INTO saldos [CHECK >= 0]` | Mantém o saldo (soma do `qtd`, ou do campo do `OF`) por chave; a tabela de saldos é criada sozinha (`saldo`, `atualizado_em`) |
| Venda sem estoque | Com `CHECK >= 0`, a operação inteira é **recusada** (nem o pedido, nem os movimentos entram) e vai para `sys.log.quarentena` com o motivo |
| `CANCEL ... [ITEMS (campo = valor)] [MOTIVO '...']` | Executa o `ON CANCEL` (estorno, devolução); cancelamento parcial por item; o mesmo registro (ou item) não é cancelado duas vezes. `SUM(itens.valor)` soma só os itens cancelados |

### Medidas
Uma conta guardada no banco e usada como se fosse uma coluna. O `GROUP BY` é automático.

```sql
CREATE MEASURE vendas.fatos.receita  = SUM(qtd * valor_unitario)              -- escrita à mão
CREATE MEASURE vendas.fatos.pedidos  = COUNT(DISTINCT pedido_id)
CREATE MEASURE vendas.fatos.ticket   = receita / pedidos                        -- medida usando medidas
CREATE MEASURE vendas.fatos.part     = PERCENT OF TOTAL(receita)                -- pronta: % do total
CREATE MEASURE vendas.fatos.cancel   = PERCENT(COUNT(CASE WHEN status = 'cancelado' THEN 1 END), COUNT(*))
CREATE OR REPLACE MEASURE vendas.fatos.receita = SUM(qtd * valor_unitario * 0.95)
DROP MEASURE [IF EXISTS] vendas.fatos.part
SHOW MEASURES

SELECT c.cidade, receita, ticket, part
FROM vendas.fatos.itens f JOIN vendas.cadastro.clientes c ON f.cliente_id = c.cliente_id
ORDER BY receita DESC
```

| Regra | Comportamento |
|---|---|
| Nome | `catalogo.secao.medida`; na consulta, basta o nome curto (ou o completo, se houver medidas com o mesmo nome em seções diferentes) |
| Conflito com coluna | Recusado: a medida não pode ter o nome de uma coluna do catálogo |
| Medida dentro de medida | Permitido; uma medida que usa a si mesma (direta ou indiretamente) é recusada |
| Funções prontas | `PERCENT(parte, total)` e `PERCENT OF TOTAL(valor)` |
| Renomear / apagar seção ou catálogo | As medidas vão junto; `DROP` sem `CASCADE` é recusado se houver medidas |

### Calendário automático
Todo catálogo com colunas `DATE` ganha a tabela **`catalogo.calendario.datas`**: um dia por linha, cobrindo os anos inteiros dos dados, atualizada a cada lote.

| Coluna | Exemplo (16/03/2024) |
|---|---|
| `data` (chave) | 2024-03-16 |
| `ano`, `semestre`, `trimestre`, `mes` | 2024, 1, 1, 3 |
| `nome_mes`, `mes_abrev` | Março, Mar |
| `ano_mes` (número, para ordenar), `mes_ano` | 202403, 2024-03 |
| `semana_ano`, `dia`, `dia_semana` (1 = domingo), `nome_dia` | 11, 16, 7, Sábado |
| `fim_de_semana` | true |

```sql
SELECT c.nome_mes, receita
FROM vendas.fatos.itens f JOIN vendas.calendario.datas c ON f.data = c.data
ORDER BY c.ano_mes
```

No Power BI, as fatos com uma coluna `data` já chegam **ligadas ao calendário** (relacionamento 1 para muitos), sem configuração. A seção `calendario` é reservada.

### Views materializadas (MVW)
O resultado da consulta fica gravado e é recalculado **sozinho, a cada lote**, quando as tabelas de origem mudam. Serve para relatórios pesados, para o Excel (que recebe as medidas já calculadas) e, no futuro, para os dashboards.

```sql
CREATE MVW vendas.gold.receita_mensal INCREMENTAL BY ano_mes AS
SELECT c.ano_mes, c.nome_mes, f.status, receita            -- medidas e GROUP BY automático valem aqui
FROM vendas.fatos.itens f JOIN vendas.calendario.datas c ON f.data = c.data

CREATE OR REPLACE MVW ...          -- troca a consulta
REFRESH MVW vendas.gold.receita_mensal [FULL]
DROP MVW [IF EXISTS] vendas.gold.receita_mensal [CASCADE]
```

| Regra | Comportamento |
|---|---|
| Recálculo | No lote, só quando alguma origem mudou; uma MVW pode ler outra (criada antes) |
| `INCREMENTAL BY coluna` | Mantém as linhas antes do último valor da coluna e recalcula daí em diante (ideal para fatos, que só recebem linhas novas). Um registro atrasado, com data anterior, entra com `REFRESH MVW ... FULL` |
| Coluna × medida com o mesmo nome | A coluna vence, dentro do `SELECT` que lê a tabela dela (como no SQL) |
| `DROP TABLE` de origem | Recusado se alguma MVW lê a tabela; `CASCADE` apaga as MVWs junto |
| Renomear tabela, seção ou catálogo | As MVWs acompanham (nome e consulta) |
| Power BI e Excel | A MVW aparece como uma tabela comum |

### Variáveis, funções e gatilhos: `DECLARE`, `@funcao(...)`, `TRIGGER`
**Variáveis de script** (valem até o fim do texto executado no terminal ou na interface):
```sql
DECLARE @inicio DATE = '2026-06-01'
DECLARE @minimo INT = 5
SET @minimo = @minimo * 2
SELECT COUNT(*) FROM vendas.fatos.itens WHERE data >= @inicio AND qtd >= @minimo
```

**Funções** guardadas no banco, com uma instrução por linha, terminando em `END`:
```sql
DECLARE FUNCTION vendas.fatos.faixa(valor DECIMAL) RETURNS STRING AS
  IF valor >= 1000 THEN RETURN 'alto'
  SET @dobro = valor * 2                -- variável local
  IF @dobro >= 200 THEN RETURN 'médio'
  RETURN 'baixo'
END

SELECT pedido_id, @vendas.fatos.faixa(valor) AS faixa FROM vendas.fatos.itens
SELECT @vendas.fatos.faixa(valor) AS faixa, COUNT(*) FROM vendas.fatos.itens GROUP BY @vendas.fatos.faixa(valor)
```
- Instruções: `IF condição THEN instrução`, `SET @local = expressão`, `INSERT INTO c.s.t (campos) VALUES (valores)` e `RETURN expressão`. As expressões são as do `CHECK` (contas, `LIKE`, `UPPER`, `CONCAT`, `ROUND`...), com os parâmetros por nome (`valor` ou `@valor`) e chamadas a outras funções (`@c.s.outra(x)`).
- `RETURNS` define o tipo devolvido (`STRING` se omitido). `DECLARE OR REPLACE FUNCTION` troca o corpo.
- Funções com `INSERT` gravam dados: só rodam por gatilho (numa consulta, são recusadas com explicação).
- `SHOW FUNCTIONS`, `SHOW CREATE FUNCTION c.s.f`, `DROP FUNCTION c.s.f` (recusado se um gatilho usa a função), `UNDROP FUNCTION c.s.f`.

**Gatilhos**: só a palavra `TRIGGER` liga um evento a uma função, sem a sintaxe tradicional:
```sql
DECLARE FUNCTION vendas.fatos.avisar(produto STRING, qtd INT) AS
  INSERT INTO vendas.fatos.avisos (msg, qtd) VALUES (CONCAT('pedido grande de ', produto), qtd)
  RETURN 1
END
TRIGGER @vendas.fatos.avisar(produto_id, qtd) ON INSERT INTO vendas.fatos.itens WHEN qtd > 100

TRIGGER @auditoria.log.registrar(usuario, origem) ON LOGIN       -- também ON UPDATE OF t, ON DELETE FROM t
SHOW TRIGGERS
DROP TRIGGER @vendas.fatos.avisar ON INSERT INTO vendas.fatos.itens
```
- Um disparo por registro: os argumentos são expressões sobre os campos do registro (no `UPDATE`, o registro novo; no `DELETE`, o apagado; no `LOGIN`, `usuario`, `origem` e `quando`). `WHEN` filtra.
- Disparam também pelas gravações de `COPY` e `MERGE`. O que a função grava passa pela gravação normal e pode disparar outros gatilhos, até 16 níveis.
- **Falha num gatilho não desfaz a gravação que o disparou:** a falha aparece na mensagem do comando e vai para `sys.log.historico`.
- **Permissão:** criar função, quem modela no catálogo; usar função numa consulta, quem consulta; gatilho de tabela, quem modela no catálogo dela; gatilho de `LOGIN`, só o DBA.

### Comentários e o banco como código: `COMMENT ON` e `SHOW CREATE`
```sql
COMMENT ON CATALOG vendas IS 'Vendas da loja física e online'
COMMENT ON TABLE vendas.fatos.itens IS 'Uma linha por item do pedido'
COMMENT ON COLUMN vendas.fatos.itens.qtd IS 'Quantidade vendida, em unidades'
COMMENT ON MEASURE vendas.fatos.receita IS 'Soma de qtd x valor, sem estornos'   -- também SECTION, MVW, VIEW
COMMENT ON TABLE vendas.fatos.itens IS NULL                                     -- tira o comentário

SHOW CREATE TABLE vendas.fatos.itens      -- o CREATE (ou a regra PARSE que a gera), ordenação, regras que a leem, comentários
SHOW CREATE MVW vendas.fatos.resumo       -- também VIEW e MEASURE
SHOW CREATE CATALOG vendas                -- o script do catálogo inteiro (também SECTION)
```
- Os comentários aparecem no `DESCRIBE`, no `SHOW CREATE`, acompanham renomeações, entram no backup e viram a **descrição no Power BI** (tabelas, colunas e medidas na exportação TMDL).
- O **`SHOW CREATE CATALOG`** gera um script que recria tudo num banco vazio: seções, tabelas e regras `PARSE` na ordem das dependências (`REF`, `EMIT TO`, origem das regras), medidas, MVWs, views (uma view depois das que ela usa), `OPTIMIZE ... ORDER BY` e comentários. Serve para versionar a estrutura no Git, revisar mudanças e montar outro ambiente. Os dados vão pelo `BACKUP` ou pelo `CLONE`.

### Views comuns (`CREATE VIEW`)
```sql
CREATE VIEW vendas.cadastro.clientes_ativos AS SELECT * FROM vendas.cadastro.clientes WHERE ativo
CREATE OR REPLACE VIEW vendas.cadastro.ativos_sp AS SELECT cod, nome FROM vendas.cadastro.clientes_ativos WHERE uf = 'SP'
DROP VIEW vendas.cadastro.clientes_ativos CASCADE      -- leva junto o que depende dela
UNDROP VIEW vendas.cadastro.clientes_ativos
```
A view comum guarda **só a consulta**, sem copiar dados: cada consulta que a usa roda a consulta dela, sempre sobre os dados atuais. Ela existe para **facilitar migrações** de SQL Server, Oracle, MySQL e Postgres. Para conta pesada (agregações, JOINs grandes), use a MVW, que guarda o resultado pronto.

- View pode usar outra view; ciclo (A usa B, B usa A) é recusado. Consulta que não funciona também é recusada, sem guardar nada.
- Aparece para as ferramentas de BI (`information_schema`) e no `SHOW TABLES`; entra no backup, no `CLONE` e na lixeira.
- **Permissão:** criar, quem modela no catálogo (e lê as tabelas da consulta); quem consulta a view precisa poder ler as tabelas de origem.

### Duplicatas (`DEDUPE`)
**Na consulta**, uma linha por chave:

```sql
SELECT * FROM ingestao.api.clientes_hist DEDUPE                                  -- cópias exatas dos campos de negócio
SELECT * FROM ingestao.api.clientes_hist DEDUPE BY cliente_id LATEST             -- a mais recente (ordem de chegada)
SELECT * FROM ingestao.api.clientes_hist DEDUPE BY cliente_id OLDEST
SELECT * FROM ingestao.api.clientes_hist DEDUPE BY cliente_id LATEST BY alterado_em
SELECT h.nome FROM ingestao.api.clientes_hist AS h DEDUPE BY cliente_id JOIN ...
```

Sem `BY`, compara todos os campos de negócio (ignora `_id` e as colunas internas). Sem a coluna de ordem, usa a ordem de chegada (o `_id` gerado pelo banco é ordenado pelo tempo).

**Na gravação**, para fatos que recebem a mesma leitura mais de uma vez (sensores, integrações que reenviam):

```sql
CREATE FACT ingestao.iot.leituras (_id GUID AUTO, sensor STRING, valor DECIMAL, lido_em DATETIME) DEDUPE EXACT

SELECT * FROM sys.log.duplicatas      -- as cópias descartadas, recuperáveis
```

A cópia exata (mesmos campos de negócio, em qualquer ordem) conta como **repetida** e é guardada em `sys.log.duplicatas` (quando, tabela, id do original e o JSON).

### Ordem do dicionário (`COLLATE`) e texto sem acento

Por padrão o texto é comparado byte a byte (rápido, mas `Zé` vem antes de `ana` e `Álvaro` depois de `Zuleica`). Com `COLLATE`, a ordem é a do dicionário:

```sql
SELECT nome FROM vendas.cadastro.clientes ORDER BY nome COLLATE "pt-BR"
--  Álvaro, ana, Ana, Ângela, eduardo, Érico, João, Zuleica

SELECT nome, ROW_NUMBER() OVER (ORDER BY nome COLLATE "pt-BR") AS posicao FROM ...
WHERE nome COLLATE "pt-BR" < 'M'                         -- comparação na mesma ordem
WHERE unaccent(lower(nome)) = 'joao'                     -- acha João, JOÃO, joão
```
- **Três níveis**, como o ICU e o Postgres: primeiro a letra sem acento e sem maiúscula; no empate, sem acento antes de com acento (`e` < `é`); depois minúscula antes de maiúscula. Vale para os idiomas de alfabeto latino (`"pt-BR"`, `"es"`, `"en"`... o nome não muda a regra). `COLLATE "C"` é a ordem byte a byte.
- O `COLLATE` vale no `ORDER BY` (inclusive o das janelas, `OVER (ORDER BY ...)`) e nas comparações (`<`, `>`, `=`...). Em outros lugares (`SELECT nome COLLATE ...`, `MIN(...)`) é ignorado: o valor continua o texto.
- `unaccent(texto)` tira os acentos (`Ação` → `Acao`), como a extensão do Postgres. Para buscar por palavras (plural, erro de digitação), use o `MATCH ... AGAINST`.
- A grade da interface já ordena por pt-BR ao clicar no cabeçalho; o Power BI ordena pela própria regra dele.

### Busca textual (`MATCH ... AGAINST`)

A mesma sintaxe do MySQL, em qualquer consulta (console, terminal, Power BI e outras ferramentas pelo conector):

```sql
-- Modo natural: devolve a relevância (0 = não combina)
SELECT codigo, nome, MATCH (nome, descricao) AGAINST ('fermentos lacteos') AS relevancia
FROM loja.cadastro.produtos
WHERE MATCH (nome, descricao) AGAINST ('fermentos lacteos')
ORDER BY relevancia DESC

-- Modo booleano: + obrigatória, - proibida, * começo de palavra, "frase exata"
SELECT * FROM loja.cadastro.produtos
WHERE estoque > 0
  AND MATCH (nome, descricao) AGAINST ('+fermento -vencido "para queijos" lact*' IN BOOLEAN MODE)

-- Relevância mínima
WHERE MATCH (nome) AGAINST ('fermento') > 1.2
```

| O analisador... | Exemplo |
|---|---|
| ignora maiúsculas e acentos | `lacteo` acha `Lácteo` |
| junta singular e plural (regras do português) | `fermentos` = `fermento`, `pães` = `pão`, `papéis` = `papel`, `flores` = `flor` |
| descarta palavras vazias | `de`, `para`, `com`, `the`... |
| no modo natural, aceita começo de palavra | `queij` acha `queijo` |
| no modo natural, tolera erro de digitação | `fremento` e `coalio` acham `fermento` e `coalho` |
| dá mais peso a frases e a textos curtos | `"cultura liofilizada"` vale mais que as palavras soltas |

No modo booleano vale exatamente o que foi pedido (sem tolerância a erro). `~palavra` reduz o peso da palavra; `WITH QUERY EXPANSION` ainda não é suportado. As colunas podem ser de qualquer tipo (são lidas como texto) e de tabelas diferentes num `JOIN`.

Hoje a busca lê as colunas a cada consulta, direto do Parquet e em paralelo (1 milhão de linhas em segundos). Para catálogos com dezenas de milhões de textos, o próximo passo é um índice invertido atualizado na gravação.

### Manutenção: `VACUUM`, `OPTIMIZE` e `SHOW STORAGE`

```sql
SHOW STORAGE                                   -- todas as tabelas (DBA)
SHOW STORAGE CATALOG vendas                    -- ou SECTION vendas.loja, ou uma tabela

VACUUM DRY RUN                                 -- só mostra o que seria apagado
VACUUM                                         -- banco inteiro
VACUUM CATALOG vendas                          -- ou SECTION vendas.loja, ou vendas.loja.pedidos

OPTIMIZE vendas.fatos.itens, vendas.fatos.estornos   -- junta os arquivos de cada tabela num só
OPTIMIZE CATALOG vendas                        -- ou SECTION, ou OPTIMIZE (banco inteiro)
OPTIMIZE vendas.fatos.itens ORDER BY (data, cliente_id)   -- e organiza por essas colunas
OPTIMIZE vendas.fatos.itens ORDER BY NONE      -- volta à ordem de chegada
```

| Comando | O que faz | Quem pode |
|---|---|---|
| `SHOW STORAGE` | Por tabela e MVW: tipo, linhas, arquivos, tamanho no analítico (Parquet) e no motor de gravação (LSM), ordenação | Leitor do catálogo; sem alcance, só o DBA |
| `VACUUM` | Apaga do analítico o que nenhuma tabela ou MVW usa (versões antigas presas por uma consulta, sobras de publicações interrompidas, temporários) e compacta o motor de gravação, descartando de vez o que foi apagado ou substituído. Também remove espaços de tabela sem dono (banco inteiro). `DRY RUN` só lista | DBA |
| `OPTIMIZE` | Reescreve cada tabela num arquivo só, já com o que ainda não tinha sido publicado, e compacta o motor de gravação | Engenheiro do catálogo; banco inteiro, só o DBA |
| `OPTIMIZE ... ORDER BY` | Grava a tabela ordenada pelas colunas; filtros por elas leem menos dados. A ordem **fica salva**: vale nas próximas reescritas e quando o banco reabre. Registros novos entram no fim, até o próximo `OPTIMIZE` (como o *liquid clustering*) | Engenheiro do catálogo |

O lote já faz a manutenção básica sozinho: fatos ganham um arquivo por lote e são juntadas num só ao chegar a 32. O `VACUUM` trava o lote enquanto roda, então nada publicado no meio é apagado. Ordenar por colunas como `data` costuma deixar o arquivo um pouco maior (a ordem de chegada comprime melhor), mas acelera os filtros por elas.

### Lixeira: `UNDROP`

Nenhum `DROP` apaga na hora: o objeto vai para a lixeira, com os registros, e volta com `UNDROP`.

```sql
DROP TABLE vendas.fatos.itens CASCADE
-- tabela vendas.fatos.itens apagada; 1 regra(s) PARSE removida(s); 1 MVW(s) apagada(s)
--   (pode ser desfeito com UNDROP TABLE vendas.fatos.itens por 7 dia(s))

SHOW DROPPED
-- tipo   nome                apagado    por    junto          apagado de vez
-- TABLE  vendas.fatos.itens  há 2 min   ana    +2 objeto(s)   em 7 dia(s)

UNDROP TABLE vendas.fatos.itens      -- volta com a regra e a MVW que saíram junto
UNDROP SECTION vendas.fatos          -- seção com tudo o que ela tinha
UNDROP CATALOG vendas                -- catálogo, seções (até as vazias), tabelas, medidas, MVWs
UNDROP MEASURE vendas.fatos.receita
UNDROP MVW vendas.fatos.resumo
```

- **Cada `DROP` é um grupo:** desfazer um `DROP ... CASCADE` traz tudo o que saiu naquele comando. Uma tabela que saiu junto com a seção pode voltar sozinha, desde que a seção exista.
- **Nada pela metade:** se já existe outro objeto com o mesmo nome, o `UNDROP` recusa e explica, sem restaurar nada.
- Se o mesmo nome foi apagado mais de uma vez, volta o mais recente.
- **Prazo:** 7 dias (`TINO_LIXEIRA_DIAS` muda). Depois disso, o lote (uma vez por hora) ou o `VACUUM` apagam de vez e devolvem o espaço. `VACUUM RETAIN 2 DAYS` usa outro prazo; `VACUUM RETAIN 0 DAYS` esvazia a lixeira.
- **Permissão:** quem podia apagar pode desfazer (o engenheiro, o que era dele; o DBA, tudo). Seção e catálogo, só o DBA. `SHOW DROPPED` mostra o que é dos catálogos que a pessoa consulta.

### Backup, restauração e cópia: `BACKUP`, `RESTORE`, `CLONE`

```sql
BACKUP TO 'D:\backups\tudo.tinobak'                  -- banco inteiro (inclui usuários e histórico)
BACKUP CATALOG vendas TO 'D:\backups\vendas.tinobak'  -- ou SECTION vendas.loja, ou uma tabela
SHOW BACKUP 'D:\backups\vendas.tinobak'               -- confere o arquivo e mostra o que há nele

RESTORE FROM 'D:\backups\tudo.tinobak'                -- tudo o que o arquivo tem
RESTORE CATALOG vendas FROM 'D:\backups\tudo.tinobak' -- só uma parte de um backup maior
RESTORE vendas.fatos.itens FROM 'D:\backups\vendas.tinobak' AS vendas.fatos.itens_ontem   -- com outro nome, para comparar

CLONE CATALOG vendas AS vendas_dev                      -- cópia independente (também SECTION e TABLE)
SHOW BACKUPS                                            -- os backups automáticos
```

- **Com o banco ligado:** o backup lê uma foto do banco inteiro no mesmo instante. Gravações que chegam durante o backup continuam normalmente e ficam para o próximo.
- **O que vai no arquivo:** catálogos, seções, tabelas com os registros, o índice de idempotência e de `DEDUPE`, os cancelamentos, regras `PARSE`, medidas e MVWs. No banco inteiro, também os usuários (só o hash da senha) e os logs do `sys`. É um arquivo `.tinobak` comprimido, que funciona em qualquer sistema.
- **Criptografado:** todo backup é cifrado com AES-256-GCM usando a **chave mestra** do banco. No Windows ela fica protegida pelo cofre do sistema (DPAPI: só o mesmo usuário, na mesma máquina, abre); no Linux, com o serviço (`tino servico instalar` ou o pacote .deb/.rpm), fica **selada pelo systemd** (`systemd-creds`: chave da máquina e, se houver, o TPM), e o systemd a entrega só ao processo do serviço: quem copiar a pasta de dados não leva a chave (nada dela fica em claro no disco; sem systemd 250+, segue o arquivo `0600`). No uso portátil do Linux e no macOS, fica num arquivo que só o dono lê (pasta `chaves` dentro da pasta dos dados). No primeiro backup aparece a **chave de recuperação**: guarde fora do computador. Ela é o que permite restaurar em outra máquina: `RESTORE FROM '...' KEY 'XXXX-XXXX-...'` (também `SHOW BACKUP '...' KEY '...'`). O DBA pode ver de novo com `SHOW RECOVERY KEY`. Chave errada ou arquivo alterado são recusados. Backups antigos, sem criptografia, continuam sendo lidos.
- **Conferido de ponta a ponta:** a última linha confere a quantidade de itens. Um arquivo cortado (cópia interrompida, disco cheio) ou corrompido é recusado **antes** de qualquer mudança. O TinoDB nunca sobrescreve um backup.
- **Restaurar por cima não destrói:** o que existe hoje com o mesmo nome vai para a lixeira antes, então o próprio `RESTORE` pode ser desfeito com `UNDROP`. Na restauração completa, catálogos que não estão no backup continuam como estão, e só voltam os usuários que não existem mais.
- **`AS`:** restaura com outro nome; regras e MVWs passam a apontar para os nomes novos. O `CLONE` usa o mesmo caminho, sem arquivo no meio.
- **Backup automático:** a cada 2 horas, do banco inteiro, na pasta `backups` dentro da pasta dos dados, guardando os 12 mais recentes. Se nada mudou desde o último, ele pula. Variáveis: `TINO_BACKUP_PASTA` (de preferência outro disco), `TINO_BACKUP_HORAS` (`0` desliga) e `TINO_BACKUP_MANTER`.
- **Permissão:** só o DBA.

### Diagnóstico: `EXPLAIN`, `SHOW SESSIONS`, `KILL` e tempo máximo
```sql
EXPLAIN SELECT cliente_id, SUM(valor) FROM vendas.fatos.itens GROUP BY cliente_id
EXPLAIN ANALYZE SELECT ...          -- roda a consulta e mostra o tempo e as linhas de cada etapa

SHOW SESSIONS                       -- quem está conectado, de onde, desde quando e o que está rodando
KILL 12                             -- cancela a consulta em andamento da sessão 12
KILL SESSION 12                     -- encerra a sessão (a próxima ação dela é recusada)
```
- **`EXPLAIN`** mostra o plano lógico e o físico e, no fim, os **avisos**: produto cartesiano (tabelas sem ligação ou `CROSS JOIN`), `JOIN` entre duas fatos (multiplica linhas), `SELECT *` numa fato grande e fato grande sem filtro (a partir de 1 milhão de linhas).
- **Sessões:** cada login na interface e cada conexão das ferramentas (Power BI, DBeaver) aparecem com número, usuário, origem, endereço, há quanto tempo estão conectadas, há quanto tempo estão paradas e a consulta em andamento (com a duração).
- **Tempo máximo por consulta:** 5 minutos (`TINO_TIMEOUT_CONSULTA`, em segundos; `0` tira o limite). A consulta que passa é interrompida com uma mensagem clara.
- `KILL` e o tempo máximo valem para consultas. Comandos que alteram dados (`OPTIMIZE`, `BACKUP`, `UPDATE`...) vão até o fim, para não deixar nada pela metade.
- **Permissão:** `EXPLAIN`, quem pode consultar as tabelas; `SHOW SESSIONS` e `KILL`, só o DBA.

### Usuários, papéis e histórico
Enquanto não houver usuários, o banco funciona aberto (como para testes). **Ao criar o primeiro usuário, o conector Postgres (Power BI) e a interface passam a pedir usuário e senha.** O terminal local continua com acesso de administrador.

```sql
CREATE USER 'joao@empresa.com' PASSWORD 'senha-forte-1'   -- 8+ caracteres, letras e números/símbolos
ALTER USER 'joao@empresa.com' PASSWORD 'outra-senha-2'    -- cada um pode trocar a própria
ALTER USER 'joao@empresa.com' ENABLE MFA                  -- código do aplicativo autenticador (DISABLE MFA desliga)
ALTER USER 'joao@empresa.com' UNLOCK                      -- desbloqueia (só o DBA)
DROP USER [IF EXISTS] 'joao@empresa.com'
GRANT ENGENHEIRO ON CATALOG vendas TO 'joao@empresa.com'  -- ou ON ALL CATALOGS, ON SECTION c.s, ON TABLE c.s.t
GRANT LEITOR ON CATALOG vendas TO 'gerente.f03@empresa.com' RLS BY filial = 3   -- só as linhas da filial 3
GRANT LEITOR ON CATALOG vendas TO 'diretoria@empresa.com' REQUIRE MFA          -- só vale com MFA ligado
GRANT UNMASK ON TABLE vendas.cadastro.clientes TO 'auditoria@empresa.com'       -- vê dados SENSITIVE sem máscara
REVOKE ENGENHEIRO ON CATALOG vendas FROM 'joao@empresa.com'
SHOW USERS
SHOW GRANTS ['joao@empresa.com']

SELECT * FROM sys.log.historico ORDER BY quando DESC       -- quem fez o quê, quando e de onde
```

O banco **nunca fica sem um DBA ativo**: um `GRANT ... REQUIRE MFA`, `REVOKE`, `DISABLE MFA` ou `DROP USER` que tiraria o último DBA é recusado (ligue o MFA antes, ou dê DBA a outro usuário primeiro). Só o último usuário pode ser apagado, o que desliga o login.

| Papel | Pode |
|---|---|
| `LEITOR` | Consultar (`SELECT`, `SHOW`, `DESCRIBE`, `EXPLORE`, `EXPORT`) nos catálogos liberados |
| `SERVICO` | Só gravar (`INSERT`): aplicações e integrações |
| `ENGENHEIRO` | Ler, gravar, criar tabelas, regras, medidas e MVWs, `CANCEL`; apagar só o que **ele mesmo** criou; sem `TRUNCATE` |
| `DBA` | Tudo, inclusive usuários, `TRUNCATE`, apagar seção e catálogo, catálogo `sys` e painel de monitoramento |

| Segurança | Como funciona |
|---|---|
| Senhas | Guardadas só como hash **Argon2**; nunca aparecem em históricos, no monitor ou nos logs (`PASSWORD '***'`) |
| Login no conector | **SCRAM-SHA-256** (como o Postgres): a senha não passa pela conexão, nem com TLS; o banco guarda só o verificador, que não serve para entrar no lugar do usuário. Nome inexistente recebe a mesma conversa (não revela quem existe). Usuário com MFA manda `senha:123456` sobre TLS. Usuários criados antes desta versão ganham o verificador no próximo login |
| Power BI e ferramentas | Usuário e senha do TinoDB nas credenciais *Básico*; cada consulta respeita os papéis |
| Interface | Tela de login; histórico e consultas salvas **por usuário**; o explorador mostra só os catálogos liberados; o monitoramento é só do DBA |
| `sys.log.historico` | Todo comando que muda o banco, com usuário, origem (terminal, interface, postgres) e resultado; **tentativas negadas também** (comandos e logins) |
| Política de senha | Pelo menos 8 caracteres, misturando letras com números ou símbolos |
| Bloqueio | 5 tentativas erradas seguidas bloqueiam o usuário por 15 minutos (interface e conector); o DBA libera com `ALTER USER ... UNLOCK` |
| MFA | `ALTER USER ... ENABLE MFA` mostra a chave (uma vez) para o Google/Microsoft Authenticator. Na interface, o login pede o código; nas ferramentas (conector), a senha vai com o código no fim: `senha:123456`. Para Power BI agendado, use uma conta de serviço sem MFA |
| Permissão por objeto | Papéis por catálogo, seção ou tabela; uma tabela liberada sozinha não abre o resto do catálogo |
| Segurança por linha (RLS) | `RLS BY condição` no `GRANT LEITOR`: vale para as tabelas que têm a coluna e para as fatos ligadas por `REF` a uma dimensão que tem (filtra pelos registros dela); tabelas sem relação aparecem inteiras. Vale em tabelas, views e MVWs, pela interface e pelas ferramentas |
| Dados em disco | Os backups são criptografados (veja *Backup*). Para os arquivos do banco em uso (pasta dos dados), ligue a criptografia do próprio sistema: BitLocker (Windows), FileVault (macOS) ou LUKS (Linux) |
| `SENSITIVE` | Coluna declarada como dado pessoal (`cpf STRING SENSITIVE`, ou `ALTER RULES t ALTER COLUMN cpf SET SENSITIVE`) aparece mascarada (`***.***.*89-00`) para quem não tem `UNMASK`, inclusive em MVWs e views que a copiam. Quem lê sem máscara fica registrado em `sys.log.historico`. A LGPD em si é decisão do DBA; o banco dá a ferramenta |

### Consultar e administrar
```sql
SELECT ...             -- SQL completo; JOIN entre catálogos com nomes completos
SELECT TOP 100 * FROM vendas.fatos.itens   -- TOP n do SQL Server (vira LIMIT n); TOP (n) também vale
SELECT cidade, SUM(valor) FROM ...         -- GROUP BY automático: agrupa pelas colunas que não são totais
REFRESH                -- publica no analítico agora, sem esperar o lote
SHOW TABLES            -- tabelas e seus tipos (FACT, DIMENSION...)
SHOW RULES             -- regras PARSE DIM / PARSE FACT ativas
DESCRIBE tabela        -- campos, tipos, chave e idempotência
```

### Terminal interativo
- Comando numa linha só: executa no Enter, se estiver completo.
- Comando em várias linhas: executa ao deixar uma linha em branco (ou terminar com `;`).
- Texto colado: executa assim que estiver completo.
- `limpar` / `clear`, `cancelar`, `ajuda` e `sair` funcionam a qualquer momento.

---

## Interface (console)

A interface roda no navegador e é servida pelo próprio TinoDB. Compile uma vez:

```powershell
cd ui
npm install
npm run build
```

Depois, com o TinoDB rodando, abra **http://localhost:8467**.

| Parte | O que faz |
|---|---|
| Explorador | Catálogos, seções e tabelas, com o tipo (FACT / DIM) e os campos; duplo clique abre os dados da tabela |
| Editor SQL | Destaque de sintaxe e autocompletar com os nomes das tabelas; **Ctrl+Enter** ou **F5** executa tudo ou só o trecho selecionado; aceita vários comandos de uma vez. **Abas**: cada uma com o seu texto, o seu Ctrl+Z e o seu último resultado; ficam guardadas no navegador (fechar e voltar não perde nada); duplo clique renomeia, botão do meio fecha |
| Procurar (**Ctrl+K**) | Tabelas, consultas salvas, abas abertas e ações (executar, nova aba, construtor, importar, painel, tema...), sem acento e em qualquer ordem: `itens vend` acha `vendas.fatos.itens` |
| Construtor visual | Botão **Construir**: escolha a tabela; os campos dela e das dimensões ligadas (pelos relacionamentos da estrela, os mesmos do Power BI) viram colunas com um clique, **Σ** vira total (soma, média, contagem, distintos, mínimo, máximo), filtros (igual, contém, começa com, um destes, vazio...), ordem e limite. O SQL (com os `JOIN` e o `GROUP BY`) aparece pronto e vai para uma aba nova, para rodar ou continuar à mão |
| Resultados | Uma aba por comando (tabela, mensagem ou erro), com tempo de execução; mostra até 5.000 linhas e avisa quando corta. A grade desenha só as linhas à vista (rápida com milhares); números decimais no formato brasileiro (`1.500,50`; o copiado é o valor original); largura das colunas ajustável (arraste a borda); clique numa célula seleciona (setas movem, **Ctrl+C** copia, **Enter** ou duplo clique mostra o valor inteiro, com JSON indentado) e o rodapé resume a coluna (soma, média, mínimo, máximo; nos textos, distintos e nulos) |
| Gráfico | **Tabela / Gráfico** no resultado: barras, linhas ou pizza, com o eixo e os valores sugeridos (data → linhas; texto → barras) e trocáveis; valores repetidos no eixo são somados. **Fixar no painel** salva a consulta com o gráfico |
| Painel | Os gráficos fixados, rodando de novo ao abrir (e, se escolhido, a cada 1, 5 ou 15 minutos), cada um com as permissões de quem vê. Abrir no editor ou tirar do painel |
| Tema | Claro ou escuro, lembrado entre as sessões |
| Importar | Arrastar um arquivo (em qualquer lugar da interface) ou escolher; ver abaixo |

Para desenvolver a interface com recarga automática: `npm run dev` dentro de `ui` (abre em http://localhost:5173 e usa a API do TinoDB rodando na porta `8467`).

Como o conector, o console só aceita conexões do próprio computador (`127.0.0.1`).

### Importar arquivo (interface)

A aba **Importar** monta o mesmo `COPY` do script e mostra o comando antes de rodar:

1. **Arquivo:** arraste (em qualquer lugar da interface) ou escolha: CSV, TXT, TSV, Excel (`.xlsx`, `.xls`, `.ods`; a prévia mostra as abas e acha o cabeçalho, pulando o título), JSON ou Parquet, de qualquer tamanho (vai ao servidor aos poucos, com barra de progresso, e é apagado depois).
2. **Leitura e prévia:** encoding (detectado; troque e a prévia muda na hora, com todos os encodings do `SHOW ENCODINGS`), separador (detectado) e se a primeira linha é cabeçalho (detectado: linha com número, data ou campo vazio é dado).
3. **Destino:** uma tabela existente (sugere a de mesmo nome do arquivo) ou **criar uma tabela nova a partir do arquivo** (dimensão com chave ou fato), com os tipos sugeridos pelos dados (código com zero à esquerda continua texto).
4. **Colunas:** de cada coluna do arquivo para a coluna da tabela, já ligadas pelo nome (sem diferenciar maiúscula e acento; `Código` → `cod`) ou, sem cabeçalho, pela ordem. Dá para ignorar colunas.
5. **Importar:** em bulk, tudo o que houver no arquivo; opções **pular o que já existe** (`SKIP_EXISTING`, com as colunas de comparação marcadas na lista) e **tudo ou nada** (`ON_ERROR stop`). Arquivo já importado para a mesma tabela: a tela avisa e pergunta antes. Embaixo, as **importações recentes** (para o DBA). No fim, o resumo e os botões **Ver os recusados** (quarentena) e **Abrir a tabela**. Trocar de aba e voltar não perde o que foi preenchido.

Importar exige o papel de quem modela no catálogo (como o `COPY`).

---

## Administração (interface)

A aba **Administração** (só o DBA) reúne o dia a dia do banco. Cada ação executa o comando SQL de sempre, que aparece no topo junto com o resultado, para aprender e repetir no terminal.

| Seção | O que mostra e faz |
|---|---|
| **Usuários** | Usuários, papéis (com alcance, RLS e MFA), MFA ligado, bloqueio. Criar usuário, conceder e retirar papéis (catálogo, seção, tabela, RLS, exige MFA), desbloquear, ligar MFA (com QR code), apagar |
| **Sessões** | Quem está conectado (interface e ferramentas), de onde, há quanto tempo e a consulta em andamento. Cancelar a consulta (`KILL`) ou encerrar a sessão |
| **Armazenamento** | Linhas, arquivos e tamanho de cada tabela no analítico e na gravação, ordenação. `OPTIMIZE` por tabela, simular e rodar o `VACUUM` |
| **Lixeira** | O que foi apagado com `DROP`, por quem, quando e até quando dá para desfazer. Botão **Desfazer** (`UNDROP`) |
| **Backups** | Pasta, intervalo e arquivos (automáticos e manuais). Fazer backup agora, conferir, restaurar, ver a chave de recuperação |

**Minha conta** (clique no seu nome, no topo): trocar a senha e ligar o MFA com QR code, para qualquer usuário.

O **primeiro usuário criado vira DBA** automaticamente (o login passa a valer, e alguém precisa administrar). Os demais começam sem papéis.

---

## API HTTP (aplicações)

Para aplicações gravarem e consultarem o TinoDB por HTTP, sem o protocolo do Postgres. Fica na mesma porta da interface (`8467`), com as mesmas regras de rede: no modo rede, só HTTPS.

### Chaves (tokens)
```sql
CREATE TOKEN app_vendas FOR 'servico@empresa.com' READ WRITE ON CATALOG vendas EXPIRES IN 90 DAYS
CREATE TOKEN painel FOR 'ana@empresa.com'               -- padrão: só leitura (READ), 90 dias
CREATE TOKEN coletor FOR 'iot@empresa.com' WRITE ON TABLE ingestao.iot.leituras EXPIRES IN 30 DAYS
SHOW TOKENS                                              -- nome, usuário, escopo, alcance, validade, último uso
DROP TOKEN app_vendas                                    -- revoga na hora
```

| Regra | Como funciona |
|---|---|
| Mostrada uma vez | O `CREATE TOKEN` mostra a chave (`tino_<id>_<segredo>`) só naquela hora. O banco guarda apenas o resumo SHA-256 do segredo |
| Nunca vale mais que o dono | A cada uso valem os papéis **atuais** do usuário e o escopo da chave: `READ` (consultar), `WRITE` (gravar) ou `READ WRITE`, e o alcance (`ON CATALOG`, `ON SECTION`, `ON TABLE`). RLS e máscara `SENSITIVE` do usuário também valem |
| Validade | 1 a 365 dias (padrão 90). Vencida, revogada, usuário bloqueado ou apagado: recusada na hora. Apagar o usuário revoga as chaves dele |
| Quem cria | Cada usuário cria e revoga as próprias chaves; o DBA, as de qualquer um. `SHOW TOKENS` mostra só as suas (o DBA vê todas) |
| Proteções | Limite de requisições por endereço (`[api] requisicoes_por_minuto`, padrão 600); 10 chaves inválidas em 5 min bloqueiam o endereço por 15 min; corpo de até `[api] tamanho_maximo_mb` (padrão 32); a chave nunca aparece em log, histórico ou mensagem de erro |
| Backup | As chaves não vão no backup: depois de restaurar em outra máquina, crie chaves novas |

### Rotas
Todas recebem a chave no cabeçalho `Authorization: Bearer <chave>` (menos `/saude`) e respondem JSON; erros vêm como `{"erro": "..."}` com o código HTTP certo (400, 401, 403, 404, 413, 429).

| Rota | Faz |
|---|---|
| `GET /api/v1/saude` | `{"status":"ok","versao":"…"}`, sem chave (para monitoramento) |
| `POST /api/v1/consulta` | `{"sql": "SELECT …", "limite": 10000}` → colunas e linhas como objetos JSON tipados (número, texto, booleano; números acima de 15 dígitos vêm como texto, para não perder precisão). Só `SELECT` (até 100 mil linhas) |
| `POST /api/v1/tabelas/{catalogo.secao.tabela}/registros` | Grava um objeto JSON, uma lista de objetos ou NDJSON (`Content-Type: application/x-ndjson`), pela gravação normal (validação, idempotência, regras `PARSE`, `EMIT`). Devolve `gravados`, `atualizados`, `inalterados`, `repetidos`, `recusados` e a mensagem com os motivos |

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
import requests
r = requests.post("http://localhost:8467/api/v1/consulta",
                  headers={"Authorization": f"Bearer {chave}"},
                  json={"sql": "SELECT numero, valor FROM vendas.f.pedidos"})
for linha in r.json()["linhas"]:
    print(linha["numero"], linha["valor"])
```

---

## Painel de monitoramento do DBA

Aba **Monitoramento** da interface. Enxuto de propósito: mostra só o que o TinoDB já registra, sem coletores externos. Atualiza a cada 5 s, com período de 15 min, 1 h, 6 h ou 24 h.

| Parte | Conteúdo |
|---|---|
| Indicadores | Memória do TinoDB, CPU, uso do disco (com marcas de aviso em 80% e bloqueio em 90%), gravações/s, consultas/min e tempo médio, atraso do analítico (e tabelas aguardando o lote), conexões das ferramentas |
| Gráficos | Memória, CPU, gravações (gravados × recusados), consultas por minuto, tempo médio das consultas, atraso do analítico. Passe o mouse para ver os valores; **Ver tabela** mostra os mesmos números em tabela |
| Totais | Gravados, atualizados, repetidos, recusados, consultas e consultas com erro desde a abertura |
| Tabelas | Consultas mais lentas do período (acima de 1 s ganham aviso) e erros recentes, com a origem: terminal, interface ou Postgres / BI |

Os mesmos dados ficam disponíveis em SQL, no catálogo `sys`:

```sql
SELECT * FROM sys.monitor.metricas ORDER BY quando DESC LIMIT 20   -- amostras a cada 5 s
SELECT * FROM sys.monitor.consultas WHERE erro IS NOT NULL         -- últimas 1.000 consultas
```

As métricas ficam em memória pelas últimas 24 horas (ainda não são gravadas em disco).

---

## Conectando o Power BI

Com o TinoDB rodando (instalado como serviço, ou `tino servir` no modo portátil):

1. **Obter dados** → **Banco de dados PostgreSQL**
2. **Servidor:** `localhost:8466` · **Banco de dados:** o catálogo (ex.: `vendas`) · modo **Importar**
3. **Credenciais:** *Básico*. Sem usuários cadastrados, qualquer usuário e senha; com usuários (`CREATE USER`), o usuário e a senha do TinoDB
4. **"Usar a conexão criptografada" pode ficar marcado** (o conector tem TLS; veja abaixo como o Windows passa a confiar no certificado)
5. Selecione as tabelas e clique em **Carregar**

Como o TinoDB se apresenta para o Power BI:

| No TinoDB | No Power BI |
|---|---|
| Catálogo (`vendas`) | Banco de dados |
| Seção (`cadastro`, `fatos`) | Esquema |
| `PRIMARY KEY` das dimensões e `_linha` das fatos | Chaves primárias |
| Campo da fato com o mesmo nome da chave de uma dimensão | **Relacionamento 1 para muitos** |
| `DATE` / `DECIMAL` / `INT` | Data / Número decimal / Número inteiro |

Resultado: o Power BI cria as colunas de relação e monta a estrela na exibição de Modelo sem nenhuma configuração manual.

**Segurança:** o conector só aceita conexões do próprio computador (`127.0.0.1`), com **TLS** (dados e senha cifrados) e login quando há usuários cadastrados.

### Conexão criptografada (TLS)
Na primeira abertura, o TinoDB cria uma **autoridade certificadora local** e o certificado do servidor para `localhost` e `127.0.0.1`, na pasta `dados\tls\` (a chave da autoridade não é guardada: ninguém consegue emitir outros certificados com ela). Para o Power BI aceitar a conexão criptografada, adicione a autoridade local às autoridades confiáveis **do seu usuário** do Windows (não precisa de administrador), uma vez:

```powershell
# instalado como serviço (instalador):
certutil -user -addstore Root C:\ProgramData\TinoDB\dados\tls\ca.crt
# modo portátil: a pasta tls fica dentro da pasta de dados (`tino config` mostra qual é)
```

| Variável | Uso |
|---|---|
| `TINO_TLS_CERT` / `TINO_TLS_KEY` | Certificado e chave (PEM) da empresa, em vez da autoridade local |
| `TINO_TLS=0` | Desliga o TLS |

Clientes que não pedem criptografia continuam conectando (compatibilidade). Para renovar o certificado local, apague a pasta `dados\tls` e reabra o TinoDB (e confie de novo no novo `ca.crt`).

Outras ferramentas que falam Postgres (DBeaver, Python com `psycopg`, Excel) usam os mesmos dados de conexão.

### Modelo pronto: exportação TMDL (`.pbip`)

```sql
EXPORT CATALOG vendas TO POWERBI 'C:\projetos\vendas.pbip'
```

Gera o projeto do Power BI com o **modelo semântico em TMDL**: as tabelas do catálogo (fatos, dimensões, calendário e MVWs) lendo o TinoDB pelo conector PostgreSQL, os tipos das colunas, os relacionamentos (`REF`, nomes iguais à chave da dimensão e o calendário, marcado como tabela de datas) e as **medidas em DAX**:

| Medida no TinoDB | DAX gerado |
|---|---|
| `SUM(valor)` | `SUM('itens'[valor])` |
| `SUM(qtd * valor_unitario)` | `SUMX('itens', 'itens'[qtd] * 'itens'[valor_unitario])` |
| `COUNT(DISTINCT pedido_id)` | `DISTINCTCOUNT('itens'[pedido_id])` |
| `receita / pedidos` | `DIVIDE([receita], [pedidos])` |
| `PERCENT OF TOTAL(receita)` | `DIVIDE([receita], CALCULATE([receita], ALL('itens'))) * 100` |
| `COUNT(CASE WHEN status = 'c' THEN 1 END)` | `COUNTX('itens', IF('itens'[status] = "c", 1, BLANK()))` |

Uma fórmula sem tradução exata (ex.: `MEDIAN`) **fica de fora com aviso**, nunca vira um DAX errado; para ela, use uma MVW. Reexportar troca só o modelo: o relatório (os visuais) nunca é sobrescrito. O modelo gerado foi validado com o leitor de modelos do próprio Power BI (TOM): tabelas, medidas e relacionamentos 1 para muitos.

---

