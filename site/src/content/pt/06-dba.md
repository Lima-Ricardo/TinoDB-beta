@@@ dba-servico-config | Serviço e configuração | dba
:resumo: Rodar o TinoDB como serviço no Windows e no Linux, onde fica cada arquivo, e o tino.toml com todas as proteções do servidor.

## Serviço

```powershell
tino servico instalar            # Windows: PowerShell como administrador · Linux: sudo
tino servico status
tino servico parar
tino servico iniciar
tino servico remover             # remove o serviço; dados e configuração ficam
```

O instalador do Windows e os pacotes `.deb`/`.rpm` já instalam o serviço. `tino servico instalar --dados D:\TinoDB` escolhe a pasta de dados na primeira instalação.

| | Windows | Linux |
|---|---|---|
| Serviço | `TinoDB` (Serviços do Windows), início automático | `tinodb.service` (systemd) |
| Conta | `NT SERVICE\TinoDB` (virtual, sem senha, privilégio mínimo) | usuário de sistema `tinodb`, sem login |
| Configuração | `C:\ProgramData\TinoDB\tino.toml` | `/etc/tinodb/tino.toml` (root escreve, o serviço lê) |
| Dados | `C:\ProgramData\TinoDB\dados` (sistema, administradores e o serviço) | `/var/lib/tinodb` (700, usuário `tinodb`) |
| Log | `C:\ProgramData\TinoDB\logs\tinodb.log` (gira a cada 20 MB, guarda 5) | `journalctl -u tinodb` |
| Se cair | Reinicia após 5 s, 30 s e 2 min | Reinicia após 5 s |
| Proteções | Pasta de dados fechada aos demais usuários | Sistema de arquivos só leitura fora dos dados, sem novos privilégios, `/home` invisível |

Instalar sobre uma pasta que já tem dados repassa a chave mestra dos backups para a conta do serviço.

## `tino.toml`

Tudo é opcional: o que não estiver no arquivo usa o padrão. Uma **variável de ambiente** (ex.: `TINO_PORTA=9000`) vale mais que o arquivo.

```toml
[dados]
pasta = "D:\\TinoDB\\dados"
bloquear_gravacao_disco_pct = 90   # disco acima disso: gravações recusadas, consultas seguem

[rede]
endereco = "127.0.0.1"             # só este computador; "0.0.0.0" abre para a rede
porta = 8466                       # conector Postgres (Power BI)
porta_interface = 8467             # interface e API HTTP
permitir = ["192.168.0.0/16"]      # quem pode conectar; o próprio computador sempre pode
conexoes_maximas = 200
sessao_ociosa_minutos = 480

[tls]
nomes = ["bd.empresa.local"]       # nomes/IPs do servidor no certificado local

[consultas]
tempo_maximo_segundos = 300
memoria_maxima_mb = 0              # 0 = metade da RAM

[backup]
pasta = "E:\\backups\\tinodb"      # de preferência outro disco
intervalo_horas = 2

[log]
arquivo = "logs\\tinodb.log"       # relativo à pasta deste arquivo
tamanho_maximo_mb = 20

[monitor]
dias = 30

[api]
requisicoes_por_minuto = 600
tamanho_maximo_mb = 32

[primeiro_dba]
usuario = "dba@empresa.com"
senha_arquivo = "senha_dba.txt"    # a senha nunca vai no arquivo
```

| Comando | Para quê |
|---|---|
| `tino config` | O valor em vigor de cada chave e de onde veio (arquivo, variável ou padrão) |
| `tino config exemplo` | Modelo comentado com todas as chaves |
| `tino config criar [caminho]` | Grava o modelo num `tino.toml` (não sobrescreve) |
| `tino --config C:\caminho\tino.toml servir` | Usa um arquivo específico |

**Onde o arquivo é procurado:** `--config`, a variável `TINO_CONFIG`, a pasta atual, a pasta do executável e a pasta do sistema (`C:\ProgramData\TinoDB` ou `/etc/tinodb`). Chave desconhecida, tipo errado ou valor fora do limite **param a abertura** com a explicação: um erro de digitação nunca é ignorado.

