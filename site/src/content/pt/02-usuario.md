@@@ usuario-primeiros-passos | Primeiros passos (para quem nunca usou um banco) | usuario
:resumo: Explicado do zero, sem termos técnicos: o que é o TinoDB, como instalar no Windows e como entrar pela primeira vez. Siga na ordem, um passo de cada vez.

## Antes de tudo: o que é isso?

Pense no TinoDB como um **armário muito organizado para informações**. Você guarda dados lá dentro (por exemplo, a lista de vendas da empresa) e depois pede respostas: "quanto vendemos por cliente?", "qual produto vende mais?".

Algumas palavras que você vai ver:

| Palavra | O que significa, em português simples |
|---|---|
| **Banco de dados** | O armário onde as informações ficam guardadas |
| **Tabela** | Uma "planilha" dentro do armário, com linhas e colunas |
| **Catálogo** | Uma gaveta do armário, com várias tabelas do mesmo assunto (ex.: `vendas`) |
| **Consulta** | Uma pergunta que você faz aos dados |
| **SQL** | O idioma usado para escrever perguntas. Você **não precisa** saber SQL para começar |
| **Interface** | A tela do TinoDB, que abre no seu navegador (Chrome, Edge…) |

## Passo 1: baixar

1. Abra a página de [download da beta](release:).
2. Clique no arquivo que termina em **`-windows-x64-instalador.exe`**.
3. Espere o download terminar (são cerca de 32 MB).

## Passo 2: instalar

1. Dê dois cliques no arquivo baixado.
2. Vai aparecer uma janela azul dizendo **"O Windows protegeu o computador"**. Isso acontece porque o programa ainda é novo e não tem "assinatura digital". Clique em **Mais informações** e depois em **Executar assim mesmo**.
3. O Windows pergunta se você permite que o programa faça alterações. Clique em **Sim**.
4. Na tela de opções, deixe marcado **Instalar como serviço**. Isso faz o TinoDB ligar sozinho quando o computador liga.
5. Clique em **Avançar** até **Concluir**.

> [!NOTE]
> Não sabe se pode instalar programas no computador da empresa? Pergunte ao time de TI antes. O TinoDB precisa de permissão de administrador para instalar.

## Passo 3: abrir a tela do TinoDB

1. Abra o navegador (Chrome, Edge ou Firefox).
2. Na barra de endereço, digite **`localhost:8467`** e aperte **Enter**.

"localhost" quer dizer "este computador": a tela do TinoDB está rodando na sua própria máquina.

![Tela de entrada do TinoDB](img:pt/login.jpg)

## Passo 4: entrar

- **Se aparecer a tela de login** (como acima): digite o usuário e a senha que o responsável pelo TinoDB na sua empresa passou para você, e clique em **Entrar**.
- **Se abrir direto a tela principal**: o banco ainda não tem usuários (está em modo de teste). Tudo bem para experimentar.

> [!TIP]
> Se a sua conta tiver verificação em duas etapas (MFA), depois da senha o TinoDB pede o **código de 6 números** do aplicativo autenticador do seu celular (Google ou Microsoft Authenticator).

## Passo 5: dar uma olhada

Pronto, você está dentro. Agora:

1. Conheça cada parte da tela em [Conhecendo a interface](doc:usuario-interface).
2. Traga os seus dados em [Importar uma planilha](doc:usuario-importar).
3. Faça perguntas sem escrever SQL em [Consultar sem escrever SQL](doc:usuario-consultar-sem-sql).

## Se algo der errado

| O que aconteceu | O que fazer |
|---|---|
| O navegador diz "não foi possível acessar o site" | O TinoDB não está ligado. Reinicie o computador ou peça ao responsável para verificar o serviço |
| Esqueci a senha | Peça ao administrador (DBA) para criar uma nova |
| "Usuário bloqueado" | Depois de 5 senhas erradas, a conta fica bloqueada por 15 minutos. Espere ou peça ao DBA para desbloquear |
| Qualquer outro problema | Veja [Minha conta, idioma e ajuda](doc:usuario-conta-ajuda) |

@@@ usuario-interface | Conhecendo a interface | usuario
:resumo: Um tour pela tela do TinoDB: o menu do topo, a barra de ferramentas, o catálogo à esquerda, o editor, o resultado e o rodapé.

## A tela principal

![A tela de Consultas: catálogo à esquerda, editor no centro e resultado embaixo](img:pt/editor.jpg)

