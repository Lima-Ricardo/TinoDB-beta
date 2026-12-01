# Complete example: clinical lab

> 📘 **Read on the website:** [Complete example: clinical lab](https://lima-ricardo.github.io/TinoDB-beta/docs/en/graficos-exemplo-laboratorio.html) · [🇧🇷 Português](../pt/graficos-exemplo-laboratorio.md)

*From JSON to a three-page dashboard: a fictitious lab with 29 thousand visits and 87 thousand tests, modeled as a star, with measures, an MVW and native visualization.*

## The scenario

**Vitalis Diagnósticos** (fictitious) has 6 units in São Paulo state, 6 health plans and 18 tests. The front-desk system sends one JSON per patient visit, with the tests inside:

```json
{"atendimento_id": "AT-000001", "data": "2026-01-02", "canal": "Domiciliar",
 "unidade": {"id": "U01", "nome": "Vitalis Paulista", "cidade": "São Paulo", "regiao": "Capital"},
 "convenio": {"id": "CV2", "nome": "Saúde Mais", "tipo": "Plano"},
 "paciente": {"faixa_etaria": "18-29", "sexo": "M"},
 "exames": [{"codigo": "HBA", "nome": "Hemoglobina glicada", "setor": "Bioquímica",
             "meta_horas": 12, "valor": 29.76, "tat_horas": 18.7,
             "no_prazo": 0, "critico": 0, "recoleta": 0}]}
```

Field names are in Portuguese: `atendimento` = visit, `exame` = test, `unidade` = unit, `convenio` = health plan, `tat_horas` = turnaround time in hours, `no_prazo` = on time, `critico` = critical result, `recoleta` = sample recollected.

> [!NOTE]
> The screenshots on this page come from an English copy of the dashboard, with translated titles and labels. The files in the repository use Portuguese labels (for example *Faturamento* for revenue and *Bioquímica* for biochemistry); the numbers are the same.

The data tells three stories for the dashboard to show:

- **Seasonality**: dengue serology spikes from March to May; respiratory tests rise in winter (June–July).
- **Incident**: in July, the chemistry analyzer in **Campinas** broke down; turnaround and recollections got worse only there.
- **Mix**: health plans are most visits; chemistry is almost half of all tests.

## 1. Generate and load the data

The files are in the repository, under [`exemplos/laboratorio`](https://github.com/Lima-Ricardo/TinoDB-beta/tree/main/exemplos/laboratorio):

| File | What it is |
|---|---|
| `gerar_dados.py` | Generates the visits (plain Python, no extra libraries) |
| `carga.tsql` | Creates everything in TinoDB: landing area, star, measures and MVW |
| `tinodb-dashboard-laboratorio.json` | The ready dashboard, to **Import** |

```powershell
python gerar_dados.py C:/dados/lab_atendimentos_2026.ndjson
tino carga.tsql
```

Or paste the contents of `carga.tsql` into the **Queries** tab editor and press **Ctrl+Enter**. The load takes a few seconds.

## 2. What the script creates

```sql
-- Landing area: JSON as it comes, without duplicate visits
CREATE FACT ingestao.lab.atendimentos (_id GUID AUTO, atendimento_id STRING NOT NULL)
  IDEMPOTENT BY (atendimento_id)
INSERT BULK INTO ingestao.lab.atendimentos FROM 'C:/dados/lab_atendimentos_2026.ndjson'

-- Star: three dimensions and a fact with one test per row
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

> [!WARNING]
> **Load the data before the PARSE rules**
> `PARSE` infers column types (date, integer, decimal) from the records **already** in the source. If the rule is created on an empty source, the new columns become text and the automatic calendar does not appear. Load at least a sample first, or run `EXPLORE` to check.

Result: `lab.cadastro.unidades` (6), `lab.cadastro.convenios` (6), `lab.cadastro.exames` (18), `lab.fatos.exames` (86,665 rows) and the `lab.calendario.datas` calendar, generated automatically because the fact has a `DATE` column.

## 3. Measures: business rules in the database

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
> Dividing two counts is integer division in SQL (`87000 / 29000 = 2`). That is why `exames_por_atendimento` uses `CAST(… AS DOUBLE)`: the right answer is 2.94.

And an MVW with monthly performance per unit, ready for fast reads:

```sql
CREATE MVW lab.gold.desempenho_mensal AS
  SELECT c.mes_ano, u.unidade, faturamento, qtd_exames, atendimentos, tat_medio, pct_no_prazo, pct_recoleta
  FROM lab.fatos.exames f
  JOIN lab.calendario.datas c ON f.data = c.data
  JOIN lab.cadastro.unidades u ON f.unidade_id = u.unidade_id
```

## 4. The dashboard

In **Dashboards → Import**, choose `tinodb-dashboard-laboratorio.json`, review it and click **Save dashboard**. It has 22 cards on 3 pages, all in SQL using the database measures.

### Overview page

![Overview: revenue, visits, average ticket, on-time rate and mix](../../site/src/assets/img/en/lab-visao-geral.jpg)

| Card | Type | SQL (summary) |
|---|---|---|
| Revenue | KPI, currency | `SELECT faturamento FROM lab.fatos.exames f` |
| Visits | KPI | `SELECT atendimentos …` |
| Average ticket | KPI, currency, 2 places | `SELECT ticket_medio …` |
| Reports on time | KPI, percentage | `SELECT pct_no_prazo / 100 AS valor …` |
| Revenue by month | Lines | calendar `mes_ano` × `faturamento` |
| Revenue by unit | Bars with labels | `unidade` × `faturamento`, sorted |
| Tests by department | Pie | `setor` × `qtd_exames` |
| Visits by payer type | Pie | `tipo_convenio` × `atendimentos` |
| Top 10 tests | Table | `exame`, `exames`, `faturamento`, `LIMIT 10` |

### Quality and turnaround page

![Quality and turnaround: the July incident in Campinas shows in the line and the table](../../site/src/assets/img/en/lab-qualidade.jpg)

Here is the incident: the orange line (Campinas) drops from ~94% to 69% of on-time reports in July, while the other units stay stable. The table reads the `lab.gold.desempenho_mensal` MVW filtered to July and confirms it: Campinas at 6.5% recollection, against less than 2.5% elsewhere.

### Epidemiology page

![Epidemiology: dengue, age group, sex, respiratory tests and home collection](../../site/src/assets/img/en/lab-epidemiologia.jpg)

Dengue serology grows sixfold between March and May; respiratory tests double in June and July.

## 5. In operations

- **Presentation / TV mode** on a screen in the quality room, with the schedule *by interval, every 30 minutes*.
- New visits arrive through the [HTTP API](dev-api-http.md): the `PARSE` rules update the star in the same batch and the dashboard shows them on the next refresh. No ETL.
- The same model serves Power BI, if management prefers it: measures become DAX in the [TMDL](analista-power-bi.md).

---

← Previous: [Appearance, pages, layout and TV mode](graficos-aparencia.md) · [Docs contents](README.md) · Next: [Best practices and choosing a chart](graficos-boas-praticas.md) →
