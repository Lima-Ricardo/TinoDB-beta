@@@ graficos-visao-geral | Visualização nativa: visão geral | graficos
:resumo: O TinoDB tem gráficos e dashboards dentro do próprio banco, sem instalar nada. São opcionais: você decide se usa a visualização nativa, a sua ferramenta de BI ou as duas.

![Dashboard nativo de um laboratório fictício, montado só com o TinoDB](img:pt/lab-visao-geral.jpg)

## O que é

A interface do TinoDB (o endereço `http://localhost:8467`) já vem com um **motor de visualização**. Os gráficos são desenhados direto do resultado do SQL, no navegador, sem plugin, sem licença e sem copiar os dados para outro lugar.

São três níveis, do mais rápido ao mais completo:

| Nível | Onde fica | Para quê | Guia |
|---|---|---|---|
| **Gráfico rápido** | Botão **Gráfico** no resultado de qualquer consulta (aba **Consultas**) | Olhar um número na hora | [Gráfico rápido e Painel](doc:graficos-rapido-painel) |
| **Painel** | Aba **Painel**: os gráficos que você fixou | Acompanhar poucos indicadores no dia a dia | [Gráfico rápido e Painel](doc:graficos-rapido-painel) |
| **Dashboards** | Aba **Dashboards** | Relatórios completos: páginas, indicadores, tabelas, tema, modo TV e agenda | [Dashboards passo a passo](doc:graficos-dashboards) |

## Você escolhe

A visualização nativa **não é obrigatória**. O TinoDB segue o princípio "o banco fornece as ferramentas; o negócio decide":

- Quer tudo num lugar só, sem outra ferramenta? Use os **dashboards nativos**.
- A empresa já tem Power BI, Excel ou outra ferramenta de dataviz? Conecte pelo **conector PostgreSQL** (porta 8466) e continue nela.
- Quer os dois? Também pode: os dois caminhos leem **os mesmos dados**, com **as mesmas permissões** e **as mesmas medidas**.

A comparação completa está em [Você escolhe: um banco que não impõe](doc:voce-escolhe) e em [Nativo ou ferramenta externa?](doc:graficos-ferramentas-externas).

## O que os gráficos nativos fazem

| Recurso | Detalhe |
|---|---|
| Tipos | **Barras**, **linhas** e **pizza**; **indicador** (um número grande) e **tabela** nos dashboards |
| Várias séries | Barras e linhas aceitam várias colunas de valores (ex.: Campinas × demais unidades) |
| Sugestão automática | Coluna de data no eixo → linhas; texto → barras; os números viram valores |
| Formatos | Número, moeda (R$) ou percentual, com 0 a 6 casas decimais |
| Paletas | Oceano, Floresta, Pôr do sol e Executivo, mais uma cor de destaque por cartão |
| Rótulos e legenda | Rótulos de dados nas barras/linhas e legenda liga/desliga |
| Dica ao passar o mouse | Mostra o valor exato de cada ponto, barra ou fatia |
| Medidas do banco | Use as medidas criadas com `CREATE MEASURE` como se fossem colunas |
| Permissões | Cada cartão roda com as permissões de quem está vendo (inclusive segurança por linha) |

## Limites desta beta

| Limite | Valor | O que acontece |
|---|---|---|
| Barras por gráfico | 50 | As primeiras 50 categorias aparecem, com aviso |
| Pontos por linha | 1.000 | Os primeiros 1.000 pontos aparecem, com aviso |
| Fatias da pizza | 7 | As 7 maiores aparecem; o resto vira **Outros** |
| Linhas numa tabela | 50 visíveis | O total aparece no rodapé do cartão |
| Páginas por dashboard | 12 | |
| Cartões por arquivo importado | 30 | |
| Atualização automática | mínimo 30 min | Funciona com a tela aberta |

> [!IMPORTANT]
> Nesta beta, os dashboards são **privados da conta** que os criou e a agenda roda **enquanto a página estiver aberta** no navegador. Compartilhar por link, papel de visualizador e agenda no servidor estão planejados (motor **TinoViz**). Use **Exportar** para guardar ou enviar a definição de um dashboard. Veja [Limitações da beta](doc:limitacoes).

