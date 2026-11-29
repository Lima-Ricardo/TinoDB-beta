# TinoDB beta: comece aqui

**O TinoDB grava como NoSQL e consulta como estrela.** Sistemas e APIs mandam
JSON do jeito que já mandam; o TinoDB guarda na hora, separa o cadastro
(dimensões) do movimento (fatos) pelas regras que você escreve uma vez, e o
Power BI, o Excel ou o SQL encontram tudo pronto, já relacionado.

## Em 5 minutos
1. **Instale** ([página de downloads](https://github.com/Lima-Ricardo/TinoDB-beta/releases)):
   - Windows: rode o instalador `tinodb-…-instalador.exe` e marque *Instalar como serviço*.
   - Linux: `sudo apt install ./tinodb_…_amd64.deb` (ou `dnf install …rpm`).
2. **Abra a interface:** http://localhost:8467
3. **Importe um arquivo:** arraste um CSV ou uma planilha do Excel para a
   janela, confira a prévia, escolha *criar tabela nova* e clique em **Importar**.
4. **Consulte:** aba *Consultas*, botão **Construir** (sem escrever SQL), ou
   escreva o SQL e aperte **Ctrl+Enter**. **Ctrl+K** procura qualquer coisa.
5. **Conecte o Power BI:** *Obter dados → Banco de dados PostgreSQL*,
   servidor `localhost:8466`, banco = o catálogo.

## Qual guia é o seu
| Você… | Guia |
|---|---|
| analisa dados, monta relatórios, usa Excel e Power BI | [GUIA-ANALISTA.md](GUIA-ANALISTA.md) |
| instala, protege, faz backup e cuida do servidor | [GUIA-DBA.md](GUIA-DBA.md) |
| integra sistemas, grava pela API, modela as regras | [GUIA-DESENVOLVEDOR.md](GUIA-DESENVOLVEDOR.md) |

Antes de pôr dados importantes: leia as [limitações conhecidas](LIMITACOES.md)
e o [aviso da beta](../README.md#aviso-da-beta).

## Achou um problema?
1. Rode `tino diagnostico` (gera um arquivo sem senhas nem dados).
2. Abra uma [issue](https://github.com/Lima-Ricardo/TinoDB-beta/issues/new/choose) com o que fez, o que esperava, o
   que aconteceu e o arquivo do diagnóstico.

A referência completa de comandos está em [REFERENCIA.md](REFERENCIA.md).
