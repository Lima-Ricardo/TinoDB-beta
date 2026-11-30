# Views e views materializadas

> 📘 **Leia no site:** [Views e views materializadas](https://lima-ricardo.github.io/TinoDB-beta/docs/pt/analista-views.html) · [🇺🇸 English](../en/analista-views.md)

*CREATE VIEW guarda só a consulta (sempre sobre os dados atuais); CREATE MVW guarda o resultado pronto e recalcula sozinha a cada lote, inclusive de forma incremental.*

## Qual usar

| | `VIEW` (comum) | `MVW` (materializada) |
|---|---|---|
| Guarda | Só a consulta | O resultado pronto |
| Custo de cada leitura | Roda a consulta inteira | Lê o resultado |
| Atualização | Sempre atual | Recalculada a cada lote quando a origem muda |
| Bom para | Migrar SQL de outros bancos, atalhos, camadas simples | Relatórios pesados, Excel, painéis com muitos usuários |

## `CREATE VIEW`

```sql
CREATE VIEW vendas.cadastro.clientes_ativos AS
  SELECT * FROM vendas.cadastro.clientes WHERE ativo
CREATE OR REPLACE VIEW vendas.cadastro.ativos_sp AS
  SELECT cod, nome FROM vendas.cadastro.clientes_ativos WHERE uf = 'SP'
DROP VIEW vendas.cadastro.clientes_ativos CASCADE     -- leva junto o que depende dela
UNDROP VIEW vendas.cadastro.clientes_ativos
SHOW CREATE VIEW vendas.cadastro.ativos_sp
```

- Uma view pode usar outra; ciclo (A usa B, B usa A) é recusado. Consulta que não funciona é recusada sem guardar nada.
- Aparece para as ferramentas de BI e no `SHOW TABLES`; entra no backup, no `CLONE` e na lixeira.
- **Permissão:** criar, quem modela o catálogo; ler, quem pode ler as tabelas de origem.

## `CREATE MVW`

```sql
CREATE MVW vendas.gold.receita_mensal INCREMENTAL BY ano_mes AS
SELECT c.ano_mes, c.nome_mes, f.status, receita            -- medidas e GROUP BY automático valem aqui
FROM vendas.fatos.itens f JOIN vendas.calendario.datas c ON f.data = c.data

CREATE OR REPLACE MVW vendas.gold.receita_mensal AS ...    -- troca a consulta
REFRESH MVW vendas.gold.receita_mensal [FULL]              -- recalcula agora
DROP MVW [IF EXISTS] vendas.gold.receita_mensal [CASCADE]
UNDROP MVW vendas.gold.receita_mensal
SHOW CREATE MVW vendas.gold.receita_mensal
```

| Regra | Comportamento |
|---|---|
| Recálculo | No lote, só quando alguma origem mudou; uma MVW pode ler outra criada antes |
| `INCREMENTAL BY coluna` | Mantém as linhas antes do último valor da coluna e recalcula daí em diante (ideal para fatos). Registro atrasado, com data anterior, entra com `REFRESH MVW … FULL` |
| Coluna × medida com o mesmo nome | A coluna vence, dentro do `SELECT` que lê a tabela dela |
| `DROP TABLE` de origem | Recusado se alguma MVW lê a tabela; `CASCADE` apaga as MVWs junto |
| Renomear | As MVWs acompanham (nome e consulta) |
| Reabrir o banco | As MVWs são recalculadas |
| Power BI e Excel | A MVW aparece como uma tabela comum |

> [!TIP]
> Muitos painéis ao vivo sobre uma fato grande? Crie uma MVW agregada (por dia, por cliente) e aponte os painéis para ela. A consulta pesada roda uma vez por lote, não uma vez por usuário.

---

← Anterior: [Medidas e calendário automático](analista-medidas-calendario.md) · [Índice do manual](README.md) · Próximo: [Construtor visual em fluxo](analista-construtor-fluxo.md) →
