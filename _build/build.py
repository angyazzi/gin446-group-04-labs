#!/usr/bin/env python3
"""Builds the GIN446 lab portfolio: hub page + one report page per lab."""
import html, re, subprocess
from pathlib import Path

SITE = Path(__file__).resolve().parent.parent
CONTENT = Path(__file__).resolve().parent / "content"

STUDENT = "Angy Azzi"
COURSE = "GIN446 – Web Programming"
TERM = "Fall 2026 (202710)"
SCHOOL = "Holy Spirit University of Kaslik (USEK) · School of Engineering"

LABS = [
    dict(slug="lab01-http-headers", md="lab01", num="Lab 01", chapter="HTTP",
         title="HTTP Request and Response Headers",
         summary="Reading the status line, request headers, response headers and JSON payload of a request to httpbin.org in the DevTools Network tab.",
         tags=["DevTools", "HTTP"]),
    dict(slug="lab02-http-methods", md="lab02", num="Lab 02", chapter="HTTP",
         title="HTTP Methods with CRUDCRUD",
         summary="Create, read, update and delete records on a REST API with fetch() from the DevTools Console, then inspect every request in the Network panel.",
         tags=["fetch()", "REST"], date="September 9, 2026",
         report="GIN446_Lab02_Angy_Azzi.pdf"),
    dict(slug="ch04-css-campus-cafe", md="ch04", num="CSS Assign 1 + 2", chapter="Chapter 4 · CSS",
         title="Campus Café: Site Shell and Components",
         summary="A two-page café site with one shared stylesheet: design tokens, header and nav, sticky footer, then buttons, alerts, a striped table and a form.",
         tags=["CSS", "Flexbox"], demo="demo/site/index.html", demo_label="Open the café site",
         sources=["demo/site/index.html", "demo/site/components.html", "demo/site/site.css"]),
    dict(slug="lab03-flexbox", md="lab03", num="Lab 03", chapter="CSS Flexbox",
         title="Flexbox Homepage: CampusConnect",
         summary="A semantic, accessible homepage for USEK student services, laid out entirely with Flexbox and checked at desktop, tablet, mobile and 200 % zoom.",
         tags=["Flexbox", "Accessibility"], group="Dia Maria Dekess, Angy Azzi, Elsa Bou Kheir",
         demo="demo/index.html", demo_label="Open CampusConnect",
         sources=["demo/index.html", "demo/css/styles.css"]),
    dict(slug="lab04-css-grid", md="lab04", num="Lab 04", chapter="CSS Grid",
         title="AI-Assisted CSS Grid",
         summary="A responsive six-card grid (3 / 2 / 1 columns) built by hand first, then reviewed with AI, with every suggestion accepted, modified or rejected on purpose.",
         tags=["CSS Grid", "Responsive"], date="December 3, 2026",
         demo="demo/index.html", demo_label="Open the grid page",
         report="GIN446_Lab04_Angy_Azzi.pdf",
         sources=["demo/index.html", "demo/style.css", "AI_LOG.md"]),
    dict(slug="ch06-sum", md="ch06", num="Ch06 Exercise", chapter="Chapter 6 · JavaScript 1",
         title="Sum of Two Numbers",
         summary="Reading two inputs, converting them to numbers, rejecting empty or invalid values, and showing the result with a template string.",
         tags=["JavaScript"], demo="demo/index.html", demo_label="Try the calculator"),
    dict(slug="lab05-js-quiz", md="lab05", num="Lab 05", chapter="Chapter 6 · JavaScript 1",
         title="Five-Question JavaScript Quiz",
         summary="Questions stored as objects in an array, rendered with template strings and loops, then scored with a per-question correction.",
         tags=["JavaScript", "Arrays"], group="Dia Maria Dekess, Elsa Bou Kheir, Angy Azzi",
         demo="demo/index.html", demo_label="Take the quiz",
         sources=["demo/lab05.js"]),
    dict(slug="lab06-form-review", md="lab06", num="Lab 06", chapter="Chapter 7 · JavaScript 2",
         title="Review Before You Submit",
         summary="Intercepting a form's submit event, validating with the browser's rules, and showing a read-only review panel before the data is sent.",
         tags=["DOM", "Forms"], date="December 4, 2026",
         demo="demo/profile.html", demo_label="Fill in the form",
         report="GIN446_Lab06_Angy_Azzi.pdf",
         sources=["demo/review.js"]),
    dict(slug="lab07-fetch-quiz", md="lab07", num="Lab 07", chapter="Chapter 8 · JavaScript 3",
         title="Live Quiz with fetch()",
         summary="Questions loaded from JSON files with fetch() and Promise.all, validated one by one, with error handling, a retry button and a best score in localStorage.",
         tags=["fetch()", "Promises", "localStorage"],
         demo="demo/quiz.html", demo_label="Play the quiz",
         sources=["demo/quiz.js", "demo/data/quiz-info.json", "demo/data/questions.json"]),
    dict(slug="lab08-flask", md="lab08", num="Lab 08", chapter="Chapter 9 · Python + Flask",
         title="Never Trust the Browser: Server-Side Validation",
         summary="Proving that browser checks can be bypassed, then validating every field in Python with Flask, refilling the form with errors, and deploying on Render.",
         tags=["Python", "Flask", "Security"],
         report="GIN446_Lab08_Angy_Azzi.pdf"),
]

