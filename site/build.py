#!/usr/bin/env python3
"""Gera o site do TinoDB (GitHub Pages) a partir de src/.

  src/content/<idioma>/*.md   manual: várias páginas por arquivo, separadas por
                               linhas "@@@ slug | Título | grupo"
  src/landing.py              textos da landing page (pt e en)
  src/assets/                 CSS, JS e imagens (copiados como estão)

Saída em out/ (raiz do GitHub Pages). Só biblioteca padrão do Python.
"""
from __future__ import annotations

import html
import json
import re
import shutil
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent
SRC = RAIZ / "src"
OUT = RAIZ / "out"

sys.path.insert(0, str(SRC))
import landing  # noqa: E402

VERSAO = "v2.0.0-beta.2"
REPO = "https://github.com/Lima-Ricardo/TinoDB-beta"
RELEASE = f"{REPO}/releases/tag/{VERSAO}"
ISSUES = f"{REPO}/issues/new/choose"

GRUPOS = {
    "pt": {
        "comecar": "Começar",
        "usuario": "Usuário geral",
        "graficos": "Gráficos e dashboards",
        "analista": "Analista de dados",
        "dev": "Desenvolvedor",
        "engenheiro": "Engenheiro de dados",
        "dba": "DBA",
        "referencia": "Referência",
    },
    "en": {
        "comecar": "Get started",
        "usuario": "General user",
        "graficos": "Charts and dashboards",
        "analista": "Data analyst",
        "dev": "Developer",
        "engenheiro": "Data engineer",
        "dba": "DBA",
        "referencia": "Reference",
    },
}
ORDEM_GRUPOS = ["comecar", "usuario", "graficos", "analista", "dev", "engenheiro", "dba", "referencia"]

UI = {
    "pt": {
        "docs": "Manual", "download": "Download", "proposta": "Proposta",
        "busca": "Procurar no manual", "nesta": "Nesta página", "anterior": "Anterior",
        "proximo": "Próximo", "relatar": "Encontrou um erro nesta página? Abra uma issue",
        "beta": "Beta", "baixar": "Baixar a beta", "inicio": "Início", "menu": "Menu",
        "sem_resultado": "Nada encontrado", "idioma": "English", "outro": "en",
        "lang": "pt-BR", "titulo_docs": "Manual do TinoDB", "indice": "Índice do manual",
        "aviso_beta": "Você está lendo o manual da <strong>beta pública 2.0</strong>. Comandos e telas podem mudar até a versão final.",
    },
    "en": {
        "docs": "Docs", "download": "Download", "proposta": "Why TinoDB",
        "busca": "Search the docs", "nesta": "On this page", "anterior": "Previous",
        "proximo": "Next", "relatar": "Found a problem on this page? Open an issue",
        "beta": "Beta", "baixar": "Download the beta", "inicio": "Home", "menu": "Menu",
        "sem_resultado": "No results", "idioma": "Português", "outro": "pt",
        "lang": "en", "titulo_docs": "TinoDB documentation", "indice": "Docs contents",
        "aviso_beta": "You are reading the docs for the <strong>2.0 public beta</strong>. Commands and screens may change before the final release.",
    },
}

# ---------------------------------------------------------------- Markdown

