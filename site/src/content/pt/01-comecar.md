@@@ introducao | O que é o TinoDB | comecar
:resumo: O TinoDB é um banco de dados que grava JSON como um NoSQL e entrega os mesmos dados ao analítico como fato e dimensão (modelo Kimball), prontos para SQL e para o Power BI.

## Em uma frase

**Grava como NoSQL, consulta como estrela.** As aplicações mandam JSON do jeito que já mandam; o TinoDB guarda na hora, separa o cadastro (dimensões) do movimento (fatos) pelas regras que você escreve uma vez, e o Power BI, o Excel ou o SQL encontram tudo pronto e relacionado.

![Editor SQL do TinoDB com uma consulta em estrela e o resultado](img:pt/editor.jpg)

## Para quem é

| Você é… | O TinoDB resolve |
|---|---|
| **Desenvolvedor** | Gravar JSON livre, sem migração de esquema a cada mudança da API, com idempotência (reenviar não duplica) |
| **Analista de dados** | Ter fatos e dimensões limpos, já relacionados, no Power BI e no Excel, sem esperar o ETL da madrugada |
| **Engenheiro de dados** | Declarar a modelagem uma vez (regras `PARSE`) em vez de manter pipelines, filas e jobs |
| **DBA** | Um executável só para instalar, proteger, fazer backup e monitorar |
| **Usuário de negócio** | Importar uma planilha, consultar sem escrever SQL e montar gráficos e dashboards |

## O problema que ele resolve

Hoje existem dois mundos que não se falam:

- **o desenvolvedor** quer gravar JSON livre e rápido (o mundo MongoDB/Cassandra);
- **o analista** quer tabelas limpas em estrela para o Power BI (o mundo SQL Server, warehouse, lakehouse).

No meio ficam ETL, filas, Spark, cópias, jobs agendados e remodelagem. Cada peça é mais atraso, custo e ponto de falha. O TinoDB junta as duas pontas num **warehouse operacional**: o banco onde a aplicação grava e onde o analista consulta, com uma modelagem só.

## O que ele faz

| Área | Recursos |
|---|---|
| Gravação | JSON livre com validação de tipos, `NOT NULL`, `CHECK`, `REF`; idempotência (`IDEMPOTENT BY`); `GUID AUTO` e `ID AUTO`; `DECIMAL` exato; quarentena do que for recusado |
| Do JSON à estrela | `EXPLORE` (raio-x do JSON), `PARSE DIM` e `PARSE FACT` como **regras permanentes** |
| Consulta | SQL completo (motor DataFusion), JOIN entre catálogos, medidas, calendário automático, `AS OF`, `DEDUPE`, busca textual `MATCH … AGAINST` |
| BI | Conector PostgreSQL (porta 8466) com chaves e relacionamentos; exportação do modelo TMDL (`.pbip`) com medidas em DAX |
| Integração | API HTTP com chaves (tokens); drivers Postgres (Npgsql, psycopg, node-postgres, JDBC…) |
| Interface | Console web (porta 8467): editor SQL, construtor visual em fluxo, gráficos, painel, dashboards, importação, administração e monitoramento |
| Segurança | Usuários, papéis, MFA, segurança por linha (RLS), colunas `SENSITIVE` mascaradas, auditoria em `sys.log.historico`, TLS |
| Operação | Serviço do Windows e do Linux, backup cifrado com o banco ligado, lixeira (`UNDROP`), `VACUUM`, `OPTIMIZE`, painel do DBA |

## Como o manual está organizado

O manual segue o estilo do Microsoft Learn: escolha o seu perfil no menu à esquerda. Cada página explica **o que é**, **para que serve**, **a sintaxe** e traz **exemplos**.

