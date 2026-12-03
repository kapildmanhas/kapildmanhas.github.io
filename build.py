# Builds the website (index, research, teaching, cv) from papers.py.
# To change a paper, edit papers.py; to change page text, edit below. Then run:  python3 build.py
import re, html
from papers import PAPERS

EMAILS = ('k.d.manhas@vu.nl', 'kapildevmanhas@rbi.org.in', 'kapildevmanhas@gmail.com')
COURSE = 'course-dsge.html'

# ---------------------------------------------------------------- research areas
ICONS = {
 'bank': '<path d="M3 10 12 4l9 6"/><path d="M5 10v8M9.5 10v8M14.5 10v8M19 10v8"/><path d="M3 20h18"/>',
 'chart': '<path d="M3 19h18"/><path d="M4 15l5-5 4 3 7-8"/><path d="M16 5h4v4"/>',
 'climate': '<path d="M7 15a4 4 0 1 1 .9-7.9A5 5 0 0 1 17.5 9 3.5 3.5 0 0 1 17 16H7z"/><path d="M8 19l-1 2M12 19l-1 2M16 19l-1 2"/>',
 'market': '<path d="M6 4v16M6 8h-2v6h2M12 4v16M12 6h-2v8h2M18 4v16M18 10h-2v5h2"/>',
 'people': '<circle cx="8" cy="8" r="3"/><circle cx="17" cy="9" r="2.5"/><path d="M3 20c0-3 2.2-5 5-5s5 2 5 5M13.5 20c.3-2.4 1.8-4 3.5-4 2 0 3.5 1.6 4 4"/>',
 'mountain': '<path d="M2 20 9 8l4 6 3-4 6 10z"/><path d="M9 8l2 3"/>',
 'globe': '<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c3 3.2 3 14.8 0 18M12 3c-3 3.2-3 14.8 0 18"/>',
}
AREAS = [
 ('banking', 'Banking and monetary transmission', 'bank',
  'How bank capital, deposit pricing, funding structure and firm uncertainty shape the pass-through of policy rates to credit and the economy.',
  ['Monetary Policy, Innovation', 'Broken Banks', 'Prices or Quantities', 'Wholesale Funding', 'Ageing Depositors', 'Firm-Level Uncertainty', 'The Endogenous Architecture', 'Markets Learn by Growing', 'Bank Bailouts', 'The Shadow Price']),
 ('policy', 'Monetary policy, inflation and expectations', 'chart',
  'Inflation targeting and the formation of expectations, fuel-price policy in oil importers, hysteresis, and the politics of interest rates.',
  ['Learning, Credibility', 'When Should Oil Importers', 'Who Is the Adjustable-Rate', 'Mortgages and the Politics', 'When Do the Data Identify']),
 ('climate', 'Climate, weather and the macroeconomy', 'climate',
  'Weather and climate-policy shocks, regional food inflation, and how the measurement of drought changes what we learn about its effects.',
  ['Two Climate Shocks', 'Heat, Rain', 'Averaging Monsoon']),
 ('markets', 'Financial markets, uncertainty and forecasting', 'market',
  'Policy uncertainty shocks, money-market stress, IPO pricing, and real-time nowcasting with daily market data and news text.',
  ['Identifying Policy Uncertainty', 'Measuring Stress', 'Priced Before the Bids', 'When Do Daily Data', 'More News', 'A Google Trends']),
 ('inclusion', 'Financial inclusion and access to banking', 'people',
  'Bank-branch mandates, banking outlets, banking concentration and the reach of the formal financial system in rural India.',
  ['Do Branch Mandates', 'Bank-Branch Mandates', 'Banking Concentration']),
 ('jk', 'The economy of Jammu and Kashmir', 'mountain',
  'Conflict, internet shutdowns, constitutional and industrial reforms, infrastructure costs and banking in a Himalayan region.',
  ['Who Keeps Lending', 'Internet Shutdowns', 'Did Money Follow', 'More Companies', 'Terrain Explains', 'The Local Costs of Armed', 'Assessing the Impact']),
 ('development', 'Development, trade and political economy', 'globe',
  'Development transitions, trade fragmentation and political lock-in, resource nationalism, and AI and entry-level jobs.',
  ['Financing the Next Stage', 'Fragmentation Builds', 'Does Resource Nationalism', 'Pricing the First Rung']),
 ('firms', 'Firms, investment and corporate finance', 'chart',
  'How monetary policy, owner leverage, networks and financing conditions shape corporate investment, R&amp;D and distress in India.', []),
 ('payments', 'Payments, cash and digital money', 'market',
  'How free digital payments, cash use and informality affect merchants, banks and the transmission of monetary policy.', []),
 ('welfare', 'Welfare, households and social policy', 'people',
  'Measuring welfare and well-being, women’s work and care, programme evaluation, and administrative data on public services.', []),
]
def icon(k): return f'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{ICONS[k]}</svg>'
def slug(t): return 'p-' + re.sub(r'[^a-z0-9]+', '-', t.lower()).strip('-')[:60]

