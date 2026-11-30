# Boas práticas e escolha do gráfico

> 📘 **Leia no site:** [Boas práticas e escolha do gráfico](https://lima-ricardo.github.io/TinoDB-beta/docs/pt/graficos-boas-praticas.html) · [🇺🇸 English](../en/graficos-boas-praticas.md)

*Qual gráfico responde qual pergunta, como deixar os dashboards rápidos e seguros, e erros comuns.*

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
- **Use MVWs** para consultas pesadas ou dashboards com muita gente olhando: o resultado fica pronto e é recalculado a cada lote. Veja [Views e views materializadas](analista-views.md).
- **Divida em páginas.** Só a página aberta roda as consultas.
- **Atualização de 30 min ou mais** é suficiente para quase todo acompanhamento; para o "agora", use **Atualizar dashboard**.

## Consistência

- Crie as regras de negócio como **medidas** no banco (`CREATE MEASURE`) e use-as nos cartões. Assim o "faturamento" do dashboard, do SQL e do Power BI é sempre a mesma conta.
- Use o **calendário automático** para eixos de tempo: `mes_ano`, `nome_mes`, `trimestre` e `ano` já vêm prontos. Veja [Medidas e calendário automático](analista-medidas-calendario.md).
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

---

← Anterior: [Exemplo completo: laboratório de análises](graficos-exemplo-laboratorio.md) · [Índice do manual](README.md) · Próximo: [Nativo ou ferramenta externa?](graficos-ferramentas-externas.md) →
