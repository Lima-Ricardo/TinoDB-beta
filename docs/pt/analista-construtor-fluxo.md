# Construtor visual em fluxo

> 📘 **Leia no site:** [Construtor visual em fluxo](https://lima-ricardo.github.io/TinoDB-beta/docs/pt/analista-construtor-fluxo.html) · [🇺🇸 English](../en/analista-construtor-fluxo.md)

*O construtor monta consultas por etapas, sem escrever SQL, e mostra o SQL gerado; também transforma um SQL existente em fluxo. Cada uma das 15 etapas explicada.*

## Abrir

- **Construir** na barra de ferramentas (ou **Ctrl+K → Construtor visual**).
- **Ver como fluxo** transforma o SQL do editor em etapas.

Há dois modos: **Simples** (campos, totais, filtros, ordem e limite numa tela só) e **Fluxo** (etapas encadeadas numa lousa).

![O construtor em modo de fluxo: catálogo, lousa e configuração da etapa](../../site/src/assets/img/pt/fluxo.jpg)

## Como montar um fluxo

1. No catálogo à esquerda, clique no **+** de uma tabela (ou marque colunas) para criar a primeira etapa.
2. Clique no **+** entre as caixas e escolha uma etapa.
3. Configure no painel **Configurar etapa** e clique em **Aplicar**.
4. **Testar fluxo** roda cada etapa: as que funcionaram ganham ✓; a **Prévia do resultado** mostra as linhas.
5. **Ver SQL gerado** (embaixo) mostra o SQL. A prévia não altera nada no banco.

## As etapas

| Etapa | O que faz | SQL equivalente |
|---|---|---|
| **Fonte** | Uma tabela, view ou MVW; escolha as colunas ou traga todas | `FROM tabela` |
| **Selecionar colunas** | Escolhe e renomeia colunas | `SELECT a, b AS c` |
| **Filtrar registros** | Condições (igual, diferente, maior, contém, começa com, um destes, vazio…) | `WHERE` |
| **Calcular coluna** | Coluna nova com uma expressão | `SELECT qtd * valor AS total` |
| **Junção** | Liga outra etapa por chaves; `INNER`, `LEFT`, `RIGHT`, `FULL OUTER`; cardinalidade declarada | `JOIN … ON` |
| **Agrupar e calcular** | Agrupa por colunas e calcula soma, média, contagem, distintos, mínimo, máximo | `GROUP BY` |
| **Ordenar e limitar** | Ordem crescente/decrescente e as primeiras N linhas | `ORDER BY … LIMIT` |
| **Ranking** | Posição por grupo (`ROW_NUMBER`, `RANK`) | `RANK() OVER (…)` |
| **Acumular e comparar** | Total acumulado, valor da linha anterior, diferença | `SUM() OVER`, `LAG` |
| **Coluna condicional** | Faixas e categorias por condição | `CASE WHEN` |
| **Deduplicar** | Uma linha por chave, com ordem e desempate | `ROW_NUMBER … QUALIFY` |
| **Combinar origens** | Empilha os resultados de duas etapas | `UNION` |
| **Linhas em colunas (pivô)** | Valores de uma coluna viram colunas | pivô com `CASE` |
| **Etapa reutilizável (CTE)** | Etapa nomeada usada por outras | `WITH etapa AS (…)` |
| **Consulta SQL avançada** | Um trecho escrito em SQL dentro do fluxo | SQL livre |
| **View materializada** | Grava o resultado do fluxo como MVW | `CREATE MVW` |

## Junções por arrastar

Ao adicionar uma tabela, o construtor sugere as ligações pelas chaves (as mesmas que o Power BI usa). Dá para ligar campos **arrastando uma chave sobre a outra** e escolher o tipo de junção e a cardinalidade (um para muitos, muitos para um, um para um).

## Limites atuais

- SQL muito complexo pode não voltar para o visual: as partes sem bloco equivalente viram **Consulta SQL avançada**.
- Deduplicar atua na tabela principal, antes das junções.
- Os filtros visuais são `WHERE`; `HAVING` ainda depende do modo SQL.

---

← Anterior: [Views e views materializadas](analista-views.md) · [Índice do manual](README.md) · Próximo: [Power BI](analista-power-bi.md) →