| Perfil | Comece por |
|---|---|
| Nunca usou um banco de dados | [Primeiros passos](doc:usuario-primeiros-passos) |
| Analista (Excel, Power BI) | [Consultas SQL](doc:analista-sql) e [Power BI](doc:analista-power-bi) |
| Desenvolvedor | [Conectar pelo protocolo Postgres](doc:dev-conexao) e [API HTTP](doc:dev-api-http) |
| Engenheiro de dados | [Do JSON à estrela](doc:eng-explore-parse) |
| DBA | [Serviço e configuração](doc:dba-servico-config) |

> [!TIP]
> Quer ver tudo funcionando em 10 minutos? Siga o [Do JSON à estrela em 10 minutos](doc:inicio-rapido).

## Sobre esta versão

Esta é a **beta pública 2.0** (`v2.0.0-beta.1`). Ela é gratuita para testar e usar. É fornecida sem garantia: faça backup e leia as [limitações conhecidas](doc:limitacoes). Relate o que encontrar nas [Issues](issues:).

@@@ conceitos | Conceitos essenciais | comecar
:resumo: Os oito conceitos que explicam como o TinoDB pensa: catálogo, seção e tabela; fato, dimensão e ponte; motor de gravação e analítico; regras permanentes; idempotência; quarentena; lote; formato dos dados.

## Catálogo, seção e tabela

Todo objeto tem um nome em **três níveis**: `catalogo.secao.tabela`.

| Nível | O que é | Exemplo | No Power BI |
|---|---|---|---|
| Catálogo | Um "banco" de assunto ou projeto | `vendas` | Banco de dados |
| Seção | Um agrupamento dentro do catálogo | `cadastro`, `fatos`, `gold` | Esquema |
| Tabela | Os dados | `vendas.fatos.itens` | Tabela |

A ordem de criação é obrigatória: **catálogo → seção → tabela**. Serve para um catálogo só, para a arquitetura medalhão (`bronze`, `silver`, `gold`) ou para um catálogo por sistema. Veja [Catálogos e seções](doc:eng-organizacao).

## Fato, dimensão e ponte (Kimball)

| Tipo | O que guarda | Comportamento |
|---|---|---|
| `FACT` (fato) | Eventos e transações: pedidos, itens, leituras, pagamentos | **Imutável por padrão**: correção vira estorno ou ajuste. `MUTABLE` libera alteração |
| `DIMENSION` (dimensão) | Cadastros: cliente, produto, filial | Reenviar com dados diferentes **atualiza** o registro |
| `BRIDGE` (ponte) | Relações muitos para muitos | Liga duas dimensões ou fato e dimensão |

Uma consulta "em estrela" junta a fato (o centro) com as dimensões (as pontas). O Power BI monta essa estrela sozinho a partir das chaves.

## Motor de gravação e analítico

O TinoDB tem duas partes, como um sanduíche:

| Camada | Tecnologia | Para quê |
|---|---|---|
| **Gravação** (o pão de baixo) | Motor LSM (fjall): diário + memória + compactação, compressão LZ4/ZSTD | Gravar rápido e com segurança; é a **fonte da verdade** |
| **Analítico** (o recheio) | Arquivos Parquet colunares | O que as consultas leem; derivado da gravação |
| **Consulta** (o pão de cima) | Motor SQL DataFusion | Lê o Parquet; JOIN em estrela |

A gravação tem prioridade: nenhuma consulta pesada atrasa uma gravação (as consultas rodam em threads próprias).

## O lote (a cada 20 segundos)

O que é gravado aparece nas consultas no **próximo lote**, que roda a cada 20 segundos e publica no analítico só o que mudou. Para ver na hora, use `REFRESH`. O rodapé de cada resultado diz de quando são os dados e avisa se há gravações ainda não publicadas.

## Regras permanentes

`PARSE DIM` e `PARSE FACT` não são cargas únicas: viram **regras**. A partir delas, **cada registro novo** que chega na tabela de origem atualiza as dimensões e gera as linhas da fato **no mesmo lote atômico**: ou entra tudo, ou nada. Veja [Do JSON à estrela](doc:eng-explore-parse).

## Idempotência

