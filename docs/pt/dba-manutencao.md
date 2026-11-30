# Lixeira e manutenção

> 📘 **Leia no site:** [Lixeira e manutenção](https://lima-ricardo.github.io/TinoDB-beta/docs/pt/dba-manutencao.html) · [🇺🇸 English](../en/dba-manutencao.md)

*A lixeira com UNDROP, VACUUM, OPTIMIZE e SHOW STORAGE, e como apagar dados pessoais de vez para atender a LGPD.*

## Lixeira: `UNDROP`

Nenhum `DROP` apaga na hora: o objeto vai para a lixeira, com os registros.

```sql
DROP TABLE vendas.fatos.itens CASCADE
-- tabela vendas.fatos.itens apagada; 1 regra(s) PARSE removida(s); 1 MVW(s) apagada(s)
--   (pode ser desfeito com UNDROP TABLE vendas.fatos.itens por 7 dia(s))

SHOW DROPPED
UNDROP TABLE vendas.fatos.itens      -- volta com a regra e a MVW que saíram junto
UNDROP SECTION vendas.fatos
UNDROP CATALOG vendas
UNDROP MEASURE vendas.fatos.receita
UNDROP MVW vendas.fatos.resumo
UNDROP VIEW vendas.cadastro.ativos
UNDROP FUNCTION vendas.fatos.faixa
```

| Regra | Comportamento |
|---|---|
| Grupo | Desfazer um `DROP … CASCADE` traz tudo o que saiu naquele comando |
| Nada pela metade | Se já existe outro objeto com o mesmo nome, recusa e explica |
| Mais recente | Se o mesmo nome foi apagado mais de uma vez, volta o mais recente |
| Prazo | 7 dias (`TINO_LIXEIRA_DIAS`); depois, o lote (uma vez por hora) ou o `VACUUM` apagam de vez |
| Permissão | Quem podia apagar pode desfazer; seção e catálogo, só o DBA |

Pela interface: **Administração → Lixeira** (botão **Desfazer**).

## `SHOW STORAGE`, `VACUUM`, `OPTIMIZE`

```sql
SHOW STORAGE                                   -- todas as tabelas (DBA)
SHOW STORAGE CATALOG vendas                    -- ou SECTION vendas.loja, ou uma tabela

VACUUM DRY RUN                                 -- só mostra o que seria apagado
VACUUM                                         -- banco inteiro
VACUUM CATALOG vendas                          -- ou SECTION, ou uma tabela
VACUUM RETAIN 2 DAYS                           -- prazo diferente para a lixeira e o histórico
VACUUM RETAIN 0 DAYS                           -- esvazia lixeira e histórico de TODAS as tabelas

OPTIMIZE vendas.fatos.itens ORDER BY (data)    -- veja Banco como código e otimização
```

| Comando | O que faz | Quem |
|---|---|---|
| `SHOW STORAGE` | Por tabela e MVW: tipo, linhas, arquivos, tamanho no analítico e no motor de gravação, ordenação | Leitor do catálogo; sem alcance, o DBA |
| `VACUUM` | Apaga do analítico o que ninguém usa (versões antigas, sobras, temporários), compacta o motor de gravação e remove espaços de tabela sem dono. Trava o lote enquanto roda | DBA |
| `OPTIMIZE` | Junta os arquivos da tabela num só e compacta o motor de gravação | Engenheiro; banco inteiro, DBA |

![Armazenamento por tabela, com VACUUM e OPTIMIZE](../../site/src/assets/img/pt/armazenamento.jpg)

Na 2.0, o motor de gravação comprime com **ZSTD** os dados já compactados: depois de um `VACUUM` ou `OPTIMIZE`, o espaço do motor de gravação cai bastante (−42% medido em pedidos de API).

## Dados pessoais (LGPD): apagar de vez

O `DELETE` tira o registro das consultas, mas ele continua 7 dias no registro de alterações (para `AS OF` e `UNDELETE`) e nos backups. Para um pedido de exclusão:

```sql
DELETE FROM vendas.cadastro.clientes WHERE cpf = '…'
VACUUM RETAIN 0 DAYS     -- apaga de vez o histórico, os apagados e a lixeira (de todas as tabelas)
```

Os backups antigos ainda contêm a pessoa até saírem da rotação (12 backups de 2 em 2 horas = 1 dia, no padrão); apague-os antes se o pedido exigir. A decisão sobre a LGPD é do controlador dos dados; o banco dá a ferramenta.

---

← Anterior: [Backup, restauração e cópia](dba-backup.md) · [Índice do manual](README.md) · Próximo: [Monitoramento e diagnóstico](dba-monitoramento.md) →
