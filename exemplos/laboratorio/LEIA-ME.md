# Exemplo: laboratório de análises · Example: clinical lab

🇧🇷 Um laboratório fictício (**Vitalis Diagnósticos**) com ~29 mil atendimentos e ~87 mil exames em 2026, modelado em estrela no TinoDB e visualizado num dashboard nativo de três páginas. Todos os nomes são inventados.

🇺🇸 A fictitious lab (**Vitalis Diagnósticos**) with ~29k visits and ~87k tests in 2026, modeled as a star schema in TinoDB and shown in a three-page native dashboard. All names are made up.

| Arquivo · File | O que é · What it is |
|---|---|
| [`gerar_dados.py`](gerar_dados.py) | Gera os dados (só Python) · Generates the data (plain Python) |
| [`carga.tsql`](carga.tsql) | Cria origem, estrela, medidas e MVW · Creates source, star, measures and MVW |
| [`tinodb-dashboard-laboratorio.json`](tinodb-dashboard-laboratorio.json) | Dashboard para **Importar** · Dashboard to **Import** |

```powershell
python gerar_dados.py C:/dados/lab_atendimentos_2026.ndjson
tino carga.tsql
```

Depois · Then: **Dashboards → Importar / Import** → `tinodb-dashboard-laboratorio.json` → **Salvar dashboard / Save dashboard**.

Passo a passo · Step by step: [português](https://lima-ricardo.github.io/TinoDB-beta/docs/pt/graficos-exemplo-laboratorio.html) · [English](https://lima-ricardo.github.io/TinoDB-beta/docs/en/graficos-exemplo-laboratorio.html)

![Dashboard](../../site/src/assets/img/pt/lab-visao-geral.jpg)