A tabela completa de chaves e variáveis está em [Configuração e variáveis](doc:referencia-configuracao).

## Proteções do servidor (ligadas por padrão)

| Proteção | Padrão | O que evita |
|---|---|---|
| Tempo máximo por consulta | 300 s | Consulta que roda para sempre (cada sessão pode baixar com `SET statement_timeout`) |
| Memória das consultas | Metade da RAM (respeita o limite do contêiner) | O excedente usa disco temporário; a que não cabe é recusada sem derrubar o banco |
| Conexões | 200 | A seguinte é recusada com aviso |
| Sessão ociosa | 480 min | Conexões esquecidas abertas |
| Disco | 90% | Gravações recusadas; consultas seguem |
| Log | 20 MB, guarda 5 | Log enchendo o disco |

@@@ dba-rede-tls | Rede e TLS | dba
:resumo: Abrir o TinoDB para a rede com segurança: modo rede, TLS obrigatório, certificado local ou da empresa, lista de endereços permitidos, primeiro DBA e firewall.

## Padrão: só o próprio computador

Por padrão o TinoDB só aceita conexões de `127.0.0.1`. É o modo certo para uso pessoal e testes.

## Modo rede

Com `rede.endereco = "0.0.0.0"` (ou o IP da máquina), o TinoDB entra no **modo rede**, com estas exigências automáticas:

| Exigência | Por quê |
|---|---|
| TLS obrigatório (o TinoDB não abre com `tls.ligado = false`) | Senha e dados nunca passam abertos pela rede |
| Conexão de outra máquina sem TLS é recusada, com o motivo | Ferramenta mal configurada não manda senha em texto |
| Interface só por **HTTPS** (`https://servidor:8467`) | O login da interface também é cifrado |
| O banco precisa ter usuários para abrir | Sem usuários, qualquer um na rede entraria como administrador |
| `rede.permitir` (opcional) | Só as faixas listadas conectam, nas duas portas |

```toml
[rede]
endereco = "0.0.0.0"
permitir = ["10.0.0.0/8"]
[tls]
nomes = ["servidor-bi", "10.0.5.20"]   # como os clientes chamam o servidor
[primeiro_dba]
usuario = "dba@empresa.com"
senha_arquivo = "senha_dba.txt"        # ou a variável TINO_DBA_SENHA
```

O primeiro DBA da configuração só é criado se o banco ainda não tiver usuários.

## Certificados

| Opção | Como |
|---|---|
| **Autoridade local** (padrão) | Na primeira abertura, o TinoDB cria uma autoridade certificadora local e o certificado para `localhost`, `127.0.0.1` e os `tls.nomes`, na pasta `tls` dos dados. A chave da autoridade não é guardada: ninguém emite outros certificados com ela |
| **Certificado da empresa** | `tls.certificado` e `tls.chave` (PEM) no `tino.toml`, ou `TINO_TLS_CERT` / `TINO_TLS_KEY` |
| Renovar o local | Apague a pasta `tls` dos dados e reabra (e confie de novo no novo `ca.crt`) |
| Mudar `tls.nomes` | Cria uma nova autoridade, que precisa ser confiada de novo |

Para cada usuário do Windows confiar na autoridade local (sem administrador):

```powershell
certutil -user -addstore Root C:\ProgramData\TinoDB\dados\tls\ca.crt
```

Para a empresa toda, distribua o `ca.crt` por política de grupo (GPO) como autoridade raiz confiável.

## Firewall

Libere só as portas **8466** (conector) e **8467** (interface e API), de preferência só para a rede da empresa. Nunca exponha o TinoDB diretamente na internet.

@@@ dba-usuarios-seguranca | Usuários, papéis e segurança | dba
:resumo: Usuários e senhas, os quatro papéis, permissões por catálogo, seção e tabela, segurança por linha (RLS), MFA, colunas sensíveis, auditoria e chaves da API.

## Como o login começa

Enquanto não houver usuários, o banco funciona aberto (para testes). **O primeiro usuário criado vira DBA** e, a partir dele, a interface e o conector pedem usuário e senha. O terminal local (`tino` no próprio servidor) continua com acesso de administrador.

