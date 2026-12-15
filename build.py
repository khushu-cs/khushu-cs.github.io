"""Builds Khushi Patel's portfolio pages from shared pieces.
Run:  python build.py   (writes the .html files next to this script)
Long project-page bodies live in parts/."""
from pathlib import Path

HERE = Path(__file__).parent
PARTS = HERE / "parts"
EMAIL = "khushipatel8777@gmail.com"
LINKEDIN = "https://www.linkedin.com/in/khushi-patel-458190285"
GITHUB = "https://github.com/khushu-cs"


def part(name):
    return (PARTS / name).read_text(encoding="utf-8")


def head(title, desc):
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="img/portrait.jpg">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wght@12..96,400..700&family=IBM+Plex+Sans:wght@400;500;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="style.css">
</head>
"""


def header(section):
    def nav(href, label, key):
        cur = ' aria-current="page"' if key == section else ""
        return f'<a href="{href}"{cur}>{label}</a>'
    return f"""<body>
<a class="skip" href="#main">Skip to content</a>
<header class="top">
  <div class="top-in">
    <a class="brand" href="index.html"><span class="logo" aria-hidden="true">KP</span><span class="bn">Khushi Patel<small>Data analytics and engineering</small></span></a>
    <nav aria-label="Pages">
      {nav("index.html", "Home", "home")}
      {nav("about.html", "About", "about")}
      {nav("projects.html", "Projects", "projects")}
      <a class="btn sm" href="resume.pdf">Resume</a>
    </nav>
  </div>
</header>
"""


def foot():
    return f"""<footer class="foot">
  <div class="foot-in">
    <div class="f-about">
      <a class="brand light" href="index.html"><span class="logo" aria-hidden="true">KP</span><span class="bn">Khushi Patel<small>Data analytics and engineering</small></span></a>
      <p>Data analyst at Accenture. Happy to talk about data, analytics and the projects on this site.</p>
      <a class="f-mail" href="mailto:{EMAIL}">{EMAIL}</a>
    </div>
    <div>
      <h2>Pages</h2>
      <a href="index.html">Home</a><a href="about.html">About</a><a href="projects.html">Projects</a><a href="resume.pdf">Resume</a>
    </div>
    <div>
      <h2>Projects</h2>
      <a href="banking.html">Banking analytics platform</a><a href="messy-data.html">Messy data to answers</a><a href="iowa-sales.html">Iowa monthly sales report</a><a href="my-inflation.html">My Inflation</a><a href="before-you-sign.html">Before You Sign</a><a href="credit-risk.html">Credit card default risk</a><a href="complaints.html">Complaint intelligence</a><a href="archer.html">ARCHER research</a>
    </div>
    <div>
      <h2>Elsewhere</h2>
      <a href="{LINKEDIN}">LinkedIn</a><a href="{GITHUB}">GitHub</a>
    </div>
  </div>
  <p class="f-base">&copy; 2026 Khushi Patel. Built by hand with HTML, CSS and JavaScript, hosted on GitHub Pages.</p>
</footer>
<script src="data.js"></script>
<script src="app.js"></script>
</body>
</html>
"""


def page(f, title, desc, section, body):
    html = head(title, desc) + header(section) + '<main id="main">\n' + body + "\n</main>\n" + foot()
    (HERE / f).write_text(html, encoding="utf-8")


def banner(title, crumb):
    return f"""<section class="banner">
  <h1>{title}</h1>
  <nav class="crumbs" aria-label="Breadcrumb"><a href="index.html">Home</a><span aria-hidden="true">/</span><a href="projects.html">Projects</a><span aria-hidden="true">/</span><span aria-current="page">{crumb}</span></nav>
</section>"""


def intro(kind, statement, stats, note=""):
    s = "".join(f"<div><dt>{a}</dt><dd>{b}</dd></div>" for a, b in stats)
    n = f'<p class="cs-note">{note}</p>' if note else ""
    return f"""<section class="cs-intro">
  <p class="cs-kind">{kind}</p>
  <p class="cs-lead">{statement}</p>
  {n}
  <dl class="cs-stats">{s}</dl>
</section>"""


def endlinks(demo_href=None, demo_label=None, code=None):
    d = f'<a class="btn" href="{demo_href}">{demo_label}</a>' if demo_href else ""
    c = f'<a class="btn ghost" href="{code}">Read the code</a>' if code else ""
    return f"""<section class="cs-end">
  <a class="back" href="projects.html">&larr; All projects</a>
  <p class="links">{d} {c}</p>
