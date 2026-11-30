# Dashboards passo a passo

> 📘 **Leia no site:** [Dashboards passo a passo](https://lima-ricardo.github.io/TinoDB-beta/docs/pt/graficos-dashboards.html) · [🇺🇸 English](../en/graficos-dashboards.md)

*Monte um dashboard com páginas, indicadores, gráficos e tabelas: criar, testar cada cartão, salvar, editar, copiar, exportar e importar.*

## Criar um dashboard

1. Abra **Dashboards → Novo dashboard**.
2. Preencha:

| Campo | Para quê |
|---|---|
| **Catálogo de painéis** e **Seção / setor** | Só organizam a lista (ex.: `lab` / `gold`). Não dão acesso a dados |
| **Nome do dashboard** | Aparece no topo e na lista |
| **Atualização** | *Manual*, *a cada 30 minutos*, *a cada hora*, *a cada 2 horas* ou *diariamente por intervalo* |

3. Clique em **+ Adicionar cartão** para cada visual.
4. Em cada cartão, preencha o **Título**, escolha a **Visualização** e escreva o SQL (ou **Usar consulta salva**).
5. Clique em **Testar e configurar**: a consulta roda e aparecem as opções do gráfico (tipo, eixo, valores).
6. Clique em **Salvar dashboard**.

![Edição do dashboard: dados gerais, páginas, tema e o primeiro cartão](../../site/src/assets/img/pt/lab-editar.jpg)

## Tipos de cartão

| Visualização | A consulta deve devolver | Exemplo |
|---|---|---|
| **Indicador (uma linha, uma coluna)** | Exatamente 1 linha e 1 coluna | `SELECT faturamento FROM lab.fatos.exames f` |
| **Gráfico** | Uma coluna para o eixo e uma ou mais de valores | `SELECT e.setor, qtd_exames FROM … ORDER BY qtd_exames DESC` |
| **Tabela** | Qualquer resultado (50 linhas visíveis) | `SELECT e.exame, qtd_exames, faturamento FROM … LIMIT 10` |

![Cartão de gráfico testado: tipo, eixo e valores, com a aparência aberta](../../site/src/assets/img/pt/lab-cartao.jpg)

> [!NOTE]
> Se o indicador mostrar "O indicador exige uma linha e uma coluna", a consulta devolveu mais de uma linha ou coluna. Use uma agregação (`SUM`, `COUNT`, uma medida) sem colunas de agrupamento.

## Ver, editar e reorganizar

| Ação | Onde |
|---|---|
| Abrir | Lista **Dashboards** no topo (mostra `catálogo / seção / nome`) |
| Trocar de página | Botões das páginas, acima do dashboard |
| Atualizar agora | **Atualizar dashboard** |
| Editar | **Editar**; **Cancelar edição** descarta o que não foi salvo |
| Mudar a ordem dos cartões | **Mover para cima** no cartão, ou arraste no editor de layout |
| Copiar | **Salvar como** cria uma cópia com "(cópia)" no nome |
| Apagar | **Excluir** (as consultas e tabelas de origem continuam) |

## Exportar e importar

- **Exportar** baixa `tinodb-dashboard.json` com a definição inteira (páginas, cartões, SQL, tema, layout e agenda). Não leva dados.
- **Importar** abre esse arquivo como **rascunho**: nada é executado até você revisar e clicar em **Salvar dashboard**.
- O arquivo aceita até 24 MB, 12 páginas e 30 cartões.

> [!TIP]
> O exemplo do laboratório tem um arquivo pronto para importar: veja [Exemplo completo: laboratório](graficos-exemplo-laboratorio.md).

## Segurança

- Cada dashboard é **privado** da conta que o criou.
- Ao salvar, o TinoDB confere se você pode ler tudo o que os cartões consultam.
- Ao exibir, cada consulta roda com **as suas** permissões: papéis, `RLS BY` (segurança por linha) e colunas `SENSITIVE` mascaradas valem também nos gráficos. Veja [Usuários, papéis e segurança](dba-usuarios-seguranca.md).
- Só `SELECT` é aceito nos cartões.

---

← Anterior: [Gráfico rápido e Painel](graficos-rapido-painel.md) · [Índice do manual](README.md) · Próximo: [Cartões, medidas e filtros](graficos-cartoes.md) →