## Comandos

```sql
CREATE USER 'joao@empresa.com' PASSWORD 'senha-forte-1'   -- 8+ caracteres, letras e números/símbolos
ALTER USER 'joao@empresa.com' PASSWORD 'outra-senha-2'    -- cada um pode trocar a própria
ALTER USER 'joao@empresa.com' ENABLE MFA                  -- DISABLE MFA desliga
ALTER USER 'joao@empresa.com' UNLOCK                      -- desbloqueia (só o DBA)
DROP USER [IF EXISTS] 'joao@empresa.com'

GRANT ENGENHEIRO ON CATALOG vendas TO 'joao@empresa.com'  -- ou ON ALL CATALOGS, ON SECTION c.s, ON TABLE c.s.t
GRANT LEITOR ON CATALOG vendas TO 'gerente.f03@empresa.com' RLS BY filial = 3   -- só as linhas da filial 3
GRANT LEITOR ON CATALOG vendas TO 'diretoria@empresa.com' REQUIRE MFA          -- só vale com MFA ligado
GRANT UNMASK ON TABLE vendas.cadastro.clientes TO 'auditoria@empresa.com'       -- vê dados SENSITIVE sem máscara
REVOKE ENGENHEIRO ON CATALOG vendas FROM 'joao@empresa.com'
SHOW USERS
SHOW GRANTS ['joao@empresa.com']
```

Pela interface: **Administração → Usuários** (criar, conceder papéis com alcance, RLS e MFA, desbloquear, apagar).

![Administração de usuários e papéis](img:pt/usuarios.jpg)

## Papéis

| Papel | Pode |
|---|---|
| `LEITOR` | Consultar (`SELECT`, `SHOW`, `DESCRIBE`, `EXPLORE`, `EXPORT`) nos catálogos liberados, com RLS e máscara |
| `SERVICO` | Só gravar (`INSERT`): aplicações e integrações |
| `ENGENHEIRO` | Ler, gravar, criar tabelas, regras, medidas e MVWs, importar, `CANCEL`; apagar só o que **ele** criou; sem `TRUNCATE` |
| `DBA` | Tudo: usuários, `TRUNCATE`, apagar seção e catálogo, catálogo `sys`, backup, manutenção, monitoramento |
| `UNMASK` | Complemento: ver colunas `SENSITIVE` sem máscara (o acesso fica registrado) |

Papéis valem por catálogo, seção ou tabela; uma tabela liberada sozinha não abre o resto do catálogo. O banco **nunca fica sem um DBA ativo**: um comando que tiraria o último DBA é recusado.

## Segurança por linha (RLS)

`RLS BY condição` no `GRANT LEITOR` filtra as linhas que o usuário vê:

- vale nas tabelas que têm a coluna;
- vale nas fatos ligadas por `REF` a uma dimensão que tem a coluna (filtra pelos registros dela);
- tabelas sem relação aparecem inteiras;
- vale em tabelas, views e MVWs, pela interface, pela API e pelas ferramentas (Power BI incluso).

## Senhas, bloqueio e MFA

| Item | Como funciona |
|---|---|
| Armazenamento | Hash **Argon2**; nunca aparecem em históricos, monitor ou logs (`PASSWORD '***'`) |
| Conector | **SCRAM-SHA-256**: a senha não passa pela conexão; o banco guarda só o verificador. Nome inexistente recebe a mesma conversa (não revela quem existe) |
| Política | Pelo menos 8 caracteres, misturando letras com números ou símbolos |
| Bloqueio | 5 tentativas erradas seguidas bloqueiam por 15 minutos (interface e conector) |
| MFA | `ENABLE MFA` mostra a chave (uma vez) para o Google/Microsoft Authenticator. Interface: pede o código. Ferramentas: `senha:123456`. Para Power BI agendado, use conta de serviço sem MFA |

## Colunas sensíveis

```sql
ALTER RULES vendas.cadastro.clientes ALTER COLUMN cpf SET SENSITIVE
GRANT UNMASK ON TABLE vendas.cadastro.clientes TO 'auditoria@empresa.com'
```