</section>"""


# ------------------------------------------------------------------ shared project rows
ROWS = {
    "messy": ("messy-data.html", "Data quality and SQL", "Messy data to answers", ["DuckDB", "SQL", "Data quality"],
              "A million real retail transactions checked, cleaned and questioned. Switch the cleaning rules off to see the damage, run the SQL in your browser, or check your own CSV.",
              [("49%", "overstatement caught before cleaning"), ("7", "SQL questions you can run live")], "analytics engineering"),
    "iowa": ("iowa-sales.html", "Reporting and BI", "Iowa monthly sales report", ["Excel", "Power BI", "DuckDB"],
             "A monthly sales report on 5.3 million state liquor orders, in Excel, Power BI and an interactive page. The raw file said November sales fell 48%. They rose 3.8%.",
             [("$95.9M", "of duplicate sales caught"), ("3", "versions of one report")], "analytics"),
    "inflation": ("my-inflation.html", "Interactive tool", "My Inflation", ["JavaScript", "CPI data", "Python"],
                  "Your own inflation rate from what you actually spend, whether your pay kept up, two households side by side, and what next year could cost.",
                  [("+32% vs +17%", "renter vs fixed-mortgage family since 2020"), ("12", "official price indexes")], "analytics"),
    "bys": ("before-you-sign.html", "Live data product", "Before You Sign", ["NYC Open Data", "APIs", "JavaScript"],
            "Type any New York address and get the building's real record, live from the city: serious violations, heat complaints, evictions and an A to F grade against similar buildings.",
            [("149,104", "buildings benchmarked"), ("70%", "of serious violations in 5% of buildings")], "analytics engineering"),
    "credit": ("credit-risk.html", "Risk analytics", "Credit card default risk", ["SQL", "pandas", "scikit-learn"],
               "Who stops paying, and how early a bank can tell, across 30,000 real cardholders. SQL analysis, early warning signals and a scorecard model with a cutoff tool you can drag.",
               [("0.75 AUC", "on unseen customers"), ("34%", "default rate after one missed payment")], "analytics ml"),
    "complaints": ("complaints.html", "Text analytics and search", "Bank complaint intelligence", ["DuckDB", "BM25", "Distillation"],
                   "Four million CFPB complaints turned into a search engine with cited answers, plus a small model that routes each complaint to the right team.",
                   [("18&times; smaller", "model, same accuracy"), ("+56%", "growth in card disputes found")], "engineering ml"),
    "archer": ("archer.html", "Research", "ARCHER: teaching small models to reason", ["Reinforcement learning", "Python", "LLMs"],
               "Research with Prof. Min Song at Stevens on a two-stage framework that helps small language models solve multi-step problems. I'm second author on the paper.",
               [("2 stages", "TRACE and HiGRA"), ("Second", "author on the paper")], "research ml"),
    "powerbi": (f"{GITHUB}/enterprise-data-analytics-platform/tree/main/powerbi", "Analytics and BI", "Power BI reporting model", ["Power BI", "DAX", "Star schema"],
                "The banking platform's gold layer exported as a Power BI model, with relationships, 13 DAX measures, three report pages and figures to check against.",
                [("13", "DAX measures"), ("7", "tables in the model")], "analytics"),
    "ml": (f"{GITHUB}/ml-projects", "Machine learning", "Churn, fraud and pricing models", ["Python", "scikit-learn", "Jupyter"],
           "Three notebooks taken from exploration to a tested model: bank customer churn, credit card fraud detection and insurance premium prediction.",
           [("3 models", "built and tested"), ("Notebooks", "on GitHub")], "ml"),
}


def row(key, n):
    href, kind, title, tags, desc, res, cats = ROWS[key]
    t = "".join(f"<span>{x}</span>" for x in tags)
    r = "".join(f"<b>{a}</b><small>{b}</small>" for a, b in res)
    return f"""<li data-cat="{cats}"><a href="{href}">
      <span class="r-num">{n:02d}</span>
      <span class="r-kind">{kind}</span>
      <span class="r-main"><strong>{title}</strong><span class="tags">{t}</span></span>
      <span class="r-desc">{desc}</span>
      <span class="r-res">{r}</span>
    </a></li>"""


FEATURE = part("feature.html")

# ------------------------------------------------------------------ HOME
page("index.html", "Khushi Patel, Data Analyst",
     "Khushi Patel is a data analyst at Accenture working with SQL, Python, PySpark and Power BI. Projects you can try, built on real public data.",
     "home", part("hero.html") + f"""

<section class="sec" id="work" aria-labelledby="work-h">
  <h2 id="work-h">Projects built on real data</h2>
  <p class="sec-lede">End-to-end work on public data, from raw files to answers, starting with a platform you can try right now.</p>
  {FEATURE}
  <ul class="rows">
    {row("bys", 1)}
    {row("messy", 2)}
    {row("iowa", 3)}
    {row("inflation", 4)}
    {row("credit", 5)}
    {row("complaints", 6)}
  </ul>
  <p class="center"><a class="btn ghost" href="projects.html">See all projects</a></p>
</section>

{part("caps.html")}