**Idempotente** quer dizer: enviar a mesma coisa duas vezes dá o mesmo resultado que enviar uma vez. Com `IDEMPOTENT BY (pedido_id)`, um reenvio do mesmo pedido é reconhecido como **repetido** e não duplica, mesmo com envios simultâneos. É o que torna seguro reenviar depois de um erro de rede.

## Quarentena

Nada é perdido em silêncio. Todo registro recusado (tipo errado, `CHECK` quebrado, `REF` inexistente, linha de JSON quebrada) vai para **`sys.log.quarentena`**, com o motivo e o documento original, para corrigir e reenviar. Os demais registros do lote entram normalmente.

## Formato dos dados e versões

A pasta de dados guarda o **formato** em que está gravada. A 2.0 usa o formato 2 (compressão ZSTD no motor de gravação). Uma versão nova abre e migra pastas antigas (com cópia de segurança antes); uma versão antiga **recusa** abrir dados novos, sem mexer em nada. Veja [Atualizar e resolver problemas](doc:dba-atualizacao-problemas).

## Portas e endereços

| Porta | Uso |
|---|---|
| **8466** | Conector PostgreSQL (Power BI, Excel, DBeaver, drivers) |
| **8467** | Interface web e API HTTP |

Por padrão o TinoDB só aceita conexões do próprio computador (`127.0.0.1`). Para abrir à rede, veja [Rede e TLS](doc:dba-rede-tls).

@@@ voce-escolhe | Você escolhe: um banco que não impõe | comecar
:resumo: O TinoDB não é arbitrário: traz padrões prontos, mas quem decide é você. Isso vale para visualizar os dados (gráficos e dashboards nativos, sua ferramenta de BI ou as duas), para gravar, para modelar e para levar os dados para fora.

## O princípio

Dois princípios guiam o projeto do TinoDB:

- **Nada chumbado.** O banco tem padrões, mas a decisão de quem escreve o SQL sempre vence.
- **O banco fornece as ferramentas; o negócio decide.** Regras de negócio, governança e LGPD são decisões de quem usa; o TinoDB entrega os recursos para cumpri-las.

Na prática: cada recurso tem um padrão que funciona sozinho, e nenhum deles é obrigatório.

## Visualização: nativa, a sua ferramenta ou as duas

O TinoDB **tem visualização nativa**, e ela é **opcional**. Você decide se os gráficos e painéis ficam dentro do próprio banco ou numa ferramenta de dataviz que a empresa já usa. Também pode misturar: os dois caminhos leem os mesmos dados, com as mesmas permissões.

| Caminho | O que é | Bom para |
|---|---|---|
| **Gráfico rápido** (nativo) | Botão **Gráfico** em qualquer resultado: barras, linhas ou pizza | Olhar um número na hora, sem sair do editor |
| **Painel** (nativo) | Os gráficos que você fixou, atualizados ao abrir, manualmente ou a cada 30 min, 1 h ou 2 h | Acompanhar poucos indicadores no dia a dia |
| **Dashboards** (nativo) | Páginas, cartões, indicadores, medidas por contexto, filtros, tema, fundo, modo TV e agenda | Painéis completos sem depender de outra ferramenta ou licença |
| **Power BI** | Conector PostgreSQL nativo, estrela montada sozinha, modelo TMDL com medidas em DAX | Empresas que já publicam relatórios no Power BI |
| **Excel** | Exportação rápida ou conexão viva pelo PostgreSQL | Quem trabalha em planilha |
| **Outras ferramentas** | Qualquer ferramenta que fale PostgreSQL usa os mesmos dados de conexão | Quem já tem outra ferramenta de BI ou dataviz |

![Gráfico nativo direto no resultado da consulta](img:pt/grafico.jpg)

### Como decidir