A coluna aparece mascarada (`***.***.*89-00`) para quem não tem `UNMASK`, inclusive em MVWs e views que a copiam. Quem lê sem máscara fica registrado em `sys.log.historico`.

## Auditoria

```sql
SELECT * FROM sys.log.historico ORDER BY quando DESC       -- quem fez o quê, quando e de onde
```

Todo comando que muda o banco, com usuário, origem (terminal, interface, postgres, configuração) e resultado; **tentativas negadas também** (comandos e logins). Pela interface: **Administração → Auditoria**, com filtros.

![Auditoria: logins, mudanças e tentativas negadas](img:pt/auditoria.jpg)

## Chaves da API

O DBA vê e revoga as chaves de todos: `SHOW TOKENS`, `DROP TOKEN nome`, ou **Administração → Chaves da API**. Detalhes em [API HTTP](doc:dev-api-http).

## Dados em disco

Os backups são criptografados. Para os arquivos em uso (pasta de dados), ligue a criptografia do sistema: **BitLocker** (Windows), **LUKS** (Linux) ou **FileVault** (macOS). Não há integração com Active Directory/LDAP/SSO nesta beta.

@@@ dba-backup | Backup, restauração e cópia | dba
:resumo: BACKUP e RESTORE com o banco ligado, cifrados com AES-256-GCM, conferidos de ponta a ponta; backup automático; chave de recuperação; restauração em outra máquina; CLONE.

## Comandos

```sql
BACKUP TO 'D:\backups\tudo.tinobak'                     -- banco inteiro (inclui usuários e histórico)
BACKUP CATALOG vendas TO 'D:\backups\vendas.tinobak'     -- ou SECTION vendas.loja, ou uma tabela
SHOW BACKUP 'D:\backups\vendas.tinobak'                  -- confere o arquivo e mostra o conteúdo

RESTORE FROM 'D:\backups\tudo.tinobak'                   -- tudo o que o arquivo tem
RESTORE CATALOG vendas FROM 'D:\backups\tudo.tinobak'    -- só uma parte
RESTORE vendas.fatos.itens FROM 'D:\backups\vendas.tinobak' AS vendas.fatos.itens_ontem   -- com outro nome
RESTORE FROM 'D:\backups\tudo.tinobak' KEY 'XXXX-XXXX-…' -- em outra máquina, com a chave de recuperação

CLONE CATALOG vendas AS vendas_dev                       -- cópia independente (também SECTION e TABLE)
SHOW BACKUPS                                             -- os backups automáticos
SHOW RECOVERY KEY                                        -- mostra a chave de recuperação (DBA)
```

## Como funciona

| Item | Detalhe |
|---|---|
| Com o banco ligado | Lê uma foto do banco inteiro no mesmo instante; gravações durante o backup seguem e ficam para o próximo |
| Conteúdo | Catálogos, seções, tabelas com os registros, índices de idempotência e `DEDUPE`, cancelamentos, regras, medidas e MVWs; no banco inteiro, também usuários (só o hash) e os logs do `sys` |
| Não vão | Chaves da API (crie novas depois de restaurar em outra máquina) e dashboards do console (exporte-os) |
| Formato | Arquivo `.tinobak` comprimido, funciona em qualquer sistema |
| Criptografia | AES-256-GCM com a **chave mestra** do banco: no Windows, protegida pelo cofre do sistema (DPAPI); no Linux com serviço, selada pelo systemd (`systemd-creds`, TPM se houver); no modo portátil, arquivo que só o dono lê |
| Chave de recuperação | Aparece no primeiro backup: **guarde fora do servidor**. É ela que permite restaurar em outra máquina |
| Conferência | A última linha confere a quantidade de itens: arquivo cortado ou corrompido é recusado **antes** de qualquer mudança. O TinoDB nunca sobrescreve um backup |
| Restaurar por cima | O que existe hoje com o mesmo nome vai para a lixeira antes: o próprio `RESTORE` pode ser desfeito com `UNDROP` |
| Restauração segura | O backup é testado numa cópia temporária antes de mexer no banco; um ponto de recuperação cifrado é guardado. Uma restauração interrompida bloqueia o banco (arquivo `restore-incomplete.json`) em vez de deixá-lo pela metade |
| `AS` | Restaura com outro nome; regras e MVWs passam a apontar para os nomes novos |
| Permissão | Só o DBA |

