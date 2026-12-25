"""python3 backend/build_buildfirst.py     Writes the Build First page of every course in backend/buildfirst/<folder>.json
to training/<folder>/buildfirst.html, puts a card linking to it on training/<folder>/index.html, and adds the Build First part to its page in syllabus/.
A course with a "kit" also gets its finished sample, training/<folder>/sample-kit.html, with backend/buildfirst/<folder>.demo.html
or the conversation in kit.talk (talk.template.html) at the top. The head, icons and menu come from the Full-Stack page (training/fullstack/buildfirst.html), which is written by hand."""
import glob, json, os, re, html
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); T = f'{R}/training'
base = open(f'{T}/fullstack/buildfirst.html').read(); head = base[:base.index('<main')]
ico = lambda n: f'<span class="bf-ico" aria-hidden="true"><svg><use href="#i-{n}"/></svg></span>'

def page(folder, c):
    M = c['modules']; n = sum('join' not in m for m in M); joins = len(M) - n; name = c['course']
    # Every module must be in the pace, in order (a long one may repeat in the next week), and every lesson link must open a real page.
    assert list(dict.fromkeys(i for w in c['pace'] for i in w)) == list(range(len(M))) and len(c['pace']) == c['weeks'], folder
    for p in [f'part{r}.html' for m in M for r in m['read']] + [c['sample']]: assert os.path.exists(f'{T}/{folder}/{p}'), (folder, p)
    num = 0; mods = []; label = []
    for i, m in enumerate(M):
        j = m.get('join'); k = f'Join<b>{j}</b>' if j else num; label.append(f'Join {j}: ' if j else f'Module {num}: '); num += not j
        read = ''.join(f'<a href="./part{r}.html">Part {r}</a>' for r in m['read'])
        idea = f'<p class="bf-try"><b>Ideas:</b> {m["ideas"]}</p>' if 'ideas' in m else ''
        mods.append(f'''        <li class="bf-mod{' join' if j else ''}"><span class="bf-num">{k}</span><div><h3>{m['t']}</h3><p class="done">{m['done']}</p>{idea}<p class="bf-try"><b>Change it:</b> {m['change']}</p><div class="bf-read">Read: {read}</div><label class="bf-tick"><input type="checkbox" data-m="{i}"> I can show, say and change it</label></div></li>''')
    weeks = ''.join(f'<div class="bf-card bf-week"><div class="wk"><span>Week</span><b>{w}</b></div><ul>' + ''.join(f'<li{" class=j" if "join" in M[i] else ""}>{label[i]}{M[i]["t"]}</li>' for i in ids) + '</ul></div>' for w, ids in enumerate(c['pace'], 1))
    h = re.sub(r'<title>.*?</title>', f'<title>Build First: {name} · The Mentorine School</title>', head)
    h = re.sub(r'(<meta name="description" content=")[^"]*', rf'\g<1>Build First, {name}: start from the {c["thing"]}, split it into parts, build each part and join them.', h)
    return h + f'''<main id="main">
  <section class="bf-hero"><div class="wrap">
    <div class="kicker">Build First · {name}</div>
    <h1>Start with the <em class="ac">{c['thing']}</em>. Then build it yourself.</h1>
    <p class="lead">{c['lead']}</p>
    <div class="bf-cta"><a class="btn" href="./{c['sample']}">{c['sampleCta']} <svg aria-hidden="true"><use href="#i-arrow"/></svg></a><a class="bf-link-arrow" href="#start">Start the day-one tour</a></div>
    <ul class="bf-facts" aria-label="The path at a glance"><li><b>{n}</b><span>modules</span></li><li><b>{joins}</b><span>join days</span></li><li><b>~{c['weeks']}</b><span>weeks, at your pace</span></li><li><b id="bfDone">0/{len(M)}</b><span>steps you have finished</span></li></ul>
    <ul class="bf-jump" aria-label="On this page"><li><a class="bf-chip" href="#start">Day one</a></li><li><a class="bf-chip" href="#modules">Modules</a></li><li><a class="bf-chip" href="#check">Finishing a module</a></li><li><a class="bf-chip" href="#weeks">Pace</a></li></ul>
    <div class="bf-note">{ico('clock')}<p>{c['need']}</p></div>
    <div class="bf-note" id="bfClass" hidden>{ico('chat')}<p><span></span> <a target="_blank" rel="noopener"></a></p></div>
  </div></section>

  <section class="section bf-alt" id="start"><div class="wrap">
    <div class="section-head"><div class="kicker">Module 0 · Day-one tour</div><h2>Use the finished project first.</h2><p>{c['tourIntro']}</p></div>
    <ol class="bf-steps">{''.join(f'<li>{s}</li>' for s in c['tour'])}</ol>
  </div></section>

  <section class="section" id="modules"><div class="wrap">
    <div class="section-head"><div class="kicker">The modules</div><h2>Build one part at a time.</h2><p>Each module makes one part. On join days you put your parts together. Open the lessons listed under a module when you need them.</p></div>
    <ol class="bf-path">
{chr(10).join(mods)}
    </ol>
  </div></section>

  <section class="section bf-alt" id="check"><div class="wrap">
    <div class="section-head"><div class="kicker">Finishing a module</div><h2>Show it, say it, change it.</h2><p>Check yourself, or ask a friend to check you. When you can do all three, tick the module. Your ticks are saved on this phone or laptop.</p></div>
    <div class="bf-grid c3"><div class="bf-card">{ico('show')}<h3>Show it</h3><p>Open your part and use it in front of someone.</p></div><div class="bf-card">{ico('say')}<h3>Say it</h3><p>Explain how it works in your own words, without notes.</p></div><div class="bf-card">{ico('change')}<h3>Change it</h3><p>Do the small change written under the module, without help.</p></div></div>
  </div></section>

  <section class="section" id="weeks"><div class="wrap">
    <div class="section-head"><div class="kicker">Suggested pace</div><h2>About {c['weeks']} weeks.</h2><p>Go faster or slower. The order matters more than the speed.</p></div>
    <div class="bf-grid c4">{weeks}</div>
  </div></section>
</main>

<footer class="footer" data-live="off"><div class="wrap"><span>Build First · {name}</span><span>&copy; 2026 Mentorine School by Ona Services Ltd. All rights reserved.</span></div></footer>
<script src="../../assets/app.js"></script>
<script>MS.initTheme();</script>
<script>window.MS_GATE={{course:"{c['slug']}",home:"../../"}};</script>
<script src="../../assets/gate.js"></script>
<script src="../../assets/buildfirst-course.js"></script>
<script>BF.path("{c['slug']}");</script>
<script>window.LIVELINESS={{accent:"#0D8C4F",distance:14,duration:900}};</script>
<script src="../../assets/liveliness.js" defer></script>
</body>
</html>
'''