<section class="sec alt" aria-labelledby="stack-h">
  <h2 id="stack-h">The stack I reach for</h2>
  <p class="sec-lede">Grouped by the kind of work. Pick a topic to read the project behind it.</p>
  <div class="stack3">
    <div class="st">
      <h3>Analytics and BI</h3>
      <p class="st-label">Projects</p>
      <ul class="cs-links">
        <li><a href="messy-data.html">Data quality and SQL analysis</a></li>
        <li><a href="iowa-sales.html">Monthly report in Excel and Power BI</a></li>
        <li><a href="my-inflation.html">Personal inflation calculator</a></li>
        <li><a href="before-you-sign.html">Building grades from live city data</a></li>
        <li><a href="banking.html">Bank peer scorecard</a></li>
        <li><a href="credit-risk.html">Credit risk segments</a></li>
        <li><a href="{GITHUB}/enterprise-data-analytics-platform/tree/main/powerbi">Power BI model</a></li>
      </ul>
      <p class="st-label">Tools</p>
      <p class="tags"><span>SQL</span><span>Excel</span><span>Power BI</span><span>DAX</span><span>pandas</span><span>Streamlit</span></p>
    </div>
    <div class="st">
      <h3>Data engineering</h3>
      <p class="st-label">Projects</p>
      <ul class="cs-links">
        <li><a href="banking.html">Batch and streaming pipeline</a></li>
        <li><a href="banking.html">Data quality and reconciliation</a></li>
        <li><a href="messy-data.html">Cleaning rules you can switch off</a></li>
        <li><a href="complaints.html">Complaint data pipeline</a></li>
      </ul>
      <p class="st-label">Tools</p>
      <p class="tags"><span>PySpark</span><span>Spark SQL</span><span>DuckDB</span><span>Databricks</span><span>Snowflake</span><span>AWS</span></p>
    </div>
    <div class="st">
      <h3>Machine learning and AI</h3>
      <p class="st-label">Projects</p>
      <ul class="cs-links">
        <li><a href="credit-risk.html">Credit risk scorecard</a></li>
        <li><a href="complaints.html">Search with BM25</a></li>
        <li><a href="complaints.html">Model distillation</a></li>
        <li><a href="archer.html">ARCHER research</a></li>
      </ul>
      <p class="st-label">Tools</p>
      <p class="tags"><span>Python</span><span>scikit-learn</span><span>PyTorch</span><span>LLMs</span><span>AWS Bedrock</span></p>
    </div>
  </div>
</section>

<section class="sec about" aria-labelledby="about-h">
  <div class="a-photo">
    <img src="img/about-home.jpg" alt="Khushi on a glass observation deck above Manhattan on a sunny day" width="600" height="801" loading="lazy">
    <p class="socials"><a href="{LINKEDIN}">LinkedIn</a><a href="{GITHUB}">GitHub</a><a href="mailto:{EMAIL}">Email</a></p>
  </div>
  <div class="a-text">
    <h2 id="about-h">About me</h2>
    <p>I'm a data analyst at Accenture, where I build validated, reporting-ready datasets with SQL, Python and PySpark across AWS, Databricks and Snowflake.</p>
    <p>I started my career in Ahmedabad, India, working as an analyst while I finished my engineering degree. In 2024 I moved to the US for my master's at Stevens Institute of Technology, and I graduated in May 2026 with a 4.0.</p>
    <p>What I enjoy most is the moment a messy dataset finally makes sense: the numbers reconcile, the outliers have a story, and I can explain the answer to someone who doesn't work with data.</p>
    <p class="links"><a class="btn" href="about.html">More about me</a> <a class="btn ghost" href="resume.pdf">Resume</a></p>
  </div>