## Backup automático

A cada **2 horas**, do banco inteiro, na pasta `backups` dos dados (ou `[backup] pasta`), guardando os **12** mais recentes. Se nada mudou, pula. Cada arquivo é **relido inteiro** logo depois de gravado; o que não passa vira `.tinobak.falhou` e vai para o log.

| Variável | Padrão |
|---|---|
| `TINO_BACKUP_PASTA` | `backups` dentro da pasta de dados (prefira outro disco) |
| `TINO_BACKUP_HORAS` | `2` (`0` desliga) |
| `TINO_BACKUP_MANTER` | `12` |

## Recuperar de uma restauração interrompida

1. Pare a instância e preserve a pasta de dados inteira e o `restore-incomplete.json`.
2. Leia nele o caminho do ponto de recuperação; tenha a chave de recuperação à mão.
3. Suba outra instância com uma **pasta de dados nova e vazia** e portas privadas, e rode `RESTORE FROM '<ponto>' KEY '<chave>'`.
4. Confira tabelas, contagens, permissões e a publicação antes de redirecionar as aplicações.
5. Guarde a pasta afetada para investigação. Nunca apague o marcador só para "destravar".

> [!TIP]
> Teste a restauração de vez em quando numa máquina separada, com a chave de recuperação. Backup que nunca foi restaurado é só uma esperança.

@@@ dba-manutencao | Lixeira e manutenção | dba
:resumo: A lixeira com UNDROP, VACUUM, OPTIMIZE e SHOW STORAGE, e como apagar dados pessoais de vez para atender a LGPD.

## Lixeira: `UNDROP`

Nenhum `DROP` apaga na hora: o objeto vai para a lixeira, com os registros.

```sql
DROP TABLE vendas.fatos.itens CASCADE
-- tabela vendas.fatos.itens apagada; 1 regra(s) PARSE removida(s); 1 MVW(s) apagada(s)
--   (pode ser desfeito com UNDROP TABLE vendas.fatos.itens por 7 dia(s))

SHOW DROPPED
UNDROP TABLE vendas.fatos.itens      -- volta com a regra e a MVW que saíram junto
UNDROP SECTION vendas.fatos
UNDROP CATALOG vendas
UNDROP MEASURE vendas.fatos.receita
UNDROP MVW vendas.fatos.resumo
UNDROP VIEW vendas.cadastro.ativos
UNDROP FUNCTION vendas.fatos.faixa
```

| Regra | Comportamento |
|---|---|
| Grupo | Desfazer um `DROP … CASCADE` traz tudo o que saiu naquele comando |
| Nada pela metade | Se já existe outro objeto com o mesmo nome, recusa e explica |
| Mais recente | Se o mesmo nome foi apagado mais de uma vez, volta o mais recente |
| Prazo | 7 dias (`TINO_LIXEIRA_DIAS`); depois, o lote (uma vez por hora) ou o `VACUUM` apagam de vez |
| Permissão | Quem podia apagar pode desfazer; seção e catálogo, só o DBA |

Pela interface: **Administração → Lixeira** (botão **Desfazer**).

## `SHOW STORAGE`, `VACUUM`, `OPTIMIZE`

```sql
SHOW STORAGE                                   -- todas as tabelas (DBA)
SHOW STORAGE CATALOG vendas                    -- ou SECTION vendas.loja, ou uma tabela

VACUUM DRY RUN                                 -- só mostra o que seria apagado
VACUUM                                         -- banco inteiro
VACUUM CATALOG vendas                          -- ou SECTION, ou uma tabela
VACUUM RETAIN 2 DAYS                           -- prazo diferente para a lixeira e o histórico
VACUUM RETAIN 0 DAYS                           -- esvazia lixeira e histórico de TODAS as tabelas

OPTIMIZE vendas.fatos.itens ORDER BY (data)    -- veja Banco como código e otimização
```