SQL_KW = (
    "SELECT FROM WHERE JOIN LEFT RIGHT FULL OUTER INNER CROSS ON AS AND OR NOT IN IS NULL "
    "GROUP BY ORDER HAVING LIMIT TOP DISTINCT COUNT SUM AVG MIN MAX CASE WHEN THEN ELSE END "
    "CREATE ALTER DROP TRUNCATE RENAME TO ADD COLUMN TYPE SET INSERT INTO VALUE VALUES BULK "
    "UPDATE DELETE UNDELETE MERGE USING MATCHED FACT DIMENSION BRIDGE CATALOG CATALOGS SECTION SECTIONS "
    "TABLE TABLES MUTABLE IDEMPOTENT PRIMARY KEY KEYS AUTO REF REQUIRED OPTIONAL CARRY CHECK UNIQUE "
    "DEFAULT PATTERN SENSITIVE PARSE DIM GRAIN MEASURES MEASURE LATEST OLDEST EXPLORE EMIT FOR EACH "
    "BALANCE CANCEL ITEMS MOTIVO MVW VIEW INCREMENTAL REFRESH REPLACE IF EXISTS CASCADE COPY WITH "
    "SHOW DESCRIBE COMMENT EXPLAIN ANALYZE KILL SESSION SESSIONS USER USERS PASSWORD ENABLE DISABLE MFA "
    "UNLOCK GRANT REVOKE RLS REQUIRE UNMASK LEITOR SERVICO ENGENHEIRO DBA TOKEN TOKENS READ WRITE EXPIRES DAYS "
    "HOURS MINUTES AGO OF BACKUP RESTORE CLONE RECOVERY VACUUM OPTIMIZE STORAGE DRY RUN RETAIN UNDROP DROPPED "
    "DEDUPE EXACT COLLATE MATCH AGAINST BOOLEAN MODE DECLARE FUNCTION RETURNS RETURN TRIGGER LOGIN EXPORT "
    "POWERBI ALL NONE UNDO IMPORT LAST RULES ENCODINGS FUNCTIONS TRIGGERS MEASURES BACKUPS GRANTS "
    "STRING INT ID DECIMAL BOOLEAN DATE DATETIME GUID JSON TRUE FALSE NOW TODAY PERCENT TOTAL OVER PARTITION "
    "BETWEEN LIKE ILIKE BEGIN COMMIT ROLLBACK WITH RECURSIVE QUALIFY ROW_NUMBER RANK FIRST"
).split()
SQL_KW_SET = set(SQL_KW)

LINGUAGENS_SQL = {"sql", "tsql"}
COMENTARIO = {"sql": "--", "tsql": "--", "bash": "#", "powershell": "#", "toml": "#",
              "python": "#", "text": None, "json": None, "csharp": "//", "js": "//",
              "javascript": "//", "java": "//", "rust": "//", "ini": "#", "yaml": "#"}


def destacar(codigo: str, lingua: str) -> str:
    """Realce simples: comentários, textos, números e (no SQL) palavras-chave."""
    marca = COMENTARIO.get(lingua, "#" if lingua else None)
    partes = []
    for linha in codigo.split("\n"):
        saida = []
        i = 0
        while i < len(linha):
            c = linha[i]
            if marca and linha.startswith(marca, i):
                saida.append(f'<span class="c">{html.escape(linha[i:])}</span>')
                break
            if c in "'\"":
                j = i + 1
                while j < len(linha) and linha[j] != c:
                    j += 1
                trecho = linha[i:j + 1]
                saida.append(f'<span class="s">{html.escape(trecho)}</span>')
                i = j + 1
                continue
            m = re.match(r"[A-Za-z_@][A-Za-z0-9_]*", linha[i:])
            if m:
                palavra = m.group(0)
                if lingua in LINGUAGENS_SQL and palavra.upper() in SQL_KW_SET and palavra.isupper():
                    saida.append(f'<span class="k">{palavra}</span>')
                else:
                    saida.append(html.escape(palavra))
                i += len(palavra)
                continue
            m = re.match(r"\d+(\.\d+)?", linha[i:])
            if m and (i == 0 or not linha[i - 1].isalnum()):
                saida.append(f'<span class="n">{m.group(0)}</span>')
                i += len(m.group(0))
                continue
            saida.append(html.escape(c))
            i += 1
        partes.append("".join(saida))
    return "\n".join(partes)


def slugify(texto: str) -> str:
    import unicodedata
    t = unicodedata.normalize("NFKD", texto).encode("ascii", "ignore").decode()
    t = re.sub(r"<[^>]+>", "", t)
    t = re.sub(r"[^a-zA-Z0-9]+", "-", t).strip("-").lower()
    return t or "secao"


class Contexto:
    def __init__(self, idioma: str, slugs: set[str]):
        self.idioma = idioma
        self.slugs = slugs
        self.faltando: list[str] = []
        self.ancoras: list[tuple[str, str]] = []   # (página de destino, âncora) para conferir


def link(url: str, ctx: Contexto) -> str:
    if url.startswith("doc:"):
        alvo = url[4:]
        slug, _, ancora = alvo.partition("#")
        if slug and slug not in ctx.slugs:
            ctx.faltando.append(slug)
        if ancora:
            ctx.ancoras.append((slug, ancora))
        return (f"{slug}.html" if slug else "") + (f"#{ancora}" if ancora else "")
    if url.startswith("img:"):
        return f"../../assets/img/{url[4:]}"
    if url == "release:":
        return RELEASE
    if url == "issues:":
        return ISSUES
    return url