ALL = []
for sec, ps in PAPERS:
    for p in ps:
        q = dict(p); q['kind'] = 'Conference paper' if sec == 'Conference papers' else ('Proposal' if p.get('lab') == 'Proposal' else 'Work in progress')
        area = next((a for a in AREAS if a[0] == p.get('area')), None) or next((a for a in AREAS if any(p['t'].startswith(k) for k in a[4])), None)
        assert area, 'No research area for: ' + p['t']
        q['area'] = area[0]; ALL.append(q)
BY = {a[0]: [p for p in ALL if p['area'] == a[0]] for a in AREAS}
N_PAPERS = len(ALL)

# ---------------------------------------------------------------- page shell
NAV = [('index.html', 'Home'), ('research.html', 'Research'), ('courses.html', 'Courses'), ('books.html', 'Textbooks'), ('teaching.html', 'Teaching'), ('cv.html', 'CV')]
FONTS = '<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&family=Newsreader:ital,opsz,wght@0,6..72,400;0,6..72,500;0,6..72,600;1,6..72,400&display=swap" rel="stylesheet">'
def page(fname, title, body, desc, script=''):
    nav = ''.join(f'<a href="{h}"{" class=\"on\" aria-current=\"page\"" if h == fname else ""}>{t}</a>' for h, t in NAV)
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="author" content="Kapil D. Manhas">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="photo.jpg">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E%3Ccircle cx='32' cy='32' r='30' fill='%230f2a47' stroke='%23a87b2d' stroke-width='4'/%3E%3Ctext x='32' y='41' font-family='Georgia' font-size='24' fill='white' text-anchor='middle'%3EKM%3C/text%3E%3C/svg%3E">
{FONTS}
<link rel="stylesheet" href="style.css">
</head>
<body>
<header class="site-head"><div class="wrap">
  <a class="brand" href="index.html"><span class="mono">KM</span><span><b>Kapil D. Manhas</b><small>Finance · Macroeconomics · Banking</small></span></a>
  <nav class="nav" aria-label="Main">{nav}</nav>
</div></header>
<main>
{body}
</main>
<footer class="site-foot"><div class="wrap">
  <div><b>Kapil D. Manhas</b><br>Vrije Universiteit Amsterdam · Reserve Bank of India<br><a href="mailto:{EMAILS[0]}">{EMAILS[0]}</a> · <a href="mailto:{EMAILS[1]}">{EMAILS[1]}</a> · <a href="mailto:{EMAILS[2]}">{EMAILS[2]}</a></div>
  <div style="max-width:520px">© 2026 Kapil D. Manhas. The views expressed on this website are my own and do not necessarily reflect those of the Reserve Bank of India or Vrije Universiteit Amsterdam.</div>
