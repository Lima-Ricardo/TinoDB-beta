# Gráfico rápido e Painel

> 📘 **Leia no site:** [Gráfico rápido e Painel](https://lima-ricardo.github.io/TinoDB-beta/docs/pt/graficos-rapido-painel.html) · [🇺🇸 English](../en/graficos-rapido-painel.md)

*Transforme qualquer resultado em gráfico com um clique e fixe os que importam na aba Painel, que roda as consultas de novo sozinha.*

## Gráfico rápido

1. Na aba **Consultas**, escreva um `SELECT` e aperte **Ctrl+Enter**.
2. No resultado, clique em **Gráfico** (ao lado de **Tabela**).
3. Escolha **Barras**, **Linhas** ou **Pizza**, a coluna do **Eixo** e os **Valores** (clique para ligar ou desligar cada série).

```sql
-- Atendimentos por mês, usando o calendário automático e uma medida
SELECT c.mes_ano AS mes, atendimentos
FROM lab.fatos.exames f
JOIN lab.calendario.datas c ON f.data = c.data
ORDER BY c.mes_ano
```

![Resultado da consulta como gráfico de barras](../../site/src/assets/img/pt/lab-grafico-rapido.jpg)

> [!TIP]
> O TinoDB sugere o gráfico sozinho: se houver uma coluna de **data**, ele propõe **linhas**; se o eixo for texto, **barras**. Você pode trocar a qualquer momento.

### Como os dados viram gráfico

| Regra | Exemplo |
|---|---|
| A primeira coluna de texto ou data costuma ser o **eixo** | `mes`, `unidade`, `setor` |
| Colunas numéricas viram **valores** (até 3 sugeridos) | `faturamento`, `atendimentos` |
| Valores repetidos no eixo são **somados** | Duas linhas `2026-03` viram uma barra só |
| Em linhas com eixo de data, os pontos ficam em **ordem de data** | |
| Na pizza, só a **primeira** série é usada | |

Para controlar a ordem das barras, use `ORDER BY` no SQL: o gráfico respeita a ordem do resultado.

## Painel

O **Painel** é um mural com os gráficos que você fixou. É o jeito mais rápido de acompanhar poucos números.

1. Com o gráfico na tela, clique em **Fixar no painel**.
2. Dê um nome (ex.: *Atendimentos por mês*) e clique em **Salvar**.
3. Abra a aba **Painel**.

![Painel com quatro gráficos fixados](../../site/src/assets/img/pt/lab-painel.jpg)

| No Painel | Como |
|---|---|
| Atualizar | Ao abrir a aba, ou em **Atualização**: *Manual*, *30 minutos*, *1 hora* ou *2 horas* |
| Abrir a consulta de um gráfico | Botão **Abrir …** com o nome dele |
| Tirar do painel | Botão **×** ao lado; a consulta continua em **Salvas** |
| Tela cheia | **Modo apresentação / TV** |

O gráfico fixado é uma **consulta salva** com o gráfico junto. Por isso ele aparece também em **Consultas → Salvas** e pode virar cartão de um dashboard (opção **Usar consulta salva**).

---

← Anterior: [Visualização nativa: visão geral](graficos-visao-geral.md) · [Índice do manual](README.md) · Próximo: [Dashboards passo a passo](graficos-dashboards.md) →
