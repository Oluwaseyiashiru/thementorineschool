"""python3 backend/build_course.py [folder ...]     Builds a whole course from backend/courses/<folder>.py:
the twelve lessons and their index in training/<folder>/, the page syllabus/<slug>/, and its entries in assets/app.js, sitemap.xml
and mentorine-backend-Code.gs. Safe to run again. The look comes from the Copywriter course. Run build_buildfirst.py after it.
Not done here: the preview picture assets/og/syllabus/<slug>.jpg, and pasting the new Code.gs into Google Apps Script."""
import glob, html, importlib, json, os, re, sys
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); HERE = f'{R}/backend'
from build_buildfirst import block, KIT_CSS, KIT_JS

# What a course file may use. Text is HTML.
p = lambda v: {'p': v}
ul = lambda *v: {'ul': list(v)}
ol = lambda *v: {'ol': list(v)}
T = lambda *v: {'table': [list(x) for x in v]}
W = lambda v: {'why': v}
X = lambda v: {'code': v}
chat = lambda *v: {'chat': [list(x) for x in v]}
def Q(q, options, best, say):  # the right answer must not always sit in the same place
    k = len(q) % len(options); return {'try': [q, options[k:] + options[:k], (best - k) % len(options), say]}
R_ = R
def R(title, *v): return {'run': [title, [list(x) for x in v]]}
def P(title, when, blurb, milestone, sections, checkpoint): return dict(title=title, when=when, blurb=blurb, mile=milestone, sections=sections, check=checkpoint)

read = lambda f: open(f'{R_}/{f}').read()
def write(f, s):
    os.makedirs(os.path.dirname(f'{R_}/{f}'), exist_ok=True); open(f'{R_}/{f}', 'w').write(s)
esc = html.escape
def swap(s, old, new):  # change something that must be there exactly once
    assert s.count(old) == 1, (s.count(old), old[:80]); return s.replace(old, new)
def between(s, a, b, new):
    i = s.index(a) + len(a); return s[:i] + new + s[s.index(b, i):]