</div></footer>
{script}
</body>
</html>
'''

PORTRAIT = '<div class="portrait"><img src="photo.jpg" alt="Portrait of Kapil D. Manhas" onerror="this.remove()">KM</div>'


from books import BOOKS, N_BOOKS, cover, shelf, books_page
BOOKS_PAGE = books_page()


# ---------------------------------------------------------------- courses
from courses import live
LIVE = live()
def course_card(c):
    return (f'<article class="ccard"><div class="cband" style="--c:{c["c"]}"><span>Interactive course</span><b>{c["title"]}</b><i>Companion to {c["book"]}</i></div>'
            f'<div class="cbody"><p>{c["d"]}</p><div class="cstats"><span><b>{c["weeks"]}</b> weeks</span><span><b>{c["lessons"]}</b> lessons</span><span><b>{c["solved"]}</b> solved problems</span><span><b>{c["questions"]:,}</b> questions</span></div>'
            f'<p class="cprice"><b>Weeks 1–{c.get("free", 2)} free</b> · full course ₹{c.get("price", 299):,}</p>'
            f'<div class="btns"><a class="btn navy" href="course-{c["slug"]}.html">Start free</a><a class="btn line" href="course-{c["slug"]}.html#unlock">Unlock full course · ₹{c.get("price", 299):,}</a></div></div></article>')
COURSES_PAGE = f'''<div class="pagehead"><div class="wrap"><h1>Interactive courses</h1><p>Courses built from my textbooks, in the style of a daily practice app: every week has the theory, worked examples, solved problems at three levels with complete solutions, and questions with detailed answers, plus a study plan, adaptive practice, timed tests and a progress dashboard. The first two weeks of every course are free; a one-time payment unlocks the full course. No account is needed; each learner's progress is saved in their own browser.</p></div></div>
<section style="padding-top:44px"><div class="wrap"><div class="clist">{''.join(course_card(c) for c in LIVE)}</div>
<p class="muted" style="margin-top:26px;font:15px/1.6 var(--sans)">More courses, one for each of the textbooks and lecture notes, are being added.</p></div></section>'''

# ---------------------------------------------------------------- home
area_cards = ''.join(f'''<a class="area" href="research.html#{k}"><span class="ic">{icon(ic)}</span><h3>{name}</h3><p>{d}</p><span class="count">{len(BY[k])} paper{"s" if len(BY[k]) != 1 else ""} →</span></a>''' for k, name, ic, d, _ in AREAS)
FEATURED = ['Monetary Policy, Innovation', 'Broken Banks', 'Two Climate Shocks', 'Learning, Credibility', 'Do Branch Mandates', 'When Do Daily Data', 'Priced Before the Bids']
AREA_NAME = {a[0]: a[1] for a in AREAS}
recent = ''.join(f'<li><span class="ar">{AREA_NAME[p["area"]]}</span><a href="research.html#{slug(p["t"])}">{p["t"]}</a></li>' for f in FEATURED for p in ALL if p['t'].startswith(f))

HOME = f'''<section class="hero" style="padding:0 0 8px">
  <div class="wrap">
    {PORTRAIT}
    <div>
      <p class="eyebrow">Economist · Researcher</p>
      <h1>Kapil D. Manhas</h1>
      <p class="roles"><b>PhD candidate in Finance</b>, School of Business and Economics, Vrije Universiteit Amsterdam<br><b>Research Economist (Assistant Adviser)</b>, Department of Economic and Policy Research, Reserve Bank of India</p>
      <div class="btns"><a class="btn gold" href="research.html">Research</a><a class="btn line" href="courses.html">Courses</a><a class="btn line" href="cv.html">Curriculum vitae</a><a class="btn line" href="mailto:{EMAILS[0]}">Contact</a></div>
    </div>
  </div>
</section>

