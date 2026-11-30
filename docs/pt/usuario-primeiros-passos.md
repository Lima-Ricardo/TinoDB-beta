# Primeiros passos (para quem nunca usou um banco)

> 📘 **Leia no site:** [Primeiros passos (para quem nunca usou um banco)](https://lima-ricardo.github.io/TinoDB-beta/docs/pt/usuario-primeiros-passos.html) · [🇺🇸 English](../en/usuario-primeiros-passos.md)

*Explicado do zero, sem termos técnicos: o que é o TinoDB, como instalar no Windows e como entrar pela primeira vez. Siga na ordem, um passo de cada vez.*

## Antes de tudo: o que é isso?

Pense no TinoDB como um **armário muito organizado para informações**. Você guarda dados lá dentro (por exemplo, a lista de vendas da empresa) e depois pede respostas: "quanto vendemos por cliente?", "qual produto vende mais?".

Algumas palavras que você vai ver:

| Palavra | O que significa, em português simples |
|---|---|
| **Banco de dados** | O armário onde as informações ficam guardadas |
| **Tabela** | Uma "planilha" dentro do armário, com linhas e colunas |
| **Catálogo** | Uma gaveta do armário, com várias tabelas do mesmo assunto (ex.: `vendas`) |
| **Consulta** | Uma pergunta que você faz aos dados |
| **SQL** | O idioma usado para escrever perguntas. Você **não precisa** saber SQL para começar |
| **Interface** | A tela do TinoDB, que abre no seu navegador (Chrome, Edge…) |

## Passo 1: baixar

1. Abra a página de [download da beta](https://github.com/Lima-Ricardo/TinoDB-beta/releases/tag/v2.0.0-beta.1).
2. Clique no arquivo que termina em **`-windows-x64-instalador.exe`**.
3. Espere o download terminar (são cerca de 32 MB).

## Passo 2: instalar

1. Dê dois cliques no arquivo baixado.
2. Vai aparecer uma janela azul dizendo **"O Windows protegeu o computador"**. Isso acontece porque o programa ainda é novo e não tem "assinatura digital". Clique em **Mais informações** e depois em **Executar assim mesmo**.
3. O Windows pergunta se você permite que o programa faça alterações. Clique em **Sim**.
4. Na tela de opções, deixe marcado **Instalar como serviço**. Isso faz o TinoDB ligar sozinho quando o computador liga.
5. Clique em **Avançar** até **Concluir**.

> [!NOTE]
> Não sabe se pode instalar programas no computador da empresa? Pergunte ao time de TI antes. O TinoDB precisa de permissão de administrador para instalar.

## Passo 3: abrir a tela do TinoDB

1. Abra o navegador (Chrome, Edge ou Firefox).
2. Na barra de endereço, digite **`localhost:8467`** e aperte **Enter**.

"localhost" quer dizer "este computador": a tela do TinoDB está rodando na sua própria máquina.

![Tela de entrada do TinoDB](../../site/src/assets/img/pt/login.jpg)

## Passo 4: entrar

- **Se aparecer a tela de login** (como acima): digite o usuário e a senha que o responsável pelo TinoDB na sua empresa passou para você, e clique em **Entrar**.
- **Se abrir direto a tela principal**: o banco ainda não tem usuários (está em modo de teste). Tudo bem para experimentar.

> [!TIP]
> Se a sua conta tiver verificação em duas etapas (MFA), depois da senha o TinoDB pede o **código de 6 números** do aplicativo autenticador do seu celular (Google ou Microsoft Authenticator).

## Passo 5: dar uma olhada

Pronto, você está dentro. Agora:

1. Conheça cada parte da tela em [Conhecendo a interface](usuario-interface.md).
2. Traga os seus dados em [Importar uma planilha](usuario-importar.md).
3. Faça perguntas sem escrever SQL em [Consultar sem escrever SQL](usuario-consultar-sem-sql.md).

## Se algo der errado

| O que aconteceu | O que fazer |
|---|---|
| O navegador diz "não foi possível acessar o site" | O TinoDB não está ligado. Reinicie o computador ou peça ao responsável para verificar o serviço |
| Esqueci a senha | Peça ao administrador (DBA) para criar uma nova |
| "Usuário bloqueado" | Depois de 5 senhas erradas, a conta fica bloqueada por 15 minutos. Espere ou peça ao DBA para desbloquear |
| Qualquer outro problema | Veja [Minha conta, idioma e ajuda](usuario-conta-ajuda.md) |

---

← Anterior: [Do JSON à estrela em 10 minutos](inicio-rapido.md) · [Índice do manual](README.md) · Próximo: [Conhecendo a interface](usuario-interface.md) →
