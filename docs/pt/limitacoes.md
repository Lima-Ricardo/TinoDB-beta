# Limitações da beta

> 📘 **Leia no site:** [Limitações da beta](https://lima-ricardo.github.io/TinoDB-beta/docs/pt/limitacoes.html) · [🇺🇸 English](../en/limitacoes.md)

*O que a beta 2.0 ainda não faz ou faz com restrição, e o que fazer enquanto isso.*

## Plataformas

- **Windows e Linux** com suporte (instalador, serviço, `.deb`/`.rpm`). macOS: só portátil, sem serviço e sem suporte oficial.
- O executável **não tem assinatura digital**: o Windows mostra "O Windows protegeu o computador" (Mais informações → Executar assim mesmo).
- Um servidor por pasta de dados. **Sem réplica, cluster nem alta disponibilidade**: use backup automático e restauração em outra máquina.
- **Sem volta para a 0.2** depois de abrir com a 2.0 (formato 2). Use a cópia `pre-migracao-…` ou um `BACKUP`.
- A imagem Docker não é distribuída nesta beta.

## Gravação e consulta

- **Atraso do analítico:** o que é gravado aparece no próximo lote (20 s); `REFRESH` publica na hora.
- **Sem transação de vários comandos:** `ROLLBACK` depois de gravar não desfaz (o TinoDB avisa). Use `UNDO IMPORT`, `UNDELETE`, `AS OF`; para cargas, `ON_ERROR stop` ou `MERGE`.
- A interface mostra até **5.000 linhas** por resultado.
- `MATCH … AGAINST`: sem `WITH QUERY EXPANSION`; analisador de português e o básico do inglês.
- MVWs são recalculadas inteiras ao reabrir o banco.
- **Calendário automático depois de reiniciar:** ao reabrir o banco (reiniciar o serviço), as tabelas `…calendario.datas` só voltam no primeiro lote com dados novos; até lá, consultas e MVWs que usam o calendário dão "tabela não existe". Para recriar na hora, grave qualquer registro (ou rode uma carga) e depois `REFRESH`. Correção prevista para a próxima beta.
- Gatilho que falha não desfaz a gravação que o disparou.

## SQL

- 60 de 64 consultas comuns do PostgreSQL funcionam. Ainda não: `age()`, `to_char` de número, `WITH RECURSIVE t(n)` com nomes no `WITH`, duas colunas com o mesmo nome no resultado.
- Ainda não há `RETURNING`, `ON CONFLICT`, `INSERT … SELECT` (use `MERGE`) nem `COPY FROM STDIN`.
- Não existe `CREATE TABLE` livre (são `FACT`, `DIMENSION` ou `BRIDGE`) nem índices (use `OPTIMIZE … ORDER BY`).
- **Datas sem fuso horário** (sem `TIMESTAMPTZ`): grave sempre no mesmo fuso. Sem `INTERVAL`, `TIME` e `bytea` como tipos de coluna.

## Dashboards

- Agenda só com a página aberta no navegador; sem filtros globais, seleção cruzada nem DAX.
- Dashboards privados de cada conta: compartilhar por link e papel de visualizador estão planejados. Guia completo: [Gráficos e dashboards](graficos-visao-geral.md).
- As definições ficam no console e **não entram no `BACKUP`**: exporte-as.

## Importação

- Excel é lido inteiro na memória: planilhas de centenas de MB, prefira CSV.
- `UNDO IMPORT` só para importações da 0.2 em diante e dentro de 7 dias.

## Segurança

- Sem integração com Active Directory/LDAP/SSO.
- Sem criptografia dos dados em repouso (os backups são cifrados): use BitLocker, LUKS ou FileVault.
- `DELETE` não apaga de vez na hora (LGPD): `DELETE` + `VACUUM RETAIN 0 DAYS` e cuidado com os backups antigos.
- Sem expiração de senha nem papéis personalizados.

## Integrações

- Power BI testado no modo **Importar**; DirectQuery ainda não testado.
- Drivers testados: Npgsql, psycopg 3, pg8000, node-postgres, tokio-postgres, JDBC/DBeaver. Não testados: psql, ODBC, pgAdmin.
- API HTTP grava e consulta (`SELECT`); modelagem e administração ficam no SQL.

## Desempenho medido (referência)

Numa máquina de 16 núcleos com SSD (Windows 11):

| Cenário | Resultado |
|---|---|
| Gravação pela API (com dimensões e fato geradas) | ~11 mil pedidos/s; 2,3 ms por pedido isolado |
| Consulta em estrela sobre 500 mil linhas | ~0,3 s |
| 10 milhões de linhas por `COPY` | ~42 mil linhas/s; 1,5 GB em disco; consultas de BI entre 0,2 e 1 s; reabrir em 1,7 s |
| 50 conexões consultando 10 milhões de linhas | ~40 s por consulta pesada (a CPU é o limite); gravações seguem (~490/s) |
| Motor de gravação com ZSTD (2.0), depois de compactar | −42% de espaço |

Para muitos painéis ao vivo sobre fatos grandes: MVWs agregadas, modo Importar do Power BI ou `OPTIMIZE … ORDER BY`.

Encontrou outra limitação? Conte nas [Issues](https://github.com/Lima-Ricardo/TinoDB-beta/issues/new/choose).

---

← Anterior: [Catálogo sys e tabelas do sistema](referencia-sys.md) · [Índice do manual](README.md) · Próximo: [Glossário](glossario.md) →