def inline(texto: str, ctx: Contexto) -> str:
    codigos: list[str] = []

    def guarda(m):
        codigos.append(f"<code>{html.escape(m.group(1))}</code>")
        return f"\x00{len(codigos) - 1}\x00"

    t = re.sub(r"`([^`]+)`", guarda, texto)
    t = html.escape(t, quote=False)

    def lnk(m):
        rotulo, url = m.group(1), m.group(2)
        destino = link(url, ctx)
        externo = destino.startswith("http") and "Lima-Ricardo.github.io" not in destino
        alvo = ' target="_blank" rel="noopener"' if externo else ""
        return f'<a href="{html.escape(destino)}"{alvo}>{rotulo}</a>'

    t = re.sub(r"\[([^\]]+)\]\(([^)\s]+)\)", lnk, t)
    t = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", t)
    t = re.sub(r"(?<![\w*])\*(?!\s)(.+?)(?<!\s)\*(?![\w*])", r"<em>\1</em>", t)
    t = re.sub(r"\x00(\d+)\x00", lambda m: codigos[int(m.group(1))], t)
    return t


CALLOUTS = {
    "NOTE": ("nota", {"pt": "Nota", "en": "Note"}),
    "TIP": ("dica", {"pt": "Dica", "en": "Tip"}),
    "IMPORTANT": ("importante", {"pt": "Importante", "en": "Important"}),
    "WARNING": ("atencao", {"pt": "Atenção", "en": "Warning"}),
    "EXAMPLE": ("exemplo", {"pt": "Exemplo", "en": "Example"}),
}