| Situação | Sugestão |
|---|---|
| Time pequeno, quer resultado rápido e sem custo de licença | Visualização **nativa** |
| A empresa já tem Power BI, com relatórios publicados e governança | **Power BI** pelo conector (e o modelo pronto em TMDL) |
| Analista que vive no Excel | **Excel** ligado ao banco |
| Painel operacional ao lado do SQL, para o time de dados | **Nativa** |
| Relatórios para a diretoria em ferramenta corporativa | **Sua ferramenta**, apontando para MVWs agregadas |
| Não sabe ainda | Comece pela **nativa** e ligue a ferramenta quando precisar; os dados e o modelo são os mesmos |

### O que vale nos dois caminhos

- **As mesmas permissões:** papéis, segurança por linha (`RLS BY`) e colunas `SENSITIVE` mascaradas valem nos gráficos nativos **e** no Power BI.
- **O mesmo modelo:** as chaves e os relacionamentos que o Power BI recebe são os mesmos que o construtor visual usa; as medidas (`CREATE MEASURE`) valem no SQL, nos dashboards e viram DAX na exportação TMDL.
- **O mesmo cuidado com o desempenho:** para muitos usuários, aponte qualquer um dos dois para views materializadas agregadas.

> [!NOTE] O que é beta e o que é planejado
> Hoje os dashboards nativos são **privados de cada usuário**, e a agenda roda com a página aberta. O motor de visualização completo (**TinoViz**) está planejado para depois da beta: compartilhar dashboards por link, papel de visualizador (`VIZ`) e atualização agendada no servidor. O objetivo não é competir com o Power BI em recursos, e sim dar uma opção completa para quem não quer outra ferramenta.

![Dashboard nativo de um laboratório fictício, montado só com o TinoDB](img:pt/lab-visao-geral.jpg)

Detalhes: o guia [Gráficos e dashboards](doc:graficos-visao-geral) (com um [exemplo completo de laboratório](doc:graficos-exemplo-laboratorio)) · [Power BI](doc:analista-power-bi) · [Excel e outras ferramentas](doc:analista-excel-ferramentas).

## Gravar: o caminho que for mais fácil

| Forma | Quando |
|---|---|
| API HTTP | Aplicações, webhooks, coletores |
| Conector PostgreSQL (`INSERT`) | Sistemas que já têm um driver Postgres |
| `COPY` e a aba Importar | Arquivos CSV, Excel, JSON e Parquet |
| `INSERT … VALUE {json}` | Scripts e testes |

Todas passam pelas mesmas regras de validação, idempotência e modelagem.

## Modelar: você escolhe quanto o banco faz

| Escolha | Opções |
|---|---|
| Como chega à estrela | Regras `PARSE DIM` / `PARSE FACT` a partir do JSON cru, **ou** criar as fatos e dimensões direto com `CREATE FACT` / `CREATE DIMENSION` e gravar nelas |
| Organização | Um catálogo só, um por sistema ou a arquitetura medalhão (`bronze`, `silver`, `gold`): nenhuma é obrigatória |
| Rigor | Só os campos que você declarar são verificados (`NOT NULL`, `CHECK`, `REF`…); o resto do JSON entra livre |
| Duplicatas | `IDEMPOTENT BY`, `DEDUPE EXACT` na gravação, `DEDUPE` na consulta, ou nada |
| Tempo real | O lote padrão de 20 s, outro intervalo (`lote.segundos`) ou `REFRESH` quando quiser |

## Consultar: os padrões não mandam

| Padrão | Como você decide |
|---|---|
| `GROUP BY` automático | Escreva o `GROUP BY` e ele é respeitado |
| Ordem do texto byte a byte | `ORDER BY … COLLATE "pt-BR"` quando quiser a ordem do dicionário |
| `TOP n` do SQL Server | Ou `LIMIT n`, como preferir |
| View comum ou materializada | `CREATE VIEW` sempre atual, ou `CREATE MVW` com o resultado pronto |

## Seus dados, sem prisão

- O analítico fica em **Parquet**, um formato aberto.
- `COPY … TO` exporta qualquer tabela ou consulta para CSV, Parquet ou JSON.
- `SHOW CREATE CATALOG` gera o script que recria toda a modelagem.
- O TinoDB roda **no seu computador ou servidor** e não envia dados para ninguém.

