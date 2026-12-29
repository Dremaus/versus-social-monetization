"""Generator statycznych stron QuizVerse.

Buduje:
  quiz-site/c/<slug>/index.html   - strona kategorii z quizem
  quiz-site/c/index.html          - hub kategorii
  quiz-site/sitemap.xml           - mapa strony

Uruchamiany w CI: python engine/generate_site.py
Kazda strona zawiera CMP (blokada reklam do zgody) oraz GA4.
"""

import json
import os
import sys
from datetime import date

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from quiz_data import CATEGORIES  # noqa: E402

ROOT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "quiz-site")
SITE = "https://dremaus.github.io/versus-social-monetization"
GA4_ID = os.environ.get("GA4_ID", "G-XXXXXXXXXX")
ADSENSE_CLIENT = os.environ.get("ADSENSE_CLIENT", "ca-pub-0000000000000000")

# ============================================================
# CMP + GA4 (wspolne dla kazdej strony)
# ============================================================
HEAD_COMMON = """<script>
window.dataLayer = window.dataLayer || [];
function gtag(){dataLayer.push(arguments);}
</script>
<script async src="https://www.googletagmanager.com/gtag/js?id=__GA4__"></script>
<script>
(function(){
  var stored = null;
  try { stored = localStorage.getItem('qv_consent'); } catch(e) {}
  window.qvConsent = stored ? JSON.parse(stored) : null;
  if (window.qvConsent && window.qvConsent.analytics) {
    gtag('js', new Date());
    gtag('config', '__GA4__', { anonymize_ip: true });
  }
  window.qvTrack = function(name, params){
    if (!window.qvConsent || !window.qvConsent.analytics) return;
    gtag('event', name, params || {});
  };
  window.qvAdsAllowed = function(){
    return !!(window.qvConsent && window.qvConsent.ads);
  };
})();
</script>"""

CONSENT_BANNER = """<div id="qv-cmp" class="cmp" hidden>
  <div class="cmp-box">
    <p class="cmp-title">Cookies &amp; consent</p>
    <p class="cmp-text">We use necessary cookies to run the quiz. With your consent we also use analytics cookies to measure traffic and advertising cookies to show ads, which fund this site.</p>
    <div class="cmp-actions">
      <button class="cmp-btn cmp-reject" data-cmp="reject">Necessary only</button>
      <button class="cmp-btn cmp-accept" data-cmp="accept">Accept all</button>
    </div>
    <button class="cmp-link" data-cmp="settings">Manage preferences</button>
    <div class="cmp-panel" id="qv-cmp-panel" hidden>
      <label><input type="checkbox" id="qv-c-analytics"> Analytics</label>
      <label><input type="checkbox" id="qv-c-ads"> Advertising</label>
      <button class="cmp-btn cmp-accept" data-cmp="save">Save choices</button>
    </div>
  </div>
</div>"""

CMP_SCRIPT = """<script>
(function(){
  var banner = document.getElementById('qv-cmp');
  var panel = document.getElementById('qv-cmp-panel');
  if (!banner) return;
  function apply(consent){
    window.qvConsent = consent;
    try { localStorage.setItem('qv_consent', JSON.stringify(consent)); } catch(e) {}
    banner.hidden = true;
    document.dispatchEvent(new CustomEvent('qv:consent', { detail: consent }));
    if (consent.analytics) {
      gtag('js', new Date());
      gtag('config', '__GA4__', { anonymize_ip: true });
    }
  }
  if (!window.qvConsent) banner.hidden = false;
  banner.addEventListener('click', function(ev){
    var action = ev.target.getAttribute('data-cmp');
    if (!action) return;
    if (action === 'accept') apply({ analytics: true, ads: true });
    if (action === 'reject') apply({ analytics: false, ads: false });
    if (action === 'settings') { panel.hidden = !panel.hidden; }
    if (action === 'save') {
      apply({
        analytics: document.getElementById('qv-c-analytics').checked,
        ads: document.getElementById('qv-c-ads').checked
      });
    }
  });
  window.qvOpenConsent = function(){ banner.hidden = false; };
})();
</script>"""

