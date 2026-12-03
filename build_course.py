# Build one course page:  python3 build_course.py SLUG
# Reads courses/SLUG/course.json and courses/SLUG/content/wNN.js; writes site/courses/SLUG/index.html
import json, glob, re, sys, base64, os
SLUG = sys.argv[1]
ROOT = '/home/claude/courses'; K = '/home/claude/web/node_modules/katex/dist/'
cfg = json.load(open(f'{ROOT}/{SLUG}/course.json'))
css = open(K + 'katex.min.css').read()
def repl(m):
    w = re.search(r'url\(fonts/([^)]+\.woff2)\)', m.group(0))
    data = base64.b64encode(open(K + 'fonts/' + w.group(1), 'rb').read()).decode()
    return re.sub(r'src:[^;}]+', f'src:url(data:font/woff2;base64,{data}) format("woff2")', m.group(0))
css = re.sub(r'@font-face\{[^}]+\}', repl, css)
head = open(f'{ROOT}/engine/head.html').read().replace('/*KATEX_CSS*/', css).replace('<title>DSGE Daily</title>', f'<title>{cfg["title"]} · Kapil D. Manhas</title>')
body = open(f'{ROOT}/engine/body.html').read()
for k, v in {'__BRAND__': cfg['brand'], '__TITLE__': cfg['title'], '__BOOK__': cfg['book'], '__NW__': str(len(cfg['weeks']))}.items():
    body = body.replace(k, v)
files = sorted(glob.glob(f'{cfg.get("content", ROOT + "/" + SLUG + "/content")}/w[0-9][0-9].js'))
groups = cfg.get('merge') or [[i + 1] for i in range(len(files))]
assert sum(len(g) for g in groups) == len(files) and len(groups) == len(cfg['weeks']), f'{len(files)} week files, {len(groups)} groups, {len(cfg["weeks"])} titles'
import subprocess, secrets as _sec, string, tempfile
FREE = cfg.get('free', 2); PRICE = cfg.get('price') or json.load(open(f'{ROOT}/prices.json')).get(SLUG, 299)
PAY = json.load(open(f'{ROOT}/pay.json')).get(SLUG, '') if os.path.exists(f'{ROOT}/pay.json') else ''
SECRETS = f'{ROOT}/secrets.json'; sec = json.load(open(SECRETS)) if os.path.exists(SECRETS) else {}
if SLUG not in sec:
    A = 'ABCDEFGHJKLMNPQRSTUVWXYZ23456789'
    sec[SLUG] = 'KDM-' + ''.join(_sec.choice(A) for _ in range(4)) + '-' + ''.join(_sec.choice(A) for _ in range(4))
    json.dump(sec, open(SECRETS, 'w'), indent=1)
LOCK = cfg.get('locked', True) and len(groups) > FREE
freefiles = {n for g in groups[:FREE] for n in g} if LOCK else set(range(1, len(files) + 1))
tag = lambda f: '<script>\n' + open(f).read().replace('</script', '<\\/script') + '\n</script>'
inline = '\n'.join(tag(f) for i, f in enumerate(files) if i + 1 in freefiles)
conf_d = {k: cfg[k] for k in ['title', 'book', 'weeks', 'key']}
boot = ''
if LOCK:
    titles = json.loads(subprocess.run(['node', f'{ROOT}/tools/titles.js', *files], capture_output=True, text=True, check=True).stdout)
    lt = {}
    for i, g in enumerate(groups):
        if i >= FREE: lt[i + 1] = [t for n in g for t in titles.get(str(n), [])]
    plain = '\n;\n'.join(open(f).read() for i, f in enumerate(files) if i + 1 not in freefiles)
    with tempfile.NamedTemporaryFile('w', suffix='.js', delete=False) as tf: tf.write(plain); tmp = tf.name
    enc = json.loads(subprocess.run(['node', f'{ROOT}/tools/enc.js', tmp, sec[SLUG]], capture_output=True, text=True, check=True).stdout)
    os.unlink(tmp)
    conf_d.update(locked=enc, free=FREE, price=PRICE, pay=PAY, lessonTitles=lt)
    boot = """<script>
DSGE.decrypt = async code => { const L = DSGE.course.locked, b = s => Uint8Array.from(atob(s), c => c.charCodeAt(0));
  const km = await crypto.subtle.importKey('raw', new TextEncoder().encode(code.trim().toUpperCase()), 'PBKDF2', false, ['deriveKey']);
  const key = await crypto.subtle.deriveKey({ name: 'PBKDF2', salt: b(L.salt), iterations: L.it, hash: 'SHA-256' }, km, { name: 'AES-GCM', length: 256 }, false, ['decrypt']);
  return new TextDecoder().decode(await crypto.subtle.decrypt({ name: 'AES-GCM', iv: b(L.iv) }, key, b(L.data))); };
DSGE.unlock = async code => { try { await DSGE.decrypt(code); try { localStorage.setItem(DSGE.course.key + '-code', code.trim().toUpperCase()); } catch (e) {} return true; } catch (e) { return false; } };
DSGE.ready = (async () => { let c = null; try { c = localStorage.getItem(DSGE.course.key + '-code'); } catch (e) {}
  if (c) { try { (0, eval)(await DSGE.decrypt(c)); DSGE.unlocked = true; } catch (e) {} }
  if (DSGE.merge) DSGE.merge(); })();
</script>"""
else:
    boot = '<script>DSGE.ready = Promise.resolve().then(() => { if (DSGE.merge) DSGE.merge(); });</script>'
if cfg.get('merge'):
    inline += '''\n<script>DSGE.merge=function(){const G=%s,T=%s,by={};DSGE.weeks.forEach(w=>by[w.week]=w);
DSGE.weeks=G.map((g,i)=>{if(!g.every(n=>by[n]))return null;const ws=g.map(n=>by[n]);const w=Object.assign({},ws[0]);w.week=i+1;w.title=T[i];
if(ws.length>1){w.chapters=ws.map(x=>x.chapters).filter(Boolean).join('; ');w.intro=ws.map(x=>x.intro).join(' ');
['skills','lessons','extra'].forEach(k=>w[k]=ws.flatMap(x=>x[k]||[]));}return w;}).filter(Boolean);};</script>''' % (json.dumps(groups), json.dumps(cfg['weeks'], ensure_ascii=False))
inline += '\n' + boot
conf = '<script>DSGE.course = ' + json.dumps(conf_d, ensure_ascii=False).replace('</', '<\\/') + ';</script>'
body = body.replace('/*CONTENT_SCRIPTS*/', conf + '\n' + inline)
body = body.replace('/*KATEX_JS*/', open(K + 'katex.min.js').read()).replace('/*AUTORENDER_JS*/', open(K + 'contrib/auto-render.min.js').read())
out = f'/home/claude/site/course-{SLUG}.html'
open(out, 'w', encoding='utf-8').write('<!doctype html>\n<html lang="en">\n<head>\n<meta charset="utf-8">\n<meta name="viewport" content="width=device-width,initial-scale=1">\n</head>\n<body>\n' + head + body + '\n</body>\n</html>\n')
print(SLUG, len(groups), 'weeks from', len(files), 'files ->', out)