Se um dia quiser levar os dados para outra ferramenta, nada impede.

@@@ instalacao | Instalar e atualizar | comecar
:resumo: Como baixar, instalar e atualizar o TinoDB 2.0 no Windows, no Linux e no macOS, e onde fica cada coisa depois de instalado.

## Baixar

Todos os arquivos estão na página da [beta v2.0.0-beta.1](release:). O arquivo `SHA256SUMS.txt` confere que o download não foi alterado.

| Sistema | Arquivo | Observação |
|---|---|---|
| **Windows 10/11 e Server (64 bits)** | `tinodb-v2.0.0-beta.1-windows-x64-instalador.exe` | Recomendado: instala como serviço |
| Windows portátil | `tinodb-v2.0.0-beta.1-windows-x64.zip` | Sem instalar; roda com `tino servir` |
| Debian / Ubuntu | `tinodb_2.0.0-beta.1_amd64.deb` ou `_arm64.deb` | Com serviço do systemd |
| Red Hat / Fedora / Rocky / SUSE | `tinodb-2.0.0-beta.1-1.x86_64.rpm` ou `.aarch64.rpm` | Com serviço do systemd |
| Linux portátil | `tinodb-v2.0.0-beta.1-linux-x64.tar.gz` ou `-linux-arm64.tar.gz` | Sem instalar |
| macOS | `tinodb-v2.0.0-beta.1-macos-arm64.tar.gz` ou `-macos-x64.tar.gz` | Só portátil, sem serviço e sem suporte oficial |

Para conferir o arquivo baixado no Windows:

```powershell
Get-FileHash .\tinodb-v2.0.0-beta.1-windows-x64-instalador.exe -Algorithm SHA256
```

Compare o resultado com a linha correspondente do `SHA256SUMS.txt`.

## Windows: instalador

1. Execute `tinodb-v2.0.0-beta.1-windows-x64-instalador.exe`.
2. O executável ainda não tem assinatura digital, então o Windows mostra **"O Windows protegeu o computador"**. Clique em **Mais informações → Executar assim mesmo**.
3. Aceite o pedido de administrador.
4. Marque **Instalar como serviço** (o TinoDB inicia com o Windows e volta sozinho se cair) e, se quiser usar o terminal em qualquer pasta, **Incluir no PATH**.
5. Conclua e abra **http://localhost:8467** no navegador.

| O quê | Onde fica |
|---|---|
| Programa | `C:\Program Files\TinoDB` |
| Dados | `C:\ProgramData\TinoDB\dados` (só sistema, administradores e o serviço acessam) |
| Configuração | `C:\ProgramData\TinoDB\tino.toml` |
| Log | `C:\ProgramData\TinoDB\logs\tinodb.log` |
| Serviço | `TinoDB` (Serviços do Windows), conta `NT SERVICE\TinoDB` |

**Desinstalar** (Configurações → Aplicativos) remove o programa e o serviço e **mantém** dados e configuração.

## Windows: portátil

1. Descompacte o `.zip` numa pasta (ex.: `C:\TinoDB`).
2. Abra o PowerShell nessa pasta e rode:

```powershell
.\tino.exe servir
```

Os dados ficam em `%LOCALAPPDATA%\TinoDB` (ou na pasta da variável `TINO_DADOS`).

## Linux: pacote

```bash
sudo apt install ./tinodb_2.0.0-beta.1_amd64.deb        # Debian, Ubuntu
sudo dnf install ./tinodb-2.0.0-beta.1-1.x86_64.rpm     # Red Hat, Fedora, Rocky
systemctl status tinodb
```

O pacote instala o executável em `/usr/bin/tino`, o serviço `tinodb` (já ligado), a configuração em `/etc/tinodb/tino.toml` e os dados em `/var/lib/tinodb`. O log fica no journal: `journalctl -u tinodb`. Remover o pacote para o serviço e **mantém** dados e configuração.

## Linux e macOS: portátil