def block(b):
    (k, v), = b.items()
    if k in ('p', 'h'): return f'<{"h4" if k == "h" else "p"}>{v}</{"h4" if k == "h" else "p"}>'
    if k in ('ul', 'ol'): return f'<{k}>' + ''.join(f'<li>{x}</li>' for x in v) + f'</{k}>'
    if k == 'chat': return '<div class="k-chat">' + ''.join(f'<p{" class=me" if me else ""}><b>{who}</b>{text}</p>' for who, text, me in v) + '</div>'
    if k == 'page': return f'<div class="k-page">{v}</div>'
    if k == 'why': return f'<details><summary>Why it works</summary><p>{v}</p></details>'
    if k == 'try':  # a choice to tap: question, answers, index of the best one, what to say about it
        q, opts, ok, say = v; assert 0 <= ok < len(opts), q
        return f'<div class="k-try" data-ok="{ok}"><span class="bf-step-label">What would you do?</span><h4>{q}</h4><div>' + ''.join(f'<button type="button" aria-pressed="false">{o}</button>' for o in opts) + f'</div><p role="status" data-say="{say}"></p></div>'
    if k == 'code': return f'<pre class="k-code" tabindex="0">{html.escape(v)}</pre>'
    if k == 'run':  # buttons that each show a prepared result: title, [[button, result], ...]
        return f'<div class="k-run"><h4>{v[0]}</h4><div>' + ''.join(f'<button type="button" aria-pressed="false" data-out="{html.escape(o)}">{l}</button>' for l, o in v[1]) + '</div><pre class="k-code" role="status" tabindex="0">Tap a button.</pre></div>'
    assert k == 'table', k; H, *rows = v; assert all(len(r) == len(H) for r in rows), rows
    # On a phone each row becomes a small card, so every cell carries its column name.
    return '<table class="k-t"><thead><tr>' + ''.join(f'<th scope="col">{x}</th>' for x in H) + '</tr></thead><tbody>' + ''.join('<tr>' + ''.join(f'<td data-l="{h}">{x}</td>' for h, x in zip(H, r)) + '</tr>' for r in rows) + '</tbody></table>'

