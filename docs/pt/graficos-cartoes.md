# Cartões, medidas e filtros

> 📘 **Leia no site:** [Cartões, medidas e filtros](https://lima-ricardo.github.io/TinoDB-beta/docs/pt/graficos-cartoes.html) · [🇺🇸 English](../en/graficos-cartoes.md)

*Dois modos de calcular um cartão: SQL pronto (com as medidas do banco) ou medidas por contexto, montadas no próprio dashboard; mais filtros de visual e de página.*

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

Mais sobre medidas: [Medidas e calendário automático](analista-medidas-calendario.md).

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

> [!NOTE]
> **SQL pronto ou contexto?**
> Medidas criadas no banco (`CREATE MEASURE`) valem em todo lugar: SQL, dashboards, Power BI (viram DAX). As medidas por contexto vivem só naquele dashboard. Para regras de negócio oficiais, prefira as do banco.

## Filtros

| Filtro | Onde | Como funciona |
|---|---|---|
| **Do visual** | No cartão em modo contexto: *Filtro do visual: coluna* e *valor* | Igualdade fixa (ex.: `regiao` = `Capital`) |
| **Da página** | No topo da página, ao ver o dashboard: **Filtro desta página**, **Igual a**, **Aplicar filtro** | Vale para todos os cartões em modo contexto da página; **Limpar** remove |
| **No SQL** | `WHERE` na consulta do cartão | O jeito mais flexível (faixas, `IN`, datas) |

---

← Anterior: [Dashboards passo a passo](graficos-dashboards.md) · [Índice do manual](README.md) · Próximo: [Aparência, páginas, layout e modo TV](graficos-aparencia.md) →
