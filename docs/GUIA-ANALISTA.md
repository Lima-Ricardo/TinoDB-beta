# Guia do analista

Para quem quer **chegar aos números**: importar planilhas, consultar,
fazer gráficos e ligar o Power BI. Não precisa saber SQL para começar.

## A interface (http://localhost:8467)
| Aba | Para quê |
|---|---|
| **Consultas** | Editor SQL com abas, explorador de tabelas à esquerda, resultado embaixo |
| **Painel** | Os gráficos que você fixou, sempre com os dados atuais |
| **Importar** | Trazer CSV, Excel, JSON ou Parquet |

Atalhos: **Ctrl+Enter** executa · **Ctrl+K** procura tabela, consulta salva
ou ação · **Ctrl+S** salva a consulta.

## Importar uma planilha
1. Arraste o arquivo para qualquer lugar da janela (ou aba *Importar*).
2. **Excel:** escolha a aba; o cabeçalho é encontrado sozinho (título e
   linhas em branco acima dele são pulados; ajuste em *Linhas antes do
   cabeçalho*). **CSV:** separador e acentos são detectados.
3. Datas e números no formato brasileiro (`31/12/2026`, `1.234,56`):
   ajuste *Números* e *Datas* se a prévia não acertou.
4. Destino: uma tabela que já existe ou **criar tabela nova** (escolha
   *dimensão* para cadastros, com uma chave, e *fato* para movimento).
5. **Importar.** O que estiver errado vai para a quarentena com a linha e o
   motivo; o resto entra. Importou o arquivo errado? Em *Importações
   recentes*, **Desfazer**.

## Consultar sem escrever SQL: **Construir**
1. Botão **Construir** (ou Ctrl+K → *Construtor visual*).
2. Escolha a tabela de movimento (ex.: `vendas.fatos.itens`).
3. Clique nos campos que quer ver (dela e dos cadastros ligados, como
   cidade do cliente ou descrição do produto). **Σ** soma um valor.
4. Filtros, ordem e limite, se quiser. O SQL aparece embaixo: **Executar**.

## Ver como gráfico e fixar no Painel
No resultado, troque **Tabela → Gráfico**: barras, linhas ou pizza, com o
eixo e os valores sugeridos. **Fixar no painel** salva a consulta com o
gráfico; o **Painel** roda todas de novo ao abrir (e a cada 1, 5 ou 15 min,
se escolher).

## A grade do resultado
- Clique no cabeçalho para ordenar; arraste a borda para alargar.
- Clique numa célula: setas andam, **Ctrl+C** copia, **Enter** mostra o
  valor inteiro. O rodapé resume a coluna (soma, média, mínimo, máximo).
- **Copiar**, **CSV** e **Excel** levam o que está na tela.

## SQL que vale a pena saber
```sql
SELECT cidade, SUM(valor) AS receita          -- o GROUP BY é automático
FROM vendas.fatos.itens f
JOIN vendas.cadastro.clientes c ON f.cliente_id = c.cliente_id
WHERE data >= '2026-01-01'
ORDER BY receita DESC

SELECT nome FROM vendas.cadastro.clientes ORDER BY nome COLLATE "pt-BR"   -- ordem do dicionário
SELECT * FROM vendas.cadastro.produtos WHERE MATCH (descricao) AGAINST ('fermento lacteo')
SELECT * FROM vendas.cadastro.produtos AS OF '2026-10-01 18:00'          -- como estava (hora em UTC; ou AS OF 2 HOURS AGO)
```
Os dados das consultas são do último lote (a cada 20 s); o rodapé avisa.

## Power BI
1. *Obter dados → Banco de dados PostgreSQL*.
2. Servidor `localhost:8466` (ou o nome do servidor que o DBA passar) ·
   banco = o catálogo (ex.: `vendas`) · modo **Importar**.
3. Credenciais *Básico*: seu usuário e senha do TinoDB (com MFA ligado:
   `senha:123456`, o código no fim).
4. Selecione as tabelas: **a estrela já vem montada** (os relacionamentos
   saem das chaves). Para já sair com as medidas em DAX e o calendário marcado, peça o
   modelo pronto: `EXPORT CATALOG vendas TO POWERBI 'C:\projetos\vendas.pbip'`
   (quem modela o catálogo gera; você abre o `.pbip` no Power BI).

## Excel
- Rápido: rode a consulta e clique em **Excel** no resultado.
- Ligado ao banco: *Dados → Obter dados → Banco de dados PostgreSQL* (mesmo
  servidor e credenciais do Power BI).
