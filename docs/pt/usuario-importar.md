# Importar uma planilha ou arquivo

> 📘 **Leia no site:** [Importar uma planilha ou arquivo](https://lima-ricardo.github.io/TinoDB-beta/docs/pt/usuario-importar.html) · [🇺🇸 English](../en/usuario-importar.md)

*Como trazer uma planilha do Excel, um CSV, um JSON ou um Parquet para o TinoDB pela tela, sem comandos, e como desfazer se importar errado.*

## O que dá para importar

| Tipo | Extensões |
|---|---|
| Excel e LibreOffice | `.xlsx`, `.xlsm`, `.xls`, `.xlsb`, `.ods` |
| Texto separado | `.csv`, `.txt`, `.tsv` |
| JSON | `.json` (uma lista) ou `.ndjson` / `.jsonl` (um por linha) |
| Parquet | `.parquet` |

Não há limite de tamanho: o arquivo vai ao servidor aos poucos, com barra de progresso.

## Passo a passo

1. **Arraste o arquivo** para qualquer lugar da janela do TinoDB (ou abra a aba **Importar** e clique na área tracejada).

![A aba Importar: arraste o arquivo para a área tracejada](../../site/src/assets/img/pt/importar.jpg)

2. **Confira a leitura.** O TinoDB descobre sozinho:
   - o **encoding** (os acentos). Se aparecer `Ã§` no lugar de `ç`, troque o encoding e a prévia muda na hora;
   - o **separador** (vírgula, ponto e vírgula, tabulação);
   - se a **primeira linha é cabeçalho** (os nomes das colunas);
   - no **Excel**: as abas da planilha e onde começa a tabela (ele pula títulos e linhas em branco).
3. **Números e datas no formato brasileiro.** Se a planilha tem `1.234,56` e `31/12/2026`, ajuste *Números* e *Datas* se a prévia não acertou.
4. **Escolha o destino:**
   - uma **tabela que já existe** (ele sugere a de mesmo nome do arquivo); ou
   - **criar uma tabela nova** a partir do arquivo. Escolha **dimensão** para cadastros (clientes, produtos) e informe a coluna que identifica cada linha (a chave), ou **fato** para movimento (vendas, pedidos).
5. **Confira as colunas.** Cada coluna do arquivo já vem ligada à coluna da tabela pelo nome (sem diferenciar maiúsculas e acentos: `Código` → `cod`). Dá para ignorar colunas.
6. Clique em **Importar**.

### Opções na hora de importar

| Opção | Para que serve |
|---|---|
| **Pular o que já existe** | Importou o mesmo arquivo de novo? Só as linhas novas entram (não duplica) |
| **Tudo ou nada** | Se uma linha tiver problema, nada é gravado (bom para cargas que precisam estar completas) |

Sem *tudo ou nada*, o que estiver certo entra e as linhas com problema vão para a **quarentena** com o motivo.

## Depois de importar

- **Ver os recusados** abre a quarentena: as linhas que não entraram e o porquê.
- **Abrir a tabela** mostra os dados importados.
- Se você importar de novo o **mesmo arquivo** para a mesma tabela, a tela avisa e pergunta o que fazer.

## Importei errado. E agora?

Em **Importações recentes**, clique em **Desfazer**. Tudo o que aquela importação gravou sai, e o que ela alterou volta a ser como era. Dá para desfazer por até 7 dias, desde que ninguém tenha mexido depois nos mesmos registros.

> [!NOTE]
> Para importar, você precisa ter permissão de modelar o catálogo (papel **ENGENHEIRO** ou **DBA**). Se o botão não funcionar, peça ao administrador.

> [!TIP]
> Quem prefere comandos faz o mesmo com o `COPY`. Veja [Importar e exportar arquivos](eng-copy.md).

---

← Anterior: [Conhecendo a interface](usuario-interface.md) · [Índice do manual](README.md) · Próximo: [Consultar sem escrever SQL](usuario-consultar-sem-sql.md) →
