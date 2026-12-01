"""Landing page do TinoDB (pt e en)."""

VERSAO = "v2.0.0-beta.2"
REPO = "https://github.com/Lima-Ricardo/TinoDB-beta"
RELEASE = f"{REPO}/releases/tag/{VERSAO}"
BAIXAR = f"{REPO}/releases/download/{VERSAO}"
ISSUES = f"{REPO}/issues/new/choose"

TITULO = {
    "pt": "TinoDB · Grava como NoSQL, consulta como estrela (beta 2.0)",
    "en": "TinoDB · Write like NoSQL, query like a star schema (2.0 beta)",
}
DESCRICAO = {
    "pt": "Banco de dados que recebe JSON e entrega fatos e dimensões (Kimball) prontos para SQL e Power BI. Beta pública gratuita para Windows, Linux e macOS.",
    "en": "A database that takes JSON and serves Kimball facts and dimensions ready for SQL and Power BI. Free public beta for Windows, Linux and macOS.",
}

ARQUIVOS = [
    # (arquivo, rótulo pt, rótulo en, tamanho)
    (f"tinodb-{VERSAO}-windows-x64-instalador.exe", "Windows · instalador (recomendado)", "Windows · installer (recommended)", "31,6 MB"),
    (f"tinodb-{VERSAO}-windows-x64.zip", "Windows · portátil (.zip)", "Windows · portable (.zip)", "56,8 MB"),
    ("tinodb_2.0.0-beta.2_amd64.deb", "Linux Debian/Ubuntu · x64", "Linux Debian/Ubuntu · x64", "56,6 MB"),
    ("tinodb_2.0.0-beta.2_arm64.deb", "Linux Debian/Ubuntu · ARM64", "Linux Debian/Ubuntu · ARM64", "54,1 MB"),
    ("tinodb-2.0.0-beta.2-1.x86_64.rpm", "Linux Red Hat/Fedora/Rocky · x64", "Linux Red Hat/Fedora/Rocky · x64", "58,5 MB"),
    ("tinodb-2.0.0-beta.2-1.aarch64.rpm", "Linux Red Hat/Fedora/Rocky · ARM64", "Linux Red Hat/Fedora/Rocky · ARM64", "55,5 MB"),
    (f"tinodb-{VERSAO}-linux-x64.tar.gz", "Linux portátil · x64", "Linux portable · x64", "55,5 MB"),
    (f"tinodb-{VERSAO}-linux-arm64.tar.gz", "Linux portátil · ARM64", "Linux portable · ARM64", "52,2 MB"),
    (f"tinodb-{VERSAO}-macos-arm64.tar.gz", "macOS Apple Silicon (portátil)", "macOS Apple Silicon (portable)", "50,5 MB"),
    (f"tinodb-{VERSAO}-macos-x64.tar.gz", "macOS Intel (portátil)", "macOS Intel (portable)", "53,2 MB"),
]

