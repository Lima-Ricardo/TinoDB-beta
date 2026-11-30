@@@ analista-sql | Consultas SQL | analista
:resumo: Tudo o que o SQL de consulta do TinoDB aceita: nomes em três níveis, JOIN em estrela e entre catálogos, GROUP BY automático, TOP, funções, JSON, comandos de inspeção e o momento dos dados.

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
| `EXPLAIN [ANALYZE] SELECT …` | O plano da consulta e os avisos (veja [Banco como código e otimização](doc:eng-codigo-otimizacao#explain)) |

## De quando são os dados

As consultas leem o analítico, publicado em **lotes a cada 20 segundos**. O rodapé de cada resultado diz "dados do último lote, há N s" e avisa se há gravações ainda não publicadas. Para publicar na hora:

```sql
REFRESH
```

## Limites da tela

A interface mostra até **5.000 linhas** por resultado, e os botões CSV e Excel exportam essas linhas. Para trazer tudo, use o Power BI, o Excel ligado ao banco ou `COPY (SELECT …) TO` (DBA).

## Compatibilidade com o PostgreSQL

Uma bateria de 64 consultas comuns de análise roda a cada versão: 60 funcionam. Ainda não: `age()`, `to_char` de número, `WITH RECURSIVE t(n)` com nomes no `WITH` (dê os nomes no `SELECT`) e duas colunas com o mesmo nome no resultado (use `AS`).

@@@ analista-busca-texto | Texto: ordem, acentos e busca | analista
:resumo: Ordenar nomes como no dicionário (COLLATE), comparar sem acento (unaccent) e buscar por palavras com relevância, plural e erro de digitação (MATCH … AGAINST).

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

@@@ analista-passado-duplicatas | Consultar o passado e tirar duplicatas | analista
:resumo: AS OF mostra uma tabela como ela estava num momento dos últimos 7 dias; DEDUPE devolve uma linha por chave, a mais recente ou a mais antiga.

## `AS OF`: a tabela como estava

```sql
SELECT * FROM vendas.cadastro.produtos AS OF '2026-10-03 14:00'     -- data e hora em UTC
SELECT SUM(qtd) FROM vendas.fatos.itens AS OF 2 HOURS AGO          -- ou MINUTES AGO, DAYS AGO

-- passado x presente: preço de ontem e de hoje
SELECT p.codigo, p.preco AS preco_ontem, hoje.preco
FROM vendas.cadastro.produtos AS OF 1 DAYS AGO p
JOIN vendas.cadastro.produtos hoje ON p.codigo = hoje.codigo
```

**Para que serve:** auditar uma mudança, conferir um relatório de ontem, comparar antes e depois de uma carga, recuperar um valor alterado por engano.

| Regra | Detalhe |
|---|---|
| Alcance | Os últimos **7 dias** (o prazo do registro de alterações, `TINO_LIXEIRA_DIAS`) |
| Como funciona | Parte do estado atual e desfaz as gravações, alterações e exclusões feitas depois daquele momento |
| Onde vale | Em qualquer tabela, na interface, no terminal e nas ferramentas de BI; respeita as permissões |
| Hora | Em **UTC** (horário de Brasília + 3 h) |
| Não vale | Em MVWs: use a tabela de origem |

## `DEDUPE` na consulta

Quando a tabela tem várias versões do mesmo registro (um histórico, uma integração que reenvia), `DEDUPE` devolve **uma linha por chave**:

```sql
SELECT * FROM ingestao.api.clientes_hist DEDUPE                                -- cópias exatas
SELECT * FROM ingestao.api.clientes_hist DEDUPE BY cliente_id LATEST           -- a mais recente
SELECT * FROM ingestao.api.clientes_hist DEDUPE BY cliente_id OLDEST           -- a mais antiga
SELECT * FROM ingestao.api.clientes_hist DEDUPE BY cliente_id LATEST BY alterado_em
SELECT h.nome FROM ingestao.api.clientes_hist AS h DEDUPE BY cliente_id JOIN ...
```

| Forma | Comportamento |
|---|---|
| `DEDUPE` (sem `BY`) | Compara todos os campos de negócio (ignora `_id` e colunas internas) |
| `BY chave LATEST` / `OLDEST` | Uma linha por chave, pela ordem de chegada (o `_id` do banco é ordenado pelo tempo) |
| `LATEST BY coluna` | Usa a coluna informada para decidir qual é a mais recente |

Para descartar duplicatas já na **gravação**, veja `DEDUPE EXACT` em [Tabelas, tipos e regras](doc:eng-tabelas#dedupe-exact-duplicatas-na-gravacao).

@@@ analista-medidas-calendario | Medidas e calendário automático | analista
:resumo: Medidas são contas guardadas no banco e usadas como colunas, com GROUP BY automático; o calendário automático dá uma tabela de datas pronta para cada catálogo.

## Medidas: `CREATE MEASURE`

Uma **medida** é uma conta guardada no banco, com nome, usada como se fosse uma coluna. Todo mundo calcula "receita" do mesmo jeito.

```sql
CREATE MEASURE vendas.fatos.receita  = SUM(qtd * valor_unitario)
CREATE MEASURE vendas.fatos.pedidos  = COUNT(DISTINCT pedido_id)
CREATE MEASURE vendas.fatos.ticket   = receita / pedidos                -- medida usando medidas
CREATE MEASURE vendas.fatos.part     = PERCENT OF TOTAL(receita)        -- % do total
CREATE MEASURE vendas.fatos.cancel   = PERCENT(COUNT(CASE WHEN status = 'cancelado' THEN 1 END), COUNT(*))
CREATE OR REPLACE MEASURE vendas.fatos.receita = SUM(qtd * valor_unitario * 0.95)
DROP MEASURE [IF EXISTS] vendas.fatos.part
SHOW MEASURES
```

Usando:

```sql
SELECT c.cidade, receita, ticket, part
FROM vendas.fatos.itens f
JOIN vendas.cadastro.clientes c ON f.cliente_id = c.cliente_id
ORDER BY receita DESC
```

| Regra | Comportamento |
|---|---|
| Nome | `catalogo.secao.medida`; na consulta basta o nome curto (ou o completo, se houver duas com o mesmo nome) |
| Conflito | A medida não pode ter o nome de uma coluna do catálogo |
| Medida dentro de medida | Permitido; uma medida que usa a si mesma é recusada |
| Funções prontas | `PERCENT(parte, total)` e `PERCENT OF TOTAL(valor)` |
| `GROUP BY` | Automático, pelas colunas que não são medidas |
| Renomear / apagar | As medidas acompanham seção e catálogo; `DROP` sem `CASCADE` é recusado se houver medidas |
| Power BI | Viram medidas DAX na exportação TMDL ([Power BI](doc:analista-power-bi#modelo-pronto-exportacao-tmdl)) |

## Calendário automático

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
FROM vendas.fatos.itens f
JOIN vendas.calendario.datas c ON f.data = c.data
ORDER BY c.ano_mes
```

No Power BI, as fatos com uma coluna `data` já chegam **ligadas ao calendário** (1 para muitos), e a tabela vem marcada como tabela de datas na exportação TMDL. A seção `calendario` é reservada.

@@@ analista-views | Views e views materializadas | analista
:resumo: CREATE VIEW guarda só a consulta (sempre sobre os dados atuais); CREATE MVW guarda o resultado pronto e recalcula sozinha a cada lote, inclusive de forma incremental.

## Qual usar

| | `VIEW` (comum) | `MVW` (materializada) |
|---|---|---|
| Guarda | Só a consulta | O resultado pronto |
| Custo de cada leitura | Roda a consulta inteira | Lê o resultado |
| Atualização | Sempre atual | Recalculada a cada lote quando a origem muda |
| Bom para | Migrar SQL de outros bancos, atalhos, camadas simples | Relatórios pesados, Excel, painéis com muitos usuários |

## `CREATE VIEW`

```sql
CREATE VIEW vendas.cadastro.clientes_ativos AS
  SELECT * FROM vendas.cadastro.clientes WHERE ativo
CREATE OR REPLACE VIEW vendas.cadastro.ativos_sp AS
  SELECT cod, nome FROM vendas.cadastro.clientes_ativos WHERE uf = 'SP'
DROP VIEW vendas.cadastro.clientes_ativos CASCADE     -- leva junto o que depende dela
UNDROP VIEW vendas.cadastro.clientes_ativos
SHOW CREATE VIEW vendas.cadastro.ativos_sp
```

- Uma view pode usar outra; ciclo (A usa B, B usa A) é recusado. Consulta que não funciona é recusada sem guardar nada.
- Aparece para as ferramentas de BI e no `SHOW TABLES`; entra no backup, no `CLONE` e na lixeira.
- **Permissão:** criar, quem modela o catálogo; ler, quem pode ler as tabelas de origem.

## `CREATE MVW`

```sql
CREATE MVW vendas.gold.receita_mensal INCREMENTAL BY ano_mes AS
SELECT c.ano_mes, c.nome_mes, f.status, receita            -- medidas e GROUP BY automático valem aqui
FROM vendas.fatos.itens f JOIN vendas.calendario.datas c ON f.data = c.data

CREATE OR REPLACE MVW vendas.gold.receita_mensal AS ...    -- troca a consulta
REFRESH MVW vendas.gold.receita_mensal [FULL]              -- recalcula agora
DROP MVW [IF EXISTS] vendas.gold.receita_mensal [CASCADE]
UNDROP MVW vendas.gold.receita_mensal
SHOW CREATE MVW vendas.gold.receita_mensal
```

| Regra | Comportamento |
|---|---|
| Recálculo | No lote, só quando alguma origem mudou; uma MVW pode ler outra criada antes |
| `INCREMENTAL BY coluna` | Mantém as linhas antes do último valor da coluna e recalcula daí em diante (ideal para fatos). Registro atrasado, com data anterior, entra com `REFRESH MVW … FULL` |
| Coluna × medida com o mesmo nome | A coluna vence, dentro do `SELECT` que lê a tabela dela |
| `DROP TABLE` de origem | Recusado se alguma MVW lê a tabela; `CASCADE` apaga as MVWs junto |
| Renomear | As MVWs acompanham (nome e consulta) |
| Reabrir o banco | As MVWs são recalculadas |
| Power BI e Excel | A MVW aparece como uma tabela comum |

> [!TIP]
> Muitos painéis ao vivo sobre uma fato grande? Crie uma MVW agregada (por dia, por cliente) e aponte os painéis para ela. A consulta pesada roda uma vez por lote, não uma vez por usuário.

@@@ analista-construtor-fluxo | Construtor visual em fluxo | analista
:resumo: O construtor monta consultas por etapas, sem escrever SQL, e mostra o SQL gerado; também transforma um SQL existente em fluxo. Cada uma das 15 etapas explicada.

## Abrir

- **Construir** na barra de ferramentas (ou **Ctrl+K → Construtor visual**).
- **Ver como fluxo** transforma o SQL do editor em etapas.

Há dois modos: **Simples** (campos, totais, filtros, ordem e limite numa tela só) e **Fluxo** (etapas encadeadas numa lousa).

![O construtor em modo de fluxo: catálogo, lousa e configuração da etapa](img:pt/fluxo.jpg)

## Como montar um fluxo

1. No catálogo à esquerda, clique no **+** de uma tabela (ou marque colunas) para criar a primeira etapa.
2. Clique no **+** entre as caixas e escolha uma etapa.
3. Configure no painel **Configurar etapa** e clique em **Aplicar**.
4. **Testar fluxo** roda cada etapa: as que funcionaram ganham ✓; a **Prévia do resultado** mostra as linhas.
5. **Ver SQL gerado** (embaixo) mostra o SQL. A prévia não altera nada no banco.

## As etapas

| Etapa | O que faz | SQL equivalente |
|---|---|---|
| **Fonte** | Uma tabela, view ou MVW; escolha as colunas ou traga todas | `FROM tabela` |
| **Selecionar colunas** | Escolhe e renomeia colunas | `SELECT a, b AS c` |
| **Filtrar registros** | Condições (igual, diferente, maior, contém, começa com, um destes, vazio…) | `WHERE` |
| **Calcular coluna** | Coluna nova com uma expressão | `SELECT qtd * valor AS total` |
| **Junção** | Liga outra etapa por chaves; `INNER`, `LEFT`, `RIGHT`, `FULL OUTER`; cardinalidade declarada | `JOIN … ON` |
| **Agrupar e calcular** | Agrupa por colunas e calcula soma, média, contagem, distintos, mínimo, máximo | `GROUP BY` |
| **Ordenar e limitar** | Ordem crescente/decrescente e as primeiras N linhas | `ORDER BY … LIMIT` |
| **Ranking** | Posição por grupo (`ROW_NUMBER`, `RANK`) | `RANK() OVER (…)` |
| **Acumular e comparar** | Total acumulado, valor da linha anterior, diferença | `SUM() OVER`, `LAG` |
| **Coluna condicional** | Faixas e categorias por condição | `CASE WHEN` |
| **Deduplicar** | Uma linha por chave, com ordem e desempate | `ROW_NUMBER … QUALIFY` |
| **Combinar origens** | Empilha os resultados de duas etapas | `UNION` |
| **Linhas em colunas (pivô)** | Valores de uma coluna viram colunas | pivô com `CASE` |
| **Etapa reutilizável (CTE)** | Etapa nomeada usada por outras | `WITH etapa AS (…)` |
| **Consulta SQL avançada** | Um trecho escrito em SQL dentro do fluxo | SQL livre |
| **View materializada** | Grava o resultado do fluxo como MVW | `CREATE MVW` |

## Junções por arrastar

Ao adicionar uma tabela, o construtor sugere as ligações pelas chaves (as mesmas que o Power BI usa). Dá para ligar campos **arrastando uma chave sobre a outra** e escolher o tipo de junção e a cardinalidade (um para muitos, muitos para um, um para um).

## Limites atuais

- SQL muito complexo pode não voltar para o visual: as partes sem bloco equivalente viram **Consulta SQL avançada**.
- Deduplicar atua na tabela principal, antes das junções.
- Os filtros visuais são `WHERE`; `HAVING` ainda depende do modo SQL.

@@@ analista-power-bi | Power BI | analista
:resumo: Conectar o Power BI ao TinoDB pelo conector PostgreSQL nativo, com a estrela montada sozinha, TLS, MFA e o modelo pronto em TMDL com medidas em DAX.

## Conectar

1. No Power BI Desktop: **Obter dados → Banco de dados PostgreSQL**.
2. **Servidor:** `localhost:8466` (ou o nome do servidor que o DBA passar, ex.: `bd.empresa.local:8466`).
3. **Banco de dados:** o **catálogo** (ex.: `vendas`).
4. **Modo:** **Importar** (o DirectQuery ainda não foi testado nesta beta).
5. **Credenciais:** *Banco de dados* (Básico) com o usuário e a senha do TinoDB. Com MFA ligado: `senha:123456` (o código no fim). Sem usuários cadastrados, qualquer usuário e senha.
6. Selecione as tabelas e clique em **Carregar**.

## Como o TinoDB aparece no Power BI

| No TinoDB | No Power BI |
|---|---|
| Catálogo (`vendas`) | Banco de dados |
| Seção (`cadastro`, `fatos`) | Esquema |
| `PRIMARY KEY` das dimensões e `_linha` das fatos | Chaves primárias |
| `REF` ou campo da fato com o mesmo nome da chave de uma dimensão | **Relacionamento 1 para muitos** |
| `DATE` / `DECIMAL` / `INT` | Data / Número decimal / Número inteiro |
| `COMMENT ON` | Descrição da tabela, coluna ou medida |
| MVW e VIEW | Tabelas comuns |

**Resultado:** o Power BI cria os relacionamentos e monta a estrela na exibição de Modelo **sem configuração manual**.

## Conexão criptografada (TLS)

O conector tem TLS: a opção "Usar a conexão criptografada" pode ficar marcada. Na primeira abertura, o TinoDB cria uma **autoridade certificadora local**. Para o Windows confiar nela, uma vez, **no seu usuário** (não precisa de administrador):

```powershell
# instalado como serviço (instalador)
certutil -user -addstore Root C:\ProgramData\TinoDB\dados\tls\ca.crt
```

No modo portátil, o `ca.crt` fica na pasta `tls` dentro da pasta de dados (`tino config` mostra qual é). Com certificado da empresa, o DBA configura `tls.certificado` e `tls.chave` (veja [Rede e TLS](doc:dba-rede-tls)).

## Modelo pronto: exportação TMDL

```sql
EXPORT CATALOG vendas TO POWERBI 'C:\projetos\vendas.pbip'
```

Gera um projeto do Power BI (`.pbip`) com o **modelo semântico em TMDL**: as tabelas do catálogo (fatos, dimensões, calendário e MVWs) lendo o TinoDB pelo conector, os tipos, os relacionamentos (`REF`, nomes iguais à chave e o calendário marcado como tabela de datas) e as **medidas em DAX**:

| Medida no TinoDB | DAX gerado |
|---|---|
| `SUM(valor)` | `SUM('itens'[valor])` |
| `SUM(qtd * valor_unitario)` | `SUMX('itens', 'itens'[qtd] * 'itens'[valor_unitario])` |
| `COUNT(DISTINCT pedido_id)` | `DISTINCTCOUNT('itens'[pedido_id])` |
| `receita / pedidos` | `DIVIDE([receita], [pedidos])` |
| `PERCENT OF TOTAL(receita)` | `DIVIDE([receita], CALCULATE([receita], ALL('itens'))) * 100` |
| `COUNT(CASE WHEN status = 'c' THEN 1 END)` | `COUNTX('itens', IF('itens'[status] = "c", 1, BLANK()))` |

- Uma fórmula sem tradução exata (ex.: `MEDIAN`) **fica de fora com aviso**, nunca vira um DAX errado; para ela, use uma MVW.
- Reexportar troca só o modelo: os visuais do relatório nunca são sobrescritos.
- Quem gera é quem modela o catálogo; o analista abre o `.pbip` no Power BI Desktop.

## Boas práticas

- Atualização agendada no serviço do Power BI: use uma **conta de serviço sem MFA**, com papel `LEITOR`.
- Fatos muito grandes: aponte os relatórios para MVWs agregadas.
- Segurança por linha (`RLS BY`) do TinoDB vale também no Power BI: cada usuário só recebe as linhas dele.

@@@ analista-excel-ferramentas | Excel e outras ferramentas | analista
:resumo: Levar dados ao Excel (exportação rápida ou conexão viva), e conectar DBeaver e outras ferramentas que falam PostgreSQL.

## Excel: exportação rápida

Rode a consulta e clique em **Excel** (ou **CSV**) no resultado. Leva o que está na tela (até 5.000 linhas). Números decimais vêm no formato brasileiro na tela; o arquivo guarda o valor original.

## Excel ligado ao banco

*Dados → Obter dados → Do Banco de Dados → Do Banco de Dados PostgreSQL*, com o mesmo servidor e as mesmas credenciais do Power BI (servidor `localhost:8466`, banco = catálogo). O Excel recebe as medidas já calculadas se você apontar para uma MVW.

> [!NOTE]
> O driver ODBC do PostgreSQL ainda não foi testado oficialmente nesta beta. Deve funcionar pelo mesmo protocolo; se testar, conte numa issue.

## DBeaver (JDBC)

1. Nova conexão **PostgreSQL**.
2. Host `localhost`, porta `8466`, banco = o catálogo, usuário e senha do TinoDB.
3. Em *SSL*, use `require` (ou desligue em testes locais).

Testado com o pgjdbc 42.7.13: árvore com chaves e relacionamentos, abrir dados, editor, edição na grade, botão parar, sessões e metadados. As mensagens do TinoDB (gravados, recusados) aparecem na aba **Output** como avisos.

## Outras ferramentas

Qualquer ferramenta que fale PostgreSQL usa os mesmos dados de conexão. Testados: Npgsql (.NET, o driver do Power BI), psycopg 3 e pg8000 (Python), node-postgres (Node.js), tokio-postgres (Rust) e JDBC. Ainda não testados: psql, ODBC e pgAdmin. Veja [Conectar pelo protocolo Postgres](doc:dev-conexao).

## Encoding de sistemas antigos

Clientes que pedem outro `client_encoding` (psql no console do Windows, ODBC "ANSI", sistemas em `LATIN1`/`WIN1252`) recebem e mandam texto nesse encoding; também com `SET client_encoding = 'WIN1252'`. Caractere que não existe no encoding do cliente sai como `?`.
