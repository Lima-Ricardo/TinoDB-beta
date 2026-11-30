# Manual do TinoDB 2.0 (beta)

> 📘 O manual completo, organizado por perfil. Também no site, com busca: **[https://lima-ricardo.github.io/TinoDB-beta/docs/pt/introducao.html](https://lima-ricardo.github.io/TinoDB-beta/docs/pt/introducao.html)**

[🇺🇸 English](../en/README.md)

## Começar

| | |
|---|---|
| [O que é o TinoDB](introducao.md) | O TinoDB é um banco de dados que grava JSON como um NoSQL e entrega os mesmos dados ao analítico como fato e dimensão (modelo Kimball), prontos para SQL e para o Power BI. |
| [Conceitos essenciais](conceitos.md) | Os oito conceitos que explicam como o TinoDB pensa: catálogo, seção e tabela; fato, dimensão e ponte; motor de gravação e analítico; regras permanentes; idempotência; quarentena; lote; formato dos dados. |
| [Você escolhe: um banco que não impõe](voce-escolhe.md) | O TinoDB não é arbitrário: traz padrões prontos, mas quem decide é você. Isso vale para visualizar os dados (gráficos e dashboards nativos, sua ferramenta de BI ou as duas), para gravar, para modelar e para levar os dados para fora. |
| [Instalar e atualizar](instalacao.md) | Como baixar, instalar e atualizar o TinoDB 2.0 no Windows, no Linux e no macOS, e onde fica cada coisa depois de instalado. |
| [Do JSON à estrela em 10 minutos](inicio-rapido.md) | Um roteiro completo e curto: criar a área de pouso, gravar JSON, deixar o TinoDB sugerir a modelagem, criar as regras e consultar em estrela. |

## Usuário geral

| | |
|---|---|
| [Primeiros passos (para quem nunca usou um banco)](usuario-primeiros-passos.md) | Explicado do zero, sem termos técnicos: o que é o TinoDB, como instalar no Windows e como entrar pela primeira vez. Siga na ordem, um passo de cada vez. |
| [Conhecendo a interface](usuario-interface.md) | Um tour pela tela do TinoDB: o menu do topo, a barra de ferramentas, o catálogo à esquerda, o editor, o resultado e o rodapé. |
| [Importar uma planilha ou arquivo](usuario-importar.md) | Como trazer uma planilha do Excel, um CSV, um JSON ou um Parquet para o TinoDB pela tela, sem comandos, e como desfazer se importar errado. |
| [Consultar sem escrever SQL](usuario-consultar-sem-sql.md) | Como abrir os dados de uma tabela, filtrar o resultado e montar perguntas clicando, com o construtor visual, sem saber SQL. |
| [Gráficos, painel e dashboards](usuario-graficos-dashboards.md) | Como transformar um resultado em gráfico, fixá-lo no Painel e montar dashboards com várias páginas, cartões, indicadores e atualização automática. |
| [Minha conta, idioma e ajuda](usuario-conta-ajuda.md) | Trocar a senha, ligar a verificação em duas etapas, mudar o idioma e o tema, sair, e o que fazer quando algo não funciona. |

## Gráficos e dashboards

| | |
|---|---|
| [Visualização nativa: visão geral](graficos-visao-geral.md) | O TinoDB tem gráficos e dashboards dentro do próprio banco, sem instalar nada. São opcionais: você decide se usa a visualização nativa, a sua ferramenta de BI ou as duas. |
| [Gráfico rápido e Painel](graficos-rapido-painel.md) | Transforme qualquer resultado em gráfico com um clique e fixe os que importam na aba Painel, que roda as consultas de novo sozinha. |
| [Dashboards passo a passo](graficos-dashboards.md) | Monte um dashboard com páginas, indicadores, gráficos e tabelas: criar, testar cada cartão, salvar, editar, copiar, exportar e importar. |
| [Cartões, medidas e filtros](graficos-cartoes.md) | Dois modos de calcular um cartão: SQL pronto (com as medidas do banco) ou medidas por contexto, montadas no próprio dashboard; mais filtros de visual e de página. |
| [Aparência, páginas, layout e modo TV](graficos-aparencia.md) | Personalize cada cartão e o dashboard inteiro: formato, paleta, páginas, layout livre, tema, logo, fundo do Figma, navegação, agenda e modo apresentação. |
| [Exemplo completo: laboratório de análises](graficos-exemplo-laboratorio.md) | Do JSON ao dashboard de três páginas: um laboratório fictício com 29 mil atendimentos e 87 mil exames, modelado em estrela, com medidas, MVW e visualização nativa. |
| [Boas práticas e escolha do gráfico](graficos-boas-praticas.md) | Qual gráfico responde qual pergunta, como deixar os dashboards rápidos e seguros, e erros comuns. |
| [Nativo ou ferramenta externa?](graficos-ferramentas-externas.md) | Quando usar os dashboards do TinoDB, quando usar Power BI, Excel ou outra ferramenta, e como usar as duas coisas juntas. |

## Analista de dados

| | |
|---|---|
| [Consultas SQL](analista-sql.md) | Tudo o que o SQL de consulta do TinoDB aceita: nomes em três níveis, JOIN em estrela e entre catálogos, GROUP BY automático, TOP, funções, JSON, comandos de inspeção e o momento dos dados. |
| [Texto: ordem, acentos e busca](analista-busca-texto.md) | Ordenar nomes como no dicionário (COLLATE), comparar sem acento (unaccent) e buscar por palavras com relevância, plural e erro de digitação (MATCH … AGAINST). |
| [Consultar o passado e tirar duplicatas](analista-passado-duplicatas.md) | AS OF mostra uma tabela como ela estava num momento dos últimos 7 dias; DEDUPE devolve uma linha por chave, a mais recente ou a mais antiga. |
| [Medidas e calendário automático](analista-medidas-calendario.md) | Medidas são contas guardadas no banco e usadas como colunas, com GROUP BY automático; o calendário automático dá uma tabela de datas pronta para cada catálogo. |
| [Views e views materializadas](analista-views.md) | CREATE VIEW guarda só a consulta (sempre sobre os dados atuais); CREATE MVW guarda o resultado pronto e recalcula sozinha a cada lote, inclusive de forma incremental. |
| [Construtor visual em fluxo](analista-construtor-fluxo.md) | O construtor monta consultas por etapas, sem escrever SQL, e mostra o SQL gerado; também transforma um SQL existente em fluxo. Cada uma das 15 etapas explicada. |
| [Power BI](analista-power-bi.md) | Conectar o Power BI ao TinoDB pelo conector PostgreSQL nativo, com a estrela montada sozinha, TLS, MFA e o modelo pronto em TMDL com medidas em DAX. |
| [Excel e outras ferramentas](analista-excel-ferramentas.md) | Levar dados ao Excel (exportação rápida ou conexão viva), e conectar DBeaver e outras ferramentas que falam PostgreSQL. |

## Desenvolvedor

| | |
|---|---|
| [Conectar pelo protocolo Postgres](dev-conexao.md) | O TinoDB fala o protocolo do PostgreSQL na porta 8466: qualquer driver Postgres conecta, consulta e grava. Cadeias de conexão e exemplos em Python, .NET, Node.js, Java e Rust. |
| [Gravar dados (INSERT)](dev-gravar.md) | As formas de gravar (JSON, lista, NDJSON, INSERT padrão), o que a resposta informa, idempotência, identificadores automáticos, durabilidade e quarentena. |
| [API HTTP](dev-api-http.md) | Gravar e consultar o TinoDB por HTTP com chaves (tokens) com escopo, alcance e validade: criação das chaves, rotas, formatos, erros, limites e exemplos em curl, Python e JavaScript. |
| [Alterar, apagar e sincronizar dados](dev-alterar.md) | UPDATE, DELETE, UNDELETE e MERGE INTO: sintaxe, regras de segurança (WHERE obrigatório, tudo ou nada), fatos imutáveis e o registro de alterações. |
| [Variáveis, funções e gatilhos](dev-funcoes-gatilhos.md) | DECLARE para variáveis de script, DECLARE FUNCTION para funções guardadas no banco e TRIGGER para disparar funções em INSERT, UPDATE, DELETE e LOGIN. |
| [Erros, transações e cancelamento](dev-erros-transacoes.md) | Códigos de erro SQLSTATE, como o TinoDB trata BEGIN/COMMIT/ROLLBACK, cancelamento, tempo máximo por consulta e limites que o servidor impõe. |

## Engenheiro de dados

| | |
|---|---|
| [Catálogos e seções](eng-organizacao.md) | Como organizar o banco em catálogos e seções (inclusive em camadas bronze, silver e gold), renomear sem copiar dados, apagar com proteção e esvaziar tabelas. |
| [Tabelas, tipos e regras de qualidade](eng-tabelas.md) | CREATE FACT, DIMENSION e BRIDGE; os tipos; e as regras que protegem a gravação: NOT NULL, REF, CARRY, CHECK, UNIQUE, DEFAULT, IN, PATTERN, SENSITIVE, DEDUPE EXACT e a quarentena. |
| [Do JSON à estrela: EXPLORE e PARSE](eng-explore-parse.md) | O coração do TinoDB: EXPLORE analisa o JSON e sugere a modelagem; PARSE DIM e PARSE FACT extraem dimensões e fatos e viram regras permanentes, atômicas e reprocessáveis sem duplicar. |
| [Eventos de negócio: EMIT, BALANCE e CANCEL](eng-eventos.md) | Uma gravação gera registros em outras tabelas no mesmo lote atômico (EMIT TO), mantém saldos que nunca ficam negativos (BALANCE BY) e trata estornos e devoluções parciais (CANCEL). |
| [Importar e exportar arquivos (COPY)](eng-copy.md) | COPY importa CSV, TSV, Excel, JSON e Parquet pela gravação normal (com regras e quarentena) e exporta tabelas ou consultas; encodings, formatos brasileiros, reimportação sem duplicar, tudo ou nada e UNDO IMPORT. |
| [Mudar estrutura e regras (ALTER)](eng-alter.md) | ALTER TABLE muda colunas (adicionar, renomear, mudar tipo, tirar); ALTER RULES muda as regras de negócio. Tudo é conferido contra os dados existentes antes de valer. |
| [Banco como código e otimização](eng-codigo-otimizacao.md) | COMMENT ON e SHOW CREATE para documentar e versionar o modelo no Git; OPTIMIZE ORDER BY, MVW incremental e EXPLAIN para consultas rápidas. |

## DBA

| | |
|---|---|
| [Serviço e configuração](dba-servico-config.md) | Rodar o TinoDB como serviço no Windows e no Linux, onde fica cada arquivo, e o tino.toml com todas as proteções do servidor. |
| [Rede e TLS](dba-rede-tls.md) | Abrir o TinoDB para a rede com segurança: modo rede, TLS obrigatório, certificado local ou da empresa, lista de endereços permitidos, primeiro DBA e firewall. |
| [Usuários, papéis e segurança](dba-usuarios-seguranca.md) | Usuários e senhas, os quatro papéis, permissões por catálogo, seção e tabela, segurança por linha (RLS), MFA, colunas sensíveis, auditoria e chaves da API. |
| [Backup, restauração e cópia](dba-backup.md) | BACKUP e RESTORE com o banco ligado, cifrados com AES-256-GCM, conferidos de ponta a ponta; backup automático; chave de recuperação; restauração em outra máquina; CLONE. |
| [Lixeira e manutenção](dba-manutencao.md) | A lixeira com UNDROP, VACUUM, OPTIMIZE e SHOW STORAGE, e como apagar dados pessoais de vez para atender a LGPD. |
| [Monitoramento e diagnóstico](dba-monitoramento.md) | O painel do DBA (recursos e consultas mais pesadas), as tabelas sys.monitor, sessões e KILL, EXPLAIN e a rota de saúde. |
| [Atualizar e resolver problemas](dba-atualizacao-problemas.md) | Atualizar de versão com segurança (formato dos dados, migração, volta), reabrir depois de queda, o tino diagnostico, os logs e um roteiro de solução de problemas. |

## Referência

| | |
|---|---|
| [Todos os comandos (A–Z)](referencia-comandos.md) | A lista completa dos comandos do TinoDB, em ordem alfabética, com a sintaxe resumida, quem pode usar e o link para a explicação detalhada. |
| [Configuração e variáveis](referencia-configuracao.md) | Todas as chaves do tino.toml, a variável de ambiente equivalente de cada uma e o valor padrão. |
| [Catálogo sys e tabelas do sistema](referencia-sys.md) | As tabelas que o próprio TinoDB mantém (histórico, quarentena, duplicatas, importações, monitoramento) e o calendário automático. |
| [Limitações da beta](limitacoes.md) | O que a beta 2.0 ainda não faz ou faz com restrição, e o que fazer enquanto isso. |
| [Glossário](glossario.md) | Os termos usados no TinoDB e neste manual, em ordem alfabética. |
