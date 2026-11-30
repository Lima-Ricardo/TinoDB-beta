# Consultar sem escrever SQL

> 📘 **Leia no site:** [Consultar sem escrever SQL](https://lima-ricardo.github.io/TinoDB-beta/docs/pt/usuario-consultar-sem-sql.html) · [🇺🇸 English](../en/usuario-consultar-sem-sql.md)

*Como abrir os dados de uma tabela, filtrar o resultado e montar perguntas clicando, com o construtor visual, sem saber SQL.*

## Ver os dados de uma tabela

1. No catálogo à esquerda, abra a gaveta (por exemplo `vendas` → `fatos`).
2. **Dê dois cliques** na tabela (por exemplo `itens`).
3. O TinoDB escreve a consulta por você e mostra o resultado.
4. Use a caixa **Filtrar linhas** do resultado para achar algo rápido.

## Montar uma pergunta clicando: o construtor

O botão **Construir** abre o construtor visual. Ele tem dois modos: **Simples** (escolher campos e totais) e **Fluxo** (desenhar etapas).

### Modo Simples

1. Clique em **Construir**.
2. Escolha a tabela de movimento (por exemplo `vendas.fatos.itens`).
3. Clique nos campos que quer ver. Aparecem também os campos dos **cadastros ligados** (a cidade do cliente, a descrição do produto…), porque o TinoDB conhece as ligações.
4. Clique em **Σ** num campo de valor para virar um total: soma, média, contagem, distintos, mínimo ou máximo.
5. Se quiser, adicione **filtros** (igual, contém, começa com, um destes, vazio…), a **ordem** e o **limite** de linhas.
6. Clique em **Executar**. O SQL montado aparece numa aba nova, para rodar de novo ou aprender.

### Modo Fluxo

No modo **Fluxo** você desenha a pergunta como uma sequência de etapas, de cima para baixo: comece por uma tabela, clique no **+** entre as caixas e escolha o que fazer.

![O construtor em modo de fluxo, com as etapas disponíveis](../../site/src/assets/img/pt/fluxo-menu.jpg)

| Etapa | O que faz, em português simples |
|---|---|
| Selecionar colunas | Escolhe quais colunas aparecem |
| Filtrar registros | Mantém só as linhas que atendem a uma condição |
| Calcular coluna | Cria uma coluna nova com uma conta (ex.: qtd × valor) |
| Junção | Junta com outra tabela (ex.: itens + clientes) |
| Agrupar e calcular | Totais por grupo (ex.: soma da quantidade por cliente) |
| Ordenar e limitar | Ordena e fica só com as primeiras linhas |
| Ranking | Numera as linhas (1º, 2º, 3º…) |
| Acumular e comparar | Totais acumulados e comparação com a linha anterior |
| Coluna condicional | "Se isso, então aquilo" (ex.: faixa de valor) |
| Deduplicar | Tira linhas repetidas |
| Combinar origens | Junta resultados de duas etapas, um embaixo do outro |
| Linhas em colunas (pivô) | Transforma valores de uma coluna em colunas |
| Etapa reutilizável (CTE) | Uma etapa que pode ser usada por outras |
| Consulta SQL avançada | Um trecho escrito em SQL |
| View materializada | Guarda o resultado no banco, atualizado sozinho |

Configure cada etapa no painel à direita, clique em **Aplicar** e depois em **Testar fluxo**. As etapas que funcionaram ganham um ✓ verde e a **Prévia do resultado** mostra as linhas.

![Um fluxo testado: tabela, agrupamento e resultado](../../site/src/assets/img/pt/fluxo.jpg)

> [!TIP]
> Já tem uma consulta escrita? O botão **Ver como fluxo** transforma o SQL em etapas para você entender o que ele faz. Detalhes de cada etapa estão em [Construtor visual em fluxo](analista-construtor-fluxo.md).

## Salvar a pergunta

Clique em **Salvar** (ou **Ctrl+S**), dê um nome e ela aparece na aba **Salvas** do catálogo. Consultas salvas e o histórico são **seus**: cada usuário vê os próprios.

---

← Anterior: [Importar uma planilha ou arquivo](usuario-importar.md) · [Índice do manual](README.md) · Próximo: [Gráficos, painel e dashboards](usuario-graficos-dashboards.md) →
