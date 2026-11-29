# Limitações conhecidas da beta (2.0.0-beta.1)

O que o TinoDB beta **ainda não faz** ou faz com restrição. Está aqui para
você decidir com os olhos abertos; cada item tem o que fazer enquanto isso.

## Plataformas
- **Windows e Linux** com suporte (instalador, serviço, pacotes `.deb`/`.rpm`).
  macOS: roda no modo portátil, sem serviço e sem suporte.
- O executável ainda **não tem assinatura digital**: o Windows mostra "O
  Windows protegeu o computador" na primeira vez (Mais informações → Executar
  assim mesmo).
- Um servidor por pasta de dados. Não há réplica, cluster nem alta
  disponibilidade: para isso, backup automático + restauração em outra máquina.
- **Sem volta para a 0.2:** a 2.0 marca a pasta de dados como formato 2 (o
  motor de gravação passa a usar ZSTD). Uma 0.2 recusa abri-la. Para voltar,
  use a cópia `pre-migracao-…` que a 2.0 faz ao atualizar, ou um `BACKUP`.

## Gravação e consulta
- **Atraso do analítico:** o que é gravado aparece nas consultas no próximo
  lote (20 s por padrão; `REFRESH` publica na hora). O rodapé do resultado diz
  de quando são os dados e avisa se há gravações ainda não publicadas.
- **Sem transação de vários comandos:** cada comando é atômico (um registro
  e tudo o que as regras geram junto) e confirmado na hora. `BEGIN`/`COMMIT`
  são aceitos (os drivers mandam sozinhos), mas um `ROLLBACK` depois de
  gravar **não desfaz**: o TinoDB avisa (WARNING) em vez de fingir. Para
  voltar atrás: `UNDO IMPORT`, `UNDELETE`, `AS OF`. `ON_ERROR stop` no
  `COPY` dá o "tudo ou nada" da carga.
- **Durabilidade:** todo comando que grava só responde depois de o registro
  estar no disco (fsync). O que estava sendo gravado no instante de uma queda
  de energia, sem resposta ainda, pode não ter entrado: reenvie (a chave e o
  `IDEMPOTENT BY` evitam duplicar).
- A interface mostra até **5.000 linhas** por resultado, e os botões CSV e
  Excel exportam essas linhas. Para exportar tudo: `COPY (SELECT …) TO
  'arquivo.csv'` (DBA) ou uma ferramenta pelo conector, que traz tudo.
- `MATCH ... AGAINST`: sem `WITH QUERY EXPANSION`; o analisador é de
  português (e o básico do inglês).
- `COLLATE` vale para idiomas de alfabeto latino (a regra não muda com o nome
  do idioma).
- **Views materializadas (MVW)** são recalculadas inteiras ao reabrir o banco.
- Gatilho (`TRIGGER`) que falha não desfaz a gravação que o disparou.

## SQL (compatibilidade com o Postgres)
O conector fala o protocolo do Postgres, e o SQL de consulta é o do motor
DataFusion. Uma bateria de 64 consultas comuns de análise roda a cada versão:
**60 funcionam**. Ainda não:
- `age()`: use a diferença de datas (`current_date - dia`).
- `to_char` de **número** (`to_char(valor, 'FM999G990D00')`): formate na
  ferramenta de BI ou use `round()`. O `to_char` de **data** funciona com o
  formato do Postgres (`'DD/MM/YYYY HH24:MI'`).
- `WITH RECURSIVE t(n) AS …` com os nomes das colunas no `WITH`: dê os
  nomes no `SELECT` (`SELECT 1 AS n …`).
- Duas colunas com o mesmo nome no resultado: dê nomes com `AS`.

Na gravação e na estrutura:
- `INSERT` padrão e JSON funcionam; ainda **não** há `RETURNING`,
  `ON CONFLICT` (a chave e o `IDEMPOTENT BY` já reconhecem o repetido) nem
  `INSERT … SELECT` (use `MERGE`). `COPY FROM STDIN` (`\copy` do psql)
  também não: o `COPY` lê arquivos do servidor ou use a API.
- `CREATE TABLE` livre não existe: as tabelas são `FACT`, `DIMENSION` ou
  `BRIDGE`. Índices também não (armazenamento colunar; `OPTIMIZE … ORDER BY`
  ordena os arquivos).
- **Datas sem fuso horário:** data e hora são guardadas como chegam, sem
  `TIMESTAMPTZ`. Grave sempre no mesmo fuso (de preferência o local).
