# Aparência, páginas, layout e modo TV

> 📘 **Leia no site:** [Aparência, páginas, layout e modo TV](https://lima-ricardo.github.io/TinoDB-beta/docs/pt/graficos-aparencia.html) · [🇺🇸 English](../en/graficos-aparencia.md)

*Personalize cada cartão e o dashboard inteiro: formato, paleta, páginas, layout livre, tema, logo, fundo do Figma, navegação, agenda e modo apresentação.*

## Aparência de cada cartão

Abra **Aparência e formato** no cartão:

| Opção | O que faz |
|---|---|
| Página do cartão | Em qual página ele aparece |
| Subtítulo | Linha pequena abaixo do título (ex.: "julho: analisador parado") |
| Paleta | Oceano, Floresta, Pôr do sol ou Executivo |
| Cor de destaque | Cor da borda superior do cartão |
| Formato | Número, Moeda (R$) ou Percentual |
| Casas decimais | 0 a 6 |
| Sem fundo / Opacidade | Deixa o cartão transparente (útil com imagem de fundo) |
| Largura | Meia página ou página inteira (no layout em grade) |
| Rótulos de dados | Escreve o valor em cada barra ou ponto |
| Mostrar legenda | Liga ou desliga a legenda |

## Páginas

Em **Páginas e capa**: **+ Página** (até 12), renomear e **Remover página** (os cartões vão para a primeira página restante). Só a página aberta roda as consultas, o que deixa dashboards grandes leves.

## Layout livre

Em **Identidade, layout, fuso e agenda**:

- **Organizar layout livre** troca a grade por um quadro 16:9 em que você **arrasta** e **redimensiona** cada cartão (o canto inferior direito redimensiona).
- **Desfazer layout** volta a mudança anterior; **Usar grade responsiva** volta para a grade automática.
- No celular, o layout livre vira uma coluna, para continuar legível.

![Editor de layout livre com os cartões da primeira página](../../site/src/assets/img/pt/lab-layout.jpg)

## Tema e identidade

| Opção | Detalhe |
|---|---|
| Cores | Fundo, painel (cartões), texto e cor principal |
| Fonte | Arial, Segoe UI, Georgia ou Verdana |
| Cantos e sombra | Raio de 0 a 40 px; sombra liga/desliga |
| Logo da empresa | PNG, JPEG ou WebP até 8 MB, no topo |
| Fuso horário | Usado na hora da última atualização e na agenda (padrão `America/Sao_Paulo`) |
| Posição da atualização | Onde aparece "Atualizado em…" |

## Fundo e navegação (capa)

- Cada página aceita uma **imagem de fundo** (PNG, JPEG ou WebP, até 8 MB), por exemplo exportada do **Figma**. Os cartões ficam por cima e continuam editáveis.
- **Navegação entre páginas**: **+ Área clicável** desenha um retângulo invisível sobre um botão desenhado no fundo; ao clicar, o dashboard vai para outra página. Bom para capas e menus.

## Agenda de atualização

| Tipo | Como |
|---|---|
| Manual | Só no botão **Atualizar dashboard** |
| Por intervalo | A cada N minutos (mínimo 30) |
| Diária | Num horário |
| Semanal | Num horário, nos dias marcados |
| Mensal | Num dia do mês (dias que não existem no mês são pulados) |

A agenda roda **com a tela aberta** e usa a última publicação do analítico (lote a cada 20 s). Retomar a tela não recupera agendas perdidas.

## Modo apresentação / TV

O botão **Modo apresentação / TV** abre o dashboard em tela cheia, sem menus, com os botões das páginas no topo. Ideal para uma TV na operação. **Sair da apresentação** (ou **Esc**) volta.

> [!TIP]
> Para uma TV, use o layout livre pensado em 16:9 e prefira poucos cartões grandes por página. Em telas baixas (menos de ~900 px de altura), deixe no máximo duas linhas de gráficos por página para os eixos não ficarem apertados.

---

← Anterior: [Cartões, medidas e filtros](graficos-cartoes.md) · [Índice do manual](README.md) · Próximo: [Exemplo completo: laboratório de análises](graficos-exemplo-laboratorio.md) →