def markdown(texto: str, ctx: Contexto) -> tuple[str, list[tuple[int, str, str]]]:
    linhas = texto.strip("\n").split("\n")
    saida: list[str] = []
    toc: list[tuple[int, str, str]] = []
    usados: dict[str, int] = {}
    i = 0

    def ancora(titulo: str) -> str:
        base = slugify(titulo)
        n = usados.get(base, 0)
        usados[base] = n + 1
        return base if n == 0 else f"{base}-{n + 1}"

    def lista(inicio: int) -> int:
        """Lista com até dois níveis (sub-itens com 2+ espaços)."""
        j = inicio
        ordenada = bool(re.match(r"\d+\. ", linhas[j]))
        tag = "ol" if ordenada else "ul"
        itens: list[list[str]] = []
        while j < len(linhas):
            ln = linhas[j]
            if re.match(r"(\d+\. |- )", ln):
                itens.append([re.sub(r"^(\d+\. |- )", "", ln), ""])
                j += 1
            elif re.match(r"\s{2,}(\d+\. |- )", ln) and itens:
                itens[-1][1] += ln.strip() + "\n"
                j += 1
            elif ln.startswith("  ") and ln.strip() and itens:
                itens[-1][0] += " " + ln.strip()
                j += 1
            else:
                break
        partes = [f"<{tag}>"]
        for texto_item, sub in itens:
            sub_html = ""
            if sub:
                sub_linhas = sub.strip("\n").split("\n")
                st = "ol" if re.match(r"\d+\. ", sub_linhas[0]) else "ul"
                sub_html = f"<{st}>" + "".join(
                    f"<li>{inline(re.sub(r'^(\d+\. |- )', '', s), ctx)}</li>" for s in sub_linhas
                ) + f"</{st}>"
            partes.append(f"<li>{inline(texto_item, ctx)}{sub_html}</li>")
        partes.append(f"</{tag}>")
        saida.append("".join(partes))
        return j

    while i < len(linhas):
        ln = linhas[i]
        if not ln.strip():
            i += 1
            continue
        m = re.match(r"```(\w*)\s*(.*)$", ln)
        if m:
            lingua, titulo = m.group(1).lower(), m.group(2)
            j = i + 1
            bloco = []
            while j < len(linhas) and not linhas[j].startswith("```"):
                bloco.append(linhas[j])
                j += 1
            codigo = "\n".join(bloco)
            rotulo = {"sql": "SQL", "tsql": "SQL", "bash": "Bash", "powershell": "PowerShell",
                      "python": "Python", "toml": "tino.toml", "json": "JSON", "text": "Texto" if ctx.idioma == "pt" else "Text",
                      "csharp": "C#", "js": "JavaScript", "javascript": "JavaScript", "java": "Java", "rust": "Rust"}.get(lingua, lingua.upper() or "")
            if titulo:
                rotulo = titulo
            saida.append(
                f'<div class="codebox"><div class="codebar"><span>{html.escape(rotulo)}</span>'
                f'<button class="copy" type="button" aria-label="Copiar">{"Copiar" if ctx.idioma == "pt" else "Copy"}</button></div>'
                f'<pre><code class="lang-{lingua}">{destacar(codigo, lingua)}</code></pre></div>'
            )
            i = j + 1
            continue
        m = re.match(r"(#{2,4}) (.+)$", ln)
        if m:
            nivel = len(m.group(1))
            titulo = m.group(2).strip()
            a = ancora(titulo)
            if nivel in (2, 3):
                toc.append((nivel, a, re.sub(r"`", "", titulo)))
            saida.append(f'<h{nivel} id="{a}"><a class="anchor" href="#{a}" aria-hidden="true">#</a>{inline(titulo, ctx)}</h{nivel}>')
            i += 1
            continue
        m = re.match(r"!\[([^\]]*)\]\(([^)]+)\)\s*$", ln)
        if m:
            alt, url = m.group(1), link(m.group(2), ctx)
            saida.append(
                f'<figure><a href="{html.escape(url)}" target="_blank" rel="noopener"><img src="{html.escape(url)}" alt="{html.escape(alt)}" loading="lazy"></a>'
                f"<figcaption>{inline(alt, ctx)}</figcaption></figure>"
            )
            i += 1
            continue
        if ln.startswith(">"):
            bloco = []
            while i < len(linhas) and linhas[i].startswith(">"):
                bloco.append(linhas[i][1:].lstrip())
                i += 1
            tipo = "nota"
            titulo_c = CALLOUTS["NOTE"][1][ctx.idioma]
            m2 = re.match(r"\[!(\w+)\]\s*(.*)$", bloco[0])
            if m2 and m2.group(1).upper() in CALLOUTS:
                tipo, nomes = CALLOUTS[m2.group(1).upper()]
                titulo_c = m2.group(2) or nomes[ctx.idioma]
                bloco = bloco[1:]
            corpo, _ = markdown("\n".join(bloco), ctx)
            saida.append(f'<div class="callout {tipo}"><p class="callout-title">{inline(titulo_c, ctx)}</p>{corpo}</div>')
            continue
        if ln.startswith("|") and i + 1 < len(linhas) and re.match(r"\|[\s:|-]+\|?\s*$", linhas[i + 1]):
            cab = [c.strip() for c in ln.strip().strip("|").split("|")]
            i += 2
            corpo = []
            while i < len(linhas) and linhas[i].startswith("|"):
                bruto = linhas[i].strip().strip("|")
                celulas = [c.strip() for c in re.split(r"(?<!\\)\|", bruto)]
                corpo.append([c.replace("\\|", "|") for c in celulas])
                i += 1
            th = "".join(f"<th>{inline(c, ctx)}</th>" for c in cab)
            trs = "".join("<tr>" + "".join(f"<td>{inline(c, ctx)}</td>" for c in linha) + "</tr>" for linha in corpo)
            saida.append(f'<div class="table-wrap"><table><thead><tr>{th}</tr></thead><tbody>{trs}</tbody></table></div>')
            continue
        if re.match(r"(\d+\. |- )", ln):
            i = lista(i)
            continue
        if ln.strip() == "---":
            saida.append("<hr>")
            i += 1
            continue
        # Parágrafo
        par = [ln.strip()]
        i += 1
        while i < len(linhas) and linhas[i].strip() and not re.match(r"(#{2,4} |```|>|\||- |\d+\. |!\[)", linhas[i]):
            par.append(linhas[i].strip())
            i += 1
        saida.append(f"<p>{inline(' '.join(par), ctx)}</p>")
    return "\n".join(saida), toc


# ---------------------------------------------------------------- Páginas


