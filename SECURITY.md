# Segurança · Security

🇧🇷 [Português](#português) · 🇺🇸 [English](#english)

📘 Segurança no manual · Security in the docs: [Usuários, papéis e segurança](https://lima-ricardo.github.io/TinoDB-beta/docs/pt/dba-usuarios-seguranca.html) · [Users, roles and security](https://lima-ricardo.github.io/TinoDB-beta/docs/en/dba-usuarios-seguranca.html)

## Português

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

## English

Found a security issue in TinoDB (unauthorized access, exposed password or
key, injection, remotely triggered crash, etc.)?

**Do not open a public issue.** Use GitHub's private reporting:
**[Report a vulnerability](https://github.com/Lima-Ricardo/TinoDB-beta/security/advisories/new)**.
Only you and the maintainer can see the report.

If you can, include:
- the version (`tino --version`) and the operating system;
- steps to reproduce;
- the impact you observed or expect;
- the output of `tino diagnostico` (it contains no passwords, keys or data).

## Versões cobertas · Supported versions

| Versão · Version | Correções de segurança · Security fixes |
|---|---|
| 2.0.0-beta (atual · current) | sim · yes |
| 0.x | não: atualize para a 2.0 · no: upgrade to 2.0 |