STYLE = """<style>
:root{--primary:#6C5CE7;--success:#00B894;--danger:#FF7675;--bg:#0F0F23;--card:#1A1A3E;--text:#E8E8F0;--muted:#9898B8;--radius:16px;}
*{margin:0;padding:0;box-sizing:border-box;}
body{font-family:'Segoe UI',system-ui,-apple-system,sans-serif;background:var(--bg);color:var(--text);min-height:100vh;display:flex;flex-direction:column;align-items:center;padding:16px;}
a{color:#A29BFE;}
nav.crumbs{width:100%;max-width:720px;font-size:.8rem;color:var(--muted);padding:12px 0;}
header.hero{text-align:center;padding:8px 0 20px;width:100%;max-width:720px;}
header.hero h1{font-size:1.7rem;line-height:1.25;background:linear-gradient(135deg,var(--primary),#A29BFE);-webkit-background-clip:text;-webkit-text-fill-color:transparent;background-clip:text;}
header.hero p{color:var(--muted);font-size:.9rem;margin-top:8px;}
.ad-slot{width:100%;max-width:728px;min-height:90px;margin:0 auto 18px;background:linear-gradient(135deg,#1a1a3e,#252550);border:1px dashed var(--primary);border-radius:8px;display:flex;align-items:center;justify-content:center;color:var(--muted);font-size:.8rem;text-align:center;padding:8px;}
.card{background:var(--card);border-radius:var(--radius);padding:24px 20px;width:100%;max-width:720px;box-shadow:0 8px 32px rgba(0,0,0,.3);margin-bottom:18px;}
.card h2{font-size:1.15rem;margin-bottom:12px;}
.q-count{color:var(--muted);font-size:.85rem;margin-bottom:14px;}
.opts{display:flex;flex-direction:column;gap:10px;margin-top:16px;}
.opt{padding:14px 16px;background:#22224A;border:1px solid #33335F;border-radius:12px;cursor:pointer;font-size:.95rem;text-align:left;color:var(--text);transition:.15s;}
.opt:hover{border-color:var(--primary);}
.opt.correct{background:rgba(0,184,148,.18);border-color:var(--success);}
.opt.wrong{background:rgba(255,118,117,.18);border-color:var(--danger);}
.opt:disabled{cursor:default;}
.expl{margin-top:14px;font-size:.85rem;color:var(--muted);border-left:3px solid var(--primary);padding-left:10px;display:none;}
.bar{height:6px;background:#22224A;border-radius:3px;overflow:hidden;margin-bottom:14px;}
.bar>i{display:block;height:100%;width:0;background:linear-gradient(90deg,var(--primary),#A29BFE);transition:width .3s;}
.btn{display:inline-block;padding:13px 26px;background:var(--primary);color:#fff;border:0;border-radius:12px;font-size:.95rem;font-weight:600;cursor:pointer;}
.btn:hover{background:#5A4BD1;}
.result{text-align:center;}
.result .score{font-size:2.6rem;font-weight:700;color:var(--primary);}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(210px,1fr));gap:12px;}
.tile{display:block;background:#22224A;border:1px solid #33335F;border-radius:14px;padding:18px;text-decoration:none;color:var(--text);}
.tile:hover{border-color:var(--primary);}
.tile .em{font-size:1.6rem;}
.tile strong{display:block;margin:8px 0 4px;font-size:1rem;}
.tile span{color:var(--muted);font-size:.8rem;}
footer{max-width:720px;width:100%;color:var(--muted);font-size:.75rem;text-align:center;padding:24px 0 40px;line-height:1.6;}
.cmp{position:fixed;inset:0;background:rgba(5,5,15,.82);display:flex;align-items:flex-end;justify-content:center;z-index:9999;padding:16px;}
.cmp[hidden]{display:none;}
.cmp-box{background:#1A1A3E;border:1px solid #33335F;border-radius:16px;padding:20px;max-width:560px;width:100%;}
.cmp-title{font-weight:700;margin-bottom:8px;}
.cmp-text{color:var(--muted);font-size:.82rem;line-height:1.5;}
.cmp-actions{display:flex;gap:10px;margin-top:16px;}
.cmp-btn{flex:1;padding:12px;border-radius:10px;border:1px solid #33335F;background:transparent;color:var(--text);font-size:.85rem;cursor:pointer;}
.cmp-accept{background:var(--primary);border-color:var(--primary);font-weight:600;}
.cmp-link{margin-top:12px;background:none;border:0;color:var(--muted);font-size:.75rem;text-decoration:underline;cursor:pointer;}
.cmp-panel{margin-top:12px;display:flex;flex-direction:column;gap:10px;font-size:.85rem;}
.cmp-panel[hidden]{display:none;}
@media(max-width:480px){header.hero h1{font-size:1.35rem;}.card{padding:20px 16px;}}
</style>"""