### O menu do topo

| Aba | Para que serve |
|---|---|
| **Dashboards** | Montar painéis com vários gráficos e indicadores, com páginas |
| **Consultas** | Fazer perguntas aos dados (a tela que você mais vai usar) |
| **Painel** | Os gráficos que você "fixou" para ver sempre atualizados |
| **Importar** | Trazer uma planilha ou arquivo para dentro do TinoDB |
| **Monitoramento** | Saúde do banco (só para o administrador) |
| **Administração** | Usuários, backups e manutenção (só para o administrador) |

No canto direito ficam o **?** (guia de ajuda dentro da própria tela) e o seu **perfil** (conta, tema claro/escuro, idioma e sair).

### A barra de ferramentas

| Item | O que faz |
|---|---|
| 🔌 **Conectado** | Mostra se a tela está ligada ao banco. Clique para conectar em outro servidor ou desconectar |
| **Catálogo** | Escolhe qual "gaveta" você está usando. *Todos permitidos* mostra tudo que você pode ver |
| **+** | Cria um catálogo ou uma seção novos (se você tiver permissão) |
| 🔍 **Ctrl+K** | Procura qualquer coisa: tabelas, consultas salvas e ações |
| **Arquivo / Editar / Exibir** | Menus do editor: abrir, salvar, desfazer, formatar, mostrar painéis |
| **Ver como fluxo** | Mostra a sua consulta como um desenho de etapas |
| **Construir** | Abre o construtor visual (montar a pergunta clicando) |
| **Salvar** | Guarda a consulta para usar depois (**Ctrl+S**) |
| **Executar** | Roda a consulta (**Ctrl+Enter** ou **F5**) |

### O catálogo (à esquerda)

É a lista de tudo o que existe no banco, em árvore: catálogo → seção → tabela. As etiquetas dizem o tipo de cada tabela:

| Etiqueta | Quer dizer |
|---|---|
| **FACT** | Tabela de movimento (vendas, pedidos, leituras) |
| **DIM** | Tabela de cadastro (clientes, produtos) |
| **MVW** | Resultado pronto de uma consulta, atualizado sozinho |

- Clique na seta para ver as colunas de uma tabela.
- **Dê dois cliques** numa tabela para ver os dados dela.
- As abas **Histórico** e **Salvas** mostram as consultas que você já rodou e as que salvou.

### O editor (no centro)

É onde a pergunta é escrita. Você pode ter várias **abas** (como no navegador), cada uma com o seu texto e o seu resultado. As abas ficam guardadas: fechar e voltar não perde nada. Dois cliques no nome renomeiam a aba; o botão do meio do mouse fecha.

### O resultado (embaixo)

- **Tabela** mostra as linhas; **Gráfico** transforma em barras, linhas ou pizza.
- Clique no **cabeçalho** de uma coluna para ordenar. Arraste a borda para alargar.
- Clique numa **célula**: as setas andam, **Ctrl+C** copia, **Enter** mostra o valor inteiro.
- O rodapé do resultado resume a coluna escolhida (soma, média, mínimo, máximo).
- **Copiar**, **CSV** e **Excel** levam o resultado para fora (até 5.000 linhas).
- O resultado mostra até 5.000 linhas e avisa quando corta.

### O rodapé da tela

Mostra se está conectado, o endereço, a versão do TinoDB e **de quando são os dados** ("dados do último lote, há 14 s · lote a cada 20 s"). Os dados novos aparecem nas consultas em até 20 segundos.

## A busca rápida (Ctrl+K)

Aperte **Ctrl+K** em qualquer lugar e digite. Ela acha tabelas, consultas salvas, abas abertas e ações (executar, nova aba, construtor, importar, tema…), mesmo sem acento e com as palavras em qualquer ordem: `itens vend` acha `vendas.fatos.itens`.

![A busca rápida encontrando uma tabela](img:pt/busca.jpg)

## Atalhos de teclado

| Atalho | Faz |
|---|---|
| **Ctrl+Enter** ou **F5** | Executa a consulta (ou só o trecho selecionado) |
| **Ctrl+K** | Busca rápida |
| **Ctrl+S** | Salva a consulta |
| **Ctrl+Z** | Desfaz no editor |
| Setas + **Ctrl+C** | Andar e copiar no resultado |

@@@ usuario-importar | Importar uma planilha ou arquivo | usuario
:resumo: Como trazer uma planilha do Excel, um CSV, um JSON ou um Parquet para o TinoDB pela tela, sem comandos, e como desfazer se importar errado.