@@@ graficos-rapido-painel | Gráfico rápido e Painel | graficos
:resumo: Transforme qualquer resultado em gráfico com um clique e fixe os que importam na aba Painel, que roda as consultas de novo sozinha.

## Gráfico rápido

1. Na aba **Consultas**, escreva um `SELECT` e aperte **Ctrl+Enter**.
2. No resultado, clique em **Gráfico** (ao lado de **Tabela**).
3. Escolha **Barras**, **Linhas** ou **Pizza**, a coluna do **Eixo** e os **Valores** (clique para ligar ou desligar cada série).

```sql
-- Atendimentos por mês, usando o calendário automático e uma medida
SELECT c.mes_ano AS mes, atendimentos
FROM lab.fatos.exames f
JOIN lab.calendario.datas c ON f.data = c.data
ORDER BY c.mes_ano
```

![Resultado da consulta como gráfico de barras](img:pt/lab-grafico-rapido.jpg)

> [!TIP]
> O TinoDB sugere o gráfico sozinho: se houver uma coluna de **data**, ele propõe **linhas**; se o eixo for texto, **barras**. Você pode trocar a qualquer momento.

### Como os dados viram gráfico

| Regra | Exemplo |
|---|---|
| A primeira coluna de texto ou data costuma ser o **eixo** | `mes`, `unidade`, `setor` |
| Colunas numéricas viram **valores** (até 3 sugeridos) | `faturamento`, `atendimentos` |
| Valores repetidos no eixo são **somados** | Duas linhas `2026-03` viram uma barra só |
| Em linhas com eixo de data, os pontos ficam em **ordem de data** | |
| Na pizza, só a **primeira** série é usada | |

Para controlar a ordem das barras, use `ORDER BY` no SQL: o gráfico respeita a ordem do resultado.

## Painel

O **Painel** é um mural com os gráficos que você fixou. É o jeito mais rápido de acompanhar poucos números.

1. Com o gráfico na tela, clique em **Fixar no painel**.
2. Dê um nome (ex.: *Atendimentos por mês*) e clique em **Salvar**.
3. Abra a aba **Painel**.

![Painel com quatro gráficos fixados](img:pt/lab-painel.jpg)

| No Painel | Como |
|---|---|
| Atualizar | Ao abrir a aba, ou em **Atualização**: *Manual*, *30 minutos*, *1 hora* ou *2 horas* |
| Abrir a consulta de um gráfico | Botão **Abrir …** com o nome dele |
| Tirar do painel | Botão **×** ao lado; a consulta continua em **Salvas** |
| Tela cheia | **Modo apresentação / TV** |

O gráfico fixado é uma **consulta salva** com o gráfico junto. Por isso ele aparece também em **Consultas → Salvas** e pode virar cartão de um dashboard (opção **Usar consulta salva**).

@@@ graficos-dashboards | Dashboards passo a passo | graficos
:resumo: Monte um dashboard com páginas, indicadores, gráficos e tabelas: criar, testar cada cartão, salvar, editar, copiar, exportar e importar.

## Criar um dashboard

1. Abra **Dashboards → Novo dashboard**.
2. Preencha:

| Campo | Para quê |
|---|---|
| **Catálogo de painéis** e **Seção / setor** | Só organizam a lista (ex.: `lab` / `gold`). Não dão acesso a dados |
| **Nome do dashboard** | Aparece no topo e na lista |
| **Atualização** | *Manual*, *a cada 30 minutos*, *a cada hora*, *a cada 2 horas* ou *diariamente por intervalo* |

3. Clique em **+ Adicionar cartão** para cada visual.
4. Em cada cartão, preencha o **Título**, escolha a **Visualização** e escreva o SQL (ou **Usar consulta salva**).
5. Clique em **Testar e configurar**: a consulta roda e aparecem as opções do gráfico (tipo, eixo, valores).
6. Clique em **Salvar dashboard**.

![Edição do dashboard: dados gerais, páginas, tema e o primeiro cartão](img:pt/lab-editar.jpg)

## Tipos de cartão

