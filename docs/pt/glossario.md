# Glossário

> 📘 **Leia no site:** [Glossário](https://lima-ricardo.github.io/TinoDB-beta/docs/pt/glossario.html) · [🇺🇸 English](../en/glossario.md)

*Os termos usados no TinoDB e neste manual, em ordem alfabética.*

| Termo | Significado |
|---|---|
| **Analítico** | A cópia colunar (Parquet) dos dados, lida pelas consultas; atualizada a cada lote |
| **Área de pouso** | Tabela (fato) que recebe o JSON cru, como a aplicação manda |
| **AS OF** | Consulta de uma tabela como ela estava num momento passado (até 7 dias) |
| **Bridge (ponte)** | Tabela de relação muitos para muitos |
| **Catálogo** | Primeiro nível do nome (`vendas`); no Power BI, o banco de dados |
| **Chave de recuperação** | Código que permite restaurar um backup cifrado em outra máquina |
| **Chave mestra** | Chave que cifra os backups, protegida pelo sistema operacional |
| **Conector** | A porta 8466, que fala o protocolo do PostgreSQL |
| **DEDUPE** | Descarte de duplicatas, na consulta (`DEDUPE BY`) ou na gravação (`DEDUPE EXACT`) |
| **Dimensão** | Tabela de cadastro (cliente, produto); reenviar com dados diferentes atualiza |
| **EMIT** | Regra que gera registros em outra tabela na mesma gravação |
| **Estrela (star schema)** | Uma fato no centro ligada às dimensões nas pontas |
| **EXPLORE** | Raio-x dos campos de uma tabela, com sugestões de modelagem |
| **Fato** | Tabela de eventos e transações; imutável por padrão |
| **Formato dos dados** | Versão da organização da pasta de dados (a 2.0 usa o formato 2) |
| **Grão** | O que uma linha da fato representa (ex.: um item de pedido) |
| **Idempotência** | Reenviar o mesmo registro não duplica |
| **Kimball** | Metodologia de modelagem dimensional (fatos e dimensões) |
| **Lixeira** | Onde ficam por 7 dias os objetos apagados com `DROP` |
| **Lote** | Publicação periódica (20 s) do que foi gravado no analítico |
| **LSM** | O motor de gravação (fjall): diário, memória e compactação; a fonte da verdade |
| **Medida** | Conta guardada no banco e usada como coluna (`receita`) |
| **MFA** | Verificação em duas etapas, com código do aplicativo autenticador |
| **MVW** | View materializada: resultado de consulta guardado e recalculado a cada lote |
| **Parquet** | Formato colunar aberto usado no analítico |
| **PARSE DIM / PARSE FACT** | Regras permanentes que extraem dimensões e fatos do JSON |
| **Quarentena** | `sys.log.quarentena`: registros recusados, com o motivo |
| **RLS** | Segurança por linha: cada usuário vê só as linhas permitidas |
| **Seção** | Segundo nível do nome (`fatos`); no Power BI, o esquema |
| **SENSITIVE** | Coluna de dado pessoal, mascarada para quem não tem `UNMASK` |
| **SQLSTATE** | Código de erro padrão do PostgreSQL |
| **TMDL** | Formato do modelo semântico do Power BI (projeto `.pbip`) |
| **Token** | Chave da API HTTP, com escopo, alcance e validade |
| **UNDROP / UNDELETE** | Desfazer um `DROP` / um `DELETE` (7 dias) |
| **ZSTD / LZ4** | Algoritmos de compressão do motor de gravação |

---

← Anterior: [Limitações da beta](limitacoes.md) · [Índice do manual](README.md)
