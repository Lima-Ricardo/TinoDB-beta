# Importar e exportar arquivos (COPY)

> 📘 **Leia no site:** [Importar e exportar arquivos (COPY)](https://lima-ricardo.github.io/TinoDB-beta/docs/pt/eng-copy.html) · [🇺🇸 English](../en/eng-copy.md)

*COPY importa CSV, TSV, Excel, JSON e Parquet pela gravação normal (com regras e quarentena) e exporta tabelas ou consultas; encodings, formatos brasileiros, reimportação sem duplicar, tudo ou nada e UNDO IMPORT.*

## Importar

```sql
COPY vendas.cadastro.clientes FROM 'C:\dados\clientes.csv' WITH (HEADER, DELIMITER ';')
COPY vendas.fatos.itens FROM 'C:\dados\itens.parquet'
COPY vendas.fatos.vendas FROM 'C:\dados\Vendas 2026.xlsx' WITH (SHEET 'Março', SKIP_ROWS 3)
COPY ingestao.api.eventos FROM 'C:\dados\eventos.json'                -- lista JSON ou um JSON por linha
COPY vendas.cadastro.clientes FROM 'C:\dados\sa1.csv' WITH (DELIMITER ';', ENCODING 'latin1')
COPY vendas.cadastro.clientes (cod, nome, IGNORE, cidade) FROM 'C:\dados\sem_cabecalho.txt' WITH (HEADER FALSE, ENCODING 'CP850')
COPY vendas.fatos.itens FROM 'C:\dados\itens.csv' WITH (ON_ERROR stop)              -- tudo ou nada
COPY vendas.fatos.itens FROM 'C:\dados\itens.csv' WITH (SKIP_EXISTING)              -- só o que ainda não está na tabela
COPY vendas.fatos.itens FROM 'C:\dados\itens.csv' WITH (SKIP_EXISTING ON (pedido, item))
COPY vendas.cadastro.produtos FROM 'C:\dados\produtos.csv' WITH (DELIMITER ';', DECIMAL ',', DATEFORMAT 'DD/MM/YYYY')
SHOW ENCODINGS
```

O caminho é **no servidor** (onde o TinoDB roda). Para enviar do seu computador, use a aba **Importar** ([Importar uma planilha](usuario-importar.md)).

## Opções

| Opção | Faz |
|---|---|
| `FORMAT csv \| tsv \| parquet \| json \| excel` | Força o formato (sem ela, vale a extensão: `.csv`/`.txt`, `.tsv`, `.parquet`, `.json`/`.ndjson`/`.jsonl`, `.xlsx`/`.xlsm`/`.xls`/`.xlsb`, `.ods`) |
| `HEADER [TRUE \| FALSE]` | Primeira linha é cabeçalho (padrão: sim) |
| `DELIMITER ';'` | Separador do CSV |
| `ENCODING '…'` | Encoding de entrada/saída (sem ele, detecta e avisa qual usou) |
| `DECIMAL ','` | Lê `1.234,56` e `R$ 10,5` |
| `DATEFORMAT 'DD/MM/YYYY'` | Lê datas no formato informado (`DD`, `MM`, `YYYY`, `YY`, `HH24`, `MI`, `SS`, qualquer separador) |
| `SHEET 'nome'` | Aba do Excel (padrão: a primeira) |
| `SKIP_ROWS n` | Pula título e linhas acima do cabeçalho do Excel |
| `ON_ERROR ignore` (padrão) | O que está certo entra; o resto vai para a quarentena com a linha e o motivo |
| `ON_ERROR stop` | Tudo ou nada: confere o arquivo inteiro e, se algo falhar, nada é gravado (até 100 mil registros e 64 MiB) |
| `SKIP_EXISTING [ON (colunas)]` | Só grava linhas que ainda não estão na tabela nem repetidas no arquivo |
| Lista de colunas e `IGNORE` | `COPY t (a, b, IGNORE, c)`: ordem das colunas do arquivo, renomeia cabeçalhos, pula colunas |

## Detalhes importantes

- **Colunas sem cabeçalho:** diga as colunas na ordem; sem a lista, o TinoDB recusa e mostra o comando certo (nunca adivinha).
- **Tipos:** cada valor vira o tipo declarado (`sim`/`true` → `TRUE`, datas, decimais). Coluna `STRING` continua texto (CEP com zero à esquerda). Colunas não declaradas: números e booleanos viram número e booleano.
- **Encodings:** todos os do padrão web (UTF-8, UTF-16, Windows-1250 a 1258, ISO-8859-1 a 16, KOI8, Shift_JIS, GBK, Big5…) e páginas do DOS (`CP850`, `CP437`); `latin1` = `windows-1252`.
- **Excel:** número e data vêm com o tipo da planilha; célula com erro (`#DIV/0!`) vai para a quarentena com a célula (`C7`); coluna sem nome ou nome repetido é recusada com a posição. A planilha é lida inteira na memória: arquivos de centenas de MB, prefira CSV.
- **Data inexistente** (31/02) vai para a quarentena.
- **Gravação normal:** passa por tipos, regras, idempotência, `PARSE` e `EMIT`, em lotes, sem carregar o arquivo inteiro na memória (exceto Excel).

## Registro das importações e `UNDO IMPORT`

Cada `COPY … FROM` registra em **`sys.log.importacoes`**: quem, quando, arquivo, tabela, tamanho, encoding, lidos, gravados, pulados, recusados, duração e o **SHA-256** do arquivo. Importar de novo o mesmo arquivo na mesma tabela mostra um aviso.

```sql
SELECT * FROM sys.log.importacoes ORDER BY quando DESC
UNDO IMPORT LAST                 -- desfaz a sua última importação
UNDO IMPORT '3f2a9c1e'           -- pelo id (bastam os 8 primeiros caracteres)
```

O `UNDO IMPORT` tira o que a importação gravou e devolve o que ela alterou, **inclusive nas tabelas das regras**. Recusa se outra gravação mexeu depois nesses registros. Vale por 7 dias.

## Exportar

```sql
COPY vendas.fatos.itens TO 'C:\exporta\itens.parquet'
COPY (SELECT cliente_id, SUM(valor) FROM vendas.fatos.itens GROUP BY cliente_id) TO 'C:\exporta\resumo.csv' WITH (DELIMITER ';')
COPY vendas.cadastro.clientes TO 'C:\exporta\clientes.csv' WITH (ENCODING 'windows-1252')   -- para sistemas antigos
```

Grava um arquivo só (de uma tabela ou de qualquer `SELECT`, com medidas, `DEDUPE`, `AS OF`…) e não sobrescreve arquivo existente. Caractere que não existe no encoding de destino sai como `?` e é contado.

**Permissão:** importar, quem modela o catálogo; exportar (gravar no disco do servidor), só o DBA.

---

← Anterior: [Eventos de negócio: EMIT, BALANCE e CANCEL](eng-eventos.md) · [Índice do manual](README.md) · Próximo: [Mudar estrutura e regras (ALTER)](eng-alter.md) →
