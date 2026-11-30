# Medidas e calendário automático

> 📘 **Leia no site:** [Medidas e calendário automático](https://lima-ricardo.github.io/TinoDB-beta/docs/pt/analista-medidas-calendario.html) · [🇺🇸 English](../en/analista-medidas-calendario.md)

*Medidas são contas guardadas no banco e usadas como colunas, com GROUP BY automático; o calendário automático dá uma tabela de datas pronta para cada catálogo.*

## Medidas: `CREATE MEASURE`

Uma **medida** é uma conta guardada no banco, com nome, usada como se fosse uma coluna. Todo mundo calcula "receita" do mesmo jeito.

```sql
CREATE MEASURE vendas.fatos.receita  = SUM(qtd * valor_unitario)
CREATE MEASURE vendas.fatos.pedidos  = COUNT(DISTINCT pedido_id)
CREATE MEASURE vendas.fatos.ticket   = receita / pedidos                -- medida usando medidas
CREATE MEASURE vendas.fatos.part     = PERCENT OF TOTAL(receita)        -- % do total
CREATE MEASURE vendas.fatos.cancel   = PERCENT(COUNT(CASE WHEN status = 'cancelado' THEN 1 END), COUNT(*))
CREATE OR REPLACE MEASURE vendas.fatos.receita = SUM(qtd * valor_unitario * 0.95)
DROP MEASURE [IF EXISTS] vendas.fatos.part
SHOW MEASURES
```

Usando:

```sql
SELECT c.cidade, receita, ticket, part
FROM vendas.fatos.itens f
JOIN vendas.cadastro.clientes c ON f.cliente_id = c.cliente_id
ORDER BY receita DESC
```

| Regra | Comportamento |
|---|---|
| Nome | `catalogo.secao.medida`; na consulta basta o nome curto (ou o completo, se houver duas com o mesmo nome) |
| Conflito | A medida não pode ter o nome de uma coluna do catálogo |
| Medida dentro de medida | Permitido; uma medida que usa a si mesma é recusada |
| Funções prontas | `PERCENT(parte, total)` e `PERCENT OF TOTAL(valor)` |
| `GROUP BY` | Automático, pelas colunas que não são medidas |
| Renomear / apagar | As medidas acompanham seção e catálogo; `DROP` sem `CASCADE` é recusado se houver medidas |
| Power BI | Viram medidas DAX na exportação TMDL ([Power BI](analista-power-bi.md#modelo-pronto-exportação-tmdl)) |

## Calendário automático

Todo catálogo com colunas `DATE` ganha a tabela **`catalogo.calendario.datas`**: um dia por linha, cobrindo os anos inteiros dos dados, atualizada a cada lote.

| Coluna | Exemplo (16/03/2024) |
|---|---|
| `data` (chave) | 2024-03-16 |
| `ano`, `semestre`, `trimestre`, `mes` | 2024, 1, 1, 3 |
| `nome_mes`, `mes_abrev` | Março, Mar |
| `ano_mes` (número, para ordenar), `mes_ano` | 202403, 2024-03 |
| `semana_ano`, `dia`, `dia_semana` (1 = domingo), `nome_dia` | 11, 16, 7, Sábado |
| `fim_de_semana` | true |

```sql
SELECT c.nome_mes, receita
FROM vendas.fatos.itens f
JOIN vendas.calendario.datas c ON f.data = c.data
ORDER BY c.ano_mes
```

No Power BI, as fatos com uma coluna `data` já chegam **ligadas ao calendário** (1 para muitos), e a tabela vem marcada como tabela de datas na exportação TMDL. A seção `calendario` é reservada.

---

← Anterior: [Consultar o passado e tirar duplicatas](analista-passado-duplicatas.md) · [Índice do manual](README.md) · Próximo: [Views e views materializadas](analista-views.md) →