def ler_paginas(idioma: str) -> list[dict]:
    paginas = []
    for arq in sorted((SRC / "content" / idioma).glob("*.md")):
        texto = arq.read_text(encoding="utf-8")
        for bloco in re.split(r"(?m)^@@@ ", texto)[1:]:
            cab, _, corpo = bloco.partition("\n")
            slug, titulo, grupo = [p.strip() for p in cab.split("|")]
            resumo = ""
            m = re.match(r"\s*:resumo:\s*(.+)\n", corpo)
            if m:
                resumo = m.group(1).strip()
                corpo = corpo[m.end():]
            paginas.append({"slug": slug, "titulo": titulo, "grupo": grupo, "corpo": corpo, "resumo": resumo, "arquivo": arq.name})
    return paginas


def cabecalho(idioma: str, base: str, ativo: str, outro_href: str) -> str:
    u = UI[idioma]
    inicio = f"{base}" + ("index.html" if idioma == "pt" else "en/index.html")
    docs = f"{base}docs/{idioma}/introducao.html"
    return f"""
<header class="topbar">
  <div class="topbar-inner">
    <a class="brand" href="{inicio}"><img src="{base}assets/img/logo.png" alt="TinoDB"><span class="badge-beta">{u['beta']}</span></a>
    <button class="menu-toggle" type="button" aria-label="{u['menu']}" aria-expanded="false">☰</button>
    <nav class="mainnav" aria-label="principal">
      <a href="{inicio}#proposta" class="{'on' if ativo == 'proposta' else ''}">{u['proposta']}</a>
      <a href="{inicio}#download" class="{'on' if ativo == 'download' else ''}">{u['download']}</a>
      <a href="{docs}" class="{'on' if ativo == 'docs' else ''}">{u['docs']}</a>
      <a href="{REPO}" target="_blank" rel="noopener" class="gh" aria-label="GitHub">GitHub</a>
      <a href="{outro_href}" class="lang" hreflang="{u['outro']}">{u['idioma']}</a>
      <a href="{RELEASE}" class="btn btn-primary btn-sm" target="_blank" rel="noopener">{u['baixar']}</a>
    </nav>
  </div>
</header>"""


def _versao_assets() -> str:
    """Resumo do CSS e do JS: muda o endereço quando eles mudam (sem cache velho)."""
    import hashlib
    h = hashlib.sha256()
    for arq in ("css/site.css", "js/site.js"):
        h.update((SRC / "assets" / arq).read_bytes())
    return h.hexdigest()[:10]


V = _versao_assets()


def html_base(idioma: str, titulo: str, descricao: str, base: str, corpo: str, classe: str) -> str:
    return f"""<!doctype html>
<html lang="{UI[idioma]['lang']}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(titulo)}</title>
<meta name="description" content="{html.escape(descricao)}">
<meta property="og:title" content="{html.escape(titulo)}">
<meta property="og:description" content="{html.escape(descricao)}">
<meta property="og:image" content="{base}assets/img/logo.png">
<link rel="icon" href="{base}assets/img/favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="{base}assets/css/site.css?v={V}">
</head>
<body class="{classe}">
{corpo}
<script src="{base}assets/js/site.js?v={V}"></script>
</body>
</html>
"""