```bash
tar -xzf tinodb-v2.0.0-beta.1-linux-x64.tar.gz
cd tinodb-v2.0.0-beta.1-linux-x64
./tino servir
```

No macOS, libere o executável sem assinatura na primeira vez:

```bash
xattr -d com.apple.quarantine tino
./tino servir
```

## Depois de instalar

| Para | Use |
|---|---|
| Interface | http://localhost:8467 |
| Power BI e ferramentas | servidor `localhost:8466` |
| Ver a versão | `tino --version` |
| Ver os modos e opções | `tino --help` |
| Ver a configuração em vigor | `tino config` |

> [!IMPORTANT]
> Enquanto não houver usuários cadastrados, o banco funciona aberto (como para testes). **O primeiro usuário criado vira DBA** e, a partir dele, a interface e o conector passam a pedir usuário e senha. Veja [Usuários, papéis e segurança](doc:dba-usuarios-seguranca).

## Modos do executável

| Comando | O que faz |
|---|---|
| `tino` | Terminal interativo (`tino>`) + conector + interface |
| `tino servir` | Conector + interface, sem terminal (para deixar rodando) |
| `tino script.tsql` | Executa um script e sai |
| `tino config` / `tino config exemplo` / `tino config criar [caminho]` | Mostra a configuração, o modelo comentado ou grava um `tino.toml` |
| `tino servico instalar \| remover \| iniciar \| parar \| status` | Gerencia o serviço |
| `tino diagnostico` | Relatório da instalação para anexar a um problema |
| `tino --config <arquivo>` | Usa um `tino.toml` específico |

## Atualizar

Rode o instalador (ou o pacote) da versão nova: o serviço é parado, o programa trocado e o serviço volta. Os dados continuam.

- Na primeira abertura de uma pasta de versão anterior, o TinoDB faz uma **cópia de segurança** (`pre-migracao-f<n>-<data>` dentro da pasta de dados) e migra o formato.
- **Da 0.x para a 2.0:** a pasta passa ao formato 2 e a 0.2 deixa de abri-la. Faça um `BACKUP` antes. Detalhes em [Atualizar e resolver problemas](doc:dba-atualizacao-problemas).

@@@ inicio-rapido | Do JSON à estrela em 10 minutos | comecar
:resumo: Um roteiro completo e curto: criar a área de pouso, gravar JSON, deixar o TinoDB sugerir a modelagem, criar as regras e consultar em estrela.

## O que você vai construir

Pedidos chegam de uma API como JSON aninhado (cliente dentro do pedido, itens numa lista). No fim, você terá:

- `vendas.cadastro.clientes` e `vendas.cadastro.produtos` (dimensões);
- `vendas.fatos.itens` (fato: uma linha por item de pedido);
- regras permanentes: cada pedido novo atualiza tudo sozinho.

Rode os comandos no editor da interface (aba **Consultas**, **Ctrl+Enter**) ou no terminal `tino`. O `;` no fim é opcional.

## 1. Catálogos e seções

```sql
CREATE CATALOG ingestao
CREATE SECTION ingestao.api
CREATE CATALOG vendas
CREATE SECTION vendas.cadastro
CREATE SECTION vendas.fatos
```

## 2. Área de pouso: o JSON entra cru

```sql
CREATE FACT ingestao.api.pedidos (
  _id        GUID AUTO,
  pedido_id  STRING NOT NULL
) IDEMPOTENT BY (pedido_id)
```

Só os campos que você quer garantir são declarados; o resto do JSON entra como vem. `IDEMPOTENT BY` impede que o mesmo pedido seja gravado duas vezes.

## 3. Gravar alguns pedidos