<section><div class="wrap about">
  <div>
    <p class="kicker">About</p>
    <h2 style="margin-bottom:18px">Banks, monetary policy and the Indian economy</h2>
    <p class="lede">I am a PhD candidate in Finance at the Department of Finance, School of Business and Economics, Vrije Universiteit Amsterdam, and a Research Economist (Assistant Adviser) at the Reserve Bank of India.</p>
    <p>My research studies how banks and financial markets transmit monetary policy, how inflation expectations and policy credibility are formed, and how climate and weather shocks reach prices and credit. I also work on financial inclusion, real-time forecasting, development and political economy, and on the economy of Jammu and Kashmir. Most of my work combines theory with Indian administrative and financial data.</p>
    <p>My PhD thesis, <i>Essays on Monetary Policy</i> (working title), is being written at the Vrije Universiteit Amsterdam and the Tinbergen Institute under the supervision of Prof. dr. Remco Zwinkels (promotor), Dr. Saskia ter Ellen and Dr. Jan Willem van den End (co-promotors).</p>
    <p>I joined the RBI in April 2014 as a Research Officer in the Department of Economic and Policy Research and became Assistant Adviser in May 2021, working on economic research and policy evaluation. I hold an MRes in Economic Analysis from the Universitat Autònoma de Barcelona and the Barcelona School of Economics, and an MA in Economics from the University of Jammu, where I was awarded the University Gold Medal and the Principal Panna Lal Memorial Gold Medal and later held a UGC Junior Research Fellowship.</p>
  </div>
  <dl class="factbox">
    <dt>Current positions</dt><dd>PhD candidate in Finance, Vrije Universiteit Amsterdam<br>Assistant Adviser (Research), Reserve Bank of India</dd>
    <dt>PhD</dt><dd><i>Essays on Monetary Policy</i> (working title)<br>Vrije Universiteit Amsterdam and Tinbergen Institute, 2025–2029</dd><dt>Promotor</dt><dd><a href="https://vu.nl/en/research/scientists/remco-zwinkels">Prof. dr. Remco Zwinkels</a></dd><dt>Co-promotors</dt><dd><a href="https://vu.nl/en/research/scientists/saskia-ter-ellen">Dr. Saskia ter Ellen</a><br><a href="https://vu.nl/en/research/scientists/jan-willem-van-den-end">Dr. Jan Willem van den End</a></dd>
    <dt>Fields</dt><dd>Macro-finance · Monetary economics · Banking · Financial inclusion · Climate economics · Political economy</dd>
    <dt>Education</dt><dd>MRes in Economic Analysis, UAB and Barcelona School of Economics<br>MA Economics (Gold Medal), University of Jammu<br>BSc Mathematics and Physics, IGNOU</dd>
    <dt>Contact</dt><dd><a href="mailto:{EMAILS[0]}">{EMAILS[0]}</a><br><a href="mailto:{EMAILS[1]}">{EMAILS[1]}</a><br><a href="mailto:{EMAILS[2]}">{EMAILS[2]}</a></dd>
  </dl>
</div></section>

<section><div class="wrap">
  <div class="sec-title"><div><p class="kicker">Research</p><h2>Research areas</h2></div><a class="btn ghost" href="research.html">All {N_PAPERS} papers →</a></div>
  <div class="areas">{area_cards}</div>
</div></section>

<section><div class="wrap">
  <div class="sec-title"><div><p class="kicker">Selected work in progress</p><h2>Recent papers</h2></div></div>
  <ul class="recent">{recent}</ul>
</div></section>

<section><div class="wrap"><div class="contact">
  <div><p class="kicker">Get in touch</p><h2>Contact</h2><p class="muted" style="margin:0">I welcome questions about my research, collaboration and the DSGE Daily course.</p></div>
  <ul><li>✉ <a href="mailto:{EMAILS[0]}">{EMAILS[0]}</a></li><li>✉ <a href="mailto:{EMAILS[1]}">{EMAILS[1]}</a></li><li>✉ <a href="mailto:{EMAILS[2]}">{EMAILS[2]}</a></li><li>Department of Finance, School of Business and Economics, Vrije Universiteit Amsterdam</li></ul>
