import re, html, pathlib, markdown
base = pathlib.Path(__file__).parent
md = (base / 'selah-study-guide.md').read_text(encoding='utf8')
body = markdown.markdown(md, extensions=['tables', 'sane_lists'])

# Questions become self-test cards: question visible, answer behind a click.
qcount = [0, 0]
def card(m):
    q, a = m.group(1).strip(), m.group(2).strip()
    hard = '(hard)' in q
    q = q.replace('(hard)', '').strip()
    qcount[0] += 1; qcount[1] += hard
    tag = '<span class="hard">hard</span>' if hard else ''
    return ('<li class="q%s"><details><summary><span class="qtext">%s</span>%s</summary>'
            '<div class="ans">%s</div></details></li>' % (' is-hard' if hard else '', q, tag, a))
body = re.sub(r'<li>\s*<strong>Q:\s*(.*?)</strong>\s*(?:<br\s*/?>)?\s*A:\s*(.*?)</li>', card, body, flags=re.S)
body = re.sub(r'<li>\s*<p>\s*<strong>Q:\s*(.*?)</strong>\s*(?:<br\s*/?>)?\s*A:\s*(.*?)</p>\s*</li>', card, body, flags=re.S)

# Sections: give each h2 an id and collect the contents list.
toc = []
def h2(m):
    t = m.group(1)
    sid = 's%d' % (len(toc) + 1)
    toc.append((sid, re.sub(r'<[^>]+>', '', t)))
    return '<h2 id="%s">%s</h2>' % (sid, t)
body = re.sub(r'<h2>(.*?)</h2>', h2, body)
body = re.sub(r'<h1>.*?</h1>', '', body, count=1)
body = body.replace('<table>', '<div class="tbl"><table>').replace('</table>', '</table></div>')
toc_html = '\n'.join('<li><a href="#%s">%s</a></li>' % (i, html.escape(html.unescape(t))) for i, t in toc)