KIT_CSS = '''<style>
.k-part{max-width:820px;margin:0 0 1rem;padding:1.3rem 1.3rem 1rem;scroll-margin-top:1rem}.k-part>*+*{margin-top:.8rem!important}.k-part h4{font:500 1rem 'DM Sans',sans-serif;color:var(--ink)}
.k-part ul,.k-part ol{padding-left:1.2rem;color:var(--ink-soft);line-height:1.6;font-size:.95rem}.k-part li+li{margin-top:.3rem}.k-part b{color:var(--ink);font-weight:500}
.k-t{width:100%;border-collapse:collapse;font-size:.93rem}.k-t th{font-weight:500;font-size:.82rem;color:var(--ink-soft)}.k-t th,.k-t td{text-align:left;vertical-align:top;padding:.6rem .8rem .6rem 0;border-bottom:1px solid var(--line-soft);color:var(--ink);line-height:1.5}
@media(max-width:640px){.k-t thead{position:absolute;clip-path:inset(50%);width:1px;height:1px;overflow:hidden}.k-t tr{display:block;padding:.7rem 0;border-bottom:1px solid var(--line-soft)}.k-t td{display:block;border:0;padding:.15rem 0}.k-t td::before{content:attr(data-l);display:block;font-size:.78rem;color:var(--ink-soft)}.k-t td:first-child{font-weight:500}.k-t td:first-child::before{display:none}}
.k-chat{display:grid;gap:.6rem}.bf .k-chat p{background:var(--paper-2);color:var(--ink);border-radius:14px 14px 14px 4px;padding:.7rem 1rem;max-width:88%;justify-self:start;font-size:.95rem}.bf .k-chat p.me{background:var(--bf-green-wash);border-radius:14px 14px 4px 14px;justify-self:end}.k-chat b{display:block;font-size:.78rem;color:var(--ink-soft)!important}
.k-page{border:1px solid var(--line);border-radius:12px;padding:1.2rem;background:var(--paper)}.k-page>*+*{margin-top:.7rem!important}.k-page h3{font-size:1.45rem!important}
.k-part summary{cursor:pointer;min-height:44px;display:flex;align-items:center;color:var(--bf-link);font-weight:500;font-size:.93rem}.k-part summary::before{content:"+";margin-right:.5rem}.k-part details[open] summary::before{content:"\\2212"}
.k-try{border:1px solid color-mix(in srgb,var(--accent) 35%,transparent);background:var(--bf-green-wash);border-radius:12px;padding:1rem}.k-try>div{display:grid;gap:.5rem;margin:.7rem 0 0}.bf .k-try p:not(:empty){margin-top:.7rem;color:var(--ink)}
.k-try button{min-height:46px;text-align:left;padding:.55rem .9rem;border:1px solid var(--line);border-radius:10px;background:var(--card);color:var(--ink);font:400 .95rem/1.4 'DM Sans',sans-serif;cursor:pointer}.k-try button[aria-pressed=true]{border:2px solid var(--ink)}.k-try button.ok{border:2px solid var(--accent);font-weight:500}
.k-code{margin:0;padding:.9rem 1rem;border-radius:10px;background:#0F1A13;color:#DDF3E4;font:400 .84rem/1.6 ui-monospace,Menlo,Consolas,monospace;white-space:pre-wrap;overflow-wrap:anywhere}
.k-run>div{display:flex;flex-wrap:wrap;gap:.5rem;margin:.6rem 0}.k-run button,.k-demo button{min-height:44px;padding:.4rem .9rem;border:1px solid var(--line);border-radius:10px;background:var(--card);color:var(--ink);font:500 .92rem 'DM Sans',sans-serif;cursor:pointer}.k-run button[aria-pressed=true],.k-demo button[aria-pressed=true]{border:2px solid var(--accent)}
.k-demo{max-width:820px;margin:0 0 1.6rem;border:1px solid var(--line);border-radius:16px;padding:1rem;background:var(--card)}.k-demo .bar{display:flex;flex-wrap:wrap;gap:.5rem;margin-top:.8rem}.bf .k-demo p{margin:.7rem 0 0;color:var(--ink)}.k-demo svg,.k-demo canvas{display:block;width:100%;height:auto;border-radius:10px}
</style>'''
KIT_JS = '''<script>
document.querySelectorAll(".k-try").forEach(function(t){var B=[].slice.call(t.querySelectorAll("button")),ok=+t.dataset.ok,p=t.querySelector("p");
B.forEach(function(b,i){b.onclick=function(){B.forEach(function(x,j){x.setAttribute("aria-pressed",x===b);x.className=j===ok?"ok":""});p.textContent=(i===ok?"Yes. ":"The kit chose the green one. ")+p.dataset.say}})});
document.querySelectorAll(".k-run").forEach(function(t){var B=t.querySelectorAll("button"),p=t.querySelector("pre");B.forEach(function(b){b.onclick=function(){B.forEach(function(x){x.setAttribute("aria-pressed",x===b)});p.textContent=b.dataset.out}})});
</script>'''

