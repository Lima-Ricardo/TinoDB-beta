# Variáveis, funções e gatilhos

> 📘 **Leia no site:** [Variáveis, funções e gatilhos](https://lima-ricardo.github.io/TinoDB-beta/docs/pt/dev-funcoes-gatilhos.html) · [🇺🇸 English](../en/dev-funcoes-gatilhos.md)

*DECLARE para variáveis de script, DECLARE FUNCTION para funções guardadas no banco e TRIGGER para disparar funções em INSERT, UPDATE, DELETE e LOGIN.*

## Variáveis de script

Valem até o fim do texto executado (no terminal ou na interface):

```sql
DECLARE @inicio DATE = '2026-06-01'
DECLARE @minimo INT = 5
SET @minimo = @minimo * 2
SELECT COUNT(*) FROM vendas.fatos.itens WHERE data >= @inicio AND qtd >= @minimo
```

## Funções guardadas no banco

Uma instrução por linha, terminando em `END`:

```sql
DECLARE FUNCTION vendas.fatos.faixa(valor DECIMAL) RETURNS STRING AS
  IF valor >= 1000 THEN RETURN 'alto'
  SET @dobro = valor * 2                -- variável local
  IF @dobro >= 200 THEN RETURN 'médio'
  RETURN 'baixo'
END

SELECT pedido_id, @vendas.fatos.faixa(valor) AS faixa FROM vendas.fatos.itens
SELECT @vendas.fatos.faixa(valor) AS faixa, COUNT(*) FROM vendas.fatos.itens GROUP BY @vendas.fatos.faixa(valor)
```

| Item | Detalhe |
|---|---|
| Instruções | `IF condição THEN instrução`, `SET @local = expressão`, `INSERT INTO c.s.t (campos) VALUES (valores)`, `RETURN expressão` |
| Expressões | As do `CHECK`, com os parâmetros por nome (`valor` ou `@valor`) e chamadas a outras funções (`@c.s.outra(x)`) |
| `RETURNS` | Tipo devolvido (`STRING` se omitido) |
| Trocar | `DECLARE OR REPLACE FUNCTION …` |
| Funções com `INSERT` | Gravam dados: só rodam por gatilho (numa consulta, são recusadas) |
| Comandos | `SHOW FUNCTIONS`, `SHOW CREATE FUNCTION c.s.f`, `DROP FUNCTION c.s.f` (recusado se um gatilho usa), `UNDROP FUNCTION c.s.f` |

## Gatilhos: `TRIGGER`

A palavra `TRIGGER` liga um evento a uma função:

```sql
DECLARE FUNCTION vendas.fatos.avisar(produto STRING, qtd INT) AS
  INSERT INTO vendas.fatos.avisos (msg, qtd) VALUES (CONCAT('pedido grande de ', produto), qtd)
  RETURN 1
END
TRIGGER @vendas.fatos.avisar(produto_id, qtd) ON INSERT INTO vendas.fatos.itens WHEN qtd > 100

TRIGGER @auditoria.log.registrar(usuario, origem) ON LOGIN       -- também ON UPDATE OF t, ON DELETE FROM t
SHOW TRIGGERS
DROP TRIGGER @vendas.fatos.avisar ON INSERT INTO vendas.fatos.itens
```

| Regra | Comportamento |
|---|---|
| Disparo | Um por registro; os argumentos são expressões sobre o registro (no `UPDATE`, o novo; no `DELETE`, o apagado; no `LOGIN`, `usuario`, `origem` e `quando`). `WHEN` filtra |
| Origens | Disparam também por `COPY` e `MERGE`. O que a função grava pode disparar outros gatilhos, até 16 níveis |
| Falha | Não desfaz a gravação que disparou: aparece na mensagem e vai para `sys.log.historico` |
| Gravações atômicas | `COPY … ON_ERROR stop` e `MERGE` recusam tabelas com gatilho `ON INSERT` (os efeitos do gatilho ainda não podem ser desfeitos juntos) |
| Permissão | Função: quem modela o catálogo. Gatilho de tabela: quem modela o catálogo dela. `ON LOGIN`: só o DBA |

---

← Anterior: [Alterar, apagar e sincronizar dados](dev-alterar.md) · [Índice do manual](README.md) · Próximo: [Erros, transações e cancelamento](dev-erros-transacoes.md) →
