# Atualizar e resolver problemas

> 📘 **Leia no site:** [Atualizar e resolver problemas](https://lima-ricardo.github.io/TinoDB-beta/docs/pt/dba-atualizacao-problemas.html) · [🇺🇸 English](../en/dba-atualizacao-problemas.md)

*Atualizar de versão com segurança (formato dos dados, migração, volta), reabrir depois de queda, o tino diagnostico, os logs e um roteiro de solução de problemas.*

## Atualizar

Rode o instalador ou o pacote da versão nova (ou troque o executável no modo portátil). A pasta de dados guarda o formato em `tinodb.formato`:

| Situação | O que acontece |
|---|---|
| Versão nova, formato antigo | Ao abrir, faz uma **cópia de segurança** (`pre-migracao-f<n>-<data>` dentro da pasta de dados) e migra passo a passo. Se algo falhar, para e diz como voltar |
| Versão antiga, formato novo | **Recusa abrir**, sem mexer em nada, e diz qual versão instalar |
| Backups | Também guardam o formato; um backup de versão mais nova é recusado com explicação |

### Da 0.x para a 2.0

- A pasta passa ao **formato 2**: o motor de gravação passa a usar ZSTD nos arquivos novos. Nada é convertido na hora; a compactação converte aos poucos.
- A cópia de segurança precisa de espaço livre do tamanho da pasta `lsm`.
- **A 0.2 não abre mais a pasta.** Para voltar: restaure a cópia `pre-migracao-…` (perdendo o que foi gravado depois) ou um `BACKUP` feito antes.
- Faça um `BACKUP` antes de atualizar.

## Reabrir depois de parar ou cair

O analítico guarda um manifesto a cada lote. Ao reabrir, inclusive depois de uma queda de energia, as tabelas voltam na hora com os arquivos já publicados e só o que foi gravado depois do último lote é publicado de novo. Tudo o que tinha sido **confirmado** está lá (o TinoDB só confirma depois de gravar no disco). As MVWs são recalculadas.

## `tino diagnostico`

```bash
tino diagnostico
```

Mostra e grava num arquivo (`tino-diagnostico-<n>.txt`, na pasta atual) o retrato da instalação: versão, sistema, configuração em vigor, pasta de dados (tamanho, formato, espaço livre, proteção da chave mestra), portas, estado do serviço e o fim do log. Funciona com o banco rodando ou parado e **não leva senhas, chaves nem dados**. Anexe ao relato do problema.

## Roteiro de solução de problemas

| Sintoma | Verifique |
|---|---|
| Interface não abre | `tino servico status`; o log; outra aplicação na porta 8467 |
| Power BI não conecta | Porta 8466 liberada; credenciais; com TLS, o `ca.crt` confiado; fora do `127.0.0.1`, modo rede configurado |
| "Gravações recusadas: disco" | Uso do disco acima de `bloquear_gravacao_disco_pct`: libere espaço, rode `VACUUM` |
| Consultas lentas com muitos usuários | Aba Consultas do monitoramento; MVWs agregadas; `OPTIMIZE … ORDER BY` |
| Dados não aparecem | Atraso do analítico no painel; `REFRESH` |
| "restauração interrompida" ao abrir | Siga [Recuperar de uma restauração interrompida](dba-backup.md#recuperar-de-uma-restauração-interrompida) |
| Usuário bloqueado | `ALTER USER '…' UNLOCK` |

Logs: Windows `C:\ProgramData\TinoDB\logs\tinodb.log`; Linux `journalctl -u tinodb -n 200`. `TINO_LOG_SQL=1` mostra cada SQL recebido pelo conector; `TINO_LOG_LOTE=1`, o tempo de cada tabela em cada lote.

Ainda com problema? Abra uma [issue](https://github.com/Lima-Ricardo/TinoDB-beta/issues/new/choose) com o que fez, o que esperava, o que aconteceu e o `tino diagnostico`.

---

← Anterior: [Monitoramento e diagnóstico](dba-monitoramento.md) · [Índice do manual](README.md) · Próximo: [Todos os comandos (A–Z)](referencia-comandos.md) →