def gerar_docs(idioma: str) -> list[str]:
    paginas = ler_paginas(idioma)
    slugs = {p["slug"] for p in paginas}
    ctx = Contexto(idioma, slugs)
    u = UI[idioma]
    base = "../../"
    destino = OUT / "docs" / idioma
    destino.mkdir(parents=True, exist_ok=True)

    por_grupo: dict[str, list[dict]] = {g: [] for g in ORDEM_GRUPOS}
    for p in paginas:
        if p["grupo"] not in por_grupo:
            raise SystemExit(f"grupo desconhecido {p['grupo']} em {p['slug']}")
        por_grupo[p["grupo"]].append(p)
    ordenadas = [p for g in ORDEM_GRUPOS for p in por_grupo[g]]
    indice_busca = []

    for n, p in enumerate(ordenadas):
        corpo_html, toc = markdown(p["corpo"], ctx)
        nav = []
        for g in ORDEM_GRUPOS:
            if not por_grupo[g]:
                continue
            aberto = " open" if g == p["grupo"] else ""
            itens = "".join(
                f'<li><a href="{q["slug"]}.html"{" class=\"on\" aria-current=\"page\"" if q["slug"] == p["slug"] else ""}>{html.escape(q["titulo"])}</a></li>'
                for q in por_grupo[g]
            )
            nav.append(f'<details class="navgroup"{aberto}><summary>{GRUPOS[idioma][g]}</summary><ul>{itens}</ul></details>')
        toc_html = "".join(
            f'<li class="l{nivel}"><a href="#{a}">{html.escape(t)}</a></li>' for nivel, a, t in toc
        )
        ant = ordenadas[n - 1] if n > 0 else None
        prox = ordenadas[n + 1] if n + 1 < len(ordenadas) else None
        pn = '<nav class="prevnext">'
        pn += f'<a class="prev" href="{ant["slug"]}.html"><small>{u["anterior"]}</small>{html.escape(ant["titulo"])}</a>' if ant else "<span></span>"
        pn += f'<a class="next" href="{prox["slug"]}.html"><small>{u["proximo"]}</small>{html.escape(prox["titulo"])}</a>' if prox else "<span></span>"
        pn += "</nav>"
        outro = "en" if idioma == "pt" else "pt"
        outro_href = f"../{outro}/{p['slug']}.html"
        resumo = f'<p class="lead">{inline(p["resumo"], ctx)}</p>' if p["resumo"] else ""
        conteudo = f"""
{cabecalho(idioma, base, 'docs', outro_href)}
<div class="docs">
  <aside class="sidebar" aria-label="{u['docs']}">
    <div class="search"><input type="search" id="busca" placeholder="{u['busca']}" autocomplete="off" aria-label="{u['busca']}"><ul id="resultados" hidden></ul></div>
    <button class="navbtn" type="button" aria-expanded="false">☰ {u['indice']} <span>· {html.escape(p['titulo'])}</span></button>
    <div class="navwrap">{''.join(nav)}</div>
  </aside>
  <main class="content" id="conteudo">
    <nav class="breadcrumb"><a href="{base}{'index.html' if idioma == 'pt' else 'en/index.html'}">{u['inicio']}</a> / <a href="introducao.html">{u['docs']}</a> / <span>{GRUPOS[idioma][p['grupo']]}</span></nav>
    <div class="betanote">{u['aviso_beta']}</div>
    <article>
      <h1>{html.escape(p['titulo'])}</h1>
      {resumo}
      {corpo_html}
    </article>
    {pn}
    <p class="feedback"><a href="{ISSUES}" target="_blank" rel="noopener">{u['relatar']}</a></p>
  </main>
  <aside class="toc" aria-label="{u['nesta']}"><p>{u['nesta']}</p><ul>{toc_html}</ul></aside>
</div>
<footer class="footer small">{landing.rodape(idioma, base)}</footer>
<script>window.TINO_BUSCA = "busca.json"; window.TINO_SEM = {json.dumps(u['sem_resultado'])};</script>"""
        titulo = f"{p['titulo']} · {u['titulo_docs']}"
        descr = p["resumo"] or p["titulo"]
        (destino / f"{p['slug']}.html").write_text(
            html_base(idioma, titulo, re.sub(r"[`*]", "", descr), base, conteudo, "page-docs"), encoding="utf-8")
        texto_puro = re.sub(r"<[^>]+>", " ", corpo_html)
        texto_puro = html.unescape(re.sub(r"\s+", " ", texto_puro))
        indice_busca.append({
            "s": p["slug"], "t": p["titulo"], "g": GRUPOS[idioma][p["grupo"]],
            "h": [[a, t] for _, a, t in toc], "x": texto_puro[:6000],
        })
    (destino / "busca.json").write_text(json.dumps(indice_busca, ensure_ascii=False), encoding="utf-8")
    if ctx.faltando:
        print(f"[{idioma}] links para páginas inexistentes: {sorted(set(ctx.faltando))}")
    quebradas = []
    for slug, ancora in set(ctx.ancoras):
        arq = destino / f"{slug}.html"
        if not arq.exists() or f'id="{ancora}"' not in arq.read_text(encoding="utf-8"):
            quebradas.append(f"{slug}#{ancora}")
    if quebradas:
        print(f"[{idioma}] âncoras inexistentes: {sorted(quebradas)}")
    return [p["slug"] for p in ordenadas]


# ---------------------------------------------------------------- Manual no repositório (Markdown do GitHub)

