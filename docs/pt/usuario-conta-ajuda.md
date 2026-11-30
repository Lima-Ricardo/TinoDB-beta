# Minha conta, idioma e ajuda

> 📘 **Leia no site:** [Minha conta, idioma e ajuda](https://lima-ricardo.github.io/TinoDB-beta/docs/pt/usuario-conta-ajuda.html) · [🇺🇸 English](../en/usuario-conta-ajuda.md)

*Trocar a senha, ligar a verificação em duas etapas, mudar o idioma e o tema, sair, e o que fazer quando algo não funciona.*

## O menu do seu perfil

Clique no ícone de pessoa no canto superior direito.

![O menu do perfil: conta, tema, idioma e sair](../../site/src/assets/img/pt/menu.jpg)

| Opção | O que faz |
|---|---|
| **Minha conta** | Trocar a sua senha e ligar a verificação em duas etapas (MFA) com QR code |
| **Tema escuro / claro** | Muda as cores da tela; a escolha é lembrada |
| **Idioma** | **Português** ou **English**; a tela inteira muda na hora |
| **Sair** | Encerra a sessão |

## Trocar a senha

1. **Minha conta**.
2. Digite a senha nova: pelo menos **8 caracteres**, misturando letras com números ou símbolos.
3. Confirme.

## Verificação em duas etapas (MFA)

É uma proteção extra: além da senha, o TinoDB pede um código de 6 números que muda a cada 30 segundos.

1. Instale no celular o **Google Authenticator** ou o **Microsoft Authenticator**.
2. Em **Minha conta**, clique em ligar o MFA. Aparece um **QR code**.
3. No aplicativo, toque em **+** e aponte a câmera para o QR code.
4. Digite o código de 6 números que aparece no aplicativo para confirmar.

Daí em diante, o login pede o código depois da senha. No Power BI e em outras ferramentas, a senha vai com o código no fim: `minhasenha:123456`.

## Ajuda dentro da tela

O botão **?** no topo abre o **guia** da própria interface, com explicações de cada parte e um modelo para relatar problemas (sem dados nem senhas).

## Quando algo não funciona

1. Anote o que você fez, o que esperava e o que apareceu (um print ajuda).
2. Peça ao responsável pelo TinoDB para rodar `tino diagnostico` (gera um relatório **sem** senhas nem dados).
3. Abra uma [issue](https://github.com/Lima-Ricardo/TinoDB-beta/issues/new/choose) com essas informações.

> [!WARNING]
> O repositório de issues é público. Nunca cole senhas, dados de clientes ou informações confidenciais.

## Perguntas frequentes

| Pergunta | Resposta |
|---|---|
| Os dados que gravei não aparecem | As consultas mostram o último lote (a cada 20 s). Espere alguns segundos ou rode `REFRESH` |
| Não vejo um catálogo | Você só vê o que tem permissão. Peça acesso ao DBA |
| O botão Importar não funciona | Importar exige permissão de modelar o catálogo |
| O resultado parou em 5.000 linhas | A tela mostra até 5.000. Para mais, use o Power BI, o Excel ligado ao banco ou peça um `COPY` ao DBA |
| Apaguei uma tabela sem querer | O DBA pode trazer de volta por 7 dias com `UNDROP` |

---

← Anterior: [Gráficos, painel e dashboards](usuario-graficos-dashboards.md) · [Índice do manual](README.md) · Próximo: [Visualização nativa: visão geral](graficos-visao-geral.md) →