## O que dá para importar

| Tipo | Extensões |
|---|---|
| Excel e LibreOffice | `.xlsx`, `.xlsm`, `.xls`, `.xlsb`, `.ods` |
| Texto separado | `.csv`, `.txt`, `.tsv` |
| JSON | `.json` (uma lista) ou `.ndjson` / `.jsonl` (um por linha) |
| Parquet | `.parquet` |

Não há limite de tamanho: o arquivo vai ao servidor aos poucos, com barra de progresso.

## Passo a passo

1. **Arraste o arquivo** para qualquer lugar da janela do TinoDB (ou abra a aba **Importar** e clique na área tracejada).

![A aba Importar: arraste o arquivo para a área tracejada](img:pt/importar.jpg)

2. **Confira a leitura.** O TinoDB descobre sozinho:
   - o **encoding** (os acentos). Se aparecer `Ã§` no lugar de `ç`, troque o encoding e a prévia muda na hora;
   - o **separador** (vírgula, ponto e vírgula, tabulação);
   - se a **primeira linha é cabeçalho** (os nomes das colunas);
   - no **Excel**: as abas da planilha e onde começa a tabela (ele pula títulos e linhas em branco).
3. **Números e datas no formato brasileiro.** Se a planilha tem `1.234,56` e `31/12/2026`, ajuste *Números* e *Datas* se a prévia não acertou.
4. **Escolha o destino:**
   - uma **tabela que já existe** (ele sugere a de mesmo nome do arquivo); ou
   - **criar uma tabela nova** a partir do arquivo. Escolha **dimensão** para cadastros (clientes, produtos) e informe a coluna que identifica cada linha (a chave), ou **fato** para movimento (vendas, pedidos).
5. **Confira as colunas.** Cada coluna do arquivo já vem ligada à coluna da tabela pelo nome (sem diferenciar maiúsculas e acentos: `Código` → `cod`). Dá para ignorar colunas.
6. Clique em **Importar**.

### Opções na hora de importar

| Opção | Para que serve |
|---|---|
| **Pular o que já existe** | Importou o mesmo arquivo de novo? Só as linhas novas entram (não duplica) |
| **Tudo ou nada** | Se uma linha tiver problema, nada é gravado (bom para cargas que precisam estar completas) |

Sem *tudo ou nada*, o que estiver certo entra e as linhas com problema vão para a **quarentena** com o motivo.

## Depois de importar

- **Ver os recusados** abre a quarentena: as linhas que não entraram e o porquê.
- **Abrir a tabela** mostra os dados importados.
- Se você importar de novo o **mesmo arquivo** para a mesma tabela, a tela avisa e pergunta o que fazer.

## Importei errado. E agora?

Em **Importações recentes**, clique em **Desfazer**. Tudo o que aquela importação gravou sai, e o que ela alterou volta a ser como era. Dá para desfazer por até 7 dias, desde que ninguém tenha mexido depois nos mesmos registros.

> [!NOTE]
> Para importar, você precisa ter permissão de modelar o catálogo (papel **ENGENHEIRO** ou **DBA**). Se o botão não funcionar, peça ao administrador.

> [!TIP]
> Quem prefere comandos faz o mesmo com o `COPY`. Veja [Importar e exportar arquivos](doc:eng-copy).

@@@ usuario-consultar-sem-sql | Consultar sem escrever SQL | usuario
:resumo: Como abrir os dados de uma tabela, filtrar o resultado e montar perguntas clicando, com o construtor visual, sem saber SQL.

## Ver os dados de uma tabela

1. No catálogo à esquerda, abra a gaveta (por exemplo `vendas` → `fatos`).
2. **Dê dois cliques** na tabela (por exemplo `itens`).
3. O TinoDB escreve a consulta por você e mostra o resultado.
4. Use a caixa **Filtrar linhas** do resultado para achar algo rápido.

## Montar uma pergunta clicando: o construtor

O botão **Construir** abre o construtor visual. Ele tem dois modos: **Simples** (escolher campos e totais) e **Fluxo** (desenhar etapas).

### Modo Simples