</section>
""")

# ------------------------------------------------------------------ ABOUT
def role(years, title, place, line, body="", current=False, open_=False, tags=None, links=None):
    cls = "role" + (" current" if current else "")
    badge = '<span class="now">Current</span>' if current else ""
    tag = ""
    if tags:
        tag = '<p class="tags">' + "".join(f"<span>{t}</span>" for t in tags) + "</p>"
    lk = ""
    if links:
        lk = '<p class="r-links">' + "".join(f'<a href="{h}">{t}</a>' for h, t in links) + "</p>"
    head_ = f"""<span class="r-yr">{years}</span><span class="r-dot" aria-hidden="true"></span>
      <span class="r-txt">{badge}<strong>{title}</strong><span class="r-place">{place}</span><span class="r-line">{line}</span></span>"""
    if body:
        o = " open" if open_ else ""
        return f"""<li class="{cls}"><details{o}><summary>{head_}<span class="plus" aria-hidden="true"></span></summary>
      <div class="r-body">{body}{tag}{lk}</div></details></li>"""
    return f'<li class="{cls}"><div class="r-static">{head_}</div></li>'


TIMELINE = "\n".join([
    role("2020 to 2024", "B.E. in Computer Engineering", "L.J. Institute of Engineering and Technology, Ahmedabad", "GPA 3.73",
         "<p>Where I learned to program and first worked with databases. From my third year on, I studied and worked full time at the same time.</p>"),
    role("2022 to 2023", "Data Analyst", "Webinnovax Solutions, Ahmedabad", "My first data job: Power BI dashboards and automated reporting",
         "<p>I built Power BI dashboards for KPIs and business trends, and automated Excel reports that used to be put together by hand. I also wrote Python and SQL to pull, clean and check the data behind them.</p><p class=\"wins\"><span><b>40%</b> less reporting effort</span><span><b>25%</b> better reporting accuracy</span></p>",
         tags=["Power BI", "Excel", "SQL", "Python"]),
    role("2023 to 2024", "Data Analyst", "Arihant AI, Ahmedabad", "Data preparation for machine learning",
         "<p>At an AI company I learned how much a model depends on the data underneath it. I profiled datasets for gaps, duplicates and outliers, wrote cleaning scripts the team reused, and tuned SQL for faster access.</p><p class=\"wins\"><span><b>45%</b> less data prep time</span><span><b>30%</b> faster data access</span></p>",
         tags=["pandas", "BigQuery", "Snowflake", "Databricks"], links=[("credit-risk.html", "Similar work: credit risk analysis")]),
    role("2024", "Moved from India to the US", "Ahmedabad to New Jersey", "A new country and a new chapter",
         """<p>I left Ahmedabad to start my master's at Stevens. Starting over in a new country taught me as much as any class did.</p>
         <svg class="flight" viewBox="0 0 520 150" role="img" aria-label="A flight path from Ahmedabad, India to New Jersey, USA">
           <path class="arc" d="M470 112 C 380 10, 140 10, 50 112" />
           <circle cx="470" cy="112" r="6" class="pt" /><circle cx="50" cy="112" r="6" class="pt" />
           <circle r="5" class="plane"><animateMotion dur="3.2s" repeatCount="indefinite" path="M470 112 C 380 10, 140 10, 50 112" /></circle>
           <text x="470" y="138" text-anchor="middle">Ahmedabad</text><text x="50" y="138" text-anchor="middle">New Jersey</text>
         </svg>"""),
    role("2024 to 2026", "M.S. in Computer Science", "Stevens Institute of Technology, Hoboken", "Graduated May 2026 with a 4.0 GPA",
         """<ul class="list">
           <li><b>Research Assistant</b> to Prof. Min Song on ARCHER, a reinforcement learning framework that helps small language models reason. I'm second author on the paper.</li>
           <li><b>Graduate Teaching Assistant</b>, helping students through course material.</li>
           <li><b>AWS certification</b> in Amazon Bedrock.</li>
         </ul>""", links=[("archer.html", "ARCHER research"), ("complaints.html", "Complaint intelligence project")]),
    role("2025 to now", "Data Analyst", "Accenture, USA", "Validated datasets and faster pipelines across AWS, Databricks and Snowflake",
         """<p>I turn raw enterprise data into validated, reporting-ready datasets that dashboards and KPI reports depend on. I build curated datasets and dimensional models, and I automate the profiling, validation and reconciliation that used to be done by hand.</p>
         <p class="wins"><span><b>35%</b> faster pipelines</span><span><b>50%</b> less manual validation</span></p>""",
         current=True, open_=True, tags=["SQL", "Python", "PySpark", "AWS", "Databricks", "Snowflake"],
         links=[("banking.html", "Similar work: banking analytics platform")]),
])

page("about.html", "About | Khushi Patel",
     "Khushi Patel's story: from a data analyst job in Ahmedabad to a master's at Stevens and a data role at Accenture.",
     "about", f"""
<section class="about-top">
  <p class="eyebrow-s">About me</p>
  <h1>Hi, I'm Khushi</h1>
  <p class="lede">Data analyst at Accenture. I turn messy data into numbers people can trust.</p>
  <div class="about-grid">
    <figure class="about-photo">
      <img src="img/photo.jpg" alt="Khushi at her Stevens graduation, holding flowers and her diploma" width="720" height="960">
      <figcaption>Graduation day at Stevens, May 2026</figcaption>
    </figure>
    <div class="about-story">
      <p>My career started in Ahmedabad, India. I took my first data analyst job at Webinnovax while I was still studying computer engineering, building Power BI dashboards and automating reports that people used to make by hand. At Arihant AI I moved closer to machine learning and learned how much every model depends on clean, well-understood data.</p>
      <p>In 2024 I moved to the US for my master's in Computer Science at Stevens Institute of Technology. Alongside classes I worked as a research assistant on ARCHER with Prof. Min Song, was a graduate teaching assistant, and earned an AWS certification. I graduated in May 2026 with a 4.0.</p>
      <p>Today I'm a data analyst at Accenture, building validated datasets and faster pipelines with SQL, Python and PySpark. On my own time I build projects on real public data, like a platform covering every FDIC-insured bank. I care about getting the numbers right and explaining them clearly.</p>
      <p class="links"><a class="btn" href="projects.html">Selected work</a> <a class="btn ghost" href="resume.pdf">Resume</a></p>
    </div>
  </div>
</section>

<section class="sec alt" aria-labelledby="tl-h">
  <p class="eyebrow-s">Experience</p>
  <h2 id="tl-h">From Ahmedabad to Accenture</h2>
  <p class="sec-lede">Open a row to see what I did there.</p>
  <ol class="timeline">
    {TIMELINE}
  </ol>
</section>
""")

# ------------------------------------------------------------------ PROJECTS
page("projects.html", "Projects | Khushi Patel",
     "Data projects by Khushi Patel: a banking analytics platform, credit risk analysis, complaint search, ARCHER research and more.",
     "projects", f"""
