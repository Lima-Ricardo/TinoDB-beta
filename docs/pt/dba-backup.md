# Backup, restauração e cópia

> 📘 **Leia no site:** [Backup, restauração e cópia](https://lima-ricardo.github.io/TinoDB-beta/docs/pt/dba-backup.html) · [🇺🇸 English](../en/dba-backup.md)

*BACKUP e RESTORE com o banco ligado, cifrados com AES-256-GCM, conferidos de ponta a ponta; backup automático; chave de recuperação; restauração em outra máquina; CLONE.*

## Comandos

```sql
BACKUP TO 'D:\backups\tudo.tinobak'                     -- banco inteiro (inclui usuários e histórico)
BACKUP CATALOG vendas TO 'D:\backups\vendas.tinobak'     -- ou SECTION vendas.loja, ou uma tabela
SHOW BACKUP 'D:\backups\vendas.tinobak'                  -- confere o arquivo e mostra o conteúdo

RESTORE FROM 'D:\backups\tudo.tinobak'                   -- tudo o que o arquivo tem
RESTORE CATALOG vendas FROM 'D:\backups\tudo.tinobak'    -- só uma parte
RESTORE vendas.fatos.itens FROM 'D:\backups\vendas.tinobak' AS vendas.fatos.itens_ontem   -- com outro nome
RESTORE FROM 'D:\backups\tudo.tinobak' KEY 'XXXX-XXXX-…' -- em outra máquina, com a chave de recuperação

CLONE CATALOG vendas AS vendas_dev                       -- cópia independente (também SECTION e TABLE)
SHOW BACKUPS                                             -- os backups automáticos
SHOW RECOVERY KEY                                        -- mostra a chave de recuperação (DBA)
```

## Como funciona

| Item | Detalhe |
|---|---|
| Com o banco ligado | Lê uma foto do banco inteiro no mesmo instante; gravações durante o backup seguem e ficam para o próximo |
| Conteúdo | Catálogos, seções, tabelas com os registros, índices de idempotência e `DEDUPE`, cancelamentos, regras, medidas e MVWs; no banco inteiro, também usuários (só o hash) e os logs do `sys` |
| Não vão | Chaves da API (crie novas depois de restaurar em outra máquina) e dashboards do console (exporte-os) |
| Formato | Arquivo `.tinobak` comprimido, funciona em qualquer sistema |
| Criptografia | AES-256-GCM com a **chave mestra** do banco: no Windows, protegida pelo cofre do sistema (DPAPI); no Linux com serviço, selada pelo systemd (`systemd-creds`, TPM se houver); no modo portátil, arquivo que só o dono lê |
| Chave de recuperação | Aparece no primeiro backup: **guarde fora do servidor**. É ela que permite restaurar em outra máquina |
| Conferência | A última linha confere a quantidade de itens: arquivo cortado ou corrompido é recusado **antes** de qualquer mudança. O TinoDB nunca sobrescreve um backup |
| Restaurar por cima | O que existe hoje com o mesmo nome vai para a lixeira antes: o próprio `RESTORE` pode ser desfeito com `UNDROP` |
| Restauração segura | O backup é testado numa cópia temporária antes de mexer no banco; um ponto de recuperação cifrado é guardado. Uma restauração interrompida bloqueia o banco (arquivo `restore-incomplete.json`) em vez de deixá-lo pela metade |
| `AS` | Restaura com outro nome; regras e MVWs passam a apontar para os nomes novos |
| Permissão | Só o DBA |

## Backup automático

A cada **2 horas**, do banco inteiro, na pasta `backups` dos dados (ou `[backup] pasta`), guardando os **12** mais recentes. Se nada mudou, pula. Cada arquivo é **relido inteiro** logo depois de gravado; o que não passa vira `.tinobak.falhou` e vai para o log.

| Variável | Padrão |
|---|---|
| `TINO_BACKUP_PASTA` | `backups` dentro da pasta de dados (prefira outro disco) |
| `TINO_BACKUP_HORAS` | `2` (`0` desliga) |
| `TINO_BACKUP_MANTER` | `12` |

## Recuperar de uma restauração interrompida

1. Pare a instância e preserve a pasta de dados inteira e o `restore-incomplete.json`.
2. Leia nele o caminho do ponto de recuperação; tenha a chave de recuperação à mão.
3. Suba outra instância com uma **pasta de dados nova e vazia** e portas privadas, e rode `RESTORE FROM '<ponto>' KEY '<chave>'`.
4. Confira tabelas, contagens, permissões e a publicação antes de redirecionar as aplicações.
5. Guarde a pasta afetada para investigação. Nunca apague o marcador só para "destravar".

> [!TIP]
> Teste a restauração de vez em quando numa máquina separada, com a chave de recuperação. Backup que nunca foi restaurado é só uma esperança.

---

← Anterior: [Usuários, papéis e segurança](dba-usuarios-seguranca.md) · [Índice do manual](README.md) · Próximo: [Lixeira e manutenção](dba-manutencao.md) →