</div></div></section>'''

# ---------------------------------------------------------------- research
def paper_html(p):
    lab = 'Proposal' if p['kind'] == 'Proposal' else 'Abstract'
    tag = f'<span class="tag{" conf" if p["kind"] == "Conference paper" else ""}">{p["kind"]}</span>'
    extra = ' · '.join(x for x in [p.get('co', ''), p.get('note', '')] if x)
    ab = f'<details><summary>{lab}</summary><p>{p["ab"]}</p></details>' if p['ab'] else ''
    return f'<article class="paper" id="{slug(p["t"])}" data-area="{AREA_NAME[p["area"]]}"><h3>{p["t"]}</h3><p class="meta">{tag}{extra}</p>{ab}</article>'
side = ''.join(f'<a href="#{k}">{name}<span>{len(BY[k])}</span></a>' for k, name, *_ in AREAS)
blocks = ''.join(f'<section class="rarea" style="padding:0;border:0"><div class="areahead" id="{k}"><span class="ic">{icon(ic)}</span><h2>{name}</h2><span>{len(BY[k])}</span></div>' + ''.join(paper_html(p) for p in BY[k]) + '</section>' for k, name, ic, *_ in AREAS)
RESEARCH = f'''<div class="pagehead"><div class="wrap"><p class="eyebrow">Research</p><h1>Research</h1></div></div>
<section style="padding-top:44px"><div class="wrap rlayout">
  <aside class="side noprint"><p>Research areas</p>{side}<p style="margin-top:22px">Textbooks and lecture notes</p><a href="books.html">All titles<span>{N_BOOKS}</span></a></aside>
  <div>
    <div class="tools noprint"><input class="search" id="q" type="search" placeholder="Search titles and abstracts" aria-label="Search papers"><button class="tbtn" id="tog" type="button">Expand all abstracts</button></div>
    <p class="found noprint" id="found">{N_PAPERS} papers</p>
    {blocks}
    <p class="empty" id="empty">No papers match your search.</p>
  </div>
</div></section>'''
RSCRIPT = '''<script>
(function(){
  var q=document.getElementById('q'),tog=document.getElementById('tog'),found=document.getElementById('found'),empty=document.getElementById('empty');
  var papers=[].slice.call(document.querySelectorAll('.paper')),areas=[].slice.call(document.querySelectorAll('.rarea')),open=false;
  function run(){var s=q.value.trim().toLowerCase(),n=0;
    papers.forEach(function(p){var hit=!s||(p.getAttribute('data-area')+' '+p.textContent).toLowerCase().indexOf(s)>-1;p.hidden=!hit;if(hit)n++;var d=p.querySelector('details');if(d&&s&&hit)d.open=true;});
    areas.forEach(function(a){a.hidden=!a.querySelector('.paper:not([hidden])');});
    found.textContent=n+(n===1?' paper':' papers')+(s?' match':'');empty.style.display=n?'none':'block';}
  q.addEventListener('input',run);
  tog.addEventListener('click',function(){open=!open;document.querySelectorAll('.paper details').forEach(function(d){d.open=open;});tog.textContent=open?'Collapse all abstracts':'Expand all abstracts';});
  function hash(){var t=location.hash&&document.getElementById(location.hash.slice(1));if(t&&t.classList.contains('paper')){var d=t.querySelector('details');if(d)d.open=true;}}
  window.addEventListener('hashchange',hash);hash();
})();
</script>'''

# ---------------------------------------------------------------- teaching
WEEKS = ['The toolkit: difference equations, saddle paths, log-linearisation', 'Households and firms', 'Growth and the Ramsey model', 'Dynamic programming', 'Uncertainty and asset pricing', 'The RBC model and calibration', 'Solution methods: Blanchard–Kahn, QZ, perturbation', 'Global methods and the zero lower bound', 'The New Keynesian model', 'Optimal monetary policy and medium-scale models', 'Open economy, financial frictions and fiscal policy', 'Kalman filter and Bayesian estimation', 'GMM, SMM and particle filters', 'Heterogeneous agents', 'HANK and the frontier']
weeks = ''.join(f'<li><span class="ar">Week {i+1}</span><a href="{COURSE}#week-{i+1}">{w}</a></li>' for i, w in enumerate(WEEKS))
TEACHING = f'''<div class="pagehead"><div class="wrap"><p class="eyebrow">Teaching</p><h1>Teaching and resources</h1><p>Learning materials for advanced undergraduate and graduate students in macroeconomics and finance.</p></div></div>
<section><div class="wrap">
  <div class="cards">
    <div class="card feature" style="grid-column:1/-1"><p class="kicker">Weeks 1–2 free · full course ₹499 · works on any device</p><h3 style="font-size:30px">DSGE Daily: an interactive course in DSGE modelling</h3>
      <p>The companion course to <i>DSGE Modelling: A Primer</i>. Each of its fifteen weeks has its own page with the theory, worked examples, solved problems at three levels (Basic, Advanced and Tricky) with complete solutions, and applications to macroeconomics, macro-finance, climate economics and finance. Students can practise with adaptive daily review, timed tests and a progress dashboard; progress is saved in each student’s own browser.</p>
      <div><span class="pill">90 lessons</span><span class="pill">525 solved problems</span><span class="pill">1,033 questions</span><span class="pill">15 weeks</span></div>
      <div class="btns"><a class="btn gold" href="{COURSE}">Open DSGE Daily</a></div></div>
  </div>