1. Clique em **Construir**.
2. Escolha a tabela de movimento (por exemplo `vendas.fatos.itens`).
3. Clique nos campos que quer ver. Aparecem também os campos dos **cadastros ligados** (a cidade do cliente, a descrição do produto…), porque o TinoDB conhece as ligações.
4. Clique em **Σ** num campo de valor para virar um total: soma, média, contagem, distintos, mínimo ou máximo.
5. Se quiser, adicione **filtros** (igual, contém, começa com, um destes, vazio…), a **ordem** e o **limite** de linhas.
6. Clique em **Executar**. O SQL montado aparece numa aba nova, para rodar de novo ou aprender.

### Modo Fluxo

No modo **Fluxo** você desenha a pergunta como uma sequência de etapas, de cima para baixo: comece por uma tabela, clique no **+** entre as caixas e escolha o que fazer.

![O construtor em modo de fluxo, com as etapas disponíveis](img:pt/fluxo-menu.jpg)

| Etapa | O que faz, em português simples |
|---|---|
| Selecionar colunas | Escolhe quais colunas aparecem |
| Filtrar registros | Mantém só as linhas que atendem a uma condição |
| Calcular coluna | Cria uma coluna nova com uma conta (ex.: qtd × valor) |
| Junção | Junta com outra tabela (ex.: itens + clientes) |
| Agrupar e calcular | Totais por grupo (ex.: soma da quantidade por cliente) |
| Ordenar e limitar | Ordena e fica só com as primeiras linhas |
| Ranking | Numera as linhas (1º, 2º, 3º…) |
| Acumular e comparar | Totais acumulados e comparação com a linha anterior |
| Coluna condicional | "Se isso, então aquilo" (ex.: faixa de valor) |
| Deduplicar | Tira linhas repetidas |
| Combinar origens | Junta resultados de duas etapas, um embaixo do outro |
| Linhas em colunas (pivô) | Transforma valores de uma coluna em colunas |
| Etapa reutilizável (CTE) | Uma etapa que pode ser usada por outras |
| Consulta SQL avançada | Um trecho escrito em SQL |
| View materializada | Guarda o resultado no banco, atualizado sozinho |

Configure cada etapa no painel à direita, clique em **Aplicar** e depois em **Testar fluxo**. As etapas que funcionaram ganham um ✓ verde e a **Prévia do resultado** mostra as linhas.

![Um fluxo testado: tabela, agrupamento e resultado](img:pt/fluxo.jpg)

> [!TIP]
> Já tem uma consulta escrita? O botão **Ver como fluxo** transforma o SQL em etapas para você entender o que ele faz. Detalhes de cada etapa estão em [Construtor visual em fluxo](doc:analista-construtor-fluxo).

## Salvar a pergunta

Clique em **Salvar** (ou **Ctrl+S**), dê um nome e ela aparece na aba **Salvas** do catálogo. Consultas salvas e o histórico são **seus**: cada usuário vê os próprios.

@@@ usuario-graficos-dashboards | Gráficos, painel e dashboards | usuario
:resumo: Como transformar um resultado em gráfico, fixá-lo no Painel e montar dashboards com várias páginas, cartões, indicadores e atualização automática.

## Gráfico rápido

1. Rode uma consulta.
2. No resultado, troque de **Tabela** para **Gráfico**.
3. Escolha **Barras**, **Linhas** ou **Pizza**. O TinoDB sugere o eixo (data → linhas; texto → barras) e os valores; dá para trocar.

![O mesmo resultado como gráfico de barras](img:pt/grafico.jpg)

Valores repetidos no eixo são somados. Passe o mouse para ver os números.

## Painel rápido

No gráfico, clique em **Fixar no painel**. A aba **Painel** mostra todos os gráficos fixados e roda as consultas de novo ao abrir. Em **Atualização**, escolha *Manual*, *30 minutos*, *1 hora* ou *2 horas*. Guia completo: [Gráficos e dashboards](doc:graficos-visao-geral). Cada gráfico respeita as permissões de quem está vendo.

## Dashboards

Para algo mais completo, use a aba **Dashboards**. Cada dashboard é **privado da sua conta**.

![Criando um dashboard](img:pt/dashboard.jpg)

### Criar

1. **Dashboards → Novo dashboard**.
2. Informe *catálogo de painéis*, *seção / setor* e *nome* (só organizam; não dão acesso a dados).
3. **Adicione um cartão**: escolha uma consulta salva ou escreva um `SELECT`.
4. **Testar e configurar**: escolha **tabela**, **gráfico** (barras, linhas ou pizza) ou **indicador** (um número grande; a consulta deve devolver 1 linha e 1 coluna).
5. **Salvar dashboard**. Ele abre em modo de exibição; **Editar** volta à edição.