page = '''<title>Selah Study Guide</title>
<meta name="claude:viewport-fit-sides" content="cover">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=IBM+Plex+Sans:wght@400;500;600&family=IBM+Plex+Sans+Arabic:wght@500&family=Space+Grotesk:wght@500;700&display=swap">
<style>
/* Layout: contents rail on the left (top on phones), one reading column; questions as self-test cards. */
:root {
  --bg: #f6f8f9; --surface: #ffffff; --fg: #17202b; --muted: #5a6776; --line: #dde3e8;
  --accent: #0e6b66; --accent-soft: #e2f1ef; --hard: #9a4b00; --hard-soft: #fbeedd;
  --display: "Space Grotesk", "Segoe UI", system-ui, sans-serif;
  --text: "IBM Plex Sans", "Segoe UI", system-ui, sans-serif;
  --arabic: "IBM Plex Sans Arabic", "Segoe UI", Tahoma, sans-serif;
}
@media (prefers-color-scheme: dark) { :root:not([data-theme="light"]) {
  --bg: #10161c; --surface: #172029; --fg: #e4eaef; --muted: #9aa8b5; --line: #2a3642;
  --accent: #4fc2b8; --accent-soft: #163a38; --hard: #f2a65a; --hard-soft: #3a2a17; color-scheme: dark } }
:root[data-theme="dark"] {
  --bg: #10161c; --surface: #172029; --fg: #e4eaef; --muted: #9aa8b5; --line: #2a3642;
  --accent: #4fc2b8; --accent-soft: #163a38; --hard: #f2a65a; --hard-soft: #3a2a17; color-scheme: dark }
body { background: var(--bg); color: var(--fg); font: 16px/1.6 var(--text); }
.wrap { display: grid; grid-template-columns: 260px minmax(0, 1fr); gap: 40px; max-width: 1160px; margin: 0 auto;
  padding-block: 32px 80px; padding-left: max(16px, env(safe-area-inset-left, 0px)); padding-right: max(16px, env(safe-area-inset-right, 0px)); }
nav { position: sticky; top: calc(env(safe-area-inset-top, 0px) + 16px); align-self: start; max-height: calc(100vh - 32px); overflow: auto; font-size: 14px; }
nav h1 { font: 700 26px/1.1 var(--display); margin: 0 0 4px; }
nav .ar { font: 500 20px var(--arabic); color: var(--accent); margin: 0 0 16px; }
nav ol { list-style: none; padding: 0; margin: 0; display: grid; gap: 2px; }
nav a { display: block; padding: 4px 8px; border-radius: 6px; color: var(--muted); text-decoration: none; }
nav a:hover, nav a:focus-visible { background: var(--accent-soft); color: var(--fg); outline: none; }
.tools { display: flex; flex-wrap: wrap; gap: 8px; margin: 16px 0; }
.tools button { font: 500 13px var(--text); padding: 6px 12px; border-radius: 999px; border: 1px solid var(--line); background: var(--surface); color: var(--fg); cursor: pointer; }
.tools button[aria-pressed="true"] { background: var(--accent); border-color: var(--accent); color: var(--bg); }
.tools button:focus-visible { outline: 2px solid var(--accent); outline-offset: 2px; }
.count { font-size: 13px; color: var(--muted); }
main { min-width: 0; max-width: 72ch; }
main h2 { font: 700 24px/1.25 var(--display); margin: 48px 0 8px; padding-top: 16px; border-top: 1px solid var(--line); text-wrap: balance; scroll-margin-top: 16px; }
main h2:first-child { margin-top: 0; border-top: 0; padding-top: 0; }
main p > em:only-child { color: var(--muted); font-size: 14px; }
main hr { display: none; }
main ul, main ol { padding-left: 22px; }
main li { margin: 4px 0; }
li.q { list-style: none; margin: 8px 0 8px -22px; }
details { background: var(--surface); border: 1px solid var(--line); border-radius: 10px; }
summary { cursor: pointer; padding: 12px 14px; display: flex; gap: 10px; align-items: baseline; justify-content: space-between; font-weight: 600; list-style: none; }
summary::-webkit-details-marker { display: none; }
summary::before { content: "Q"; font: 700 12px var(--display); color: var(--accent); flex: none; }
summary .qtext { flex: 1; }
summary:focus-visible { outline: 2px solid var(--accent); outline-offset: 2px; border-radius: 10px; }
details[open] summary { border-bottom: 1px solid var(--line); }
.ans { padding: 12px 14px 12px 36px; color: var(--fg); }
.hard { flex: none; font: 600 11px var(--text); letter-spacing: .04em; text-transform: uppercase; color: var(--hard); background: var(--hard-soft); padding: 2px 8px; border-radius: 999px; }
.tbl { overflow-x: auto; margin: 12px 0; }
table { border-collapse: collapse; width: 100%; font-size: 14px; font-variant-numeric: tabular-nums; }
th, td { border: 1px solid var(--line); padding: 6px 10px; text-align: left; vertical-align: top; }
th { background: var(--accent-soft); }
strong { font-weight: 600; }
body.hard-only li.q:not(.is-hard) { display: none; }
@media (max-width: 820px) {
  .wrap { grid-template-columns: minmax(0, 1fr); gap: 16px; }
  nav { position: static; max-height: none; }
  nav ol { grid-template-columns: repeat(auto-fill, minmax(150px, 1fr)); }
}
@media (prefers-reduced-motion: reduce) { * { scroll-behavior: auto !important; } }
</style>
<div class="wrap">
<nav aria-label="Contents">
  <h1>Selah Study Guide</h1>
  <p class="ar" lang="ar" dir="rtl">صِلَة</p>
  <p class="count">@@N@@ questions, @@H@@ marked hard. Read the question, answer it aloud, then open the card.</p>
  <div class="tools">
    <button id="openAll" type="button" aria-pressed="false">Show all answers</button>
    <button id="hardOnly" type="button" aria-pressed="false">Hard questions only</button>
  </div>
  <ol>@@TOC@@</ol>
</nav>
<main>@@BODY@@</main>
</div>
<script>
(function () {
  var openAll = document.getElementById('openAll'), hardOnly = document.getElementById('hardOnly');
  openAll.addEventListener('click', function () {
    var on = openAll.getAttribute('aria-pressed') !== 'true';
    openAll.setAttribute('aria-pressed', on); openAll.textContent = on ? 'Hide all answers' : 'Show all answers';
    document.querySelectorAll('li.q details').forEach(function (d) { d.open = on; });
  });
  hardOnly.addEventListener('click', function () {
    var on = hardOnly.getAttribute('aria-pressed') !== 'true';
    hardOnly.setAttribute('aria-pressed', on); document.body.classList.toggle('hard-only', on);
  });
})();
</script>
'''
page = page.replace('@@N@@', str(qcount[0])).replace('@@H@@', str(qcount[1])).replace('@@TOC@@', toc_html).replace('@@BODY@@', body)
(base / 'selah-study-guide.html').write_text(page, encoding='utf8')
print('questions', qcount, 'sections', len(toc))