</div></section>
<section><div class="wrap">
  <div class="sec-title"><div><p class="kicker">Syllabus</p><h2>Fifteen weeks, from the toolkit to HANK</h2></div></div>
  <ul class="recent">{weeks}</ul>
</div></section>
<section><div class="wrap">
  <div class="sec-title"><div><p class="kicker">Textbooks and lecture notes</p><h2>Textbooks and lecture notes</h2></div><a class="btn ghost" href="books.html">See all {N_BOOKS} →</a></div>
  {shelf()}
</div></section>
<section><div class="wrap">
  <div class="sec-title"><div><p class="kicker">Teaching experience</p><h2>Teaching assistant, MA Economics</h2></div></div>
  <p class="lede" style="margin-bottom:26px">Department of Economics, University of Jammu, 2010–2013. Teaching assistant to Prof. Dipankar Sengupta for three courses of the MA Economics programme, with responsibility for tutorials, setting and conducting examinations, and evaluating answer scripts.</p>
  <div class="courses">
    <article class="course"><span class="ic">{icon('chart')}</span><p class="kicker">MA Economics · 2010–2013</p><h3>Theory of Economic Growth</h3><p>Teaching assistant · University of Jammu</p></article>
    <article class="course"><span class="ic">{icon('market')}</span><p class="kicker">MA Economics · 2010–2013</p><h3>Statistical Analysis</h3><p>Teaching assistant · University of Jammu</p></article>
    <article class="course"><span class="ic">{icon('globe')}</span><p class="kicker">MA Economics · 2010–2013</p><h3>Mathematical Methods</h3><p>Teaching assistant · University of Jammu</p></article>
  </div>
</div></section>
<section><div class="wrap">
  <div class="sec-title"><div><p class="kicker">Fellowship and honours</p><h2>Fellowship and gold medals</h2></div></div>
  <div class="courses">
    <article class="course"><p class="kicker">Awarded 2010</p><h3>Junior Research Fellowship</h3><p>University Grants Commission, India · held at the Department of Economics, University of Jammu</p></article>
    <article class="course"><p class="kicker">2008</p><h3>University Gold Medal</h3><p>First rank, MA Economics · University of Jammu</p></article>
    <article class="course"><p class="kicker">2008</p><h3>Principal Panna Lal Memorial Gold Medal</h3><p>MA Economics · University of Jammu</p></article>
  </div>