def kit(folder, c):
    K = c['kit']; h = head[:head.index('</head>')]; name = c['course']; d = f'{R}/backend/buildfirst/{folder}.demo.html'
    h = re.sub(r'<title>.*?</title>', f'<title>{K["title"]}: the finished project · The Mentorine School</title>', h)
    h = re.sub(r'(<meta name="description" content=")[^"]*', rf'\g<1>{K["title"]}: the finished practice project for {name}.', h)
    jump = ''.join(f'<li><a class="bf-chip" href="#p{i}">{i}. {p["t"]}</a></li>' for i, p in enumerate(K['parts'], 1))
    parts = ''.join(f'<section class="bf-card k-part" id="p{i}"><div class="bf-step-label">Part {i} of {len(K["parts"])}</div><h3>{p["t"]}</h3>{"".join(map(block, p["b"]))}</section>' for i, p in enumerate(K['parts'], 1))
    demo = open(d).read() if os.path.exists(d) else ''
    if t := K.get('talk'):  # a practice conversation: three answers a turn, worth -3 to 2, and three endings
        assert len(t['steps']) == 5 and all(len(x) == 3 and x[0][1] == 2 for x in t['steps']), folder
        demo = open(f'{R}/backend/buildfirst/talk.template.html').read().replace('__TITLE__', t['title']).replace('__METER__', t['meter']).replace('__TALK__', json.dumps(t, ensure_ascii=False))
    return h + KIT_CSS + f'''
</head>
<body class="bf">
<main class="wrap" style="padding-top:1rem;padding-bottom:3rem">
  <div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:1rem"><a class="bf-link-arrow" href="buildfirst.html">← Back to Build First</a><button class="theme-btn" aria-label="Toggle theme">◐</button></div>
  <div class="kicker">The finished project · made up for practice</div>
  <h1>{K['title']}</h1>
  <p style="margin:.8rem 0 1.4rem;max-width:60ch">{K['brief']}</p>
{demo}
  <ul class="bf-jump" aria-label="Parts" style="margin:0 0 1.4rem">{jump}</ul>
  {parts}
  <p style="margin-top:1.6rem"><a class="btn" href="buildfirst.html#start">Now draw your parts map</a></p>
</main>
<script src="../../assets/app.js"></script>
<script>MS.initTheme();</script>
<script>window.MS_GATE={{course:"{c['slug']}",home:"../../"}};</script>
<script src="../../assets/gate.js"></script>
{KIT_JS if any('try' in b or 'run' in b for p in K['parts'] for b in p['b']) else ''}
</body>
</html>
'''