<section class="proj-top">
  <p class="eyebrow-s">Projects</p>
  <h1>Ten projects, raw data to answers</h1>
  <p class="lede">Data platforms, analysis, dashboards and machine learning, all built on real public data. Eight of them have something you can try in the browser.</p>
  <div class="filters" role="group" aria-label="Filter projects">
    <button type="button" data-f="all" aria-pressed="true">All work <span>10</span></button>
    <button type="button" data-f="engineering" aria-pressed="false">Data engineering <span>4</span></button>
    <button type="button" data-f="analytics" aria-pressed="false">Analytics and BI <span>7</span></button>
    <button type="button" data-f="ml" aria-pressed="false">Machine learning <span>4</span></button>
    <button type="button" data-f="research" aria-pressed="false">Research <span>1</span></button>
  </div>
</section>

<section class="sec" aria-label="Project list">
  <div class="fitem" data-cat="engineering analytics">{FEATURE}</div>
  <div class="pgroup">
    <h2>Analytics and data products</h2>
    <p class="sec-lede">Questions answered end to end, from raw files to something people can use.</p>
    <ul class="rows">
      {row("bys", 1)}
      {row("messy", 2)}
      {row("iowa", 3)}
      {row("inflation", 4)}
      {row("credit", 5)}
      {row("complaints", 6)}
      {row("powerbi", 7)}
    </ul>
  </div>
  <div class="pgroup">
    <h2>Machine learning and research</h2>
    <p class="sec-lede">Models, experiments and research from my master's.</p>
    <ul class="rows">
      {row("archer", 8)}
      {row("ml", 9)}
    </ul>
  </div>
  <p class="empty" hidden>No projects in this group yet.</p>
</section>
""")

# ------------------------------------------------------------------ CASE STUDIES
page("banking.html", "US banking analytics platform | Khushi Patel",
     "A PySpark platform for the whole US banking system: FDIC financials, 76,097 branches and 422,061 CFPB complaints, with a merger simulator.",
     "projects",
     banner("US banking analytics platform", "Banking analytics platform")
     + intro("Data engineering and analytics, built on public FDIC and CFPB data",
             "I built a data platform for the whole US banking system, so banks can be compared fairly on complaints, risk and market share. Every number is checked before it reaches a report.",
             [("422,061", "complaints streamed and checked"), ("28", "data quality checks per load"), ("99.8%", "of banks reconcile within 1%")])
     + '<section class="cs-sec"><p class="links"><a class="btn" href="https://us-banking-analytics.streamlit.app">Open the live dashboard</a> <a class="btn ghost" href="https://github.com/khushu-cs/enterprise-data-analytics-platform">Read the code</a></p><p class="tools">PySpark, Spark Structured Streaming, Spark SQL, DuckDB, Power BI, Streamlit, pytest</p></section>'
     + part("banking.html")
     + endlinks("https://us-banking-analytics.streamlit.app", "Open the live dashboard", "https://github.com/khushu-cs/enterprise-data-analytics-platform"))

page("credit-risk.html", "Credit card default risk | Khushi Patel",
     "Credit card default risk analysis of 30,000 real cardholders: SQL, early-warning signals, a scorecard model and a risk cutoff tool.",
     "projects",
     banner("Credit card default risk", "Credit card default risk")
     + intro("Risk analytics and modeling, on 30,000 real cardholders",
             "I worked out who stops paying their credit card and how early a bank can tell, then turned it into a risk score and an action for every customer.",
             [("0.75", "AUC on customers the model never saw"), ("34%", "default rate after one missed payment"), ("12", "data problems found and logged")])
     + '<section class="cs-sec"><p class="links"><a class="btn" href="https://khushu-cs.github.io/credit-card-default-risk-analytics/">Open the dashboard</a> <a class="btn ghost" href="https://github.com/khushu-cs/credit-card-default-risk-analytics">Read the code</a></p><p class="tools">Python, pandas, SQL (CTEs, window functions), scikit-learn, logistic regression, HTML and JavaScript</p></section>'
     + part("credit.html")
     + endlinks("https://khushu-cs.github.io/credit-card-default-risk-analytics/", "Open the dashboard", "https://github.com/khushu-cs/credit-card-default-risk-analytics"))

page("complaints.html", "Bank complaint intelligence | Khushi Patel",
     "Four million CFPB complaints turned into a searchable, citable knowledge base, with SQL analysis and a distilled routing model.",
     "projects",
     banner("Bank complaint intelligence", "Complaint intelligence")
     + intro("Text analytics, search and machine learning, on CFPB complaints",
             "I turned four million consumer complaints into something you can question in plain English, with every answer backed by real customer quotes, and I measured the search honestly.",
             [("117,179", "card and bank complaints analyzed"), ("44.6%", "top-10 search match rate vs 3.9% random"), ("18&times;", "smaller model, same accuracy")])
     + '<section class="cs-sec"><p class="links"><a class="btn" href="https://bank-complaint-intelligence.streamlit.app">Open the live app</a> <a class="btn ghost" href="https://github.com/khushu-cs/Rag-Knowledge-Distillation-Platform">Read the code</a></p><p class="tools">Python, DuckDB, SQL, BM25 retrieval, knowledge distillation, scikit-learn, Streamlit</p></section>'
     + part("complaints.html")
     + endlinks("https://bank-complaint-intelligence.streamlit.app", "Open the live app", "https://github.com/khushu-cs/Rag-Knowledge-Distillation-Platform"))

page("messy-data.html", "Messy data to answers | Khushi Patel",
     "A million real retail transactions checked, cleaned and analyzed in SQL, with a data health check you can run on your own CSV.",
     "projects",
     banner("Messy data to answers", "Messy data to answers")
     + intro("Data quality and SQL analysis, on 1,067,371 real retail transactions",
             "Before answering any business question, I checked whether the data could be trusted. It couldn't yet, so I fixed it with rules I could explain and measured what each one changed.",
             [("49%", "December 2010 overstatement caught"), ("£377,488", "that would have been counted twice"), ("7", "SQL questions that run in your browser")])
     + """<section class="cs-sec"><p class="links"><a class="btn" href="https://khushu-cs.github.io/messy-data-to-answers/">Open the live page</a> <a class="btn ghost" href="https://github.com/khushu-cs/messy-data-to-answers">Read the code</a></p><p class="tools">Python, pandas, DuckDB, SQL (CTEs, window functions, cohorts, RFM), DuckDB-WASM, JavaScript</p></section>
