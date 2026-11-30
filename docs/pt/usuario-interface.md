# Conhecendo a interface

> 📘 **Leia no site:** [Conhecendo a interface](https://lima-ricardo.github.io/TinoDB-beta/docs/pt/usuario-interface.html) · [🇺🇸 English](../en/usuario-interface.md)

*Um tour pela tela do TinoDB: o menu do topo, a barra de ferramentas, o catálogo à esquerda, o editor, o resultado e o rodapé.*

## A tela principal

![A tela de Consultas: catálogo à esquerda, editor no centro e resultado embaixo](../../site/src/assets/img/pt/editor.jpg)

### O menu do topo

| Aba | Para que serve |
|---|---|
| **Dashboards** | Montar painéis com vários gráficos e indicadores, com páginas |
| **Consultas** | Fazer perguntas aos dados (a tela que você mais vai usar) |
| **Painel** | Os gráficos que você "fixou" para ver sempre atualizados |
| **Importar** | Trazer uma planilha ou arquivo para dentro do TinoDB |
| **Monitoramento** | Saúde do banco (só para o administrador) |
| **Administração** | Usuários, backups e manutenção (só para o administrador) |

No canto direito ficam o **?** (guia de ajuda dentro da própria tela) e o seu **perfil** (conta, tema claro/escuro, idioma e sair).

### A barra de ferramentas

| Item | O que faz |
|---|---|
| 🔌 **Conectado** | Mostra se a tela está ligada ao banco. Clique para conectar em outro servidor ou desconectar |
| **Catálogo** | Escolhe qual "gaveta" você está usando. *Todos permitidos* mostra tudo que você pode ver |
| **+** | Cria um catálogo ou uma seção novos (se você tiver permissão) |
| 🔍 **Ctrl+K** | Procura qualquer coisa: tabelas, consultas salvas e ações |
| **Arquivo / Editar / Exibir** | Menus do editor: abrir, salvar, desfazer, formatar, mostrar painéis |
| **Ver como fluxo** | Mostra a sua consulta como um desenho de etapas |
| **Construir** | Abre o construtor visual (montar a pergunta clicando) |
| **Salvar** | Guarda a consulta para usar depois (**Ctrl+S**) |
| **Executar** | Roda a consulta (**Ctrl+Enter** ou **F5**) |

### O catálogo (à esquerda)

É a lista de tudo o que existe no banco, em árvore: catálogo → seção → tabela. As etiquetas dizem o tipo de cada tabela:

| Etiqueta | Quer dizer |
|---|---|
| **FACT** | Tabela de movimento (vendas, pedidos, leituras) |
| **DIM** | Tabela de cadastro (clientes, produtos) |
| **MVW** | Resultado pronto de uma consulta, atualizado sozinho |

- Clique na seta para ver as colunas de uma tabela.
- **Dê dois cliques** numa tabela para ver os dados dela.
- As abas **Histórico** e **Salvas** mostram as consultas que você já rodou e as que salvou.

### O editor (no centro)

É onde a pergunta é escrita. Você pode ter várias **abas** (como no navegador), cada uma com o seu texto e o seu resultado. As abas ficam guardadas: fechar e voltar não perde nada. Dois cliques no nome renomeiam a aba; o botão do meio do mouse fecha.

### O resultado (embaixo)

- **Tabela** mostra as linhas; **Gráfico** transforma em barras, linhas ou pizza.
- Clique no **cabeçalho** de uma coluna para ordenar. Arraste a borda para alargar.
- Clique numa **célula**: as setas andam, **Ctrl+C** copia, **Enter** mostra o valor inteiro.
- O rodapé do resultado resume a coluna escolhida (soma, média, mínimo, máximo).
- **Copiar**, **CSV** e **Excel** levam o resultado para fora (até 5.000 linhas).
- O resultado mostra até 5.000 linhas e avisa quando corta.

### O rodapé da tela

Mostra se está conectado, o endereço, a versão do TinoDB e **de quando são os dados** ("dados do último lote, há 14 s · lote a cada 20 s"). Os dados novos aparecem nas consultas em até 20 segundos.

## A busca rápida (Ctrl+K)

Aperte **Ctrl+K** em qualquer lugar e digite. Ela acha tabelas, consultas salvas, abas abertas e ações (executar, nova aba, construtor, importar, tema…), mesmo sem acento e com as palavras em qualquer ordem: `itens vend` acha `vendas.fatos.itens`.

![A busca rápida encontrando uma tabela](../../site/src/assets/img/pt/busca.jpg)

## Atalhos de teclado

| Atalho | Faz |
|---|---|
| **Ctrl+Enter** ou **F5** | Executa a consulta (ou só o trecho selecionado) |
| **Ctrl+K** | Busca rápida |
| **Ctrl+S** | Salva a consulta |
| **Ctrl+Z** | Desfaz no editor |
| Setas + **Ctrl+C** | Andar e copiar no resultado |

---

← Anterior: [Primeiros passos (para quem nunca usou um banco)](usuario-primeiros-passos.md) · [Índice do manual](README.md) · Próximo: [Importar uma planilha ou arquivo](usuario-importar.md) →