def build(c, parts):
    assert len(parts) == 12; folder, slug, name = c['folder'], c['slug'], c['name']
    css = KIT_CSS.replace('<style>', '<style>\n:root{--bf-link:#0A6F3F;--bf-green-wash:color-mix(in srgb,#0D8C4F 8%,var(--card))}html[data-theme="night"]{--bf-link:#4CC684;--bf-green-wash:color-mix(in srgb,#2FB36B 12%,var(--card))}\narticle table.k-t{min-width:0;display:table}@media(max-width:640px){article table.k-t,article .k-t tbody{display:block}}article .k-t,article .k-try,article .k-run,article .k-chat,article details{margin:0 0 1.3rem}article details summary{cursor:pointer;min-height:44px;display:flex;align-items:center;color:var(--bf-link);font-weight:500}.k-try .bf-step-label{font-size:.8rem;font-weight:500;color:var(--bf-link)}.k-try h4,.k-run h4{font:500 1.05rem/1.4 var(--sans);margin:.3rem 0 0;color:var(--ink)}article .k-try p{margin:0}article .k-code{margin:0 0 1.3rem}article .k-run .k-code{margin:0}')
    foot = f'<div>{esc(name)} · zero to professional in a recommended {c["weeks"]} weeks</div>'
    label = lambda i: f'Part {i}' if i < 10 else f'Appendix {"AB"[i-10]}'
    num = lambda i, j: f'{i if i < 10 else "AB"[i-10]}.{j}'
    base = read('training/copywriter/part3.html'); used = 0
    for i, x in enumerate(parts):
        s = base; heads = [(f's{j}', f'{num(i, j)} {h}') for j, (h, _) in enumerate(x['sections'], 1)]
        body = ''.join(f'<h2 id="{a}">{h}</h2>\n' + '\n'.join(map(block, b)) + '\n' for (a, h), (_, b) in zip(heads, x['sections']))
        if x['check']: body += f'<div class="callout"><div class="co-label">CHECKPOINT</div><p>{x["check"]}</p></div>\n'
        live = 'k-try' in body or 'k-run' in body; used += live
        s = re.sub(r'<title>.*?</title>', lambda m: f'<title>{esc(x["title"])} — {esc(name)} · The Mentorine School</title>', s, count=1)
        s = swap(s, '</head>', css + '\n</head>')
        s = between(s, '<div class="part-hero">', '  <article>', f'\n    <div class="kicker">{label(i)} · {x["when"]}</div>\n    <h1>{x["title"]}</h1>\n    <div class="anchor-row" data-live="stagger">' + ''.join(f'<a href="#{a}">{h}</a>' for a, h in heads) + '</div>\n  </div>\n')
        s = between(s, '<article>', '</article>', '\n' + body + '  ')
        prev = f'<a href="part{i-1}.html"><span class="dir">← PREVIOUS</span><span class="pt">{label(i-1)} · {parts[i-1]["title"]}</span></a>' if i else '<a href="index.html"><span class="dir">← BACK</span><span class="pt">Curriculum</span></a>'
        nxt = f'<a class="next" href="part{i+1}.html"><span class="dir">NEXT →</span><span class="pt">{label(i+1)} · {parts[i+1]["title"]}</span></a>' if i < 11 else '<a class="next" href="index.html"><span class="dir">DONE →</span><span class="pt">Curriculum</span></a>'
        s = between(s, '<nav class="pager" data-live="off">', '</nav>', f'\n  {prev}\n  {nxt}\n')
        s = re.sub(r'<div>Copywriter · zero.*?</div>', foot, s); s = swap(s, 'course:"copywriter"', f'course:"{slug}"')
        if live: s = swap(s, '<script>window.LIVELINESS', KIT_JS + '\n<script>window.LIVELINESS')
        assert 'opywrit' not in s, (i, 'template words left'); write(f'training/{folder}/part{i}.html', s)

    # The curriculum page
    s = re.sub(r'<!--BF-->.*?<!--/BF-->\n', '', read('training/copywriter/index.html'), flags=re.S)
    s = re.sub(r'<title>.*?</title>', lambda m: f'<title>{esc(name)} — Training Portal · The Mentorine School</title>', s, count=1)
    s = re.sub(r'<meta name="description"[^>]*>\n?', '', s)
    s = between(s, '<section class="hero">', '</section>', f'\n      <div class="kicker">Mentorine School · {esc(name)}</div>\n      <h1>Become {c["a"]} <span class="em">{c["role"]}</span> in {c["weeks"]} weeks.</h1>\n      <p class="sub">{c["sub"]}</p>\n      <div class="cta-row"><a class="link-quiet" href="#curriculum">See the curriculum</a></div>\n    ')
    n = sum(len(x['sections']) for x in parts); stat = lambda a, b: f'<div class="stat"><div class="n">{a}</div><div class="l">{b}</div></div>'
    s = between(s, '<div class="stat-strip" data-live="stagger">', '    </div>\n  </div>\n\n  <div class="wide">', '\n      ' + stat(c['weeks'], 'Weeks') + stat(12, 'Parts') + stat(n, 'Short lessons') + stat(1, 'Finished project') + '\n')
    s = between(s, 'One transformation.</h2>', '</section>', f'\n      <p class="section-sub">Short lessons, things to tap and try, and something to make in every part. By Part 9 you finish {c["project"]}.</p>\n      <div class="parts-grid" data-live="stagger">\n' + ''.join(f'<a class="part-card" href="part{i}.html"><div class="pc-kicker">{label(i).upper()} · {x["when"]}</div><h3>{x["title"]}</h3><p>{x["blurb"]}</p><div class="pc-mile"><strong>Milestone</strong> — {x["mile"]}</div></a>\n' for i, x in enumerate(parts)) + '      </div>\n    ')
    s = between(s, '<div class="kicker">The toolbox</div>', '</section>', '\n      <h2 class="section-head">What you will use.</h2>\n      <p class="section-sub">You can begin with free tools. You set each one up when you need it.</p>\n      <div class="proj-strip" data-live="stagger">' + ''.join(f'<div class="proj"><span class="dot">•</span>{t}</div>' for t in c['tools']) + '</div>\n    ')
    s = between(s, '<section class="cta-band">', '</section>', '\n      <div class="kicker">Day one starts now</div>\n      <h2>Begin with Part 0.</h2>\n      <p>It takes less than an hour, and you will have your tools ready.</p>\n      <a class="link-quiet" href="./part0.html">Open Part 0 →</a>\n    ')
    s = re.sub(r'<div>Copywriter · zero.*?</div>', foot, s); s = swap(s, 'course:"copywriter"', f'course:"{slug}"')
    assert 'opywrit' not in s, re.findall('.{40}opywrit.{40}', s); write(f'training/{folder}/index.html', s)

    # The syllabus page and its data
    mods = [dict(title=f'{label(i)} — {x["title"]}', items=[f'{num(i, j)} {h}' for j, (h, _) in enumerate(x['sections'], 1)]) for i, x in enumerate(parts)]
    road = [[x['when'].capitalize(), f'Part {i} · {x["title"]}', x['blurb'], x['mile']] for i, x in enumerate(parts) if 0 < i < 10]
    s = read('syllabus/copywriter/index.html'); old = 'Write headlines, sales pages and copy that moves readers to act. Free 12-part syllabus, 6–9 weeks, capstone and certificate. Start free for 7 days.'
    a, b = '<script type="application/ld+json">', '</script>'; i = s.index(a) + len(a); ld = json.loads(s[i:s.index(b, i)]); g = ld['@graph']; g[0].update(name=name, keywords=f'{name} course, ' + ', '.join(x['title'] for x in parts[2:5]), syllabusSections=[{'@type': 'Syllabus', 'name': m['title']} for m in mods]); g[0]['hasCourseInstance']['courseWorkload'] = f'{c["weeks"]} weeks'
    app = read('assets/app.js'); fid, flabel = re.findall(r'id: "(\w+)", label: "([^"]+)"', app[:app.index(f'{{ slug: "{c["after"]}"')])[-1]
    g[1]['itemListElement'][1].update(name=flabel, item=f'https://thementorineschool.com/field.html?cat={fid}')
    g[1]['itemListElement'][2]['name'] = f'{name} Syllabus'
    s = between(s, a, b, json.dumps(ld, ensure_ascii=False)); s = s.replace(old, c['desc']).replace('Write words that sell', c['tag'])
    s = re.sub(r'(<p id="sylSub">).*?</p>', lambda m: m[1] + c['subtitle'] + '</p>', s); s = s.replace('The 16-Week Fast-Track Roadmap', 'The roadmap, week by week')
    s = between(s, '<div id="modules">', '</div>\n', ''.join(f'<details class="module"{"" if k else " open"}><summary><h3>{m["title"]}</h3></summary><ul>' + ''.join(f'<li>{t}</li>' for t in m['items']) + '</ul></details>' for k, m in enumerate(mods)))
    s = s.replace('syllabus/copywriter', f'syllabus/{slug}').replace("var slug = 'copywriter'", f"var slug = '{slug}'").replace('Copywriter', esc(name))
    assert 'opywrit' not in s, re.findall('.{40}opywrit.{40}', s); write(f'syllabus/{slug}/index.html', s)

    # Lists: the course menu, its syllabus, the sitemap and the backend's names
    j = lambda v: json.dumps(v, ensure_ascii=False); s = read('assets/app.js'); m1, m2 = f'/*{slug}*/', f'/*end {slug}*/'
    s = re.sub(re.escape(m1) + '.*?' + re.escape(m2) + r'\n[ ]*', '', s, flags=re.S)
    k = s.index(f'{{ slug: "{c["after"]}"'); entry = f'{m1}{{ slug: {j(slug)}, name: {j(name)}, courses: "12 guided parts", duration: {j(c["weeks"] + " weeks")}, featured: true, training: {j(f"training/{folder}/index.html")},\n          blurb: {j(c["blurb"])} }},{m2}\n        '
    s = s[:k] + entry + s[k:]; k = s.index(f'\n    "{c["after"]}": {{') + 5
    s = s[:k] + f'{m1}{j(slug)}: {j(dict(title=name, subtitle=c["subtitle"], training=f"training/{folder}/index.html", roadmap=road, modules=mods))},{m2}\n    ' + s[k:]; write('assets/app.js', s)
    s = read('sitemap.xml'); u = f'syllabus/{slug}/'
    if u not in s: s = re.sub(rf'(  <url><loc>[^<]*syllabus/{c["after"]}/.*?</url>\n)', lambda m: m[1] + m[1].replace(f'syllabus/{c["after"]}/', u), s, count=1); assert u in s; write('sitemap.xml', s)
    s = read('backend/mentorine-backend-Code.gs')
    if f'"{slug}"' not in s: s = re.sub(rf'(  "{c["after"]}": .*\n)', lambda m: f'  "{slug}": {j(name)},\n' + m[1], s, count=1); assert f'"{slug}"' in s; write('backend/mentorine-backend-Code.gs', s)
    print(folder, n, 'lessons,', used, 'parts with something to tap')

if __name__ == '__main__':
    sys.path.insert(0, f'{HERE}/courses')
    for f in sys.argv[1:] or [os.path.basename(x)[:-3] for x in sorted(glob.glob(f'{HERE}/courses/*.py'))]:
        m = importlib.import_module(f); build(m.COURSE, m.PARTS)
