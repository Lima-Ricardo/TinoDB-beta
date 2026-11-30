# Serviço e configuração

> 📘 **Leia no site:** [Serviço e configuração](https://lima-ricardo.github.io/TinoDB-beta/docs/pt/dba-servico-config.html) · [🇺🇸 English](../en/dba-servico-config.md)

*Rodar o TinoDB como serviço no Windows e no Linux, onde fica cada arquivo, e o tino.toml com todas as proteções do servidor.*

## Serviço

```powershell
tino servico instalar            # Windows: PowerShell como administrador · Linux: sudo
tino servico status
tino servico parar
tino servico iniciar
tino servico remover             # remove o serviço; dados e configuração ficam
```

O instalador do Windows e os pacotes `.deb`/`.rpm` já instalam o serviço. `tino servico instalar --dados D:\TinoDB` escolhe a pasta de dados na primeira instalação.

| | Windows | Linux |
|---|---|---|
| Serviço | `TinoDB` (Serviços do Windows), início automático | `tinodb.service` (systemd) |
| Conta | `NT SERVICE\TinoDB` (virtual, sem senha, privilégio mínimo) | usuário de sistema `tinodb`, sem login |
| Configuração | `C:\ProgramData\TinoDB\tino.toml` | `/etc/tinodb/tino.toml` (root escreve, o serviço lê) |
| Dados | `C:\ProgramData\TinoDB\dados` (sistema, administradores e o serviço) | `/var/lib/tinodb` (700, usuário `tinodb`) |
| Log | `C:\ProgramData\TinoDB\logs\tinodb.log` (gira a cada 20 MB, guarda 5) | `journalctl -u tinodb` |
| Se cair | Reinicia após 5 s, 30 s e 2 min | Reinicia após 5 s |
| Proteções | Pasta de dados fechada aos demais usuários | Sistema de arquivos só leitura fora dos dados, sem novos privilégios, `/home` invisível |

Instalar sobre uma pasta que já tem dados repassa a chave mestra dos backups para a conta do serviço.

## `tino.toml`

Tudo é opcional: o que não estiver no arquivo usa o padrão. Uma **variável de ambiente** (ex.: `TINO_PORTA=9000`) vale mais que o arquivo.

```toml
[dados]
pasta = "D:\\TinoDB\\dados"
bloquear_gravacao_disco_pct = 90   # disco acima disso: gravações recusadas, consultas seguem

[rede]
endereco = "127.0.0.1"             # só este computador; "0.0.0.0" abre para a rede
porta = 8466                       # conector Postgres (Power BI)
porta_interface = 8467             # interface e API HTTP
permitir = ["192.168.0.0/16"]      # quem pode conectar; o próprio computador sempre pode
conexoes_maximas = 200
sessao_ociosa_minutos = 480

[tls]
nomes = ["bd.empresa.local"]       # nomes/IPs do servidor no certificado local

[consultas]
tempo_maximo_segundos = 300
memoria_maxima_mb = 0              # 0 = metade da RAM

[backup]
pasta = "E:\\backups\\tinodb"      # de preferência outro disco
intervalo_horas = 2

[log]
arquivo = "logs\\tinodb.log"       # relativo à pasta deste arquivo
tamanho_maximo_mb = 20

[monitor]
dias = 30

[api]
requisicoes_por_minuto = 600
tamanho_maximo_mb = 32

[primeiro_dba]
usuario = "dba@empresa.com"
senha_arquivo = "senha_dba.txt"    # a senha nunca vai no arquivo
```

| Comando | Para quê |
|---|---|
| `tino config` | O valor em vigor de cada chave e de onde veio (arquivo, variável ou padrão) |
| `tino config exemplo` | Modelo comentado com todas as chaves |
| `tino config criar [caminho]` | Grava o modelo num `tino.toml` (não sobrescreve) |
| `tino --config C:\caminho\tino.toml servir` | Usa um arquivo específico |

**Onde o arquivo é procurado:** `--config`, a variável `TINO_CONFIG`, a pasta atual, a pasta do executável e a pasta do sistema (`C:\ProgramData\TinoDB` ou `/etc/tinodb`). Chave desconhecida, tipo errado ou valor fora do limite **param a abertura** com a explicação: um erro de digitação nunca é ignorado.

A tabela completa de chaves e variáveis está em [Configuração e variáveis](referencia-configuracao.md).

## Proteções do servidor (ligadas por padrão)

| Proteção | Padrão | O que evita |
|---|---|---|
| Tempo máximo por consulta | 300 s | Consulta que roda para sempre (cada sessão pode baixar com `SET statement_timeout`) |
| Memória das consultas | Metade da RAM (respeita o limite do contêiner) | O excedente usa disco temporário; a que não cabe é recusada sem derrubar o banco |
| Conexões | 200 | A seguinte é recusada com aviso |
| Sessão ociosa | 480 min | Conexões esquecidas abertas |
| Disco | 90% | Gravações recusadas; consultas seguem |
| Log | 20 MB, guarda 5 | Log enchendo o disco |

---

← Anterior: [Banco como código e otimização](eng-codigo-otimizacao.md) · [Índice do manual](README.md) · Próximo: [Rede e TLS](dba-rede-tls.md) →