T = {
    "pt": {
        "eyebrow": "Beta pública 2.0 · gratuita para testar",
        "h1": "Grava como NoSQL,<br><em>consulta como estrela.</em>",
        "sub": "O TinoDB recebe o JSON das suas aplicações do jeito que elas já mandam e entrega os mesmos dados ao analítico como <strong>fato e dimensão</strong>, prontos para SQL e para o <strong>Power BI</strong>. Um executável só, sem pipeline de ETL no meio.",
        "cta1": "Baixar a beta para Windows", "cta2": "Ler o manual",
        "meta": "Windows 10/11 e Server · Linux (.deb / .rpm) · macOS portátil · versão " + VERSAO,
        "tag": "<b>●</b> Estrela pronta no Power BI",
        "strip": "<strong>Isto é uma beta.</strong> Funciona de verdade e já passou por testes de carga, queda e instalação, mas ainda pode ter defeitos. Faça backup, teste com calma e nos conte o que encontrar.",
        "strip_link": "Relatar um problema",
        "k1": "A proposta", "h_prob": "Dois mundos que não se falam",
        "i_prob": "O desenvolvedor quer gravar JSON livre e rápido. O analista quer tabelas limpas em estrela. No meio, a empresa cola ETL, filas, jobs e cópias — cada peça é mais atraso, custo e ponto de falha.",
        "prob": [
            ("{ }", "O desenvolvedor", "Grava JSON livre, sem migrar esquema a cada mudança da API."),
            ("★", "O analista", "Precisa de fato e dimensão limpos, relacionados, para o Power BI e o Excel."),
            ("⚠", "O meio do caminho", "ETL, Kafka, Spark, warehouse e jobs agendados: horas de atraso e várias ferramentas para manter."),
        ],
        "k2": "Como funciona", "h_como": "Um motor, uma modelagem, do JSON ao BI",
        "i_como": "A gravação e a consulta são separadas: o JSON entra num motor de gravação rápido e durável, regras escritas uma vez montam a estrela, e o analítico em Parquet é atualizado a cada 20 segundos.",
        "flow": [
            ("Aplicação", "manda JSON pela API HTTP ou pelo conector Postgres"),
            ("Gravação", "valida, evita duplicar e confirma no disco"),
            ("Regras PARSE", "geram dimensões e fatos no mesmo instante"),
            ("Analítico", "Parquet colunar, publicado a cada 20 s"),
            ("SQL · Power BI · Excel", "a estrela chega pronta, com os relacionamentos"),
        ],
        "k3": "Funcionalidades", "h_func": "Tudo o que um warehouse operacional precisa",
        "i_func": "Da gravação à governança, com SQL simples e erros em português.",
        "func": [
            ("JSON → estrela", "EXPLORE faz o raio-x do JSON; PARSE DIM e PARSE FACT viram regras permanentes."),
            ("Pronto para o Power BI", "Conector PostgreSQL nativo, chaves e relacionamentos automáticos e exportação do modelo TMDL com medidas em DAX."),
            ("Gravação segura", "Idempotência, validação, quarentena, fsync antes de responder e gravação atômica com as regras."),
            ("SQL completo", "JOIN entre catálogos, medidas, calendário automático, busca textual, AS OF e DEDUPE."),
            ("Interface web", "Editor com abas, construtor visual em fluxo, gráficos, dashboards e importação de CSV/Excel."),
            ("API HTTP", "Chaves com escopo e validade para gravar e consultar por HTTP."),
            ("Segurança", "Usuários, papéis, MFA, segurança por linha, colunas sensíveis mascaradas e auditoria."),
            ("Operação", "Backup cifrado com o banco ligado, lixeira com UNDROP, VACUUM, OPTIMIZE e painel do DBA."),
        ],
        "k_viz": "Você escolhe", "h_viz": "Gráficos nativos ou a sua ferramenta de BI",
        "i_viz": "O TinoDB não impõe nada. Ele traz <strong>dashboards nativos</strong> (indicadores, gráficos, tabelas, páginas, tema e modo TV), sem instalar nada e sem licença. Se a empresa já usa Power BI, Excel ou outra ferramenta, é só conectar. Os dois caminhos leem os mesmos dados, com as mesmas medidas e permissões.",
        "viz": [("Nativo", "Gráfico em um clique no resultado, Painel com os gráficos fixados e dashboards completos dentro do próprio banco."), ("Sua ferramenta", "Power BI pelo conector PostgreSQL, com a estrela e as medidas prontas (TMDL); Excel e qualquer cliente Postgres."), ("As duas", "Operação olhando o dashboard nativo na TV; diretoria no Power BI. Mesmo modelo, mesma regra de negócio.")],
        "viz_btn": "Guia de gráficos e dashboards", "viz_ex": "Ver o exemplo do laboratório",
        "viz_alt": "Dashboard nativo do TinoDB com dados fictícios de um laboratório",
        "k4": "Para cada perfil", "h_perf": "Um manual feito para quem vai usar",
        "i_perf": "O manual é organizado por perfil, como no Microsoft Learn. Comece pelo seu.",
        "perf": [
            ("usuario-primeiros-passos", "Usuário geral", "Nunca usou um banco de dados?", ["Instalar passo a passo", "Importar uma planilha", "Consultar sem escrever SQL"]),
            ("analista-sql", "Analista de dados", "Chegar aos números", ["SQL, medidas e calendário", "Power BI e Excel", "Construtor em fluxo"]),
            ("dev-conexao", "Desenvolvedor", "Integrar sistemas", ["Conectar com drivers Postgres", "API HTTP com chaves", "Gravar, alterar e sincronizar"]),
            ("eng-explore-parse", "Engenheiro de dados", "Modelar e carregar", ["Do JSON à estrela", "Regras de qualidade", "COPY, eventos e otimização"]),
            ("dba-servico-config", "DBA", "Instalar, proteger e manter", ["Serviço, rede e TLS", "Usuários e segurança", "Backup e monitoramento"]),
        ],
        "mais": "Abrir o guia →",
        "k5": "Números medidos", "h_num": "Rápido o bastante para o dia a dia",
        "i_num": "Medido numa máquina de 16 núcleos com SSD (Windows 11). Os detalhes estão no manual.",
        "num": [("~11 mil", "pedidos/s gravados pela API, com fato e dimensões geradas"), ("2,3 ms", "para gravar um pedido sozinho"), ("~1 s", "estrela sobre 10 milhões de linhas"), ("−42%", "de disco no motor de gravação com o ZSTD da 2.0")],
        "k6": "Download", "h_dl": "Baixe a beta 2.0",
        "i_dl": "Gratuita para testar e usar, em quantos computadores quiser. O TinoDB roda no seu computador ou servidor e não envia dados para ninguém.",
        "dl_titulo": "Windows: instalador com serviço",
        "dl_texto": "Instala em Program Files, roda como serviço do Windows (inicia sozinho) e pode ir para o PATH.",
        "dl_passos": ["Baixe e execute o instalador.", "No aviso “O Windows protegeu o computador”: Mais informações → Executar assim mesmo (o executável ainda não tem assinatura digital).", "Marque Instalar como serviço e conclua.", "Abra http://localhost:8467 no navegador."],
        "dl_btn": "Baixar para Windows", "dl_todos": "Todos os arquivos e o SHA256SUMS", "dl_guia": "Passo a passo da instalação",
        "k7": "Sobre a beta", "h_beta": "O que significa ser beta",
        "beta": [
            ("Gratuita e sem prazo para expirar", "A versão instalada continua funcionando. Versões novas saem na página de Releases (use Watch → Releases para ser avisado)."),
            ("Sem garantia: faça backup", "Betas têm defeitos. O backup automático já vem ligado; guarde a chave de recuperação fora do computador."),
            ("Sua opinião manda", "Relate problemas, sugestões e dúvidas nas Issues. Não anexe dados pessoais ou confidenciais: o repositório é público."),
        ],
        "beta_btn": "Abrir uma issue", "lim": "Limitações conhecidas",
    },
    "en": {
        "eyebrow": "2.0 public beta · free to try",
        "h1": "Write like NoSQL,<br><em>query like a star schema.</em>",
        "sub": "TinoDB takes the JSON your applications already send and serves the same data to analytics as <strong>facts and dimensions</strong>, ready for SQL and <strong>Power BI</strong>. A single executable, with no ETL pipeline in between.",
        "cta1": "Download the beta for Windows", "cta2": "Read the docs",
        "meta": "Windows 10/11 and Server · Linux (.deb / .rpm) · portable macOS · version " + VERSAO,
        "tag": "<b>●</b> Star schema ready in Power BI",
        "strip": "<strong>This is a beta.</strong> It works for real and has passed load, crash and installation tests, but it may still have bugs. Keep backups, test calmly and tell us what you find.",
        "strip_link": "Report a problem",
        "k1": "Why TinoDB", "h_prob": "Two worlds that don't talk",
        "i_prob": "Developers want to write free-form JSON fast. Analysts want clean star schemas. In between, companies glue ETL, queues, jobs and copies — every piece adds delay, cost and failure points.",
        "prob": [
            ("{ }", "The developer", "Writes free-form JSON without migrating a schema at every API change."),
            ("★", "The analyst", "Needs clean, related facts and dimensions for Power BI and Excel."),
            ("⚠", "Everything in between", "ETL, Kafka, Spark, warehouses and scheduled jobs: hours of delay and many tools to maintain."),
        ],
        "k2": "How it works", "h_como": "One engine, one model, from JSON to BI",
        "i_como": "Writes and queries are separated: JSON lands in a fast, durable write engine, rules written once build the star schema, and the Parquet analytical layer refreshes every 20 seconds.",
        "flow": [
            ("Application", "sends JSON through the HTTP API or the Postgres connector"),
            ("Write engine", "validates, prevents duplicates and syncs to disk"),
            ("PARSE rules", "build dimensions and facts at the same instant"),
            ("Analytics", "columnar Parquet, published every 20 s"),
            ("SQL · Power BI · Excel", "the star schema arrives ready, with relationships"),
        ],
        "k3": "Features", "h_func": "Everything an operational warehouse needs",
        "i_func": "From ingestion to governance, with plain SQL and clear error messages.",
        "func": [
            ("JSON → star schema", "EXPLORE profiles the JSON; PARSE DIM and PARSE FACT become permanent rules."),
            ("Power BI ready", "Native PostgreSQL connector, automatic keys and relationships, and TMDL model export with DAX measures."),
            ("Safe writes", "Idempotency, validation, quarantine, fsync before replying and atomic writes with the rules."),
            ("Full SQL", "Cross-catalog JOINs, measures, automatic calendar, full-text search, AS OF and DEDUPE."),
            ("Web console", "Tabbed editor, visual flow builder, charts, dashboards and CSV/Excel import."),
            ("HTTP API", "Scoped, expiring keys to write and query over HTTP."),
            ("Security", "Users, roles, MFA, row-level security, masked sensitive columns and auditing."),
            ("Operations", "Encrypted online backups, recycle bin with UNDROP, VACUUM, OPTIMIZE and a DBA dashboard."),
        ],
        "k_viz": "Your choice", "h_viz": "Native charts or your own BI tool",
        "i_viz": "TinoDB imposes nothing. It ships <strong>native dashboards</strong> (KPIs, charts, tables, pages, theme and TV mode) with nothing to install and no license. If your company already uses Power BI, Excel or another tool, just connect it. Both paths read the same data, with the same measures and permissions.",
        "viz": [("Native", "One-click charts on any result, a Board with pinned charts and full dashboards inside the database itself."), ("Your tool", "Power BI through the PostgreSQL connector, with the star schema and measures ready (TMDL); Excel and any Postgres client."), ("Both", "Operations watch the native dashboard on a TV; management uses Power BI. Same model, same business rules.")],
        "viz_btn": "Charts and dashboards guide", "viz_ex": "See the lab example",
        "viz_alt": "Native TinoDB dashboard with fictitious lab data",
        "k4": "For every role", "h_perf": "Docs written for the people who use it",
        "i_perf": "The documentation is organized by role, like Microsoft Learn. Start with yours.",
        "perf": [
            ("usuario-primeiros-passos", "General user", "Never used a database?", ["Step-by-step installation", "Import a spreadsheet", "Query without writing SQL"]),
            ("analista-sql", "Data analyst", "Get to the numbers", ["SQL, measures and calendar", "Power BI and Excel", "Flow builder"]),
            ("dev-conexao", "Developer", "Integrate systems", ["Connect with Postgres drivers", "HTTP API with keys", "Write, change and sync data"]),
            ("eng-explore-parse", "Data engineer", "Model and load", ["From JSON to star schema", "Quality rules", "COPY, events and tuning"]),
            ("dba-servico-config", "DBA", "Install, secure and maintain", ["Service, network and TLS", "Users and security", "Backup and monitoring"]),
        ],
        "mais": "Open the guide →",
        "k5": "Measured numbers", "h_num": "Fast enough for everyday work",
        "i_num": "Measured on a 16-core machine with an SSD (Windows 11). Details are in the docs.",
        "num": [("~11k", "orders/s written through the API, with facts and dimensions generated"), ("2.3 ms", "to write a single order"), ("~1 s", "star query over 10 million rows"), ("−42%", "write-engine disk with 2.0's ZSTD compression")],
        "k6": "Download", "h_dl": "Download the 2.0 beta",
        "i_dl": "Free to try and use, on as many computers as you like. TinoDB runs on your own computer or server and sends data to no one.",
        "dl_titulo": "Windows: installer with service",
        "dl_texto": "Installs into Program Files, runs as a Windows service (starts automatically) and can be added to PATH.",
        "dl_passos": ["Download and run the installer.", "On “Windows protected your PC”: More info → Run anyway (the executable is not digitally signed yet).", "Tick Install as a service and finish.", "Open http://localhost:8467 in your browser."],
        "dl_btn": "Download for Windows", "dl_todos": "All files and SHA256SUMS", "dl_guia": "Step-by-step installation",
        "k7": "About the beta", "h_beta": "What being a beta means",
        "beta": [
            ("Free, and it does not expire", "Your installed version keeps working. New versions appear on the Releases page (use Watch → Releases to be notified)."),
            ("No warranty: keep backups", "Betas have bugs. Automatic backup is on by default; keep the recovery key off the computer."),
            ("Your feedback drives it", "Report problems, ideas and questions in Issues. Do not attach personal or confidential data: the repository is public."),
        ],
        "beta_btn": "Open an issue", "lim": "Known limitations",
    },
}


