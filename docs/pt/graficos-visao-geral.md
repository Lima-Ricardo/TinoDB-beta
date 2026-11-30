# Visualização nativa: visão geral

> 📘 **Leia no site:** [Visualização nativa: visão geral](https://lima-ricardo.github.io/TinoDB-beta/docs/pt/graficos-visao-geral.html) · [🇺🇸 English](../en/graficos-visao-geral.md)

*O TinoDB tem gráficos e dashboards dentro do próprio banco, sem instalar nada. São opcionais: você decide se usa a visualização nativa, a sua ferramenta de BI ou as duas.*

![Dashboard nativo de um laboratório fictício, montado só com o TinoDB](../../site/src/assets/img/pt/lab-visao-geral.jpg)

## O que é

A interface do TinoDB (o endereço `http://localhost:8467`) já vem com um **motor de visualização**. Os gráficos são desenhados direto do resultado do SQL, no navegador, sem plugin, sem licença e sem copiar os dados para outro lugar.

São três níveis, do mais rápido ao mais completo:

| Nível | Onde fica | Para quê | Guia |
|---|---|---|---|
| **Gráfico rápido** | Botão **Gráfico** no resultado de qualquer consulta (aba **Consultas**) | Olhar um número na hora | [Gráfico rápido e Painel](graficos-rapido-painel.md) |
| **Painel** | Aba **Painel**: os gráficos que você fixou | Acompanhar poucos indicadores no dia a dia | [Gráfico rápido e Painel](graficos-rapido-painel.md) |
| **Dashboards** | Aba **Dashboards** | Relatórios completos: páginas, indicadores, tabelas, tema, modo TV e agenda | [Dashboards passo a passo](graficos-dashboards.md) |

## Você escolhe

A visualização nativa **não é obrigatória**. O TinoDB segue o princípio "o banco fornece as ferramentas; o negócio decide":

- Quer tudo num lugar só, sem outra ferramenta? Use os **dashboards nativos**.
- A empresa já tem Power BI, Excel ou outra ferramenta de dataviz? Conecte pelo **conector PostgreSQL** (porta 8466) e continue nela.
- Quer os dois? Também pode: os dois caminhos leem **os mesmos dados**, com **as mesmas permissões** e **as mesmas medidas**.

A comparação completa está em [Você escolhe: um banco que não impõe](voce-escolhe.md) e em [Nativo ou ferramenta externa?](graficos-ferramentas-externas.md).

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
> Nesta beta, os dashboards são **privados da conta** que os criou e a agenda roda **enquanto a página estiver aberta** no navegador. Compartilhar por link, papel de visualizador e agenda no servidor estão planejados (motor **TinoViz**). Use **Exportar** para guardar ou enviar a definição de um dashboard. Veja [Limitações da beta](limitacoes.md).

---

← Anterior: [Minha conta, idioma e ajuda](usuario-conta-ajuda.md) · [Índice do manual](README.md) · Próximo: [Gráfico rápido e Painel](graficos-rapido-painel.md) →