- Sem `INTERVAL`, `TIME` e binário (`bytea`) como tipo de coluna; listas só
  dentro de JSON.

## Proteções (ligadas por padrão)
Consultas com tempo máximo de 300 s e memória somada de metade da RAM (o
excedente usa o disco temporário); 200 conexões no conector; conexão
parada há 8 h é encerrada; com o disco dos dados acima de 90 %, gravações são
recusadas (consultas seguem). Tudo ajustável no `tino.toml` (veja o guia do
DBA).

## Importação
- **Excel:** a planilha é lida inteira na memória (o formato é compactado);
  planilhas muito grandes (centenas de MB) pedem CSV. A exportação é para CSV,
  Parquet ou JSON (o Excel abre o CSV).
- `UNDO IMPORT` só vale para importações feitas a partir da 0.2 e dentro do
  prazo do registro de alterações (7 dias por padrão); recusa se alguém mexeu
  depois nos registros.

## Segurança
- **Login com senha no conector:** SCRAM-SHA-256. Usuário com MFA manda a
  senha com o código (`senha:123456`), protegida pelo TLS.
- **Chave mestra dos backups no Linux** só fica selada pelo sistema
  (systemd-creds) no modo serviço com systemd 250 ou mais novo; no modo
  portátil, é um arquivo que só o dono lê.
- Sem integração com Active Directory / LDAP / SSO (usuários do próprio
  TinoDB, com MFA opcional).
- Sem criptografia dos arquivos de dados em repouso (use a criptografia de
  disco do sistema: BitLocker, LUKS). Os **backups** são criptografados.
- **Dados pessoais (LGPD):** `DELETE` não apaga de vez na hora (o registro
  fica 7 dias para `UNDELETE` e `AS OF`, e continua nos backups até a
  rotação). Para apagar de vez: `DELETE` + `VACUUM RETAIN 0 DAYS` (que limpa
  o histórico de **todas** as tabelas) e, se preciso, apagar os backups
  antigos. Um comando dedicado, só para a pessoa, vem depois da beta.
- Sem expiração de senha nem papéis personalizados (os 4 papéis cobrem os
  perfis; `UNMASK` e `RLS BY` refinam).

## Integrações
- **Power BI:** pelo conector PostgreSQL, testado no modo **Importar** (com o
  driver do próprio Power BI: conectar, navegar, montar a estrela pelas
  chaves). O modo **DirectQuery** ainda não foi testado. Funções muito
  específicas do Postgres podem não existir.
- **Drivers testados:** Npgsql (.NET/Power BI), psycopg 3 e pg8000
  (Python), node-postgres, tokio-postgres e **JDBC/DBeaver** (pgjdbc 42.7.13:
  árvore com chaves e relacionamentos, abrir dados, editor, edição na grade,
  parar, sessões, metadados do JDBC). **Não testados ainda:** psql, ODBC
  (Excel) e pgAdmin. Devem funcionar pelo mesmo protocolo; se testar, conte
  numa issue.
- **API HTTP:** grava e consulta (`SELECT`); comandos de modelagem e
  administração ficam no SQL (terminal, interface ou conector).
- Sem conector nativo para Excel além do ODBC do PostgreSQL e da exportação.

## Desempenho medido (referência)
Numa máquina de 16 núcleos com SSD (Windows 11), release 0.2:
- gravação pela API: ~11 mil pedidos/s (com dimensões e fato geradas pelas
  regras); 2,3 ms para gravar um pedido sozinho;
- consulta em estrela sobre 500 mil linhas: ~0,3 s;
- reabrir depois de uma queda: poucos segundos (as tabelas voltam na hora; o
  que faltava publicar entra em seguida);
- **10 milhões de linhas:** carga por `COPY` a ~42 mil linhas/s; 1,5 GB em
  disco; consultas típicas de BI entre 0,2 e 1 s (estrela com a dimensão:
  ~1 s); reabrir: 1,7 s;
- **muitos usuários ao mesmo tempo:** a capacidade é do processador. Com 50
  conexões consultando os 10 milhões de linhas sem parar, cada consulta leva
  ~40 s (~1–2 por segundo no total), e as gravações continuam (~490/s) porque
  as consultas têm threads próprias. Para muitos painéis ao vivo sobre fatos
  grandes, use views materializadas agregadas (`CREATE MVW`), o modo
  Importar do Power BI ou `OPTIMIZE … ORDER BY` na coluna mais filtrada.

Relate o que encontrar nas
[Issues do repositório da beta](https://github.com/Lima-Ricardo/TinoDB-beta/issues/new/choose).