<section class="cs-sec prose">
  <h2>The problem</h2>
  <p>Most messy data doesn't look broken. This file of two years of sales from a UK online gift wholesaler opens without errors and its totals look plausible. But the same week sits in both yearly sheets, a quarter of the rows have no customer, cancellations, stock write-offs and bank charges are mixed in with sales, and one product can have several names. Any report built straight on it would be wrong, and nobody would notice.</p>
  <h2>What I built</h2>
  <ul>
    <li><b>A health check and cleaning script</b> that finds nine kinds of problems and fixes them with six removal rules and two fixes, each logged with the rows it removed and the revenue it changed.</li>
    <li><b>Cleaning switches</b> on the live page. Turn a rule off and see what a report on the raw file would have said. With no cleaning, December 2010 revenue is 49% too high.</li>
    <li><b>Seven SQL questions</b> that run in the browser on all 1,021,332 clean rows using DuckDB-WASM, each in well under a second.</li>
    <li><b>A SQL editor</b> where visitors write their own queries on the same million rows, with examples, a clickable schema, helpful error messages and a CSV download.</li>
    <li><b>A data health check for any CSV.</b> Drop in a file and get a score out of 100, a ranked list of problems and a column-by-column profile, without the file leaving the computer.</li>
  </ul>
  <h2>What the data says</h2>
  <ul>
    <li>The top 10% of customers bring in 63% of revenue.</li>
    <li>Only 21% of customers who first bought in the 2010 holiday season came back the next quarter, against 39 to 51% for other start dates.</li>
    <li>888 customers who used to order often have gone quiet for about nine months. They hold 12% of all spending, £2.1M.</li>
    <li>November is the peak month in both years, roughly three times February.</li>
  </ul>
  <h2>Measured honestly</h2>
  <p>My customer segment counts first came out slightly differently in the browser than on my laptop. The cause was customers tied on the same value being split between groups in whatever order the engine read them. A tie-breaker on every ranking made the results identical everywhere, which is the kind of detail that decides whether two reports agree in a real team.</p>
</section>"""
     + endlinks("https://khushu-cs.github.io/messy-data-to-answers/", "Open the live page", "https://github.com/khushu-cs/messy-data-to-answers"))

page("iowa-sales.html", "Iowa monthly sales report | Khushi Patel",
     "A monthly sales report on 5.3 million Iowa liquor orders in Excel, Power BI and an interactive web page, and the duplicate rows that made November look like a crash.",
     "projects",
     banner("Iowa monthly sales report", "Iowa monthly sales report")
     + intro("Reporting and BI, on 5,288,314 real state sales records",
             "I built the monthly sales report a business would send around on the first of the month, in Excel, Power BI and on the web. Checking the data first turned a 48% drop into a 3.8% rise.",
             [("554,098", "duplicate rows found and removed"), ("$95.9M", "of sales that would have been counted twice"), ("221", "Excel formulas, zero errors")])
     + """<section class="cs-sec"><p class="links"><a class="btn" href="https://khushu-cs.github.io/iowa-monthly-sales-report/">Open the live report</a> <a class="btn ghost" href="https://github.com/khushu-cs/iowa-monthly-sales-report">Read the code</a></p><p class="tools">DuckDB, SQL, Python, pandas, Excel (SUMIFS, INDEX/MATCH, data validation), Power BI and DAX, JavaScript, SVG</p></section>