FULLSTACK = dict(thing='finished sign-up site', weeks=6, need='A phone is enough to look around. You need a laptop to build.', modules=[
  dict(t='The shop window', done='Your home page, live on the internet and shown on a phone', join=1),
  dict(t='Working sign-up', done='A friend signs up on your live site and the row appears in your sheet', join=2),
  dict(t='The full site', done='A visitor signs up and you approve them on your admin page, all live', join=3),
  dict(t='Rebuild on your own', done='A second live project with the same parts, for a new purpose you choose')])  # that page is written by hand

def syllabus(slug, folder, c):  # the Build First part of the public syllabus page. Every lesson already on the page stays.
    f = f'{R}/syllabus/{slug}/index.html'; s = re.sub(r'<!--BF-->.*?<!--/BF-->\n', '', open(f).read(), flags=re.S); M = c['modules']; n = 13 if folder == 'fullstack' else len(M)
    assert os.path.exists(f'{R}/assets/buildfirst/{folder}.jpg'), f'node backend/shoot_buildfirst.js {folder}'
    end = lambda t: t if t[-1] in '.!?' else t + '.'
    li = ''.join(f'<li><b>{m["t"]}</b><span>{end(m["done"])}</span></li>' for m in [m for m in M if 'join' in m] + [M[-1]])
    b = f'''<!--BF-->
  <section class="bfs" aria-labelledby="bfsH">
    <div class="kicker">Build First</div>
    <h2 id="bfsH">Start with the <em class="ac">{c["thing"]}</em>. Then build it yourself.</h2>
    <div class="bfs-g">
      <figure><img src="assets/buildfirst/{folder}.jpg" width="780" height="840" loading="lazy" alt="Part of the {c["thing"]}"><figcaption>Part of the {c["thing"]}, made up for practice. You use it on day one.</figcaption></figure>
      <div><h3>What you will have by the end</h3><ul>{li}</ul></div>
    </div>
    <dl><div><dt>Show it</dt><dd>Use your part in front of someone.</dd></div><div><dt>Say it</dt><dd>Explain it without notes.</dd></div><div><dt>Change it</dt><dd>Make one small change without help.</dd></div></dl>
    <p class="bfs-n">{n} steps, about {c["weeks"]} weeks. Go faster or slower. {c["need"]}</p>
  </section>
<!--/BF-->
'''
    at = '  <div id="roadmapWrap"'; assert s.count(at) == 1, slug
    s = re.sub(r'(<div class="kicker">)(The 16-Week Fast-Track Roadmap|The roadmap, week by week)<', r'\1Week by week<', s).replace('<div class="kicker">Modules</div>', '<div class="kicker">The lessons behind each part</div>')
    open(f, 'w').write(s.replace(at, b + at))

if __name__ == '__main__':
  for f in sorted(glob.glob(f'{R}/backend/buildfirst/*.json')):
      folder = os.path.basename(f)[:-5]; c = json.load(open(f))
      if 'kit' in c: open(f'{T}/{folder}/sample-kit.html', 'w').write(kit(folder, c))
      open(f'{T}/{folder}/buildfirst.html', 'w').write(page(folder, c))
      p = f'{T}/{folder}/index.html'; s = re.sub(r'<!--BF-->.*?<!--/BF-->\n', '', open(p).read(), flags=re.S); at = '    <div class="stat-strip"'
      assert s.count(at) == 1, p
      card = f'''<!--BF--><a class="part-card" href="./buildfirst.html" style="display:block;margin:0 0 1.6rem;border-color:var(--accent)"><div class="pc-kicker">BUILD FIRST</div><h3>See the {c['thing']}, then build it yourself</h3><p>A guided path through these lessons. Use the finished project on day one, then make it one part at a time.</p></a><!--/BF-->\n'''
      open(p, 'w').write(s.replace(at, card + at)); print(folder)
  tracks = re.findall(r'slug: "([^"]+)"[^}]*?training: "training/([^/]+)/', open(f'{R}/assets/app.js').read()); assert len(tracks) == 62, len(tracks)
  for slug, folder in tracks: syllabus(slug, folder, FULLSTACK if folder == 'fullstack' else json.load(open(f'{R}/backend/buildfirst/{folder}.json')))
