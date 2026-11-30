# Power BI

> 📘 **Read on the website:** [Power BI](https://lima-ricardo.github.io/TinoDB-beta/docs/en/analista-power-bi.html) · [🇧🇷 Português](../pt/analista-power-bi.md)

*Connect Power BI to TinoDB through the native PostgreSQL connector, with the star schema built automatically, TLS, MFA and a ready-made TMDL model with DAX measures.*

## Connect

1. In Power BI Desktop: **Get data → PostgreSQL database**.
2. **Server:** `localhost:8466` (or the server name your DBA gives you, e.g. `db.company.local:8466`).
3. **Database:** the **catalog** (e.g. `vendas`).
4. **Mode:** **Import** (DirectQuery has not been tested in this beta).
5. **Credentials:** *Database* (Basic) with your TinoDB username and password. With MFA on: `password:123456` (the code at the end). With no users registered, any username and password.
6. Select the tables and click **Load**.

## How TinoDB looks in Power BI

| In TinoDB | In Power BI |
|---|---|
| Catalog (`vendas`) | Database |
| Section (`cadastro`, `fatos`) | Schema |
| Dimension `PRIMARY KEY` and fact `_linha` | Primary keys |
| `REF`, or a fact field named like a dimension's key | **One-to-many relationship** |
| `DATE` / `DECIMAL` / `INT` | Date / Decimal number / Whole number |
| `COMMENT ON` | Table, column or measure description |
| MVW and VIEW | Regular tables |

**Result:** Power BI creates the relationships and builds the star in Model view **with no manual setup**.

## Encrypted connection (TLS)

The connector supports TLS: "Use encrypted connection" can stay ticked. On first start, TinoDB creates a **local certificate authority**. To make Windows trust it, once, **for your user** (no administrator needed):

```powershell
# installed as a service (installer)
certutil -user -addstore Root C:\ProgramData\TinoDB\dados\tls\ca.crt
```

In portable mode, `ca.crt` is in the `tls` folder inside the data folder (`tino config` shows which). With a company certificate, the DBA sets `tls.certificado` and `tls.chave` (see [Network and TLS](dba-rede-tls.md)).

## Ready-made model: TMDL export

```sql
EXPORT CATALOG vendas TO POWERBI 'C:\projects\vendas.pbip'
```

Generates a Power BI project (`.pbip`) with the **semantic model in TMDL**: the catalog's tables (facts, dimensions, calendar and MVWs) reading TinoDB through the connector, column types, relationships (`REF`, names matching the key, and the calendar marked as a date table) and **DAX measures**:

| Measure in TinoDB | Generated DAX |
|---|---|
| `SUM(valor)` | `SUM('itens'[valor])` |
| `SUM(qtd * valor_unitario)` | `SUMX('itens', 'itens'[qtd] * 'itens'[valor_unitario])` |
| `COUNT(DISTINCT pedido_id)` | `DISTINCTCOUNT('itens'[pedido_id])` |
| `receita / pedidos` | `DIVIDE([receita], [pedidos])` |
| `PERCENT OF TOTAL(receita)` | `DIVIDE([receita], CALCULATE([receita], ALL('itens'))) * 100` |
| `COUNT(CASE WHEN status = 'c' THEN 1 END)` | `COUNTX('itens', IF('itens'[status] = "c", 1, BLANK()))` |

- A formula without an exact translation (e.g. `MEDIAN`) **is left out with a warning**, never turned into wrong DAX; use an MVW for it.
- Re-exporting replaces only the model: the report visuals are never overwritten.
- The catalog's modeler generates it; the analyst opens the `.pbip` in Power BI Desktop.

## Good practices

- Scheduled refresh in the Power BI service: use a **service account without MFA**, with the `LEITOR` (reader) role.
- Very large facts: point reports at aggregated MVWs.
- TinoDB's row-level security (`RLS BY`) also applies in Power BI: each user receives only their rows.

---

← Previous: [Visual flow builder](analista-construtor-fluxo.md) · [Docs contents](README.md) · Next: [Excel and other tools](analista-excel-ferramentas.md) →
