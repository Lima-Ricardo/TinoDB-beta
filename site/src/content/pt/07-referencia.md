@@@ referencia-comandos | Todos os comandos (A–Z) | referencia
:resumo: A lista completa dos comandos do TinoDB, em ordem alfabética, com a sintaxe resumida, quem pode usar e o link para a explicação detalhada.

O `;` no fim é opcional. Palavras-chave não diferenciam maiúsculas de minúsculas. Colchetes `[ ]` indicam partes opcionais; `|` separa alternativas.

| Comando | Sintaxe resumida | Quem | Detalhes |
|---|---|---|---|
| `ALTER CATALOG` | `ALTER CATALOG c RENAME TO novo` | DBA | [Catálogos e seções](doc:eng-organizacao) |
| `ALTER RULES` | `ALTER RULES t ALTER COLUMN col SET\|DROP CHECK\|UNIQUE\|NOT NULL\|IN\|PATTERN\|DEFAULT\|REF\|SENSITIVE`, `ADD\|DROP [ON CANCEL] EMIT TO`, `SET\|DROP DEDUPE EXACT` | Engenheiro dono, DBA | [ALTER](doc:eng-alter) |
| `ALTER SECTION` | `ALTER SECTION c.s RENAME TO nova` | DBA | [Catálogos e seções](doc:eng-organizacao) |
| `ALTER TABLE` | `ADD COLUMN`, `RENAME COLUMN`, `ALTER COLUMN … TYPE`, `DROP COLUMN`, `RENAME TO` | Engenheiro dono, DBA | [ALTER](doc:eng-alter) |
| `ALTER USER` | `ALTER USER 'u' PASSWORD '…' \| ENABLE MFA \| DISABLE MFA \| UNLOCK` | Próprio (senha), DBA | [Usuários](doc:dba-usuarios-seguranca) |
| `BACKUP` | `BACKUP [CATALOG c \| SECTION c.s \| c.s.t] TO 'arquivo.tinobak'` | DBA | [Backup](doc:dba-backup) |
| `BEGIN` / `COMMIT` / `ROLLBACK` | Aceitos por compatibilidade; `ROLLBACK` não desfaz gravações | Todos | [Erros e transações](doc:dev-erros-transacoes) |
| `CANCEL` | `CANCEL t WHERE … [ITEMS (campo = valor)] [MOTIVO '…']` | Engenheiro | [Eventos](doc:eng-eventos) |
| `CLONE` | `CLONE CATALOG\|SECTION\|TABLE origem AS destino` | DBA | [Backup](doc:dba-backup) |
| `COMMENT ON` | `COMMENT ON CATALOG\|SECTION\|TABLE\|COLUMN\|MEASURE\|MVW\|VIEW obj IS '…' \| NULL` | Engenheiro | [Banco como código](doc:eng-codigo-otimizacao) |
| `COPY … FROM` | `COPY t [(cols)] FROM 'arquivo' [WITH (…)]` | Engenheiro | [COPY](doc:eng-copy) |
| `COPY … TO` | `COPY t \| (SELECT …) TO 'arquivo' [WITH (…)]` | DBA | [COPY](doc:eng-copy) |
| `CREATE CATALOG` | `CREATE CATALOG [IF NOT EXISTS] c` | DBA, engenheiro | [Catálogos e seções](doc:eng-organizacao) |
| `CREATE FACT/DIMENSION/BRIDGE` | `CREATE [IF NOT EXISTS] FACT c.s.t (campos) [MUTABLE] [IDEMPOTENT BY (…)] [DEDUPE EXACT] [BALANCE BY …] [EMIT TO …] [ON CANCEL …]` | Engenheiro | [Tabelas](doc:eng-tabelas) |
| `CREATE MEASURE` | `CREATE [OR REPLACE] MEASURE c.s.m = expressão` | Engenheiro | [Medidas](doc:analista-medidas-calendario) |
| `CREATE MVW` | `CREATE [OR REPLACE] MVW c.s.m [INCREMENTAL BY col] AS SELECT …` | Engenheiro | [Views](doc:analista-views) |
| `CREATE SECTION` | `CREATE SECTION [IF NOT EXISTS] c.s` | DBA, engenheiro | [Catálogos e seções](doc:eng-organizacao) |
| `CREATE TOKEN` | `CREATE TOKEN nome FOR 'u' [READ\|WRITE\|READ WRITE] [ON CATALOG\|SECTION\|TABLE …] [EXPIRES IN n DAYS]` | Próprio, DBA | [API HTTP](doc:dev-api-http) |
| `CREATE USER` | `CREATE USER 'u' PASSWORD '…'` | DBA (o primeiro vira DBA) | [Usuários](doc:dba-usuarios-seguranca) |
| `CREATE VIEW` | `CREATE [OR REPLACE] VIEW c.s.v AS SELECT …` | Engenheiro | [Views](doc:analista-views) |
| `DECLARE` / `SET` | `DECLARE @v TIPO = valor`, `SET @v = expr` | Todos | [Funções](doc:dev-funcoes-gatilhos) |
| `DECLARE FUNCTION` | `DECLARE [OR REPLACE] FUNCTION c.s.f(p TIPO, …) [RETURNS TIPO] AS … END` | Engenheiro | [Funções](doc:dev-funcoes-gatilhos) |
| `DELETE` | `DELETE FROM t WHERE …` \| `DELETE ALL FROM t` | Engenheiro; `ALL`, DBA | [Alterar dados](doc:dev-alterar) |
| `DESCRIBE` | `DESCRIBE t` | Leitor | [SQL](doc:analista-sql) |
| `DROP …` | `DROP TABLE\|SECTION\|CATALOG\|MEASURE\|MVW\|VIEW\|FUNCTION [IF EXISTS] nome [CASCADE]` | Dono, DBA | [Catálogos](doc:eng-organizacao), [Lixeira](doc:dba-manutencao) |
| `DROP TOKEN` | `DROP TOKEN nome` | Próprio, DBA | [API HTTP](doc:dev-api-http) |
| `DROP TRIGGER` | `DROP TRIGGER @c.s.f ON INSERT INTO t` | Engenheiro | [Gatilhos](doc:dev-funcoes-gatilhos) |
| `DROP USER` | `DROP USER [IF EXISTS] 'u'` | DBA | [Usuários](doc:dba-usuarios-seguranca) |
| `EXPLAIN` | `EXPLAIN [ANALYZE] SELECT …` | Leitor | [Otimização](doc:eng-codigo-otimizacao#explain) |
| `EXPLORE` | `EXPLORE t [LIMIT n]` | Leitor | [EXPLORE e PARSE](doc:eng-explore-parse) |
| `EXPORT … TO POWERBI` | `EXPORT CATALOG c TO POWERBI 'pasta\projeto.pbip'` | Engenheiro | [Power BI](doc:analista-power-bi) |
| `GRANT` | `GRANT LEITOR\|SERVICO\|ENGENHEIRO\|DBA\|UNMASK ON ALL CATALOGS\|CATALOG\|SECTION\|TABLE … TO 'u' [RLS BY cond] [REQUIRE MFA]` | DBA | [Usuários](doc:dba-usuarios-seguranca) |
| `INSERT` | `INSERT INTO t VALUE {…}` \| `VALUES [ … ]` \| `(cols) VALUES (…)` | Serviço, engenheiro | [Gravar](doc:dev-gravar) |
| `INSERT BULK` | `INSERT BULK INTO t FROM 'arquivo.ndjson'` | Serviço, engenheiro | [Gravar](doc:dev-gravar) |
| `KILL` | `KILL n` \| `KILL SESSION n` | DBA | [Monitoramento](doc:dba-monitoramento) |
| `MATCH … AGAINST` | `MATCH (cols) AGAINST ('…' [IN BOOLEAN MODE])` | Leitor | [Texto e busca](doc:analista-busca-texto) |
| `MERGE INTO` | `MERGE INTO t USING s ON … WHEN [NOT] MATCHED … THEN UPDATE\|DELETE\|INSERT` | Engenheiro | [Alterar dados](doc:dev-alterar) |
| `OPTIMIZE` | `OPTIMIZE [t, … \| CATALOG c \| SECTION c.s] [ORDER BY (cols) \| ORDER BY NONE]` | Engenheiro; banco inteiro, DBA | [Otimização](doc:eng-codigo-otimizacao) |
| `PARSE DIM` | `PARSE DIM destino FROM origem KEY … [VALUE …] [LATEST BY …]` | Engenheiro | [EXPLORE e PARSE](doc:eng-explore-parse) |
| `PARSE FACT` | `PARSE FACT destino FROM origem [GRAIN lista[]] KEYS … [MEASURES …]` | Engenheiro | [EXPLORE e PARSE](doc:eng-explore-parse) |
| `REFRESH` | `REFRESH` \| `REFRESH MVW c.s.m [FULL]` | Todos / engenheiro | [SQL](doc:analista-sql), [Views](doc:analista-views) |
| `RESTORE` | `RESTORE [CATALOG\|SECTION\|t] FROM 'arquivo' [AS novo] [KEY '…']` | DBA | [Backup](doc:dba-backup) |
| `REVOKE` | `REVOKE papel ON … FROM 'u'` | DBA | [Usuários](doc:dba-usuarios-seguranca) |
| `SELECT` | SQL completo, `TOP n`, `AS OF`, `DEDUPE`, `COLLATE`, medidas, `@funcao()` | Leitor | [SQL](doc:analista-sql) |
| `SET client_encoding` / `SET statement_timeout` | `SET statement_timeout = '30s'` | Todos | [Erros e transações](doc:dev-erros-transacoes) |
| `SHOW …` | `CATALOGS`, `SECTIONS`, `TABLES`, `RULES`, `MEASURES`, `FUNCTIONS`, `TRIGGERS`, `USERS`, `GRANTS`, `TOKENS`, `SESSIONS`, `STORAGE`, `DROPPED`, `BACKUPS`, `ENCODINGS`, `RECOVERY KEY` | Conforme o item | Páginas de cada tema |
| `SHOW BACKUP` | `SHOW BACKUP 'arquivo' [KEY '…']` | DBA | [Backup](doc:dba-backup) |
| `SHOW CREATE` | `SHOW CREATE TABLE\|MVW\|VIEW\|MEASURE\|FUNCTION\|SECTION\|CATALOG nome` | Leitor | [Banco como código](doc:eng-codigo-otimizacao) |
| `TRIGGER` | `TRIGGER @c.s.f(args) ON INSERT INTO t \| UPDATE OF t \| DELETE FROM t \| LOGIN [WHEN cond]` | Engenheiro; `LOGIN`, DBA | [Gatilhos](doc:dev-funcoes-gatilhos) |
| `TRUNCATE` | `TRUNCATE [TABLE] t` | DBA | [Catálogos e seções](doc:eng-organizacao) |
| `UNDELETE` | `UNDELETE FROM t [WHERE …]` | Engenheiro | [Alterar dados](doc:dev-alterar) |
| `UNDO IMPORT` | `UNDO IMPORT LAST` \| `UNDO IMPORT 'id'` | Quem importou, DBA | [COPY](doc:eng-copy) |
| `UNDROP` | `UNDROP TABLE\|SECTION\|CATALOG\|MEASURE\|MVW\|VIEW\|FUNCTION nome` | Quem apagou, DBA | [Lixeira](doc:dba-manutencao) |
| `UPDATE` | `UPDATE t SET … WHERE …` \| `UPDATE ALL t SET …` | Engenheiro | [Alterar dados](doc:dev-alterar) |
| `VACUUM` | `VACUUM [DRY RUN] [CATALOG c \| SECTION c.s \| t] [RETAIN n DAYS]` | DBA | [Manutenção](doc:dba-manutencao) |

## Terminal interativo (`tino`)

| Situação | Comportamento |
|---|---|
| Comando numa linha | Executa no **Enter**, se estiver completo |
| Comando em várias linhas | Executa ao deixar uma linha em branco (ou terminar com `;`) |
| Texto colado | Executa assim que estiver completo |
| `limpar` / `clear`, `cancelar`, `ajuda`, `sair` | Funcionam a qualquer momento |
| Scripts | `tino script.tsql` executa um arquivo inteiro |

@@@ referencia-configuracao | Configuração e variáveis | referencia
:resumo: Todas as chaves do tino.toml, a variável de ambiente equivalente de cada uma e o valor padrão.

Uma variável de ambiente vale mais que o `tino.toml`. `tino config` mostra o valor em vigor e de onde veio.

| Chave do `tino.toml` | Variável | Padrão | Para quê |
|---|---|---|---|
| `dados.pasta` | `TINO_DADOS` | Pasta do sistema | Pasta dos dados |
| `dados.bloquear_gravacao_disco_pct` | `TINO_DISCO_BLOQUEIO_PCT` | 90 | Uso do disco que bloqueia gravações (0 = nunca) |
| `rede.endereco` | `TINO_ENDERECO` | 127.0.0.1 | Onde escuta; `0.0.0.0` = rede (exige TLS e usuários) |
| `rede.porta` | `TINO_PORTA` | 8466 | Conector Postgres |
| `rede.porta_interface` | `TINO_PORTA_CONSOLE` | 8467 | Interface e API HTTP |
| `rede.permitir` | `TINO_PERMITIR` | todos | Endereços ou faixas que podem conectar |
| `rede.conexoes_maximas` | `TINO_CONEXOES_MAXIMAS` | 200 | Conexões simultâneas no conector |
| `rede.sessao_ociosa_minutos` | `TINO_SESSAO_OCIOSA_MINUTOS` | 480 | Encerra conexões paradas (0 = nunca) |
| `tls.certificado` | `TINO_TLS_CERT` | Autoridade local | Certificado da empresa (PEM) |
| `tls.chave` | `TINO_TLS_KEY` | Autoridade local | Chave do certificado (PEM) |
| `tls.nomes` | `TINO_TLS_NOMES` | localhost, 127.0.0.1 | Nomes e IPs no certificado local |
| `tls.ligado` | `TINO_TLS` | ligado | `0` desliga (não permitido no modo rede) |
| `api.requisicoes_por_minuto` | `TINO_API_REQUISICOES` | 600 | Limite por endereço (acima: 429) |
| `api.tamanho_maximo_mb` | `TINO_API_TAMANHO_MB` | 32 | Tamanho máximo de uma requisição |
| `lote.segundos` | `TINO_LOTE_SEGUNDOS` | 20 | Intervalo do lote analítico |
| `consultas.tempo_maximo_segundos` | `TINO_TIMEOUT_CONSULTA` | 300 | Tempo máximo de uma consulta (0 = sem limite) |
| `consultas.memoria_maxima_mb` | `TINO_MEMORIA_CONSULTAS_MB` | 0 (metade da RAM) | Memória das consultas, somadas |
| `lixeira.dias` | `TINO_LIXEIRA_DIAS` | 7 | Prazo da lixeira, do `UNDELETE` e do `AS OF` |
| `backup.pasta` | `TINO_BACKUP_PASTA` | `<dados>/backups` | Pasta dos backups automáticos |
| `backup.intervalo_horas` | `TINO_BACKUP_HORAS` | 2 | Intervalo do backup automático (0 desliga) |
| `backup.manter` | `TINO_BACKUP_MANTER` | 12 | Quantos backups automáticos guardar |
| `log.arquivo` | `TINO_LOG_ARQUIVO` | Tela (no serviço, `<dados>/logs`) | Arquivo de log |
| `log.tamanho_maximo_mb` | `TINO_LOG_TAMANHO_MB` | 20 | Tamanho em que o log gira (guarda 5) |
| `monitor.dias` | `TINO_MONITOR_DIAS` | 30 | Dias que o painel do DBA guarda |
| `primeiro_dba.usuario` | `TINO_DBA_USUARIO` | — | Cria este DBA se o banco não tiver usuários |
| `primeiro_dba.senha_arquivo` | `TINO_DBA_SENHA_ARQUIVO` | — | Arquivo com a senha desse DBA |
| `interface.pasta` | `TINO_UI` | Embutida | Pasta da interface (só para desenvolver) |

## Só como variável de ambiente

| Variável | Para quê |
|---|---|
| `TINO_CONFIG` | Caminho do `tino.toml` |
| `TINO_DBA_SENHA` | Senha do primeiro DBA (alternativa ao arquivo) |
| `TINO_LOG_SQL=1` | Mostra cada SQL recebido pelo conector (diagnóstico) |
| `TINO_LOG_LOTE=1` | Mostra o tempo de cada tabela em cada lote |

## Onde ficam os dados por padrão

| Instalação | Pasta |
|---|---|
| Serviço Windows | `C:\ProgramData\TinoDB\dados` |
| Serviço Linux | `/var/lib/tinodb` |
| Portátil Windows | `%LOCALAPPDATA%\TinoDB` |
| Portátil Linux | `~/.local/share/tinodb` |
| Portátil macOS | `~/Library/Application Support/TinoDB` |

Uma pasta `data` na pasta atual, se já existir, também é usada no modo portátil.

@@@ referencia-sys | Catálogo sys e tabelas do sistema | referencia
:resumo: As tabelas que o próprio TinoDB mantém (histórico, quarentena, duplicatas, importações, monitoramento) e o calendário automático.

| Tabela | Conteúdo | Quem lê |
|---|---|---|
| `sys.log.historico` | Todo comando que muda o banco, logins aceitos e recusados, tentativas negadas, leituras sem máscara, falhas de gatilho; com usuário, origem e resultado | DBA |
| `sys.log.quarentena` | Registros recusados pelas regras, com o motivo e o documento original | DBA (e pela tela *Qualidade dos dados*) |
| `sys.log.duplicatas` | Cópias descartadas pelo `DEDUPE EXACT` (quando, tabela, id do original, JSON) | DBA |
| `sys.log.importacoes` | Cada `COPY … FROM`: quem, quando, arquivo, tabela, tamanho, encoding, lidos, gravados, pulados, recusados, duração, SHA-256 | DBA |
| `sys.monitor.metricas` | Amostras a cada 5 s: memória, CPU, disco, gravações, consultas, atraso | DBA |
| `sys.monitor.consultas` | Consultas recentes com tempo, usuário, origem e erro | DBA |
| `<catalogo>.calendario.datas` | Calendário automático (um dia por linha) | Quem lê o catálogo |
| `information_schema.*`, `pg_catalog.*` | Metadados para as ferramentas (tabelas, colunas, chaves, relacionamentos) | Ferramentas |

```sql
SELECT quando, usuario, origem, comando, resultado FROM sys.log.historico ORDER BY quando DESC LIMIT 50
SELECT * FROM sys.log.quarentena WHERE tabela = 'vendas.fatos.itens'
TRUNCATE sys.log.importacoes                                   -- só o DBA
DELETE FROM sys.log.importacoes WHERE quando < '2026-01-01'
```

Os nomes `sys`, `datafusion`, `information_schema` e `pg_catalog` são reservados.

@@@ limitacoes | Limitações da beta | referencia
:resumo: O que a beta 2.0 ainda não faz ou faz com restrição, e o que fazer enquanto isso.

## Plataformas

- **Windows e Linux** com suporte (instalador, serviço, `.deb`/`.rpm`). macOS: só portátil, sem serviço e sem suporte oficial.
- O executável **não tem assinatura digital**: o Windows mostra "O Windows protegeu o computador" (Mais informações → Executar assim mesmo).
- Um servidor por pasta de dados. **Sem réplica, cluster nem alta disponibilidade**: use backup automático e restauração em outra máquina.
- **Sem volta para a 0.2** depois de abrir com a 2.0 (formato 2). Use a cópia `pre-migracao-…` ou um `BACKUP`.
- A imagem Docker não é distribuída nesta beta.

## Gravação e consulta

- **Atraso do analítico:** o que é gravado aparece no próximo lote (20 s); `REFRESH` publica na hora.
- **Sem transação de vários comandos:** `ROLLBACK` depois de gravar não desfaz (o TinoDB avisa). Use `UNDO IMPORT`, `UNDELETE`, `AS OF`; para cargas, `ON_ERROR stop` ou `MERGE`.
- A interface mostra até **5.000 linhas** por resultado.
- `MATCH … AGAINST`: sem `WITH QUERY EXPANSION`; analisador de português e o básico do inglês.
- MVWs são recalculadas inteiras ao reabrir o banco.
- **Calendário automático depois de reiniciar:** ao reabrir o banco (reiniciar o serviço), as tabelas `…calendario.datas` só voltam no primeiro lote com dados novos; até lá, consultas e MVWs que usam o calendário dão "tabela não existe". Para recriar na hora, grave qualquer registro (ou rode uma carga) e depois `REFRESH`. Correção prevista para a próxima beta.
- Gatilho que falha não desfaz a gravação que o disparou.

## SQL

- 60 de 64 consultas comuns do PostgreSQL funcionam. Ainda não: `age()`, `to_char` de número, `WITH RECURSIVE t(n)` com nomes no `WITH`, duas colunas com o mesmo nome no resultado.
- Ainda não há `RETURNING`, `ON CONFLICT`, `INSERT … SELECT` (use `MERGE`) nem `COPY FROM STDIN`.
- Não existe `CREATE TABLE` livre (são `FACT`, `DIMENSION` ou `BRIDGE`) nem índices (use `OPTIMIZE … ORDER BY`).
- **Datas sem fuso horário** (sem `TIMESTAMPTZ`): grave sempre no mesmo fuso. Sem `INTERVAL`, `TIME` e `bytea` como tipos de coluna.

## Dashboards

- Agenda só com a página aberta no navegador; sem filtros globais, seleção cruzada nem DAX.
- Dashboards privados de cada conta: compartilhar por link e papel de visualizador estão planejados. Guia completo: [Gráficos e dashboards](doc:graficos-visao-geral).
- As definições ficam no console e **não entram no `BACKUP`**: exporte-as.

## Importação

- Excel é lido inteiro na memória: planilhas de centenas de MB, prefira CSV.
- `UNDO IMPORT` só para importações da 0.2 em diante e dentro de 7 dias.

## Segurança

- Sem integração com Active Directory/LDAP/SSO.
- Sem criptografia dos dados em repouso (os backups são cifrados): use BitLocker, LUKS ou FileVault.
- `DELETE` não apaga de vez na hora (LGPD): `DELETE` + `VACUUM RETAIN 0 DAYS` e cuidado com os backups antigos.
- Sem expiração de senha nem papéis personalizados.

## Integrações

- Power BI testado no modo **Importar**; DirectQuery ainda não testado.
- Drivers testados: Npgsql, psycopg 3, pg8000, node-postgres, tokio-postgres, JDBC/DBeaver. Não testados: psql, ODBC, pgAdmin.
- API HTTP grava e consulta (`SELECT`); modelagem e administração ficam no SQL.

## Desempenho medido (referência)

Numa máquina de 16 núcleos com SSD (Windows 11):

| Cenário | Resultado |
|---|---|
| Gravação pela API (com dimensões e fato geradas) | ~11 mil pedidos/s; 2,3 ms por pedido isolado |
| Consulta em estrela sobre 500 mil linhas | ~0,3 s |
| 10 milhões de linhas por `COPY` | ~42 mil linhas/s; 1,5 GB em disco; consultas de BI entre 0,2 e 1 s; reabrir em 1,7 s |
| 50 conexões consultando 10 milhões de linhas | ~40 s por consulta pesada (a CPU é o limite); gravações seguem (~490/s) |
| Motor de gravação com ZSTD (2.0), depois de compactar | −42% de espaço |

Para muitos painéis ao vivo sobre fatos grandes: MVWs agregadas, modo Importar do Power BI ou `OPTIMIZE … ORDER BY`.

Encontrou outra limitação? Conte nas [Issues](issues:).

@@@ glossario | Glossário | referencia
:resumo: Os termos usados no TinoDB e neste manual, em ordem alfabética.

| Termo | Significado |
|---|---|
| **Analítico** | A cópia colunar (Parquet) dos dados, lida pelas consultas; atualizada a cada lote |
| **Área de pouso** | Tabela (fato) que recebe o JSON cru, como a aplicação manda |
| **AS OF** | Consulta de uma tabela como ela estava num momento passado (até 7 dias) |
| **Bridge (ponte)** | Tabela de relação muitos para muitos |
| **Catálogo** | Primeiro nível do nome (`vendas`); no Power BI, o banco de dados |
| **Chave de recuperação** | Código que permite restaurar um backup cifrado em outra máquina |
| **Chave mestra** | Chave que cifra os backups, protegida pelo sistema operacional |
| **Conector** | A porta 8466, que fala o protocolo do PostgreSQL |
| **DEDUPE** | Descarte de duplicatas, na consulta (`DEDUPE BY`) ou na gravação (`DEDUPE EXACT`) |
| **Dimensão** | Tabela de cadastro (cliente, produto); reenviar com dados diferentes atualiza |
| **EMIT** | Regra que gera registros em outra tabela na mesma gravação |
| **Estrela (star schema)** | Uma fato no centro ligada às dimensões nas pontas |
| **EXPLORE** | Raio-x dos campos de uma tabela, com sugestões de modelagem |
| **Fato** | Tabela de eventos e transações; imutável por padrão |
| **Formato dos dados** | Versão da organização da pasta de dados (a 2.0 usa o formato 2) |
| **Grão** | O que uma linha da fato representa (ex.: um item de pedido) |
| **Idempotência** | Reenviar o mesmo registro não duplica |
| **Kimball** | Metodologia de modelagem dimensional (fatos e dimensões) |
| **Lixeira** | Onde ficam por 7 dias os objetos apagados com `DROP` |
| **Lote** | Publicação periódica (20 s) do que foi gravado no analítico |
| **LSM** | O motor de gravação (fjall): diário, memória e compactação; a fonte da verdade |
| **Medida** | Conta guardada no banco e usada como coluna (`receita`) |
| **MFA** | Verificação em duas etapas, com código do aplicativo autenticador |
| **MVW** | View materializada: resultado de consulta guardado e recalculado a cada lote |
| **Parquet** | Formato colunar aberto usado no analítico |
| **PARSE DIM / PARSE FACT** | Regras permanentes que extraem dimensões e fatos do JSON |
| **Quarentena** | `sys.log.quarentena`: registros recusados, com o motivo |
| **RLS** | Segurança por linha: cada usuário vê só as linhas permitidas |
| **Seção** | Segundo nível do nome (`fatos`); no Power BI, o esquema |
| **SENSITIVE** | Coluna de dado pessoal, mascarada para quem não tem `UNMASK` |
| **SQLSTATE** | Código de erro padrão do PostgreSQL |
| **TMDL** | Formato do modelo semântico do Power BI (projeto `.pbip`) |
| **Token** | Chave da API HTTP, com escopo, alcance e validade |
| **UNDROP / UNDELETE** | Desfazer um `DROP` / um `DELETE` (7 dias) |
| **ZSTD / LZ4** | Algoritmos de compressão do motor de gravação |