| Comando | O que faz | Quem |
|---|---|---|
| `SHOW STORAGE` | Por tabela e MVW: tipo, linhas, arquivos, tamanho no analítico e no motor de gravação, ordenação | Leitor do catálogo; sem alcance, o DBA |
| `VACUUM` | Apaga do analítico o que ninguém usa (versões antigas, sobras, temporários), compacta o motor de gravação e remove espaços de tabela sem dono. Trava o lote enquanto roda | DBA |
| `OPTIMIZE` | Junta os arquivos da tabela num só e compacta o motor de gravação | Engenheiro; banco inteiro, DBA |

![Armazenamento por tabela, com VACUUM e OPTIMIZE](img:pt/armazenamento.jpg)

Na 2.0, o motor de gravação comprime com **ZSTD** os dados já compactados: depois de um `VACUUM` ou `OPTIMIZE`, o espaço do motor de gravação cai bastante (−42% medido em pedidos de API).

## Dados pessoais (LGPD): apagar de vez

O `DELETE` tira o registro das consultas, mas ele continua 7 dias no registro de alterações (para `AS OF` e `UNDELETE`) e nos backups. Para um pedido de exclusão:

```sql
DELETE FROM vendas.cadastro.clientes WHERE cpf = '…'
VACUUM RETAIN 0 DAYS     -- apaga de vez o histórico, os apagados e a lixeira (de todas as tabelas)
```

Os backups antigos ainda contêm a pessoa até saírem da rotação (12 backups de 2 em 2 horas = 1 dia, no padrão); apague-os antes se o pedido exigir. A decisão sobre a LGPD é do controlador dos dados; o banco dá a ferramenta.

@@@ dba-monitoramento | Monitoramento e diagnóstico | dba
:resumo: O painel do DBA (recursos e consultas mais pesadas), as tabelas sys.monitor, sessões e KILL, EXPLAIN e a rota de saúde.

## Painel de monitoramento

Aba **Monitoramento** (só o DBA), atualizada a cada 5 s, com período de 15 min, 1 h, 6 h ou 24 h.

![Monitoramento: memória, CPU, disco, gravações, consultas e atraso do analítico](img:pt/monitor.jpg)

| Parte | Conteúdo |
|---|---|
| Indicadores | Memória do TinoDB, CPU, disco (aviso 10 pontos antes do bloqueio), gravações/s, consultas/min e tempo médio, atraso do analítico e tabelas aguardando, conexões |
| Gráficos | Memória, CPU, gravações (gravados × recusados), consultas por minuto, tempo médio, atraso do analítico; **Ver tabela** mostra os números |
| Totais | Gravados, atualizados, repetidos, recusados, consultas e erros desde a abertura |

### Aba Consultas

O ranking da consulta mais pesada para a mais leve: tempo total, médio, máximo, execuções, linhas, erros, usuário, programa (Power BI, DBeaver, interface…) e o **SQL inteiro** ao clicar. A mesma consulta com valores diferentes conta junto. Filtro por período (até 30 dias) e usuário.

![As consultas mais pesadas do período](img:pt/monitor-consultas.jpg)

## Em SQL

```sql
SELECT * FROM sys.monitor.metricas ORDER BY quando DESC LIMIT 20   -- amostras a cada 5 s
SELECT * FROM sys.monitor.consultas WHERE erro IS NOT NULL         -- consultas recentes com erro
```

O painel guarda consultas e recursos em disco por `[monitor] dias` (padrão 30), sobrevivendo a reinícios.

## Sessões e `KILL`

```sql
SHOW SESSIONS          -- quem está conectado, de onde, desde quando e o que está rodando
KILL 12                -- cancela a consulta em andamento da sessão 12
KILL SESSION 12        -- encerra a sessão (a próxima ação dela é recusada)
```

Cada login na interface e cada conexão de ferramenta aparece com número, usuário, origem, endereço, tempo conectado, tempo parado e a consulta em andamento. `KILL` para a consulta mesmo no meio da entrega das linhas. Pela interface: **Administração → Sessões**.

## `EXPLAIN`