</div></section>'''

# ---------------------------------------------------------------- CV
def row(when, title, *lines, bullets=()):
    ul = ('<ul>' + ''.join(f'<li>{b}</li>' for b in bullets) + '</ul>') if bullets else ''
    return f'<div class="when">{when}</div><div class="what"><b>{title}</b>' + ''.join(f'<span>{l}</span>' for l in lines) + ul + '</div>'
cv_research = ''.join(f'<p class="cvsub">{name}</p>' + ''.join(row(p['kind'], p['t'], *[x for x in [p.get('co', ''), p.get('note', '')] if x]) for p in BY[k]) for k, name, *_ in AREAS)
CV = f'''<div class="pagehead"><div class="wrap"><p class="eyebrow">Curriculum vitae</p><h1>Kapil Dev Manhas</h1><p><a style="color:#e2c48c" href="mailto:{EMAILS[0]}">{EMAILS[0]}</a> · <a style="color:#e2c48c" href="mailto:{EMAILS[1]}">{EMAILS[1]}</a> · <a style="color:#e2c48c" href="mailto:{EMAILS[2]}">{EMAILS[2]}</a></p>
<div class="btns" style="margin-top:20px"><button class="btn gold" type="button" onclick="window.print()">Print or save as PDF</button></div></div></div>
<section><div class="wrap"><div class="cvgrid">
<h2>Current positions</h2>
{row('May 2025 – present', 'External PhD candidate in Finance', 'Department of Finance, School of Business and Economics, Vrije Universiteit Amsterdam; Tinbergen Institute', 'Thesis (working title): <i>Essays on Monetary Policy</i>')}
{row('May 2021 – present', 'Assistant Adviser (Research), Reserve Bank of India', 'Department of Economic and Policy Research, Jammu and Kashmir', bullets=['State finances report: contributions on the economies of Jammu and Kashmir and Mizoram', 'Municipal finances: contribution on the Jammu and Kashmir economy', 'Assisted in the publication of the history of the Reserve Bank of India, Volume 5 (Cambridge University Press)', 'Monetary policy expectations survey', 'Handbook of Statistics on Indian States'])}
<h2>PhD supervision</h2>
{row('Promotor', '<a href="https://vu.nl/en/research/scientists/remco-zwinkels">Prof. dr. Remco Zwinkels</a>', 'Professor of International Finance and Head of the Department of Finance, School of Business and Economics, Vrije Universiteit Amsterdam; Tinbergen Institute')}
{row('Co-promotor', '<a href="https://vu.nl/en/research/scientists/saskia-ter-ellen">Dr. Saskia ter Ellen</a>', 'Associate Professor of Finance, School of Business and Economics, Vrije Universiteit Amsterdam; Tinbergen Institute; Netspar')}
{row('Co-promotor', '<a href="https://vu.nl/en/research/scientists/jan-willem-van-den-end">Dr. Jan Willem van den End</a>', 'Associate Professor of Finance, School of Business and Economics, Vrije Universiteit Amsterdam; Principal Economist, Economics and Research Division, De Nederlandsche Bank')}
<h2>Previous experience</h2>
{row('Apr 2014 – Apr 2021', 'Research Officer (Research Economist), Reserve Bank of India', 'Department of Economic and Policy Research, Mumbai and Jammu and Kashmir', bullets=['Estimation of financial savings of the Indian economy', 'Estimation of the flow of funds of the Indian economy', 'GDP forecasting', 'Research on topical issues'])}
{row('Aug 2010 – Jul 2013', 'Junior Research Fellow and Teaching Assistant', 'with Prof. Dipankar Sengupta, Department of Economics, University of Jammu', bullets=['Data analysis and literature reviews', 'Teaching assistant for MA Economics: Theory of Economic Growth, Statistical Analysis and Mathematical Methods', 'Conducting examinations and evaluating answer scripts'])}
<h2>Education</h2>
{row('2025 – 2029 (planned)', 'PhD in Finance', 'Department of Finance, School of Business and Economics, Vrije Universiteit Amsterdam · Tinbergen Institute PhD Programme', 'Thesis (working title): <i>Essays on Monetary Policy</i>', 'Promotor: Prof. dr. Remco Zwinkels · Co-promotors: Dr. Saskia ter Ellen and Dr. Jan Willem van den End')}
{row('2022 – 2024', 'MRes in Economic Analysis', 'Universitat Autònoma de Barcelona and Barcelona School of Economics', 'Dissertation: Asymmetric Transmission of Oil Supply News Shocks in Emerging Economies: Evidence from India')}
{row('2016 – 2021', 'BSc in Mathematics and Physics', 'Indira Gandhi National Open University, India · First Division')}
{row('2006 – 2008', 'MA in Economics', 'University of Jammu, India · First Division with Merit · Gold Medal (first position)', 'Dissertation: Household Energy Consumption in India: A Rural–Urban Comparison')}
{row('2003 – 2006', 'BA in Economics, Political Science and History', 'University of Jammu, India · First Division')}
<h2>Research areas</h2>
<div></div><div class="what" style="border:0"><span style="color:var(--ink)">{" · ".join(a[1] for a in AREAS)}</span></div>
<h2>Research</h2>
{cv_research}
{row('Work in progress', 'District-level Financial Inclusion Index for Jammu and Kashmir: A Revisit')}
<h2>Textbooks and lecture notes</h2>
{''.join(f'<p class="cvsub">{g}</p>' + ''.join(row('Book / Lecture notes', bk['t'], bk['sub'] + ' · ' + bk['pages']) for bk in bs) for g,bs in BOOKS)}
{row('Online course', f'<a href="{COURSE}">DSGE Daily</a>', 'Interactive 15-week course in DSGE modelling')}
<h2>Training and professional development</h2>
{row('Jun 2026', 'DSGE modelling course', 'IMF–Singapore Regional Training Institute (STI), Singapore')}
{row('Jun 2025', 'Programme on Applied Time Series Econometrics for Macroeconomics and Finance', 'Reserve Bank Staff College (RBSC), Chennai')}
{row('Apr 2019', 'Indian Financial System: Stability vs Efficiency', 'Reserve Bank Staff College (RBSC), Chennai, 11–12 April 2019')}
{row('Nov 2018', 'Central Banking Policy Seminar', 'Reserve Bank Staff College (RBSC), Chennai, 26–30 November 2018')}
{row('2018', 'Programme on Bayesian Econometrics')}
{row('Jul 2017', 'Financial Market Analytics', 'Reserve Bank Staff College (RBSC), Chennai, 24–26 July 2017')}
{row('2015', '4th Programme on Advanced Econometrics, with a focus on time series')}
{row('2014', 'Training in Economics, Econometrics and Time Series Analysis (two months)', 'Indira Gandhi Institute of Development Research (IGIDR), Mumbai')}
<h2>Conferences</h2>
{row('2021', '2nd SEBI–NISM International Conference', 'Paper presented: A Google Trends Data Analysis of the Indian Economy (with Manoj Bhatt); revised as “When Google Changes the Measure” (2026)')}
{row('2014 – 2022', 'RBI Annual Research Conferences')}
<h2>Awards</h2>
{row('2008', 'University Gold Medal, MA Economics (first rank)', 'University of Jammu')}
{row('2008', 'Principal Panna Lal Memorial Gold Medal, MA Economics', 'University of Jammu')}
{row('2010', 'Junior Research Fellowship', 'University Grants Commission, India')}
{row('2013', 'Qualified the Reserve Bank of India recruitment examination', 'Joined the Department of Economic and Policy Research in April 2014')}
<h2>Certifications</h2>
{row('Professional', 'CAIIB', 'Certified Associate of the Indian Institute of Banking and Finance')}
{row('Oct 2026', 'The Finance of Climate Change', 'EDHEC Business School, online course offered through Coursera (Prof. Gianfranco Gianfrate)', '<a href="https://coursera.org/verify/YM5SLW91REU9">Verify certificate</a>')}
{row('Oct 2026', 'Principles of Sustainable Finance', 'Erasmus University Rotterdam, online course offered through Coursera (Dirk Schoenmaker, Eva Rood, Rob van Tulder, Steve Kennedy)', '<a href="https://coursera.org/verify/UKZPWMO85AHI">Verify certificate</a>')}
<h2>Skills and languages</h2>
{row('Software', 'MATLAB · Dynare · EViews · Stata · R · LaTeX')}
{row('Languages', 'Kashmiri, Bhalessi and Hindi (native) · English and Urdu (fluent) · Spanish (basic)')}
<h2>References</h2>
{row('', 'Available on request')}
</div></div></section>'''

D = 'Kapil D. Manhas: PhD candidate in Finance at Vrije Universiteit Amsterdam and Research Economist at the Reserve Bank of India. Research on banking, monetary policy, inflation expectations, climate and the Indian economy.'
for f, t, b, sc in [('index.html', 'Kapil D. Manhas · Economist', HOME, ''), ('research.html', 'Research · Kapil D. Manhas', RESEARCH, RSCRIPT), ('courses.html', 'Courses · Kapil D. Manhas', COURSES_PAGE, ''), ('books.html', 'Textbooks and Lecture Notes · Kapil D. Manhas', BOOKS_PAGE, ''), ('teaching.html', 'Teaching · Kapil D. Manhas', TEACHING, ''), ('cv.html', 'CV · Kapil D. Manhas', CV, '')]:
    open(f, 'w').write(page(f, t, b, D, sc))
print('built', N_PAPERS, 'papers;', {a[1]: len(BY[a[0]]) for a in AREAS})