| Visualização | A consulta deve devolver | Exemplo |
|---|---|---|
| **Indicador (uma linha, uma coluna)** | Exatamente 1 linha e 1 coluna | `SELECT faturamento FROM lab.fatos.exames f` |
| **Gráfico** | Uma coluna para o eixo e uma ou mais de valores | `SELECT e.setor, qtd_exames FROM … ORDER BY qtd_exames DESC` |
| **Tabela** | Qualquer resultado (50 linhas visíveis) | `SELECT e.exame, qtd_exames, faturamento FROM … LIMIT 10` |

![Cartão de gráfico testado: tipo, eixo e valores, com a aparência aberta](img:pt/lab-cartao.jpg)

> [!NOTE]
> Se o indicador mostrar "O indicador exige uma linha e uma coluna", a consulta devolveu mais de uma linha ou coluna. Use uma agregação (`SUM`, `COUNT`, uma medida) sem colunas de agrupamento.

## Ver, editar e reorganizar

| Ação | Onde |
|---|---|
| Abrir | Lista **Dashboards** no topo (mostra `catálogo / seção / nome`) |
| Trocar de página | Botões das páginas, acima do dashboard |
| Atualizar agora | **Atualizar dashboard** |
| Editar | **Editar**; **Cancelar edição** descarta o que não foi salvo |
| Mudar a ordem dos cartões | **Mover para cima** no cartão, ou arraste no editor de layout |
| Copiar | **Salvar como** cria uma cópia com "(cópia)" no nome |
| Apagar | **Excluir** (as consultas e tabelas de origem continuam) |

## Exportar e importar

- **Exportar** baixa `tinodb-dashboard.json` com a definição inteira (páginas, cartões, SQL, tema, layout e agenda). Não leva dados.
- **Importar** abre esse arquivo como **rascunho**: nada é executado até você revisar e clicar em **Salvar dashboard**.
- O arquivo aceita até 24 MB, 12 páginas e 30 cartões.

> [!TIP]
> O exemplo do laboratório tem um arquivo pronto para importar: veja [Exemplo completo: laboratório](doc:graficos-exemplo-laboratorio).

## Segurança

- Cada dashboard é **privado** da conta que o criou.
- Ao salvar, o TinoDB confere se você pode ler tudo o que os cartões consultam.
- Ao exibir, cada consulta roda com **as suas** permissões: papéis, `RLS BY` (segurança por linha) e colunas `SENSITIVE` mascaradas valem também nos gráficos. Veja [Usuários, papéis e segurança](doc:dba-usuarios-seguranca).
- Só `SELECT` é aceito nos cartões.

@@@ graficos-cartoes | Cartões, medidas e filtros | graficos
:resumo: Dois modos de calcular um cartão: SQL pronto (com as medidas do banco) ou medidas por contexto, montadas no próprio dashboard; mais filtros de visual e de página.

## Modo 1: consulta SQL pronta

É o modo padrão: o cartão mostra o resultado do `SELECT` que você escreveu. A melhor dupla é **SQL + medidas do banco** (`CREATE MEASURE`): a conta fica guardada uma vez só, e cada cartão só escolhe por onde agrupar.

```sql
-- As medidas são criadas uma vez (veja "Medidas e calendário automático")
CREATE MEASURE lab.fatos.faturamento  = SUM(valor)
CREATE MEASURE lab.fatos.atendimentos = COUNT(DISTINCT atendimento_id)
CREATE MEASURE lab.fatos.ticket_medio = faturamento / atendimentos
CREATE MEASURE lab.fatos.pct_no_prazo = PERCENT(SUM(no_prazo), COUNT(*))

-- Indicador
SELECT ticket_medio FROM lab.fatos.exames f

-- Gráfico (o GROUP BY é automático)
SELECT u.unidade, faturamento
FROM lab.fatos.exames f JOIN lab.cadastro.unidades u ON f.unidade_id = u.unidade_id
ORDER BY faturamento DESC
```

Mais sobre medidas: [Medidas e calendário automático](doc:analista-medidas-calendario).

> [!IMPORTANT]
> O formato **Percentual** espera frações: `0,25` aparece como `25%`. Se a sua medida já devolve de 0 a 100 (como `PERCENT(...)`), divida por 100 no SQL: `SELECT pct_no_prazo / 100 AS valor FROM …`. Ou use o formato **Número** com 1 casa.

