# Você escolhe: um banco que não impõe

> 📘 **Leia no site:** [Você escolhe: um banco que não impõe](https://lima-ricardo.github.io/TinoDB-beta/docs/pt/voce-escolhe.html) · [🇺🇸 English](../en/voce-escolhe.md)

*O TinoDB não é arbitrário: traz padrões prontos, mas quem decide é você. Isso vale para visualizar os dados (gráficos e dashboards nativos, sua ferramenta de BI ou as duas), para gravar, para modelar e para levar os dados para fora.*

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

![Gráfico nativo direto no resultado da consulta](../../site/src/assets/img/pt/grafico.jpg)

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

> [!NOTE]
> **O que é beta e o que é planejado**
> Hoje os dashboards nativos são **privados de cada usuário**, e a agenda roda com a página aberta. O motor de visualização completo (**TinoViz**) está planejado para depois da beta: compartilhar dashboards por link, papel de visualizador (`VIZ`) e atualização agendada no servidor. O objetivo não é competir com o Power BI em recursos, e sim dar uma opção completa para quem não quer outra ferramenta.

![Dashboard nativo de um laboratório fictício, montado só com o TinoDB](../../site/src/assets/img/pt/lab-visao-geral.jpg)

Detalhes: o guia [Gráficos e dashboards](graficos-visao-geral.md) (com um [exemplo completo de laboratório](graficos-exemplo-laboratorio.md)) · [Power BI](analista-power-bi.md) · [Excel e outras ferramentas](analista-excel-ferramentas.md).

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

---

← Anterior: [Conceitos essenciais](conceitos.md) · [Índice do manual](README.md) · Próximo: [Instalar e atualizar](instalacao.md) →
