# Power BI

> 📘 **Leia no site:** [Power BI](https://lima-ricardo.github.io/TinoDB-beta/docs/pt/analista-power-bi.html) · [🇺🇸 English](../en/analista-power-bi.md)

*Conectar o Power BI ao TinoDB pelo conector PostgreSQL nativo, com a estrela montada sozinha, TLS, MFA e o modelo pronto em TMDL com medidas em DAX.*

## Conectar

1. No Power BI Desktop: **Obter dados → Banco de dados PostgreSQL**.
2. **Servidor:** `localhost:8466` (ou o nome do servidor que o DBA passar, ex.: `bd.empresa.local:8466`).
3. **Banco de dados:** o **catálogo** (ex.: `vendas`).
4. **Modo:** **Importar** (o DirectQuery ainda não foi testado nesta beta).
5. **Credenciais:** *Banco de dados* (Básico) com o usuário e a senha do TinoDB. Com MFA ligado: `senha:123456` (o código no fim). Sem usuários cadastrados, qualquer usuário e senha.
6. Selecione as tabelas e clique em **Carregar**.

## Como o TinoDB aparece no Power BI

| No TinoDB | No Power BI |
|---|---|
| Catálogo (`vendas`) | Banco de dados |
| Seção (`cadastro`, `fatos`) | Esquema |
| `PRIMARY KEY` das dimensões e `_linha` das fatos | Chaves primárias |
| `REF` ou campo da fato com o mesmo nome da chave de uma dimensão | **Relacionamento 1 para muitos** |
| `DATE` / `DECIMAL` / `INT` | Data / Número decimal / Número inteiro |
| `COMMENT ON` | Descrição da tabela, coluna ou medida |
| MVW e VIEW | Tabelas comuns |

**Resultado:** o Power BI cria os relacionamentos e monta a estrela na exibição de Modelo **sem configuração manual**.

## Conexão criptografada (TLS)

O conector tem TLS: a opção "Usar a conexão criptografada" pode ficar marcada. Na primeira abertura, o TinoDB cria uma **autoridade certificadora local**. Para o Windows confiar nela, uma vez, **no seu usuário** (não precisa de administrador):

```powershell
# instalado como serviço (instalador)
certutil -user -addstore Root C:\ProgramData\TinoDB\dados\tls\ca.crt
```

No modo portátil, o `ca.crt` fica na pasta `tls` dentro da pasta de dados (`tino config` mostra qual é). Com certificado da empresa, o DBA configura `tls.certificado` e `tls.chave` (veja [Rede e TLS](dba-rede-tls.md)).

## Modelo pronto: exportação TMDL

```sql
EXPORT CATALOG vendas TO POWERBI 'C:\projetos\vendas.pbip'
```

Gera um projeto do Power BI (`.pbip`) com o **modelo semântico em TMDL**: as tabelas do catálogo (fatos, dimensões, calendário e MVWs) lendo o TinoDB pelo conector, os tipos, os relacionamentos (`REF`, nomes iguais à chave e o calendário marcado como tabela de datas) e as **medidas em DAX**:

| Medida no TinoDB | DAX gerado |
|---|---|
| `SUM(valor)` | `SUM('itens'[valor])` |
| `SUM(qtd * valor_unitario)` | `SUMX('itens', 'itens'[qtd] * 'itens'[valor_unitario])` |
| `COUNT(DISTINCT pedido_id)` | `DISTINCTCOUNT('itens'[pedido_id])` |
| `receita / pedidos` | `DIVIDE([receita], [pedidos])` |
| `PERCENT OF TOTAL(receita)` | `DIVIDE([receita], CALCULATE([receita], ALL('itens'))) * 100` |
| `COUNT(CASE WHEN status = 'c' THEN 1 END)` | `COUNTX('itens', IF('itens'[status] = "c", 1, BLANK()))` |

- Uma fórmula sem tradução exata (ex.: `MEDIAN`) **fica de fora com aviso**, nunca vira um DAX errado; para ela, use uma MVW.
- Reexportar troca só o modelo: os visuais do relatório nunca são sobrescritos.
- Quem gera é quem modela o catálogo; o analista abre o `.pbip` no Power BI Desktop.

## Boas práticas

- Atualização agendada no serviço do Power BI: use uma **conta de serviço sem MFA**, com papel `LEITOR`.
- Fatos muito grandes: aponte os relatórios para MVWs agregadas.
- Segurança por linha (`RLS BY`) do TinoDB vale também no Power BI: cada usuário só recebe as linhas dele.

---

← Anterior: [Construtor visual em fluxo](analista-construtor-fluxo.md) · [Índice do manual](README.md) · Próximo: [Excel e outras ferramentas](analista-excel-ferramentas.md) →