SITE = "https://lima-ricardo.github.io/TinoDB-beta"
OUT_REPO = RAIZ / "out-repo"


def ancora_github(titulo: str) -> str:
    """Âncora que o GitHub gera para um título (mantém acentos)."""
    t = titulo.replace("`", "").strip().lower()
    t = re.sub(r"[^\w\- ]", "", t)
    return t.replace(" ", "-")


def titulos(corpo: str) -> dict[str, str]:
    """Âncora do site → âncora do GitHub, para os títulos de uma página."""
    mapa: dict[str, str] = {}
    usados_site: dict[str, int] = {}
    usados_gh: dict[str, int] = {}
    dentro_codigo = False
    for ln in corpo.split("\n"):
        if ln.startswith("```"):
            dentro_codigo = not dentro_codigo
            continue
        m = re.match(r"(#{2,4}) (.+)$", ln)
        if dentro_codigo or not m:
            continue
        t = m.group(2).strip()
        s, g = slugify(t), ancora_github(t)
        ns, ng = usados_site.get(s, 0), usados_gh.get(g, 0)
        usados_site[s], usados_gh[g] = ns + 1, ng + 1
        mapa[s if ns == 0 else f"{s}-{ns + 1}"] = g if ng == 0 else f"{g}-{ng}"
    return mapa


REPO_UI = {
    "pt": {"site": "Leia no site", "outro": "🇺🇸 English", "ant": "Anterior", "prox": "Próximo",
           "indice": "Índice do manual", "titulo": "Manual do TinoDB 2.0 (beta)",
           "intro": "O manual completo, organizado por perfil. Também no site, com busca:"},
    "en": {"site": "Read on the website", "outro": "🇧🇷 Português", "ant": "Previous", "prox": "Next",
           "indice": "Docs contents", "titulo": "TinoDB 2.0 documentation (beta)",
           "intro": "The complete documentation, organized by role. Also on the website, with search:"},
}


def exportar_repo() -> None:
    """Gera docs/pt e docs/en em Markdown do GitHub, a partir do mesmo conteúdo do site."""
    if OUT_REPO.exists():
        shutil.rmtree(OUT_REPO)
    paginas = {i: ler_paginas(i) for i in ("pt", "en")}
    mapas = {i: {p["slug"]: titulos(p["corpo"]) for p in paginas[i]} for i in paginas}
    problemas: list[str] = []
    for idioma, lista in paginas.items():
        r = REPO_UI[idioma]
        outro = "en" if idioma == "pt" else "pt"
        destino = OUT_REPO / "docs" / idioma
        destino.mkdir(parents=True)
        por_grupo = {g: [p for p in lista if p["grupo"] == g] for g in ORDEM_GRUPOS}
        ordenadas = [p for g in ORDEM_GRUPOS for p in por_grupo[g]]

        def trocar_link(m, pagina):
            rotulo, url = m.group(1), m.group(2)
            if url.startswith("doc:"):
                slug, _, a = url[4:].partition("#")
                slug = slug or pagina
                alvo = f"{slug}.md" if slug != pagina else ""
                if a:
                    gh = mapas[idioma].get(slug, {}).get(a)
                    if gh is None:
                        problemas.append(f"{idioma}/{pagina}: {url}")
                        gh = a
                    alvo += f"#{gh}"
                return f"[{rotulo}]({alvo})"
            if url.startswith("img:"):
                return f"[{rotulo}](../../site/src/assets/img/{url[4:]})"
            if url == "release:":
                return f"[{rotulo}]({RELEASE})"
            if url == "issues:":
                return f"[{rotulo}]({ISSUES})"
            return m.group(0)

        for n, p in enumerate(ordenadas):
            corpo = p["corpo"].strip("\n")
            # Avisos: o GitHub só aceita o tipo sozinho na linha ([!EXAMPLE] vira NOTE com título em negrito).
            def aviso(m):
                tipo, titulo = m.group(1).upper(), m.group(2).strip()
                tipo = {"EXAMPLE": "NOTE"}.get(tipo, tipo)
                return f"> [!{tipo}]" + (f"\n> **{titulo}**" if titulo else "")
            corpo = re.sub(r"(?m)^> \[!(\w+)\][ \t]*(.*)$", aviso, corpo)
            corpo = re.sub(r"(?<!!)\[([^\]]+)\]\(([^)\s]+)\)", lambda m: trocar_link(m, p["slug"]), corpo)
            corpo = re.sub(r"!\[([^\]]*)\]\(img:([^)]+)\)", r"![\1](../../site/src/assets/img/\2)", corpo)
            nav = []
            if n > 0:
                nav.append(f"← {r['ant']}: [{ordenadas[n - 1]['titulo']}]({ordenadas[n - 1]['slug']}.md)")
            nav.append(f"[{r['indice']}](README.md)")
            if n + 1 < len(ordenadas):
                nav.append(f"{r['prox']}: [{ordenadas[n + 1]['titulo']}]({ordenadas[n + 1]['slug']}.md) →")
            topo = (f"> 📘 **{r['site']}:** [{p['titulo']}]({SITE}/docs/{idioma}/{p['slug']}.html)"
                    f" · [{r['outro']}](../{outro}/{p['slug']}.md)")
            texto = (f"# {p['titulo']}\n\n{topo}\n\n" + (f"*{p['resumo']}*\n\n" if p["resumo"] else "")
                     + corpo + "\n\n---\n\n" + " · ".join(nav) + "\n")
            (destino / f"{p['slug']}.md").write_text(texto, encoding="utf-8")

        linhas = [f"# {r['titulo']}", "",
                  f"> 📘 {r['intro']} **[{SITE}/docs/{idioma}/introducao.html]({SITE}/docs/{idioma}/introducao.html)**", "",
                  f"[{r['outro']}](../{outro}/README.md)", ""]
        for g in ORDEM_GRUPOS:
            if not por_grupo[g]:
                continue
            linhas += [f"## {GRUPOS[idioma][g]}", "", "| | |", "|---|---|"]
            for p in por_grupo[g]:
                resumo = p["resumo"].replace("|", "\\|")
                linhas.append(f"| [{p['titulo']}]({p['slug']}.md) | {resumo} |")
            linhas.append("")
        (destino / "README.md").write_text("\n".join(linhas), encoding="utf-8")
    if problemas:
        print("âncoras sem correspondente no Markdown:", problemas)
    print("ok:", OUT_REPO)