### Várias séries no mesmo gráfico

Cada coluna numérica do resultado pode ser uma série. Para comparar grupos, transforme-os em colunas:

```sql
SELECT c.mes_ano AS mes,
       100.0 * SUM(CASE WHEN f.unidade_id = 'U04' THEN f.no_prazo END)
             / SUM(CASE WHEN f.unidade_id = 'U04' THEN 1 END) AS campinas,
       100.0 * SUM(CASE WHEN f.unidade_id <> 'U04' THEN f.no_prazo END)
             / SUM(CASE WHEN f.unidade_id <> 'U04' THEN 1 END) AS demais_unidades
FROM lab.fatos.exames f JOIN lab.calendario.datas c ON f.data = c.data
GROUP BY c.mes_ano ORDER BY c.mes_ano
```

## Modo 2: medidas por contexto

Para quem prefere montar sem escrever o `GROUP BY`: o dashboard guarda **medidas reutilizáveis** e cada cartão escolhe os campos.

1. Em **Medidas reutilizáveis**, clique em **+ Medida** e defina nome, **cálculo** e coluna.
2. No cartão, troque **Modo de cálculo** para **Medidas por contexto**.
3. Em **SELECT de origem**, escreva as linhas *antes* da agregação (ex.: `SELECT u.regiao, f.valor, f.atendimento_id FROM …`).
4. Em **Campos do contexto**, informe o eixo (ex.: `regiao`) e marque as medidas.
5. **Ver SQL gerado** mostra a consulta que o TinoDB vai rodar.

| Cálculo | SQL gerado |
|---|---|
| Soma, Média, Mínimo, Máximo | `SUM`, `AVG`, `MIN`, `MAX` da coluna |
| Contagem de registros | `COUNT(*)` |
| Contagem distinta | `COUNT(DISTINCT coluna)` |
| Razão | Soma de uma coluna ÷ soma do denominador (zero no denominador devolve vazio) |

Regras do modo contexto:

- **Indicador**: deixe os campos vazios e escolha uma medida.
- **Gráfico**: exatamente um campo no eixo. Tipos: *Barras comparativas*, *Linhas* ou *Pizza (primeira medida)*.
- **Tabela**: vários campos; cada combinação vira uma linha, com **total** recalculado (inclusive médias e razões).
- Até 40 medidas por dashboard.

> [!NOTE] SQL pronto ou contexto?
> Medidas criadas no banco (`CREATE MEASURE`) valem em todo lugar: SQL, dashboards, Power BI (viram DAX). As medidas por contexto vivem só naquele dashboard. Para regras de negócio oficiais, prefira as do banco.

## Filtros

| Filtro | Onde | Como funciona |
|---|---|---|
| **Do visual** | No cartão em modo contexto: *Filtro do visual: coluna* e *valor* | Igualdade fixa (ex.: `regiao` = `Capital`) |
| **Da página** | No topo da página, ao ver o dashboard: **Filtro desta página**, **Igual a**, **Aplicar filtro** | Vale para todos os cartões em modo contexto da página; **Limpar** remove |
| **No SQL** | `WHERE` na consulta do cartão | O jeito mais flexível (faixas, `IN`, datas) |

@@@ graficos-aparencia | Aparência, páginas, layout e modo TV | graficos
:resumo: Personalize cada cartão e o dashboard inteiro: formato, paleta, páginas, layout livre, tema, logo, fundo do Figma, navegação, agenda e modo apresentação.

## Aparência de cada cartão

Abra **Aparência e formato** no cartão:

| Opção | O que faz |
|---|---|
| Página do cartão | Em qual página ele aparece |
| Subtítulo | Linha pequena abaixo do título (ex.: "julho: analisador parado") |
| Paleta | Oceano, Floresta, Pôr do sol ou Executivo |
| Cor de destaque | Cor da borda superior do cartão |
| Formato | Número, Moeda (R$) ou Percentual |
| Casas decimais | 0 a 6 |
| Sem fundo / Opacidade | Deixa o cartão transparente (útil com imagem de fundo) |
| Largura | Meia página ou página inteira (no layout em grade) |
| Rótulos de dados | Escreve o valor em cada barra ou ponto |
| Mostrar legenda | Liga ou desliga a legenda |