def pagina(idioma: str, base: str) -> str:
    t = T[idioma]
    docs = f"{base}docs/{idioma}/"
    shot = f"{base}assets/img/{idioma}/editor.jpg"
    prob = "".join(f'<div class="card problem"><div class="ico">{i}</div><h3>{h}</h3><p>{p}</p></div>' for i, h, p in t["prob"])
    flow = "".join(
        f'<div class="step{" hot" if n in (1, 2) else ""}"><b>{h}</b><span>{p}</span></div>' for n, (h, p) in enumerate(t["flow"])
    )
    func = "".join(f'<div class="card"><div class="ico">{n + 1}</div><h3>{h}</h3><p>{p}</p></div>' for n, (h, p) in enumerate(t["func"]))
    perf = "".join(
        f'<a class="card persona" href="{docs}{slug}.html"><span class="who">{quem}</span><h3>{titulo}</h3>'
        f'<ul>{"".join(f"<li>{x}</li>" for x in itens)}</ul><span class="more">{t["mais"]}</span></a>'
        for slug, quem, titulo, itens in t["perf"]
    )
    viz = "".join(f'<div class="card"><div class="ico">{n + 1}</div><h3>{h}</h3><p>{p}</p></div>' for n, (h, p) in enumerate(t["viz"]))
    lab = f"{base}assets/img/{idioma}/lab-visao-geral.jpg"
    num = "".join(f"<div><b>{a}</b><span>{b}</span></div>" for a, b in t["num"])
    def tam(t: str) -> str:
        return t if idioma == "pt" else t.replace(",", ".")

    arquivos = "".join(
        f'<a href="{BAIXAR}/{arq}"><span>{pt if idioma == "pt" else en}<br><small>{arq}</small></span><span class="size">{tam(t)}</span></a>'
        for arq, pt, en, t in ARQUIVOS[1:]
    )
    inst = ARQUIVOS[0][0]
    inst_tam = tam(ARQUIVOS[0][3])
    passos = "".join(f"<li>{p}</li>" for p in t["dl_passos"])
    beta = "".join(f'<div class="card"><h3>{h}</h3><p>{p}</p></div>' for h, p in t["beta"])
    return f"""
<section class="hero">
  <div class="hero-inner">
    <div>
      <span class="eyebrow">{t['eyebrow']}</span>
      <h1>{t['h1']}</h1>
      <p class="sub">{t['sub']}</p>
      <div class="ctas">
        <a class="btn btn-primary" href="{BAIXAR}/{inst}">⬇ {t['cta1']}</a>
        <a class="btn btn-ghost" href="{docs}introducao.html">{t['cta2']}</a>
      </div>
      <p class="meta">{t['meta']}</p>
    </div>
    <div class="hero-shot"><img src="{shot}" alt="TinoDB"><span class="tag">{t['tag']}</span></div>
  </div>
</section>
<div class="strip"><div class="strip-inner"><span>{t['strip']}</span><a href="{ISSUES}" target="_blank" rel="noopener">{t['strip_link']} →</a></div></div>

<section class="section" id="proposta">
  <span class="kicker">{t['k1']}</span><h2>{t['h_prob']}</h2><p class="intro">{t['i_prob']}</p>
  <div class="grid c3">{prob}</div>
</section>

<section class="section alt" id="como-funciona"><div class="wrap">
  <span class="kicker">{t['k2']}</span><h2>{t['h_como']}</h2><p class="intro">{t['i_como']}</p>
  <div class="flow">{flow}</div>
</div></section>

<section class="section" id="funcionalidades">
  <span class="kicker">{t['k3']}</span><h2>{t['h_func']}</h2><p class="intro">{t['i_func']}</p>
  <div class="grid c4">{func}</div>
</section>

<section class="section alt" id="graficos"><div class="wrap">
  <span class="kicker">{t['k_viz']}</span><h2>{t['h_viz']}</h2><p class="intro">{t['i_viz']}</p>
  <div class="viz">
    <div class="viz-cards">{viz}
      <p class="viz-links"><a class="btn btn-primary" href="{docs}graficos-visao-geral.html">{t['viz_btn']}</a> <a class="btn btn-line" href="{docs}graficos-exemplo-laboratorio.html">{t['viz_ex']}</a></p>
    </div>
    <a class="viz-shot" href="{docs}graficos-exemplo-laboratorio.html"><img src="{lab}" alt="{t['viz_alt']}" loading="lazy"></a>
  </div>
</div></section>

<section class="section" id="perfis"><div class="wrap">
  <span class="kicker">{t['k4']}</span><h2>{t['h_perf']}</h2><p class="intro">{t['i_perf']}</p>
  <div class="grid c3">{perf}</div>
</div></section>

<section class="section alt" id="numeros"><div class="wrap">
  <span class="kicker">{t['k5']}</span><h2>{t['h_num']}</h2><p class="intro">{t['i_num']}</p>
  <div class="numbers">{num}</div>
</div></section>

<section class="section" id="download"><div class="wrap">
  <span class="kicker">{t['k6']}</span><h2>{t['h_dl']}</h2><p class="intro">{t['i_dl']}</p>
  <div class="dl">
    <div class="dl-main">
      <span class="badge-beta">{VERSAO}</span>
      <h3>{t['dl_titulo']}</h3>
      <p>{t['dl_texto']}</p>
      <p class="file">{inst} · {inst_tam}</p>
      <ol class="steps-mini">{passos}</ol>
      <p style="margin-top:20px;display:flex;gap:10px;flex-wrap:wrap">
        <a class="btn btn-primary" href="{BAIXAR}/{inst}">⬇ {t['dl_btn']}</a>
        <a class="btn btn-ghost" href="{docs}instalacao.html">{t['dl_guia']}</a>
      </p>
    </div>
    <div class="dl-list">{arquivos}<a href="{RELEASE}" target="_blank" rel="noopener"><span><strong>{t['dl_todos']}</strong></span><span class="size">↗</span></a></div>
  </div>
</div></section>

<section class="section" id="beta">
  <span class="kicker">{t['k7']}</span><h2>{t['h_beta']}</h2>
  <div class="betabox">{beta}</div>
  <p style="margin-top:24px;display:flex;gap:10px;flex-wrap:wrap"><a class="btn btn-primary" href="{ISSUES}" target="_blank" rel="noopener">{t['beta_btn']}</a> <a class="btn" href="{docs}limitacoes.html">{t['lim']}</a></p>
</section>
"""


def rodape(idioma: str, base: str) -> str:
    if idioma == "pt":
        return (f'<div class="foot-inner"><div>© TinoDB · beta pública {VERSAO} · software gratuito para testes, código fechado, sem garantia.</div>'
                f'<div class="cols"><a href="{base}docs/pt/introducao.html">Manual</a><a href="{RELEASE}">Download</a>'
                f'<a href="{ISSUES}">Issues</a><a href="{REPO}/security/advisories/new">Segurança</a><a href="{REPO}">GitHub</a></div></div>')
    return (f'<div class="foot-inner"><div>© TinoDB · public beta {VERSAO} · free software for testing, closed source, no warranty.</div>'
            f'<div class="cols"><a href="{base}docs/en/introducao.html">Docs</a><a href="{RELEASE}">Download</a>'
            f'<a href="{ISSUES}">Issues</a><a href="{REPO}/security/advisories/new">Security</a><a href="{REPO}">GitHub</a></div></div>')
