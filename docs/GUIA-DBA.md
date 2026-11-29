# Guia do DBA

Para quem **instala, protege e mantém** o TinoDB. Os detalhes de cada
comando estão na [referência](REFERENCIA.md); aqui está o roteiro.

## 1. Instalar como serviço
| Sistema | Como | Onde fica |
|---|---|---|
| Windows | instalador, *Instalar como serviço* (ou `tino servico instalar` como administrador) | programa em `C:\Program Files\TinoDB`; dados, configuração e log em `C:\ProgramData\TinoDB`; conta `NT SERVICE\TinoDB` |
| Linux | `apt install ./tinodb_…deb` ou `dnf install ./tinodb-…rpm` (ou `sudo tino servico instalar`) | `/usr/bin/tino`; configuração `/etc/tinodb/tino.toml`; dados `/var/lib/tinodb`; usuário `tinodb`; log `journalctl -u tinodb` |

`tino servico status | parar | iniciar | remover`. O serviço reinicia sozinho
se cair. Remover ou desinstalar **mantém** dados e configuração.

## 2. Configurar (`tino.toml`)
`tino config criar` grava o modelo comentado; `tino config` mostra o que
está valendo e de onde veio cada valor. Senha nunca vai no arquivo (o
primeiro DBA lê a senha de `senha_arquivo` ou de `TINO_DBA_SENHA`).

**Proteções do servidor** (já ligadas; ajuste se precisar):

| Chave | Padrão | O que protege |
|---|---|---|
| `[consultas] tempo_maximo_segundos` | 300 | consulta que roda demais é interrompida (cada sessão pode baixar com `SET statement_timeout`) |
| `[consultas] memoria_maxima_mb` | metade da RAM | consultas somadas; o que passa usa o disco temporário, e a que não cabe é recusada sem derrubar o banco |
| `[rede] conexoes_maximas` | 200 | conexões no conector; a seguinte é recusada com aviso |
| `[rede] sessao_ociosa_minutos` | 480 | conexão parada há muito tempo é encerrada (a ferramenta reconecta) |
| `[dados] bloquear_gravacao_disco_pct` | 90 | disco acima disso: gravações recusadas, consultas seguem |
| `[log] tamanho_maximo_mb` | 20 | o log gira (guarda 5), também com o banco ligado |
| `[monitor] dias` | 30 | quanto tempo o painel guarda consultas e recursos |

## 3. Abrir para a rede, com segurança
Por padrão o TinoDB só atende o próprio computador. Para a rede:
```toml
[rede]
endereco = "0.0.0.0"
permitir = ["10.0.0.0/8"]            # quem pode conectar
[tls]
nomes = ["servidor-bi", "10.0.5.20"] # como os clientes chamam o servidor
[primeiro_dba]
usuario = "dba@empresa.com"
senha_arquivo = "senha_dba.txt"
```
Fora do `127.0.0.1` o TinoDB **exige** TLS (conector e interface em HTTPS) e
usuários. No firewall, libere só 8466 (conector) e 8467 (interface/API).

## 4. Usuários e papéis
```sql
CREATE USER 'ana@empresa.com' PASSWORD 'Senha-forte-1'
GRANT LEITOR ON CATALOG vendas TO 'ana@empresa.com'
GRANT LEITOR ON CATALOG vendas TO 'gerente.f03@empresa.com' RLS BY filial = 3
GRANT ENGENHEIRO ON CATALOG vendas TO 'joao@empresa.com'
ALTER USER 'ana@empresa.com' ENABLE MFA
ALTER USER 'ana@empresa.com' UNLOCK            -- 5 senhas erradas bloqueiam por 15 min
SHOW USERS
```
| Papel | Pode |
|---|---|
| `LEITOR` | consultar (com RLS e máscara `SENSITIVE`, se houver) |
| `SERVICO` | gravar (sistemas e integrações) |
| `ENGENHEIRO` | modelar o catálogo: tabelas, regras, medidas, MVWs |
| `DBA` | tudo, inclusive usuários, backup e manutenção |