<section class="cs-sec prose">
  <h2>The problem</h2>
  <p>Iowa sells all liquor wholesale itself and publishes every order a store places. A monthly report on that file looks simple: add up sales, compare with last month and last year. But summed as published, October to December 2025 come out near double a normal month. Nearly every row from November and December 2025 is in the file twice. A report built on it would tell management that November 2026 sales fell 48% and the year is down 14%.</p>
  <h2>What I built</h2>
  <ul>
    <li><b>A cleaning script in DuckDB</b> that reads all 5.3 million rows, removes exact duplicates, fills missing counties from each store's usual county, merges stores that appear under several names, and keeps returns as negative sales. It runs in under a minute on a laptop.</li>
    <li><b>An Excel report</b> with one month dropdown. Headline numbers, changes against last month and last year, year to date, categories and top 10 counties, stores and products are all formulas, so next month is a refresh, not a rebuild.</li>
    <li><b>A Power BI version</b> as a small star schema with a date table and DAX measures for month-on-month, year-on-year and year to date, with a written build guide.</li>
    <li><b>An interactive page</b> where you can flip between the raw file and the cleaned numbers, pick any month, and hover over a county map of Iowa.</li>
    <li><b>A "spot the problem" game</b> that shows the raw monthly totals and asks you to click the months you'd question before revealing the duplicates.</li>
    <li><b>"Why sales changed"</b>, which splits each month's change into the number of selling days and the sales per day, so a longer month isn't mistaken for growth.</li>
    <li><b>A brand lookup</b> across 2,226 products and <b>a county comparison</b> for any two of Iowa's 99 counties.</li>
  </ul>
  <h2>What the data says</h2>
  <ul>
    <li>2026 is close to flat: $376.4M through November, 1.8% below the same months of 2025. November itself was up 3.8%.</li>
    <li>Whiskey is the biggest category, then vodka. Tito's Handmade Vodka is the top product in 22 of 23 months.</li>
    <li>Polk County, which is Des Moines, makes up about a quarter of the state's sales.</li>
    <li>November 2026 had two more selling days than November 2025. Those two days are worth more than the whole 3.8% rise; per selling day, sales were down 6.1%.</li>
  </ul>
  <h2>Measured honestly</h2>
  <p>For every month without duplicates, the cleaned total matches the raw file to the cent, so the cleaning removes only what it should. The Excel report and the web page both show $35,991,958 for November 2026, the Power BI guide gives the same figures to check against, and running the script again from the raw files gives the same totals.</p>
</section>"""
     + endlinks("https://khushu-cs.github.io/iowa-monthly-sales-report/", "Open the live report", "https://github.com/khushu-cs/iowa-monthly-sales-report"))

page("my-inflation.html", "My Inflation | Khushi Patel",
     "A personal inflation calculator: put in what you spend and see how much your own costs have risen, using official BLS price indexes.",
     "projects",
     banner("My Inflation", "My Inflation")
     + intro("Interactive tool, built on U.S. Bureau of Labor Statistics price data",
             "The inflation number on the news is an average, and nobody spends like the average. I built a calculator that works out your own rate from what you actually spend.",
             [("+31.6%", "a renting student's prices since January 2020"), ("+16.9%", "a family with a fixed mortgage, same period"), ("+30.1%", "the official CPI")])
     + """<section class="cs-sec"><p class="links"><a class="btn" href="https://khushu-cs.github.io/my-inflation/">Try the calculator</a> <a class="btn ghost" href="https://github.com/khushu-cs/my-inflation">Read the code</a></p><p class="tools">Python, pandas, FRED and BLS CPI data, JavaScript, SVG charts, weighted index math</p></section>
<section class="cs-sec prose">
  <h2>The question</h2>
  <p>When someone says inflation is 3%, they mean prices for an average basket of everything the country buys. But a student who pays rent, a family with a fixed-rate mortgage and a retiree with big medical bills buy very different baskets. I wanted to see how far apart their numbers really are, and to let anyone check their own.</p>
  <h2>What I built</h2>
  <ul>
    <li><b>A calculator</b> with twelve budget lines, each matched to an official Consumer Price Index. Move a slider and your rate, the official rate and the dollar difference update straight away.</li>
    <li><b>A chart over time</b> of your prices against the official CPI from any start month back to 2000.</li>
    <li><b>A breakdown</b> of which bills are behind your increase, and a receipt that prices the same month of spending then and now.</li>
    <li><b>Did your pay keep up?</b> Put in your pay then and now, and it tells you whether you're ahead or behind your own prices, in percent and dollars.</li>
    <li><b>Two households side by side</b>, such as a renter against a family with a fixed mortgage, with both lines over time.</li>
    <li><b>What if prices keep moving?</b> Scenarios like "gas spikes 30%" or "the last 12 months repeat", with a slider for every bill, showing what your month would cost next year.</li>
    <li><b>Biggest movers this year</b>, every index ranked by its 12-month change, and a card for every index back to 2000.</li>
    <li><b>A share link</b> that puts the budget in the URL. Nothing is sent anywhere.</li>
  </ul>
  <h2>What the data says</h2>
  <ul>
    <li>Since January 2020 the official CPI is up 30.1%. A student who mostly pays rent is up 31.6%, a retiree 26.4%, and a family with a fixed mortgage only 16.9%, because their biggest bill never changed.</li>
    <li>Over just the last year the three are close together, between 3.0% and 3.8%. The differences build up slowly.</li>
    <li>Electricity is up 46% since January 2020, the most of any budget line in the tool.</li>
  </ul>
  <h2>Measured honestly</h2>
  <p>BLS never published October 2025 for most indexes because of the federal shutdown. Rather than fill it in, the tool leaves a gap and won't let you start from that month. I also recompute the example budgets in a separate Python script, so the numbers in the browser are checked against an independent calculation.</p>