## Páginas

Em **Páginas e capa**: **+ Página** (até 12), renomear e **Remover página** (os cartões vão para a primeira página restante). Só a página aberta roda as consultas, o que deixa dashboards grandes leves.

## Layout livre

Em **Identidade, layout, fuso e agenda**:

- **Organizar layout livre** troca a grade por um quadro 16:9 em que você **arrasta** e **redimensiona** cada cartão (o canto inferior direito redimensiona).
- **Desfazer layout** volta a mudança anterior; **Usar grade responsiva** volta para a grade automática.
- No celular, o layout livre vira uma coluna, para continuar legível.

![Editor de layout livre com os cartões da primeira página](img:pt/lab-layout.jpg)

## Tema e identidade

| Opção | Detalhe |
|---|---|
| Cores | Fundo, painel (cartões), texto e cor principal |
| Fonte | Arial, Segoe UI, Georgia ou Verdana |
| Cantos e sombra | Raio de 0 a 40 px; sombra liga/desliga |
| Logo da empresa | PNG, JPEG ou WebP até 8 MB, no topo |
| Fuso horário | Usado na hora da última atualização e na agenda (padrão `America/Sao_Paulo`) |
| Posição da atualização | Onde aparece "Atualizado em…" |

## Fundo e navegação (capa)

- Cada página aceita uma **imagem de fundo** (PNG, JPEG ou WebP, até 8 MB), por exemplo exportada do **Figma**. Os cartões ficam por cima e continuam editáveis.
- **Navegação entre páginas**: **+ Área clicável** desenha um retângulo invisível sobre um botão desenhado no fundo; ao clicar, o dashboard vai para outra página. Bom para capas e menus.

## Agenda de atualização

| Tipo | Como |
|---|---|
| Manual | Só no botão **Atualizar dashboard** |
| Por intervalo | A cada N minutos (mínimo 30) |
| Diária | Num horário |
| Semanal | Num horário, nos dias marcados |
| Mensal | Num dia do mês (dias que não existem no mês são pulados) |

A agenda roda **com a tela aberta** e usa a última publicação do analítico (lote a cada 20 s). Retomar a tela não recupera agendas perdidas.

## Modo apresentação / TV

O botão **Modo apresentação / TV** abre o dashboard em tela cheia, sem menus, com os botões das páginas no topo. Ideal para uma TV na operação. **Sair da apresentação** (ou **Esc**) volta.

> [!TIP]
> Para uma TV, use o layout livre pensado em 16:9 e prefira poucos cartões grandes por página. Em telas baixas (menos de ~900 px de altura), deixe no máximo duas linhas de gráficos por página para os eixos não ficarem apertados.

@@@ graficos-exemplo-laboratorio | Exemplo completo: laboratório de análises | graficos
:resumo: Do JSON ao dashboard de três páginas: um laboratório fictício com 29 mil atendimentos e 87 mil exames, modelado em estrela, com medidas, MVW e visualização nativa.

## O cenário

A **Vitalis Diagnósticos** (fictícia) tem 6 unidades em SP, 6 convênios e 18 exames. O sistema de atendimento envia um JSON por paciente atendido, com os exames dentro:

```json
{"atendimento_id": "AT-000001", "data": "2026-01-02", "canal": "Domiciliar",
 "unidade": {"id": "U01", "nome": "Vitalis Paulista", "cidade": "São Paulo", "regiao": "Capital"},
 "convenio": {"id": "CV2", "nome": "Saúde Mais", "tipo": "Plano"},
 "paciente": {"faixa_etaria": "18-29", "sexo": "M"},
 "exames": [{"codigo": "HBA", "nome": "Hemoglobina glicada", "setor": "Bioquímica",
             "meta_horas": 12, "valor": 29.76, "tat_horas": 18.7,
             "no_prazo": 0, "critico": 0, "recoleta": 0}]}
```

Os dados contam três histórias, para o dashboard mostrar:

