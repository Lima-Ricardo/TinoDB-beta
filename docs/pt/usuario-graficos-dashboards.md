# Gráficos, painel e dashboards

> 📘 **Leia no site:** [Gráficos, painel e dashboards](https://lima-ricardo.github.io/TinoDB-beta/docs/pt/usuario-graficos-dashboards.html) · [🇺🇸 English](../en/usuario-graficos-dashboards.md)

*Como transformar um resultado em gráfico, fixá-lo no Painel e montar dashboards com várias páginas, cartões, indicadores e atualização automática.*

## Gráfico rápido

1. Rode uma consulta.
2. No resultado, troque de **Tabela** para **Gráfico**.
3. Escolha **Barras**, **Linhas** ou **Pizza**. O TinoDB sugere o eixo (data → linhas; texto → barras) e os valores; dá para trocar.

![O mesmo resultado como gráfico de barras](../../site/src/assets/img/pt/grafico.jpg)

Valores repetidos no eixo são somados. Passe o mouse para ver os números.

## Painel rápido

No gráfico, clique em **Fixar no painel**. A aba **Painel** mostra todos os gráficos fixados e roda as consultas de novo ao abrir. Em **Atualização**, escolha *Manual*, *30 minutos*, *1 hora* ou *2 horas*. Guia completo: [Gráficos e dashboards](graficos-visao-geral.md). Cada gráfico respeita as permissões de quem está vendo.

## Dashboards

Para algo mais completo, use a aba **Dashboards**. Cada dashboard é **privado da sua conta**.

![Criando um dashboard](../../site/src/assets/img/pt/dashboard.jpg)

### Criar

1. **Dashboards → Novo dashboard**.
2. Informe *catálogo de painéis*, *seção / setor* e *nome* (só organizam; não dão acesso a dados).
3. **Adicione um cartão**: escolha uma consulta salva ou escreva um `SELECT`.
4. **Testar e configurar**: escolha **tabela**, **gráfico** (barras, linhas ou pizza) ou **indicador** (um número grande; a consulta deve devolver 1 linha e 1 coluna).
5. **Salvar dashboard**. Ele abre em modo de exibição; **Editar** volta à edição.

### O que dá para personalizar

| Recurso | Detalhe |
|---|---|
| Páginas | Até 12 por dashboard; só a página aberta roda as consultas |
| Cartões | Subtítulo, destaque, meia página ou página inteira, quatro paletas, rótulos, legenda, formato número/moeda/percentual com 0 a 6 casas |
| Layout | Mover e redimensionar os visuais, alinhar em grade, desfazer até 20 mudanças; setas do teclado movem |
| Fundo | Imagem PNG, JPEG ou WebP (por exemplo exportada do Figma), até 8 MB por página |
| Tema | Cores de fundo, cartões, texto e destaque, quatro fontes, cantos, sombra, transparência e logo da empresa |
| Navegação | Áreas transparentes clicáveis que levam a outra página |
| Medidas reutilizáveis | Soma, média, mínimo, máximo, contagem, distintos e razão de somas, calculadas por contexto |
| Filtros | Filtro de visual e de página (igualdade) |
| Apresentação | Modo TV (16:9), sai com o botão ou **Esc** |
| Atualização | Manual ou agenda (a cada 30 min ou mais, diária, semanal, mensal) enquanto a tela estiver aberta |
| Exportar / Importar | Guarda a definição em JSON; *Salvar como* cria uma cópia |

> [!IMPORTANT]
> Nesta beta, a agenda só roda com a página aberta no navegador, e os dashboards ficam guardados no console (não entram no `BACKUP` do banco). Use **Exportar** para guardar uma cópia.

---

← Anterior: [Consultar sem escrever SQL](usuario-consultar-sem-sql.md) · [Índice do manual](README.md) · Próximo: [Minha conta, idioma e ajuda](usuario-conta-ajuda.md) →
