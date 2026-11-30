# Site do TinoDB · TinoDB website

Fontes do site https://lima-ricardo.github.io/TinoDB-beta/ (landing + manual em português e inglês) e do manual em Markdown em `docs/pt` e `docs/en`.
Sources of the website (landing + docs in Portuguese and English) and of the Markdown docs in `docs/pt` and `docs/en`.

- `src/content/pt`, `src/content/en`: o manual · the docs (`@@@ slug | Título | grupo` separa as páginas · separates pages).
- `src/landing.py`: landing page.
- `src/assets`: CSS, JS, imagens · images.

`python build.py` (Python 3.12+, só biblioteca padrão · standard library only):
- `out/` → branch `gh-pages` (site);
- `out-repo/docs/{pt,en}` → pasta `docs/` deste repositório · this repository's `docs/` folder.

O gerador avisa links para páginas ou seções que não existem · The generator warns about links to missing pages or sections.
