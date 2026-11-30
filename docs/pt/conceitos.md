# Conceitos essenciais

> 📘 **Leia no site:** [Conceitos essenciais](https://lima-ricardo.github.io/TinoDB-beta/docs/pt/conceitos.html) · [🇺🇸 English](../en/conceitos.md)

*Os oito conceitos que explicam como o TinoDB pensa: catálogo, seção e tabela; fato, dimensão e ponte; motor de gravação e analítico; regras permanentes; idempotência; quarentena; lote; formato dos dados.*

## Catálogo, seção e tabela

Todo objeto tem um nome em **três níveis**: `catalogo.secao.tabela`.

| Nível | O que é | Exemplo | No Power BI |
|---|---|---|---|
| Catálogo | Um "banco" de assunto ou projeto | `vendas` | Banco de dados |
| Seção | Um agrupamento dentro do catálogo | `cadastro`, `fatos`, `gold` | Esquema |
| Tabela | Os dados | `vendas.fatos.itens` | Tabela |

A ordem de criação é obrigatória: **catálogo → seção → tabela**. Serve para um catálogo só, para a arquitetura medalhão (`bronze`, `silver`, `gold`) ou para um catálogo por sistema. Veja [Catálogos e seções](eng-organizacao.md).

## Fato, dimensão e ponte (Kimball)

| Tipo | O que guarda | Comportamento |
|---|---|---|
| `FACT` (fato) | Eventos e transações: pedidos, itens, leituras, pagamentos | **Imutável por padrão**: correção vira estorno ou ajuste. `MUTABLE` libera alteração |
| `DIMENSION` (dimensão) | Cadastros: cliente, produto, filial | Reenviar com dados diferentes **atualiza** o registro |
| `BRIDGE` (ponte) | Relações muitos para muitos | Liga duas dimensões ou fato e dimensão |

Uma consulta "em estrela" junta a fato (o centro) com as dimensões (as pontas). O Power BI monta essa estrela sozinho a partir das chaves.

## Motor de gravação e analítico

O TinoDB tem duas partes, como um sanduíche:

| Camada | Tecnologia | Para quê |
|---|---|---|
| **Gravação** (o pão de baixo) | Motor LSM (fjall): diário + memória + compactação, compressão LZ4/ZSTD | Gravar rápido e com segurança; é a **fonte da verdade** |
| **Analítico** (o recheio) | Arquivos Parquet colunares | O que as consultas leem; derivado da gravação |
| **Consulta** (o pão de cima) | Motor SQL DataFusion | Lê o Parquet; JOIN em estrela |

A gravação tem prioridade: nenhuma consulta pesada atrasa uma gravação (as consultas rodam em threads próprias).

## O lote (a cada 20 segundos)

O que é gravado aparece nas consultas no **próximo lote**, que roda a cada 20 segundos e publica no analítico só o que mudou. Para ver na hora, use `REFRESH`. O rodapé de cada resultado diz de quando são os dados e avisa se há gravações ainda não publicadas.

## Regras permanentes

`PARSE DIM` e `PARSE FACT` não são cargas únicas: viram **regras**. A partir delas, **cada registro novo** que chega na tabela de origem atualiza as dimensões e gera as linhas da fato **no mesmo lote atômico**: ou entra tudo, ou nada. Veja [Do JSON à estrela](eng-explore-parse.md).

## Idempotência

**Idempotente** quer dizer: enviar a mesma coisa duas vezes dá o mesmo resultado que enviar uma vez. Com `IDEMPOTENT BY (pedido_id)`, um reenvio do mesmo pedido é reconhecido como **repetido** e não duplica, mesmo com envios simultâneos. É o que torna seguro reenviar depois de um erro de rede.

## Quarentena

Nada é perdido em silêncio. Todo registro recusado (tipo errado, `CHECK` quebrado, `REF` inexistente, linha de JSON quebrada) vai para **`sys.log.quarentena`**, com o motivo e o documento original, para corrigir e reenviar. Os demais registros do lote entram normalmente.

## Formato dos dados e versões

A pasta de dados guarda o **formato** em que está gravada. A 2.0 usa o formato 2 (compressão ZSTD no motor de gravação). Uma versão nova abre e migra pastas antigas (com cópia de segurança antes); uma versão antiga **recusa** abrir dados novos, sem mexer em nada. Veja [Atualizar e resolver problemas](dba-atualizacao-problemas.md).

## Portas e endereços

| Porta | Uso |
|---|---|
| **8466** | Conector PostgreSQL (Power BI, Excel, DBeaver, drivers) |
| **8467** | Interface web e API HTTP |

Por padrão o TinoDB só aceita conexões do próprio computador (`127.0.0.1`). Para abrir à rede, veja [Rede e TLS](dba-rede-tls.md).

---

← Anterior: [O que é o TinoDB](introducao.md) · [Índice do manual](README.md) · Próximo: [Você escolhe: um banco que não impõe](voce-escolhe.md) →