```sql
INSERT INTO ingestao.api.pedidos VALUES [
  {"pedido_id": "PC-1001", "data": "2026-10-01", "status": "faturado",
   "cliente": {"id": "C01", "nome": "Fazenda Boa Vista", "cidade": "Uberaba"},
   "itens": [{"produto_id": "P33", "descricao": "Fermento Lácteo A", "qtd": 2, "valor": 90.00},
             {"produto_id": "P41", "descricao": "Fermento Lácteo B", "qtd": 1, "valor": 95.50}]},
  {"pedido_id": "PC-1002", "data": "2026-10-02", "status": "faturado",
   "cliente": {"id": "C02", "nome": "Laticínio Serra", "cidade": "Araxá"},
   "itens": [{"produto_id": "P33", "descricao": "Fermento Lácteo A", "qtd": 1, "valor": 90.00}]}
]
```

Para um arquivo com um JSON por linha: `INSERT BULK INTO ingestao.api.pedidos FROM 'C:/dados/pedidos.ndjson'`.

## 4. Raio-x: o TinoDB sugere a modelagem

```sql
EXPLORE ingestao.api.pedidos
```

![EXPLORE: cada campo com tipo, preenchimento, distintos, exemplos e a sugestão de modelagem](img:pt/explore.jpg)

A coluna **sugestão** diz o que cada campo parece ser: chave primária, chave estrangeira para uma dimensão, atributo, medida ou data ligada ao calendário.

## 5. As regras: dimensões e fato

```sql
PARSE DIM vendas.cadastro.clientes FROM ingestao.api.pedidos
  KEY cliente.id AS cliente_id
  VALUE cliente.nome AS nome, cliente.cidade AS cidade
  LATEST BY data

PARSE DIM vendas.cadastro.produtos FROM ingestao.api.pedidos
  KEY itens[].produto_id AS produto_id
  VALUE itens[].descricao AS descricao

PARSE FACT vendas.fatos.itens FROM ingestao.api.pedidos
  GRAIN itens[]
  KEYS pedido_id, data, status, cliente.id AS cliente_id, itens[].produto_id AS produto_id
  MEASURES itens[].qtd AS qtd, itens[].valor AS valor_unitario
```

- `cliente.id` lê um campo dentro de um objeto; `itens[].produto_id` lê dentro de cada item da lista.
- `GRAIN itens[]` = uma linha na fato **por item**; as chaves do pedido valem para todos os itens.
- `LATEST BY data`: se o mesmo cliente vier com nomes diferentes, vence o pedido mais recente.

## 6. Consultar em estrela

```sql
REFRESH
SELECT c.nome AS cliente, p.descricao AS produto,
       SUM(f.qtd * f.valor_unitario) AS receita
FROM vendas.fatos.itens f
JOIN vendas.cadastro.clientes c ON f.cliente_id = c.cliente_id
JOIN vendas.cadastro.produtos p ON f.produto_id = p.produto_id
ORDER BY receita DESC
```

O `GROUP BY` é automático: o TinoDB agrupa pelas colunas que não são totais. `REFRESH` publica na hora, sem esperar o lote de 20 s.

## 7. A regra funciona sozinha

```sql
INSERT INTO ingestao.api.pedidos VALUE {
  "pedido_id": "PC-1003", "data": "2026-10-03", "status": "faturado",
  "cliente": {"id": "C05", "nome": "Laticínio Novo", "cidade": "Uberlândia"},
  "itens": [{"produto_id": "P33", "descricao": "Fermento Lácteo A", "qtd": 4, "valor": 90.00}]
}
```

A resposta mostra o que foi gerado: `→ dimensão vendas.cadastro.clientes: 1 nova(s)` e `→ fato vendas.fatos.itens: 1 linha(s) nova(s)`. Um item com quantidade inválida (por exemplo `"qtd": "três"`) é **recusado só na fato**, com o motivo, sem derrubar o resto do pedido.

## Próximos passos

- Ligar o Power BI: [Power BI](doc:analista-power-bi).
- Criar medidas como `receita` e `ticket`: [Medidas e calendário](doc:analista-medidas-calendario).
- Gravar pela API HTTP: [API HTTP](doc:dev-api-http).
- Regras de qualidade (`CHECK`, `REF`…): [Tabelas, tipos e regras](doc:eng-tabelas).