</section>"""
     + endlinks("https://khushu-cs.github.io/my-inflation/", "Try the calculator", "https://github.com/khushu-cs/my-inflation"))

page("before-you-sign.html", "Before You Sign | Khushi Patel",
     "Before You Sign: type a New York City address and see the building's record live from NYC Open Data, graded against 149,104 similar buildings.",
     "projects",
     banner("Before You Sign", "Before You Sign")
     + intro("Live data product, built on NYC Open Data",
             "Renters in New York see a freshly painted apartment, not the building's history. I built a tool that pulls that history from six city datasets for any address and grades it against every similar building in the city.",
             [("149,104", "buildings benchmarked, 2.7 million apartments"), ("70%", "of serious violations come from 5% of buildings"), ("4&times;", "more serious violations per apartment in the Bronx than Manhattan")])
     + """<section class="cs-sec"><p class="links"><a class="btn" href="https://khushu-cs.github.io/before-you-sign/">Check a building</a> <a class="btn ghost" href="https://github.com/khushu-cs/before-you-sign">Read the code</a></p><p class="tools">NYC Open Data (Socrata API, SoQL), Python, JavaScript, percentile benchmarking, SVG charts</p></section>
<section class="cs-sec prose">
  <h2>The problem</h2>
  <p>Everything a renter would want to know about a building is public: what housing inspectors found, how often tenants went without heat, how many households were evicted, whether the owner reported bedbugs. But it's spread across half a dozen datasets with codes, legal wording and different ID systems, so almost nobody checks before signing a lease.</p>
  <h2>What I built</h2>
  <ul>
    <li><b>An address search</b> on the city's own address database that turns a typed address into the tax lot the city's records use.</li>
    <li><b>A live report</b> fetched straight from NYC Open Data in the visitor's browser: violations, complaints, evictions, bedbugs and the owner's registration. No server, always current.</li>
    <li><b>An A to F grade</b> that compares the building, per apartment, with every NYC building of the same size, using percentiles I built from three years of records for all 149,104 buildings.</li>
    <li><b>Plain-language results.</b> Legal violation notices sorted into categories like pests, leaks and mold, lead paint and fire safety, plus questions to ask the landlord written from the building's own record.</li>
    <li><b>A shortlist</b> to compare the buildings you're considering side by side.</li>
  </ul>
  <h2>What the data says</h2>
  <ul>
    <li>5% of buildings account for 70% of all serious violations. Most buildings are fine, so the specific address matters more than the neighborhood.</li>
    <li>The Bronx had 68 serious violations per 100 apartments over three years; Manhattan had 16.</li>
    <li>28% of buildings had at least one serious violation, and 18% had no violation, heat complaint or eviction at all.</li>
  </ul>
  <h2>Measured honestly</h2>
  <p>My first version counted evictions per building and got 103,000. The city's own total was about 50,000. Evictions are recorded per tax lot, and big complexes have several buildings on one lot, so each eviction was being counted several times. Combining everything per lot brought it to 38,700, all within the buildings I compare.</p>
</section>"""
     + endlinks("https://khushu-cs.github.io/before-you-sign/", "Check a building", "https://github.com/khushu-cs/before-you-sign"))

page("archer.html", "ARCHER research | Khushi Patel",
     "ARCHER: research at Stevens on a two-stage reinforcement learning framework for reasoning in small language models.",
     "projects",
     banner("ARCHER: teaching small models to reason", "ARCHER research")
     + intro("Research, reinforcement learning, Stevens Institute of Technology",
             "As a research assistant to Prof. Min Song, I worked on a framework that helps small language models solve multi-step reasoning problems, and I'm second author on the paper.",
             [("2 stages", "TRACE and HiGRA"), ("Small models", "the focus of the work"), ("Second", "author on the paper")],
             note="This is a high-level account. The code and full results aren't public yet, so this page describes the problem and the approach rather than the details.")
     + """<section class="cs-sec prose">
  <h2>The problem</h2>
  <p>Large language models can work through multi-step problems, but they're expensive to run. Small models are cheap and fast, yet they often lose the thread halfway through a chain of reasoning. The question behind ARCHER is how to teach a small model to reason more reliably without simply making it bigger.</p>
  <h2>The approach</h2>
  <p>ARCHER is a two-stage reinforcement learning framework:</p>
  <ul>
    <li><b>TRACE</b> takes written reasoning steps and compiles them into supervision the model can actually execute and check, rather than text it only imitates.</li>
    <li><b>HiGRA</b> then refines the model's reasoning with reward signals, rewarding steps that execute correctly and lead to the right answer.</li>
  </ul>
  <h2>My part</h2>
  <p>I worked on the project as a research assistant during my master's at Stevens, and I'm second author on the paper. It taught me to design experiments carefully, measure results against a fixed benchmark, and write up the method so someone else could check it.</p>
  <h2>Why it matters for data work</h2>
  <p>The habits carry straight over to analytics: define what "correct" means before you start, measure against a fixed set, and don't report a number you can't reproduce.</p>
</section>"""
     + endlinks())

print("built index, about, projects, banking, credit-risk, complaints, archer")