- **Sazonalidade**: sorologia de dengue dispara de março a maio; exames respiratórios sobem no inverno.
- **Incidente**: em julho, o analisador de bioquímica de **Campinas** parou; o prazo e as recoletas pioraram só lá.
- **Mix**: planos de saúde são a maioria dos atendimentos; bioquímica é quase metade dos exames.

## 1. Gerar e carregar os dados

Os arquivos estão no repositório, em [`exemplos/laboratorio`](https://github.com/Lima-Ricardo/TinoDB-beta/tree/main/exemplos/laboratorio):

| Arquivo | O que é |
|---|---|
| `gerar_dados.py` | Gera os atendimentos (só Python, sem bibliotecas extras) |
| `carga.tsql` | Cria tudo no TinoDB: área de pouso, estrela, medidas e MVW |
| `tinodb-dashboard-laboratorio.json` | O dashboard pronto, para **Importar** |

```powershell
python gerar_dados.py C:/dados/lab_atendimentos_2026.ndjson
tino carga.tsql
```

Ou cole o conteúdo de `carga.tsql` no editor da aba **Consultas** e aperte **Ctrl+Enter**. A carga leva poucos segundos.

## 2. O que o script cria

```sql
-- Área de pouso: o JSON entra como vem, sem duplicar atendimentos
CREATE FACT ingestao.lab.atendimentos (_id GUID AUTO, atendimento_id STRING NOT NULL)
  IDEMPOTENT BY (atendimento_id)
INSERT BULK INTO ingestao.lab.atendimentos FROM 'C:/dados/lab_atendimentos_2026.ndjson'

-- Estrela: três dimensões e uma fato com um exame por linha
PARSE DIM lab.cadastro.unidades FROM ingestao.lab.atendimentos
  KEY unidade.id AS unidade_id
  VALUE unidade.nome AS unidade, unidade.cidade AS cidade, unidade.regiao AS regiao

PARSE FACT lab.fatos.exames FROM ingestao.lab.atendimentos
  GRAIN exames[]
  KEYS atendimento_id, data, canal, unidade.id AS unidade_id, convenio.id AS convenio_id,
       paciente.faixa_etaria AS faixa_etaria, paciente.sexo AS sexo, exames[].codigo AS exame_id
  MEASURES exames[].valor AS valor, exames[].tat_horas AS tat_horas, exames[].no_prazo AS no_prazo,
           exames[].critico AS critico, exames[].recoleta AS recoleta
```

> [!WARNING] Grave os dados antes das regras PARSE
> O `PARSE` descobre os tipos das colunas (data, inteiro, decimal) olhando os registros que **já estão** na origem. Se a regra for criada com a origem vazia, as colunas novas viram texto e o calendário automático não aparece. Carregue ao menos uma amostra antes, ou rode `EXPLORE` para conferir.

Resultado: `lab.cadastro.unidades` (6), `lab.cadastro.convenios` (6), `lab.cadastro.exames` (18), `lab.fatos.exames` (86.665 linhas) e o calendário `lab.calendario.datas`, gerado sozinho porque a fato tem uma coluna `DATE`.

## 3. Medidas: a regra de negócio no banco

```sql
CREATE MEASURE lab.fatos.faturamento            = SUM(valor)
CREATE MEASURE lab.fatos.qtd_exames             = COUNT(*)
CREATE MEASURE lab.fatos.atendimentos           = COUNT(DISTINCT atendimento_id)
CREATE MEASURE lab.fatos.ticket_medio           = faturamento / atendimentos
CREATE MEASURE lab.fatos.exames_por_atendimento = CAST(qtd_exames AS DOUBLE) / atendimentos
CREATE MEASURE lab.fatos.tat_medio              = AVG(tat_horas)
CREATE MEASURE lab.fatos.pct_no_prazo           = PERCENT(SUM(no_prazo), COUNT(*))
CREATE MEASURE lab.fatos.pct_critico            = PERCENT(SUM(critico), COUNT(*))
CREATE MEASURE lab.fatos.pct_recoleta           = PERCENT(SUM(recoleta), COUNT(*))
```

> [!TIP]
> Divisão entre contagens é inteira no SQL (`87000 / 29000 = 2`). Por isso `exames_por_atendimento` usa `CAST(… AS DOUBLE)`: o resultado certo é 2,94.

E uma MVW com o desempenho mensal por unidade, pronta para leituras rápidas:

```sql
CREATE MVW lab.gold.desempenho_mensal AS
  SELECT c.mes_ano, u.unidade, faturamento, qtd_exames, atendimentos, tat_medio, pct_no_prazo, pct_recoleta
  FROM lab.fatos.exames f
  JOIN lab.calendario.datas c ON f.data = c.data
  JOIN lab.cadastro.unidades u ON f.unidade_id = u.unidade_id
```

## 4. O dashboard

Em **Dashboards → Importar**, escolha `tinodb-dashboard-laboratorio.json`, revise e clique em **Salvar dashboard**. São 22 cartões em 3 páginas, todos em SQL com as medidas do banco.

### Página "Visão geral"

![Visão geral: faturamento, atendimentos, ticket médio, prazo e mix](img:pt/lab-visao-geral.jpg)

| Cartão | Tipo | SQL (resumo) |
|---|---|---|
| Faturamento | Indicador, moeda | `SELECT faturamento FROM lab.fatos.exames f` |
| Atendimentos | Indicador | `SELECT atendimentos …` |
| Ticket médio | Indicador, moeda, 2 casas | `SELECT ticket_medio …` |
| Laudos no prazo | Indicador, percentual | `SELECT pct_no_prazo / 100 AS valor …` |
| Faturamento por mês | Linhas | `mes_ano` do calendário × `faturamento` |
| Faturamento por unidade | Barras com rótulos | `unidade` × `faturamento`, ordenado |
| Exames por setor | Pizza | `setor` × `qtd_exames` |
| Atendimentos por tipo de convênio | Pizza | `tipo_convenio` × `atendimentos` |
| Top 10 exames | Tabela | `exame`, `exames`, `faturamento`, `LIMIT 10` |

### Página "Qualidade e prazo"

![Qualidade e prazo: o incidente de julho em Campinas aparece na linha e na tabela](img:pt/lab-qualidade.jpg)

Aqui está o incidente: a linha laranja (Campinas) cai de ~94% para 69% de laudos no prazo em julho, enquanto as demais unidades seguem estáveis. A tabela lê a MVW `lab.gold.desempenho_mensal` filtrada em julho e confirma: Campinas com 6,5% de recoleta, contra menos de 2,5% nas outras.

### Página "Epidemiologia"

![Epidemiologia: dengue, faixa etária, sexo, exames respiratórios e coleta domiciliar](img:pt/lab-epidemiologia.jpg)

A sorologia de dengue multiplica por seis entre março e maio; os exames respiratórios dobram em junho e julho.

## 5. Na operação

- **Modo apresentação / TV** numa tela da central de qualidade, com a agenda *por intervalo, a cada 30 minutos*.
- Novos atendimentos chegam pela [API HTTP](doc:dev-api-http): as regras `PARSE` atualizam a estrela no mesmo lote e o dashboard mostra na próxima atualização. Nenhum ETL.
- O mesmo modelo serve ao Power BI, se a diretoria preferir: as medidas viram DAX no [TMDL](doc:analista-power-bi).

@@@ graficos-boas-praticas | Boas práticas e escolha do gráfico | graficos
:resumo: Qual gráfico responde qual pergunta, como deixar os dashboards rápidos e seguros, e erros comuns.

## Qual gráfico usar

| Pergunta | Use | Evite |
|---|---|---|
| Como evoluiu no tempo? | **Linhas** com o eixo em data ou `mes_ano` | Pizza |
| Quem é maior? | **Barras** ordenadas (`ORDER BY valor DESC`) | Linhas (sugere continuidade) |
| Qual a participação no total? | **Pizza** com até 7 fatias | Pizza com dezenas de categorias |
| Qual é o número? | **Indicador** | Tabela com uma célula |
| Preciso dos detalhes | **Tabela** com `LIMIT` | Gráfico com 50 barras |
| Dois grupos ao longo do tempo | **Linhas** com duas séries | Dois gráficos separados com escalas diferentes |

## Desempenho

- **Agregue no banco.** Peça ao SQL só o que o gráfico mostra (12 meses, 6 unidades), não as linhas cruas.
- **Use MVWs** para consultas pesadas ou dashboards com muita gente olhando: o resultado fica pronto e é recalculado a cada lote. Veja [Views e views materializadas](doc:analista-views).
- **Divida em páginas.** Só a página aberta roda as consultas.
- **Atualização de 30 min ou mais** é suficiente para quase todo acompanhamento; para o "agora", use **Atualizar dashboard**.

## Consistência

- Crie as regras de negócio como **medidas** no banco (`CREATE MEASURE`) e use-as nos cartões. Assim o "faturamento" do dashboard, do SQL e do Power BI é sempre a mesma conta.
- Use o **calendário automático** para eixos de tempo: `mes_ano`, `nome_mes`, `trimestre` e `ano` já vêm prontos. Veja [Medidas e calendário automático](doc:analista-medidas-calendario).
- Para **percentuais**, decida um padrão: medida de 0 a 100 com formato Número, ou fração com formato Percentual.

## Segurança e LGPD

- Os cartões rodam com as permissões de quem vê: um usuário com `RLS BY` só vê as linhas permitidas, inclusive nos totais.
- Colunas `SENSITIVE` aparecem mascaradas também nos gráficos e tabelas.
- No exemplo do laboratório, os pacientes entram só como faixa etária e sexo: **agregue dados pessoais** antes de levá-los a um dashboard.

## Erros comuns

| Sintoma | Causa | Solução |
|---|---|---|
| "O indicador exige uma linha e uma coluna" | A consulta devolve mais de um valor | Agregue (`SUM`, medida) e tire as colunas de grupo |
| Percentual mostra 9.423% | Valor de 0 a 100 com formato Percentual | Divida por 100 no SQL ou use formato Número |
| Média de exames = 2 (esperado 2,94) | Divisão inteira | `CAST(… AS DOUBLE)` |
| Gráfico sem eixo de datas, só "texto" | A coluna de data foi gravada como texto | Carregue dados antes do `PARSE`, ou use o calendário |
| "tabela não existe: …calendario.datas" | O catálogo não tem coluna `DATE` publicada | Confira com `DESCRIBE` o tipo da coluna `data` |
| Barras sem nomes no eixo | Cartão baixo demais para o gráfico | Aumente o cartão ou tire o subtítulo |

@@@ graficos-ferramentas-externas | Nativo ou ferramenta externa? | graficos
:resumo: Quando usar os dashboards do TinoDB, quando usar Power BI, Excel ou outra ferramenta, e como usar as duas coisas juntas.

## A decisão é sua

O TinoDB não obriga nenhum caminho. A visualização nativa existe para quem quer resolver tudo num lugar só; o conector PostgreSQL existe para quem já tem a sua ferramenta.

| Critério | Nativo | Ferramenta externa (Power BI, Excel…) |
|---|---|---|
| Instalação | Nada: já está na interface | Instalar e configurar a ferramenta |
| Licença | Nenhuma | A da ferramenta |
| Dados | Lidos na hora do banco, sem cópia | Import ou DirectQuery, conforme a ferramenta |
| Permissões | As do TinoDB, por usuário | As do TinoDB na conexão + as da ferramenta |
| Compartilhar | Nesta beta, só exportar o arquivo (link planejado) | Recursos da ferramenta |
| Tipos de gráfico | Barras, linhas, pizza, indicador, tabela | Muito mais |
| Modelagem | A do banco (estrela, medidas, calendário) | A do banco, mais o que a ferramenta adicionar |

## Usar os dois

O cenário mais comum: o time de dados usa os **dashboards nativos** no dia a dia (operação, qualidade, TV) e a diretoria recebe relatórios no **Power BI**. Os dois leem:

- as **mesmas tabelas** (fatos, dimensões, MVWs);
- as **mesmas medidas** (`CREATE MEASURE` vira DAX na exportação TMDL);
- com as **mesmas permissões** e a mesma segurança por linha.

## Próximos passos

- Conectar o Power BI: [Power BI](doc:analista-power-bi)
- Excel, DBeaver e outras: [Excel e outras ferramentas](doc:analista-excel-ferramentas)
- A filosofia por trás: [Você escolhe: um banco que não impõe](doc:voce-escolhe)
