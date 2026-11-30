# Exemplo completo: laboratório de análises

> 📘 **Leia no site:** [Exemplo completo: laboratório de análises](https://lima-ricardo.github.io/TinoDB-beta/docs/pt/graficos-exemplo-laboratorio.html) · [🇺🇸 English](../en/graficos-exemplo-laboratorio.md)

*Do JSON ao dashboard de três páginas: um laboratório fictício com 29 mil atendimentos e 87 mil exames, modelado em estrela, com medidas, MVW e visualização nativa.*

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

> [!WARNING]
> **Grave os dados antes das regras PARSE**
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

![Visão geral: faturamento, atendimentos, ticket médio, prazo e mix](../../site/src/assets/img/pt/lab-visao-geral.jpg)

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

![Qualidade e prazo: o incidente de julho em Campinas aparece na linha e na tabela](../../site/src/assets/img/pt/lab-qualidade.jpg)

Aqui está o incidente: a linha laranja (Campinas) cai de ~94% para 69% de laudos no prazo em julho, enquanto as demais unidades seguem estáveis. A tabela lê a MVW `lab.gold.desempenho_mensal` filtrada em julho e confirma: Campinas com 6,5% de recoleta, contra menos de 2,5% nas outras.

### Página "Epidemiologia"

![Epidemiologia: dengue, faixa etária, sexo, exames respiratórios e coleta domiciliar](../../site/src/assets/img/pt/lab-epidemiologia.jpg)

A sorologia de dengue multiplica por seis entre março e maio; os exames respiratórios dobram em junho e julho.

## 5. Na operação

- **Modo apresentação / TV** numa tela da central de qualidade, com a agenda *por intervalo, a cada 30 minutos*.
- Novos atendimentos chegam pela [API HTTP](dev-api-http.md): as regras `PARSE` atualizam a estrela no mesmo lote e o dashboard mostra na próxima atualização. Nenhum ETL.
- O mesmo modelo serve ao Power BI, se a diretoria preferir: as medidas viram DAX no [TMDL](analista-power-bi.md).

---

← Anterior: [Aparência, páginas, layout e modo TV](graficos-aparencia.md) · [Índice do manual](README.md) · Próximo: [Boas práticas e escolha do gráfico](graficos-boas-praticas.md) →