FOOTER = """<footer>
  <p>QuizVerse \u2014 free quizzes, no sign-up required.</p>
  <p><a href="__ROOT__c/index.html">All categories</a> \u00b7 <a href="#" onclick="qvOpenConsent();return false;">Cookie settings</a></p>
  <p>Ads and analytics load only after you consent. Questions are for entertainment; scores are not an IQ assessment.</p>
</footer>"""


# ============================================================
# Szablon strony kategorii
# ============================================================
def category_page(cat):
    questions = [[q[0], q[1]] for q in cat["questions"]]
    answers = [q[2] for q in cat["questions"]]
    explanations = [q[3] for q in cat["questions"]]

    payload = json.dumps(
        {"questions": questions, "answers": answers, "explanations": explanations},
        ensure_ascii=False,
    )

    schema = {
        "@context": "https://schema.org",
        "@type": "Quiz",
        "name": cat["name"] + " Quiz \u2013 QuizVerse",
        "about": {"@type": "Thing", "name": cat["name"]},
        "educationalUse": "Self assessment",
        "isAccessibleForFree": True,
        "url": f"{SITE}/c/{cat['slug']}/",
    }

    title = f"{cat['name']} Quiz \u2013 {len(questions)} Questions with Answers | QuizVerse"
    desc = f"Free {cat['name'].lower()} quiz: {len(questions)} multiple-choice questions. Instant feedback, no sign-up. {cat['desc']}"

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{SITE}/c/{cat['slug']}/">
<meta property="og:title" content="{cat['name']} Quiz \u2013 QuizVerse">
<meta property="og:description" content="{desc}">
<meta property="og:type" content="article">
<meta property="og:url" content="{SITE}/c/{cat['slug']}/">
<meta name="robots" content="index,follow">
<script type="application/ld+json">{json.dumps(schema, ensure_ascii=False)}</script>
{STYLE}
{HEAD_COMMON.replace('__GA4__', GA4_ID)}
</head>
<body>
<nav class="crumbs"><a href="__ROOT__index.html">QuizVerse</a> \u203a <a href="__ROOT__c/index.html">Categories</a> \u203a {cat['name']}</nav>
<header class="hero">
  <h1>{cat['emoji']} {cat['name']} Quiz</h1>
  <p>{cat['desc']}</p>
</header>
<div class="ad-slot" id="ad-top">Advertisement</div>
<main class="card" id="quiz" data-category="{cat['slug']}">
  <h2 id="q-title">Loading question\u2026</h2>
  <div class="bar"><i id="progress"></i></div>
  <div class="q-count" id="q-count"></div>
  <div class="opts" id="opts"></div>
  <p class="expl" id="expl"></p>
</main>
<div class="ad-slot" id="ad-bottom">Advertisement</div>
<section class="card">
  <h2>About this quiz</h2>
  <p class="q-count">{len(questions)} multiple-choice questions on {cat['name'].lower()}. Every answer comes with a short explanation, so the quiz teaches something even when you miss. Results are entertainment only \u2014 not a psychological or IQ test.</p>