# Paste the Render URL of the Lab 08 Flask app here once it is deployed (leave "" to hide the button).
LAB08_LIVE_URL = ""

FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com">'
         '<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
         '<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=JetBrains+Mono:wght@400;600&display=swap" rel="stylesheet">')
HLJS = ('<link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/highlight.js/11.9.0/styles/atom-one-dark.min.css">'
        '<script src="https://cdnjs.cloudflare.com/ajax/libs/highlight.js/11.9.0/highlight.min.js" defer></script>'
        '<script>window.addEventListener("DOMContentLoaded",()=>{if(window.hljs)document.querySelectorAll("pre code[class*=language-]").forEach(e=>hljs.highlightElement(e));});</script>')


def head(title, root, extra=""):
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(COURSE)} lab reports – {STUDENT}">
{FONTS}
<link rel="icon" href="{root}favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="{root}assets/site.css">
{extra}
</head>
<body>
<header class="topbar"><div class="wrap">
  <a class="home" href="{root}index.html">GIN446 <span>· Web Programming</span></a>
  <nav aria-label="Site"><a href="{root}index.html#labs">All labs</a></nav>
</div></header>
"""


def foot(root):
    return f"""<footer class="site"><div class="wrap">
  <span>{html.escape(COURSE)} · {TERM}</span>
  <span>{STUDENT}</span>
</div></footer>
<script src="{root}assets/site.js"></script>
</body>
</html>
"""


def md_to_html(md_text):
    out = subprocess.run(["pandoc", "-f", "markdown", "-t", "html5", "--no-highlight", "--wrap=none"],
                         input=md_text, capture_output=True, text=True, check=True).stdout
    # language classes for highlight.js
    out = re.sub(r'<pre class="(\w+)"><code>', lambda m: f'<pre><code class="language-{m.group(1)}">', out)
    out = out.replace('<code class="language-text">', '<code class="language-plaintext">')
    # scrollable tables
    out = re.sub(r"<table>", '<div class="table-wrap"><table>', out)
    out = out.replace("</table>", "</table></div>")
    # images open full size in a new tab
    out = re.sub(r'<figure>\s*<img src="([^"]+)" alt="([^"]*)" />',
                 r'<figure><a href="\1"><img src="\1" alt="\2" loading="lazy"></a>', out)
    out = re.sub(r'<figcaption aria-hidden="true">', '<figcaption>', out)
    return out


def preview(lab):
    src = lab["demo"]
    return f"""<div class="preview">
  <div class="preview-bar">
    <div class="dots"><i></i><i></i><i></i></div>
    <div class="sizes" role="group" aria-label="Preview width">
      <button type="button" data-width="100%" aria-pressed="true">Desktop</button>
      <button type="button" data-width="768" aria-pressed="false">Tablet</button>
      <button type="button" data-width="375" aria-pressed="false">Phone</button>
    </div>
    <a href="{src}" target="_blank" rel="noopener">Open in a new tab ↗</a>
  </div>
  <div class="preview-stage"><iframe src="{src}" title="Live demo: {html.escape(lab['title'])}" loading="lazy"></iframe></div>
</div>"""


LANG = {".html": "xml", ".css": "css", ".js": "javascript", ".json": "json", ".md": "markdown", ".py": "python"}


def sources(lab):
    parts = []
    for rel in lab.get("sources", []):
        p = SITE / "labs" / lab["slug"] / rel
        code = p.read_text(encoding="utf-8")
        lines = code.count("\n") + 1
        parts.append(f"""<details class="src"><summary>{html.escape(Path(rel).name)} <span>{lines} lines · <a href="{rel}">raw</a></span></summary>