def main() -> None:
    if OUT.exists():
        shutil.rmtree(OUT)
    OUT.mkdir()
    shutil.copytree(SRC / "assets", OUT / "assets")
    slugs = {}
    for idioma in ("pt", "en"):
        slugs[idioma] = gerar_docs(idioma)
        print(f"[{idioma}] {len(slugs[idioma])} páginas")
    if slugs["pt"] != slugs["en"]:
        print("AVISO: páginas diferentes entre pt e en:",
              sorted(set(slugs["pt"]) ^ set(slugs["en"])))
    for idioma in ("pt", "en"):
        base = "" if idioma == "pt" else "../"
        pasta = OUT if idioma == "pt" else OUT / "en"
        pasta.mkdir(exist_ok=True)
        outro_href = "en/index.html" if idioma == "pt" else "../index.html"
        corpo = cabecalho(idioma, base, "proposta", outro_href) + landing.pagina(idioma, base) + \
            f'<footer class="footer">{landing.rodape(idioma, base)}</footer>'
        (pasta / "index.html").write_text(
            html_base(idioma, landing.TITULO[idioma], landing.DESCRICAO[idioma], base, corpo, "page-landing"),
            encoding="utf-8")
    (OUT / ".nojekyll").write_text("", encoding="utf-8")
    (OUT / "404.html").write_text(
        html_base("pt", "Página não encontrada · TinoDB", "Página não encontrada", "/TinoDB-beta/",
                  cabecalho("pt", "/TinoDB-beta/", "", "/TinoDB-beta/en/index.html") +
                  '<main class="notfound"><h1>404</h1><p>Página não encontrada / Page not found.</p>'
                  '<p><a class="btn btn-primary" href="/TinoDB-beta/">TinoDB</a> '
                  '<a class="btn" href="/TinoDB-beta/docs/pt/introducao.html">Manual</a> '
                  '<a class="btn" href="/TinoDB-beta/docs/en/introducao.html">Docs</a></p></main>', "page-404"),
        encoding="utf-8")
    print("ok:", OUT)
    exportar_repo()


if __name__ == "__main__":
    main()
