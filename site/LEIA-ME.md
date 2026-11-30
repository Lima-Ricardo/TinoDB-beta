# Site do TinoDB (GitHub Pages)

Fontes da página https://lima-ricardo.github.io/TinoDB-beta/ (landing + manual em português e inglês).

- `src/content/pt` e `src/content/en`: o manual, várias páginas por arquivo, separadas por `@@@ slug | Título | grupo`.
- `src/landing.py`: textos da landing page.
- `src/assets`: CSS, JS e imagens.

Gerar: `python build.py` (só biblioteca padrão; Python 3.12+). Sai em `out/`, que é publicado na branch `gh-pages`.
O gerador avisa links para páginas ou seções que não existem.