<pre><code class="language-{LANG.get(p.suffix, 'plaintext')}">{html.escape(code)}</code></pre></details>""")
    return "\n".join(parts)


def lab_page(i, lab):
    root = "../../"
    body = md_to_html((CONTENT / f"{lab['md']}.md").read_text(encoding="utf-8"))
    if "demo" in lab:
        body = body.replace("<p>{{PREVIEW}}</p>", preview(lab))
    body = body.replace("<p>{{PREVIEW}}</p>", "")
    body = body.replace("<p>{{SOURCES}}</p>", sources(lab))
    if LAB08_LIVE_URL:
        live = (f'<div class="callout"><p>The Flask app is deployed on Render: '
                f'<a href="{LAB08_LIVE_URL}" target="_blank" rel="noopener">{LAB08_LIVE_URL}</a>. '
                f'The free plan sleeps when idle, so the first load can take about 30 seconds.</p></div>')
    else:
        live = ""
    body = body.replace("<p>{{LIVE_FLASK}}</p>", live)

    toc = "".join(f'<li><a href="#{m.group(1)}">{m.group(2)}</a></li>'
                  for m in re.finditer(r'<h2 id="([^"]+)">(.*?)</h2>', body))

    meta = [f"<li><strong>{lab['chapter']}</strong></li>"]
    meta.append(f"<li>{'Group work: ' + lab['group'] if lab.get('group') else STUDENT}</li>")
    if lab.get("date"):
        meta.append(f"<li>{lab['date']}</li>")

    actions = []
    if lab.get("demo"):
        actions.append(f'<a class="btn primary" href="{lab["demo"]}" target="_blank" rel="noopener">{lab["demo_label"]} ↗</a>')
    if lab["slug"] == "lab08-flask" and LAB08_LIVE_URL:
        actions.append(f'<a class="btn primary" href="{LAB08_LIVE_URL}" target="_blank" rel="noopener">Open the Flask app ↗</a>')
    if lab.get("report"):
        actions.append(f'<a class="btn" href="../reports/{lab["report"]}">Original report (PDF)</a>')

    prev_lab = LABS[i - 1] if i > 0 else None
    next_lab = LABS[i + 1] if i < len(LABS) - 1 else None
    pager = '<nav class="pager" aria-label="Other labs">'
    if prev_lab:
        pager += f'<a class="prev" href="../{prev_lab["slug"]}/index.html"><small>← {prev_lab["num"]}</small>{prev_lab["title"]}</a>'
    if next_lab:
        pager += f'<a class="next" href="../{next_lab["slug"]}/index.html"><small>{next_lab["num"]} →</small>{next_lab["title"]}</a>'
    pager += "</nav>"

    page = head(f"{lab['num']} – {lab['title']} | GIN446", root, HLJS)
    page += f"""<main>
<section class="lab-head"><div class="wrap">
  <p class="crumb"><a href="{root}index.html">← All labs</a></p>
  <p class="num">{lab['num']}</p>
  <h1>{lab['title']}</h1>
  <p class="summary">{lab['summary']}</p>
  <ul class="meta">{''.join(meta)}</ul>
  <div class="actions">{''.join(actions)}</div>
</div></section>
<div class="wrap layout">
  <aside class="toc"><p>On this page</p><ol>{toc}</ol></aside>
  <article class="report">
{body}
{pager}
  </article>
</div>
</main>
"""
    page += foot(root)
    out = SITE / "labs" / lab["slug"] / "index.html"
    out.write_text(page, encoding="utf-8")


def hub():
    cards = []
    for lab in LABS:
        tags = ""
        if lab.get("demo") or (lab["slug"] == "lab08-flask" and LAB08_LIVE_URL):
            tags += '<li class="tag live">Live demo</li>'
        if lab.get("group"):
            tags += '<li class="tag group">Group work</li>'
        tags += "".join(f'<li class="tag">{html.escape(t)}</li>' for t in lab["tags"])
        cards.append(f"""<li><a class="lab-card" href="labs/{lab['slug']}/index.html">
  <div class="row"><span class="num">{lab['num']}</span><span class="chapter">{lab['chapter']}</span></div>
  <h3>{lab['title']}</h3>
  <p>{lab['summary']}</p>
  <ul class="tags">{tags}</ul>
</a></li>""")
    live = sum(1 for l in LABS if l.get("demo"))
    page = head(f"{COURSE} – Lab Reports | {STUDENT}", "")
    page += f"""<main class="wrap">
<section class="hero">
  <p class="eyebrow">GIN446 · {TERM}</p>
  <h1>Web Programming lab reports</h1>
  <p class="lead">Every lab and assignment of the course, from HTTP in DevTools to server-side validation with Flask. Each page has the full write-up, the code, the screenshots, and a live demo where the lab runs in the browser.</p>
  <dl class="facts">
    <div><dt>Student</dt><dd>{STUDENT}</dd></div>
    <div><dt>Course</dt><dd>{html.escape(COURSE)}</dd></div>
    <div><dt>School</dt><dd>USEK · School of Engineering</dd></div>
    <div><dt>Labs</dt><dd>{len(LABS)} reports · {live} live demos</dd></div>
  </dl>
</section>
<div class="section-title" id="labs"><h2>Labs and assignments</h2><p>In course order</p></div>
<ul class="lab-list">
{''.join(cards)}
</ul>
</main>
"""
    page += foot("")
    (SITE / "index.html").write_text(page, encoding="utf-8")


if __name__ == "__main__":
    for i, lab in enumerate(LABS):
        lab_page(i, lab)
    hub()
    print("built", len(LABS), "lab pages + hub")