`EXPLAIN [ANALYZE]` mostra o plano e os avisos de modelagem (cartesiano, JOIN entre fatos, `SELECT *` e fato grande sem filtro). Veja [Banco como código e otimização](doc:eng-codigo-otimizacao#explain).

## Saúde

`GET http://servidor:8467/api/v1/saude` responde `{"status":"ok","versao":"…"}` sem chave, para o seu monitoramento externo (Zabbix, Prometheus blackbox, Uptime Kuma). Responde **503** quando o banco precisa de recuperação, está desligando ou a publicação falhou.

@@@ dba-atualizacao-problemas | Atualizar e resolver problemas | dba
:resumo: Atualizar de versão com segurança (formato dos dados, migração, volta), reabrir depois de queda, o tino diagnostico, os logs e um roteiro de solução de problemas.

## Atualizar

Rode o instalador ou o pacote da versão nova (ou troque o executável no modo portátil). A pasta de dados guarda o formato em `tinodb.formato`:

| Situação | O que acontece |
|---|---|
| Versão nova, formato antigo | Ao abrir, faz uma **cópia de segurança** (`pre-migracao-f<n>-<data>` dentro da pasta de dados) e migra passo a passo. Se algo falhar, para e diz como voltar |
| Versão antiga, formato novo | **Recusa abrir**, sem mexer em nada, e diz qual versão instalar |
| Backups | Também guardam o formato; um backup de versão mais nova é recusado com explicação |

### Da 0.x para a 2.0

- A pasta passa ao **formato 2**: o motor de gravação passa a usar ZSTD nos arquivos novos. Nada é convertido na hora; a compactação converte aos poucos.
- A cópia de segurança precisa de espaço livre do tamanho da pasta `lsm`.
- **A 0.2 não abre mais a pasta.** Para voltar: restaure a cópia `pre-migracao-…` (perdendo o que foi gravado depois) ou um `BACKUP` feito antes.
- Faça um `BACKUP` antes de atualizar.

## Reabrir depois de parar ou cair

O analítico guarda um manifesto a cada lote. Ao reabrir, inclusive depois de uma queda de energia, as tabelas voltam na hora com os arquivos já publicados e só o que foi gravado depois do último lote é publicado de novo. Tudo o que tinha sido **confirmado** está lá (o TinoDB só confirma depois de gravar no disco). As MVWs são recalculadas.

## `tino diagnostico`

```bash
tino diagnostico
```

Mostra e grava num arquivo (`tino-diagnostico-<n>.txt`, na pasta atual) o retrato da instalação: versão, sistema, configuração em vigor, pasta de dados (tamanho, formato, espaço livre, proteção da chave mestra), portas, estado do serviço e o fim do log. Funciona com o banco rodando ou parado e **não leva senhas, chaves nem dados**. Anexe ao relato do problema.

## Roteiro de solução de problemas

| Sintoma | Verifique |
|---|---|
| Interface não abre | `tino servico status`; o log; outra aplicação na porta 8467 |
| Power BI não conecta | Porta 8466 liberada; credenciais; com TLS, o `ca.crt` confiado; fora do `127.0.0.1`, modo rede configurado |
| "Gravações recusadas: disco" | Uso do disco acima de `bloquear_gravacao_disco_pct`: libere espaço, rode `VACUUM` |
| Consultas lentas com muitos usuários | Aba Consultas do monitoramento; MVWs agregadas; `OPTIMIZE … ORDER BY` |
| Dados não aparecem | Atraso do analítico no painel; `REFRESH` |
| "restauração interrompida" ao abrir | Siga [Recuperar de uma restauração interrompida](doc:dba-backup#recuperar-de-uma-restauracao-interrompida) |
| Usuário bloqueado | `ALTER USER '…' UNLOCK` |

Logs: Windows `C:\ProgramData\TinoDB\logs\tinodb.log`; Linux `journalctl -u tinodb -n 200`. `TINO_LOG_SQL=1` mostra cada SQL recebido pelo conector; `TINO_LOG_LOTE=1`, o tempo de cada tabela em cada lote.

Ainda com problema? Abra uma [issue](issues:) com o que fez, o que esperava, o que aconteceu e o `tino diagnostico`.