### O que dá para personalizar

| Recurso | Detalhe |
|---|---|
| Páginas | Até 12 por dashboard; só a página aberta roda as consultas |
| Cartões | Subtítulo, destaque, meia página ou página inteira, quatro paletas, rótulos, legenda, formato número/moeda/percentual com 0 a 6 casas |
| Layout | Mover e redimensionar os visuais, alinhar em grade, desfazer até 20 mudanças; setas do teclado movem |
| Fundo | Imagem PNG, JPEG ou WebP (por exemplo exportada do Figma), até 8 MB por página |
| Tema | Cores de fundo, cartões, texto e destaque, quatro fontes, cantos, sombra, transparência e logo da empresa |
| Navegação | Áreas transparentes clicáveis que levam a outra página |
| Medidas reutilizáveis | Soma, média, mínimo, máximo, contagem, distintos e razão de somas, calculadas por contexto |
| Filtros | Filtro de visual e de página (igualdade) |
| Apresentação | Modo TV (16:9), sai com o botão ou **Esc** |
| Atualização | Manual ou agenda (a cada 30 min ou mais, diária, semanal, mensal) enquanto a tela estiver aberta |
| Exportar / Importar | Guarda a definição em JSON; *Salvar como* cria uma cópia |

> [!IMPORTANT]
> Nesta beta, a agenda só roda com a página aberta no navegador, e os dashboards ficam guardados no console (não entram no `BACKUP` do banco). Use **Exportar** para guardar uma cópia.

@@@ usuario-conta-ajuda | Minha conta, idioma e ajuda | usuario
:resumo: Trocar a senha, ligar a verificação em duas etapas, mudar o idioma e o tema, sair, e o que fazer quando algo não funciona.

## O menu do seu perfil

Clique no ícone de pessoa no canto superior direito.

![O menu do perfil: conta, tema, idioma e sair](img:pt/menu.jpg)

| Opção | O que faz |
|---|---|
| **Minha conta** | Trocar a sua senha e ligar a verificação em duas etapas (MFA) com QR code |
| **Tema escuro / claro** | Muda as cores da tela; a escolha é lembrada |
| **Idioma** | **Português** ou **English**; a tela inteira muda na hora |
| **Sair** | Encerra a sessão |

## Trocar a senha

1. **Minha conta**.
2. Digite a senha nova: pelo menos **8 caracteres**, misturando letras com números ou símbolos.
3. Confirme.

## Verificação em duas etapas (MFA)

É uma proteção extra: além da senha, o TinoDB pede um código de 6 números que muda a cada 30 segundos.

1. Instale no celular o **Google Authenticator** ou o **Microsoft Authenticator**.
2. Em **Minha conta**, clique em ligar o MFA. Aparece um **QR code**.
3. No aplicativo, toque em **+** e aponte a câmera para o QR code.
4. Digite o código de 6 números que aparece no aplicativo para confirmar.

Daí em diante, o login pede o código depois da senha. No Power BI e em outras ferramentas, a senha vai com o código no fim: `minhasenha:123456`.

## Ajuda dentro da tela

O botão **?** no topo abre o **guia** da própria interface, com explicações de cada parte e um modelo para relatar problemas (sem dados nem senhas).

## Quando algo não funciona

1. Anote o que você fez, o que esperava e o que apareceu (um print ajuda).
2. Peça ao responsável pelo TinoDB para rodar `tino diagnostico` (gera um relatório **sem** senhas nem dados).
3. Abra uma [issue](issues:) com essas informações.

> [!WARNING]
> O repositório de issues é público. Nunca cole senhas, dados de clientes ou informações confidenciais.

## Perguntas frequentes

| Pergunta | Resposta |
|---|---|
| Os dados que gravei não aparecem | As consultas mostram o último lote (a cada 20 s). Espere alguns segundos ou rode `REFRESH` |
| Não vejo um catálogo | Você só vê o que tem permissão. Peça acesso ao DBA |
| O botão Importar não funciona | Importar exige permissão de modelar o catálogo |
| O resultado parou em 5.000 linhas | A tela mostra até 5.000. Para mais, use o Power BI, o Excel ligado ao banco ou peça um `COPY` ao DBA |
| Apaguei uma tabela sem querer | O DBA pode trazer de volta por 7 dias com `UNDROP` |
