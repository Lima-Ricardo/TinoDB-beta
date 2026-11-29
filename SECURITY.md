# Segurança

Encontrou uma falha de segurança no TinoDB (acesso sem permissão, senha ou
chave exposta, injeção, travamento provocado de fora, etc.)?

**Não abra uma issue pública.** Use o relato privado do GitHub:
**[Report a vulnerability](https://github.com/Lima-Ricardo/TinoDB-beta/security/advisories/new)**.
Só você e o mantenedor veem o relato.

Inclua, se puder:
- a versão (`tino --version`) e o sistema;
- os passos para reproduzir;
- o impacto que você observou ou imagina;
- o relatório do `tino diagnostico` (ele não contém senhas, chaves nem dados).

## Versões cobertas

| Versão | Recebe correções de segurança |
|---|---|
| 2.0.0-beta (atual) | sim |
| 0.x | não: atualize para a 2.0 |