</section>
{FOOTER.replace('__ROOT__', '../' if False else '../')}
{CONSENT_BANNER}
<script>
const DATA = {payload};
(function(){{
  let i = 0, score = 0, locked = false;
  const opts = document.getElementById('opts');
  const title = document.getElementById('q-title');
  const count = document.getElementById('q-count');
  const expl = document.getElementById('expl');
  const prog = document.getElementById('progress');
  const total = DATA.questions.length;

  function render(){{
    locked = false;
    const q = DATA.questions[i];
    title.textContent = q[0];
    count.textContent = 'Question ' + (i + 1) + ' of ' + total;
    prog.style.width = Math.round((i / total) * 100) + '%';
    expl.style.display = 'none';
    expl.textContent = '';
    opts.innerHTML = '';
    q[1].forEach(function(text, idx){{
      const b = document.createElement('button');
      b.className = 'opt';
      b.textContent = text;
      b.addEventListener('click', function(){{ answer(idx, b); }});
      opts.appendChild(b);
    }});
    if (window.qvTrack) qvTrack('quiz_question_view', {{category: '{cat['slug']}', index: i + 1}});
  }}

  function answer(idx, btn){{
    if (locked) return;
    locked = true;
    const correct = DATA.answers[i];
    const all = opts.querySelectorAll('.opt');
    all.forEach(function(el, n){{
      el.disabled = true;
      if (n === correct) el.classList.add('correct');
    }});
    if (idx === correct) {{ score += 1; }}
    else {{ btn.classList.add('wrong'); }}
    if (window.qvTrack) qvTrack('quiz_answer', {{category: '{cat['slug']}', index: i + 1, correct: idx === correct}});
    expl.textContent = DATA.explanations[i];
    expl.style.display = 'block';
    setTimeout(function(){{
      i += 1;
      if (i < total) render(); else finish();
    }}, 1400);
  }}

  function finish(){{
    prog.style.width = '100%';
    const pct = Math.round((score / total) * 100);
    title.textContent = 'You scored ' + score + ' / ' + total;
    count.textContent = pct + '% correct';
    opts.innerHTML = '<div class="result"><div class="score">' + score + '/' + total + '</div><p class="q-count">' +
      (pct >= 80 ? 'Excellent \u2014 top tier.' : pct >= 50 ? 'Solid effort.' : 'Room to improve. Try again?') + '</p>' +
      '<button class="btn" onclick="location.reload()">Play again</button></div>';
    if (window.qvTrack) qvTrack('quiz_complete', {{category: '{cat['slug']}', score: score, total: total, percent: pct}});
  }}

  document.addEventListener('qv:consent', function(){{ /* ads would init here on consent */ }});
  render();
}})();
</script>
{CMP_SCRIPT.replace('__GA4__', GA4_ID)}
</body>
</html>
"""


def hub_page():
    tiles = "\n".join(
        f'<a class="tile" href="{c["slug"]}/index.html"><span class="em">{c["emoji"]}</span>'
        f'<strong>{c["name"]}</strong><span>{len(c["questions"])} questions</span></a>'
        for c in CATEGORIES
    )
    schema = {
        "@context": "https://schema.org",
        "@type": "CollectionPage",
        "name": "All quizzes \u2013 QuizVerse",
        "url": f"{SITE}/c/",
    }
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>All Quizzes \u2013 {len(CATEGORIES)} Categories | QuizVerse</title>
<meta name="description" content="Browse every QuizVerse category: {', '.join(c['name'] for c in CATEGORIES)}. Free, instant feedback, no sign-up.">
<link rel="canonical" href="{SITE}/c/">
<script type="application/ld+json">{json.dumps(schema, ensure_ascii=False)}</script>
{STYLE}
{HEAD_COMMON.replace('__GA4__', GA4_ID)}
</head>
<body>
<nav class="crumbs"><a href="../index.html">QuizVerse</a> \u203a Categories</nav>
<header class="hero">
  <h1>All Quiz Categories</h1>
  <p>{len(CATEGORIES)} categories, {sum(len(c['questions']) for c in CATEGORIES)} questions. Pick one and start.</p>
</header>
<div class="ad-slot">Advertisement</div>
<main class="card">
  <div class="grid">
{tiles}
  </div>
</main>
{FOOTER.replace('__ROOT__', '../')}
{CONSENT_BANNER}
{CMP_SCRIPT.replace('__GA4__', GA4_ID)}
</body>
</html>
"""


def sitemap():
    today = date.today().isoformat()
    urls = [f"{SITE}/", f"{SITE}/c/"] + [f"{SITE}/c/{c['slug']}/" for c in CATEGORIES]
    items = "\n".join(
        f"  <url><loc>{u}</loc><lastmod>{today}</lastmod><changefreq>weekly</changefreq>"
        f"<priority>{'1.0' if u.endswith('monetization/') else '0.8'}</priority></url>"
        for u in urls
    )
    return (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        f"{items}\n</urlset>\n"
    )


def write(path, content):
    full = os.path.join(ROOT, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "w", encoding="utf-8") as fh:
        fh.write(content)
    print("wrote", path, len(content), "bytes")


def main():
    for cat in CATEGORIES:
        html = category_page(cat).replace("__ROOT__", "../../")
        write(os.path.join("c", cat["slug"], "index.html"), html)
    write(os.path.join("c", "index.html"), hub_page())
    write("sitemap.xml", sitemap())
    write("robots.txt", f"User-agent: *\nAllow: /\nSitemap: {SITE}/sitemap.xml\n")
    print("done:", len(CATEGORIES), "categories")


if __name__ == "__main__":
    main()