Senhas: guardadas como hash (Argon2) e, para o conector, só o verificador
SCRAM. Tudo o que muda o banco vai para `sys.log.historico` (com quem e de onde).
Chaves da API: `CREATE TOKEN … FOR 'usuario'`, com escopo, alcance e validade;
`SHOW TOKENS`, `DROP TOKEN` (ou na interface: **Administração → Chaves da API**).
**Administração → Auditoria** mostra o histórico (logins aceitos e recusados,
mudanças, tentativas negadas) com filtros.

**Dados pessoais (LGPD), apagar de vez:** o `DELETE` tira o registro das
consultas, mas ele continua 7 dias no registro de alterações (para `AS OF`
e `UNDELETE`) e nos backups. Para um pedido de exclusão:
```sql
DELETE FROM vendas.cadastro.clientes WHERE cpf = '…'
VACUUM RETAIN 0 DAYS     -- apaga de vez o histórico, os apagados e a lixeira (de todas as tabelas)
```
Os backups antigos ainda contêm a pessoa até saírem da rotação (12 backups
de 2 em 2 horas = 1 dia, no padrão); apague-os antes se o pedido exigir.

## 5. Backup
- **Automático:** a cada 2 h (se algo mudou), mantém os 12 últimos, na
  pasta `[backup] pasta`. Cada um é **conferido** logo depois de gravado
  (relido inteiro); o que não passa vira `.tinobak.falhou` e vai para o log.
  `SHOW BACKUPS` lista.
- **Manual:** `BACKUP TO 'D:\backups\tudo.tinobak'` (banco inteiro),
  `BACKUP CATALOG vendas TO …`.
- **Criptografados** com a chave mestra (protegida pelo Windows / pelo
  systemd). No primeiro backup aparece a **chave de recuperação**: guarde
  **fora** do servidor. `SHOW RECOVERY KEY` mostra de novo.
- **Restaurar:** `RESTORE FROM '…'` (na mesma máquina) ou
  `RESTORE FROM '…' KEY 'XXXX-…'` (em outra). Teste a restauração de vez em
  quando numa máquina separada.

## 6. Monitorar
Aba **Monitoramento** (só DBA), guardada em disco (sobrevive a reinícios):
- **Recursos:** memória, CPU, disco, gravações e consultas por segundo,
  atraso do analítico, alertas de disco (aviso 10 pontos antes do bloqueio).
- **Consultas:** o ranking da mais pesada para a mais leve (tempo total,
  máximo, médio, execuções, linhas, erros), com usuário, programa (Power BI,
  DBeaver…) e o **SQL inteiro** ao clicar. A mesma consulta com valores
  diferentes conta junto. Filtro por período (até 30 dias) e usuário.

`SHOW SESSIONS` e `KILL <n>` (ou **Administração → Sessões**) param uma
consulta mesmo no meio da entrega das linhas; o botão parar das ferramentas
também funciona.

**Administração → Qualidade dos dados:** a quarentena (o que as regras
recusaram, com o motivo e o documento original) e as importações, com
**Desfazer**.

## 7. Manutenção
```sql
VACUUM                          -- apaga sobras do analítico e compacta o motor
OPTIMIZE vendas.fatos.itens     -- junta os arquivos da tabela (ORDER BY (col) ordena)
SHOW STORAGE                    -- espaço por tabela
SHOW DROPPED / UNDROP TABLE …   -- lixeira (7 dias)
UNDELETE FROM … WHERE …         -- registros apagados (7 dias)
```

## 8. Atualizar
Rode o instalador / pacote da versão nova. Os dados migram sozinhos (com
cópia de segurança antes); uma versão mais velha recusa abrir dados novos,
sem mexer neles.

## 9. Quando algo der errado
1. `tino servico status` e o log (Windows: `C:\ProgramData\TinoDB\logs`;
   Linux: `journalctl -u tinodb`).
2. `tino diagnostico` → anexe o arquivo ao relato (não leva senhas nem dados).
3. Queda de energia: ao voltar, o banco abre em segundos; tudo o que tinha
   sido **confirmado** está lá (o TinoDB só confirma depois de gravar no disco).
