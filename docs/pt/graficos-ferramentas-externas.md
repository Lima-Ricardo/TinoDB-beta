# Nativo ou ferramenta externa?

> 📘 **Leia no site:** [Nativo ou ferramenta externa?](https://lima-ricardo.github.io/TinoDB-beta/docs/pt/graficos-ferramentas-externas.html) · [🇺🇸 English](../en/graficos-ferramentas-externas.md)

*Quando usar os dashboards do TinoDB, quando usar Power BI, Excel ou outra ferramenta, e como usar as duas coisas juntas.*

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

- Conectar o Power BI: [Power BI](analista-power-bi.md)
- Excel, DBeaver e outras: [Excel e outras ferramentas](analista-excel-ferramentas.md)
- A filosofia por trás: [Você escolhe: um banco que não impõe](voce-escolhe.md)

---

← Anterior: [Boas práticas e escolha do gráfico](graficos-boas-praticas.md) · [Índice do manual](README.md) · Próximo: [Consultas SQL](analista-sql.md) →
