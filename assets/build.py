"""Draws the animated pictures of the profile. Text becomes outlines, so nothing is loaded from elsewhere.

Needs: pip install fonttools brotli uharfbuzz
       npm pack @fontsource-variable/bricolage-grotesque   (SIL Open Font License)
Usage: python3 build.py <bricolage-grotesque-latin-standard-normal.woff2> <output folder>
"""
import io, random, sys
from pathlib import Path
import uharfbuzz as hb
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont

FONT, OUT = Path(sys.argv[1]), Path(sys.argv[2])
OUT.mkdir(parents=True, exist_ok=True)
THEMES = {
    'dark':  dict(ink='#f0f6fc', muted='#9198a1', line='#3d444d', faint='#262c36', mint='#7fdcae', blue='#6c93ff', orange='#ff8f5c', page='#0d1117', shade='#000', key='#17915c'),
    'light': dict(ink='#1f2328', muted='#59636e', line='#c5ced6', faint='#e6eaef', mint='#17915c', blue='#3560dd', orange='#d4571e', page='#ffffff', shade='#fff', key='#7fdcae'),
}
W = 880
_fonts = {}

def font(wght, opsz):
    if (wght, opsz) not in _fonts:
        f = instantiateVariableFont(TTFont(FONT), {'wght': wght, 'opsz': opsz, 'wdth': 100})
        f.flavor = None
        b = io.BytesIO(); f.save(b)
        _fonts[wght, opsz] = hb.Font(hb.Face(b.getvalue()))
    return _fonts[wght, opsz]

def shape(text, wght, opsz):
    buf = hb.Buffer(); buf.add_str(text); buf.guess_segment_properties()
    f = font(wght, opsz); hb.shape(f, buf, {'kern': True})
    return f, buf, sum(p.x_advance for p in buf.glyph_positions)

def width(text, size, wght=500, opsz=24): return shape(text, wght, opsz)[2] * size / 1000

def text(s, x, y, size, fill, wght=500, opsz=24, anchor='start', cls=''):
    f, buf, adv = shape(s, wght, opsz); k = size / 1000
    x -= {'start': 0, 'middle': adv * k / 2, 'end': adv * k}[anchor]
    d, pen = [], 0
    n = lambda v: f'{v:.1f}'.rstrip('0').rstrip('.')
    for g, p in zip(buf.glyph_infos, buf.glyph_positions):
        ox, oy = x + (pen + p.x_offset) * k, y - p.y_offset * k
        px = lambda a, b: f'{n(ox + a * k)} {n(oy - b * k)}'
        fn = hb.DrawFuncs()
        fn.set_move_to_func(lambda a, b, *_: d.append('M' + px(a, b)))
        fn.set_line_to_func(lambda a, b, *_: d.append('L' + px(a, b)))
        fn.set_quadratic_to_func(lambda a, b, c, e, *_: d.append('Q' + px(a, b) + ' ' + px(c, e)))
        fn.set_cubic_to_func(lambda a, b, c, e, g2, h, *_: d.append('C' + px(a, b) + ' ' + px(c, e) + ' ' + px(g2, h)))
        fn.set_close_path_func(lambda *_: d.append('Z'))
        f.draw_glyph(g.codepoint, fn, None); pen += p.x_advance
    return f'<path{f" class={chr(34)}{cls}{chr(34)}" if cls else ""} fill="{fill}" d="{"".join(d)}"/>'

def svg(name, theme, h, title, css, body):
    h += 18  # air before the text that follows on GitHub
    (OUT / f'{name}-{theme}.svg').write_text(
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {h}" width="{W}" height="{h}" role="img" aria-label="{title}"><title>{title}</title>'
        f'<style>{css}@media (prefers-reduced-motion:reduce){{*{{animation:none!important}}}}</style>{body}</svg>\n')

SHAPES = {'circle': '<circle r="9"/>', 'square': '<path d="M-8-8H8V8H-8z"/>', 'triangle': '<path d="M8-9.5V9.5L-9 0z"/>'}
COLOR = {'circle': 'mint', 'square': 'blue', 'triangle': 'orange'}

# ---------------------------------------------------------------- banner
def banner(theme, c):
    rnd = random.Random(76)
    kinds = ['circle', 'square', 'triangle']; per = 20; n = per * 3
    size = 872 / width('Taha Mesbahi', 1, 800, 96)
    top, strip = size * .74, 150
    y0 = top + 46
    css = ['.p{animation:14s cubic-bezier(.6,0,.2,1) infinite}.s{animation:s 14s linear infinite}.t{opacity:0;animation:t 14s linear infinite}'
           '@keyframes s{0%,67%{opacity:1}71%,96%{opacity:0}99%,to{opacity:1}}@keyframes t{0%,67%{opacity:0}71%,96%{opacity:1}99%,to{opacity:0}}'
           '.b{transform-box:fill-box;transform-origin:center;animation:b 1.75s ease-in-out infinite}@keyframes b{0%,30%,to{transform:scaleY(1)}12%{transform:scaleY(1.55)}}']
    body = [text('Taha Mesbahi', 0, top, size, c['ink'], 800, 96)]
    order = list(range(n)); rnd.shuffle(order)
    # Scattered points that keep their distance from each other.
    pts = []
    while len(pts) < n:
        best = max(((rnd.uniform(14, W - 14), rnd.uniform(12, strip - 12)) for _ in range(14)), key=lambda q: min(((q[0] - a) ** 2 + (q[1] - b) ** 2 for a, b in pts), default=1e9))
        pts.append(best)
    for i in range(n):
        kind = kinds[i // per]; col, row = i % per, i // per
        ax, ay = pts[order[i]]; rot = rnd.uniform(-160, 160)
        bx, by = 14 + col * (W - 28) / (per - 1), 25 + row * 50                 # sorted
        k = i; cols = 12; cx, cy = W / 2 - 6 * 27 + 13.5 + (k % cols) * 27, strip - 14 - (k // cols) * 27  # one solid piece
        dx, dy = 8 + ((row + col * 3)) * (W - 16) / (n - 1), strip / 2            # uptime row
        j = (dx / W) * 3
        T = lambda x, y, r=0: f'transform:translate({x:.0f}px,{y:.0f}px)' + (f' rotate({r:.0f}deg)' if r else ' rotate(0deg)')
        css.append(f'@keyframes p{i}{{0%{{{T(ax, ay, rot)}}}{17 + j:.1f}%{{{T(min(max(ax + rnd.uniform(-16, 16), 14), W - 14), min(max(ay + rnd.uniform(-9, 9), 12), strip - 12), rot + rnd.uniform(-50, 50))}}}{25 + j:.1f}%,{39 + j:.1f}%{{{T(bx, by)}}}{47 + j:.1f}%,{59 + j:.1f}%{{{T(cx, cy)}}}{67 + j:.1f}%,{92 + j:.1f}%{{{T(dx, dy)}}}to{{{T(ax, ay, rot)}}}}}')
        body.append(f'<g transform="translate(0 {y0:.0f})"><g class="p" style="animation-name:p{i};{T(bx, by)}"><g class="s" fill="{c[COLOR[kind]]}">{SHAPES[kind]}</g><g class="t"><path class="b" style="animation-delay:{(row + col * 3) * .029:.2f}s" fill="{c["mint"]}" d="M-4-30h8v60h-8z"/></g></g></g>')
    ly = y0 + strip + 52; words = ['Understand', 'Design', 'Build', 'Run']
    spans = [(0, 20), (24, 42), (46, 62), (68, 96)]
    ws = [width(w, 34) for w in words]; gap = (W - sum(ws)) / 3
    xs = [sum(ws[:k]) + gap * k for k in range(4)]; anchors = ['start'] * 4
    for k, (w, (a, b)) in enumerate(zip(words, spans)):
        keys = []
        if a > 0: keys.append(f'0%,{a - 1.5:.1f}%{{opacity:.0}}')
        keys.append(f'{a + 1 if a else 0}%,{b}%{{opacity:1}}'); keys.append(f'{b + 2.5:.1f}%{{opacity:0}}')
        keys.append('to{opacity:0}' if a else f'98%{{opacity:0}}to{{opacity:1}}')
        css.append(f'.w{k}{{animation:w{k} 14s linear infinite}}@keyframes w{k}{{{"".join(keys)}}}')
        body.append(text(w, xs[k], ly, 34, c['muted'], 500, 24, anchors[k]))
        body.append(text(w, xs[k], ly, 34, c['ink'], 500, 24, anchors[k], f'w{k}'))
    svg('banner', theme, round(ly + 14), 'Taha Mesbahi. Loose shapes are sorted, built into one block, then run as a steady line: understand, design, build, run.', ''.join(css), ''.join(body))

# ---------------------------------------------------------------- Silex: 128 experts, 43 kept in memory
def silex(theme, c):
    rnd = random.Random(5); n = 128
    a = set(rnd.sample(range(n), 43)); keep = set(rnd.sample(sorted(a), 25)); b = keep | set(rnd.sample(sorted(set(range(n)) - a), 18))
    css = ['.d,.f{animation:11s ease-in-out infinite}'
           '@keyframes out{0%,26%{opacity:1}33%,93%{opacity:0}to{opacity:1}}@keyframes a{0%,60%{opacity:1}65%,93%{opacity:0}to{opacity:1}}@keyframes b{0%,26%{opacity:1}33%,60%{opacity:0}65%,to{opacity:1}}'
           '@keyframes full{0%,27%{opacity:1}31%,95%{opacity:0}99%,to{opacity:1}}@keyframes small{0%,29%{opacity:0}33%,93%{opacity:1}97%,to{opacity:0}}']
    body, x0, step = [], 366, 33.6
    for i in range(n):
        x, y = x0 + (i % 16) * step, 14 + (i // 16) * 30.5
        cls = 'both' if i in a and i in b else 'a' if i in a else 'b' if i in b else 'out'
        body.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="9.5" fill="{c["faint"]}"/>')
        style = '' if cls == 'both' else f' class="d" style="animation-name:{cls}{";opacity:0" if cls in ("out", "b") else ""}"'
        body.append(f'<circle{style} cx="{x:.1f}" cy="{y:.1f}" r="9.5" fill="{c["orange"]}"/>')
    def state(cls, label, big, speed, hidden):
        g = text(label, 0, 26, 27, c['muted']) + text(big, 0, 116, 92, c['ink'], 800, 96) + text('GiB', width(big, 92, 800, 96) + 12, 116, 40, c['ink'], 700, 40) + text(speed, 0, 166, 27, c['muted'])
        return f'<g class="f" style="animation-name:{cls}{";opacity:0" if hidden else ""}">{g}</g>'
    body += [state('full', 'All 128 experts loaded', '16.3', '113 tokens per second', True), state('small', '43 of 128 experts loaded', '6.2', '27 tokens per second', False)]
    body.append(text('Qwen3 30B on an M5 Pro', 0, 232, 27, c['muted']))
    svg('silex', theme, 242, 'Silex runs a 30B model in 6.2 GiB instead of 16.3 by keeping 43 of 128 experts loaded, at 27 tokens per second instead of 113.', ''.join(css), ''.join(body))

# ---------------------------------------------------------------- Before You Ship: only a proven check goes through
def gate(theme, c):
    X, lanes = 560, [44, 121, 198]
    css = ['.m,.o{animation:12s cubic-bezier(.5,0,.2,1) infinite}'
           '@keyframes go0{0%{transform:translateX(0);opacity:1}18%,93%{transform:translateX(306px);opacity:1}96%{transform:translateX(306px);opacity:0}96.1%{transform:translateX(0);opacity:0}to{transform:translateX(0);opacity:1}}'
           '@keyframes go1{0%,6%{transform:translateX(0);opacity:1}20%,56%{transform:translateX(232px)}66%,93%{transform:translateX(306px);opacity:1}96%{transform:translateX(306px);opacity:0}96.1%{transform:translateX(0);opacity:0}to{transform:translateX(0);opacity:1}}'
           '@keyframes go2{0%,12%{transform:translateX(0);opacity:1}26%,60%{transform:translateX(232px)}70%,93%{transform:translateX(306px);opacity:1}96%{transform:translateX(306px);opacity:0}96.1%{transform:translateX(0);opacity:0}to{transform:translateX(0);opacity:1}}'
           '@keyframes bad{0%,46%{opacity:1}50%,96%{opacity:0}96.1%,to{opacity:1}}@keyframes good{0%,46%{opacity:0}50%,96%{opacity:1}96.1%,to{opacity:0}}'
           '@keyframes stop{0%,26%{opacity:0}30%,58%{opacity:1}62%,to{opacity:0}}@keyframes clear{0%,73%{opacity:0}77%,93%{opacity:1}97%,to{opacity:0}}']
    big = '<circle r="17"/>', '<path d="M-15-15H15V15H-15z"/>', '<path d="M16-18V18L-17 0z"/>'
    body = [f'<path d="M{X} 0V{lanes[0]-26}M{X} {lanes[0]+26}V{lanes[1]-26}M{X} {lanes[1]+26}V{lanes[2]-26}M{X} {lanes[2]+26}V242" stroke="{c["ink"]}" stroke-width="7"/>']
    items = [('npm audit', None, None), ('Known attacks', big[2], c['orange']), ('OWASP evidence', big[1], c['blue'])]
    for i, ((label, bad, col), y) in enumerate(zip(items, lanes)):
        body.append(f'<path d="M296 {y}H{X - 22}" stroke="{c["line"]}" stroke-width="3" stroke-dasharray="0 10" stroke-linecap="round"/>')
        body.append(text(label, 0, y + 11, 33, c['ink'], 500))
        inner = f'<g fill="{c["mint"]}">{big[0]}</g>' if bad is None else f'<g class="o" style="animation-name:bad" fill="{col}">{bad}</g><g class="o" style="animation-name:good;opacity:0" fill="{c["mint"]}">{big[0]}</g>'
        rest = 306 if bad is None else 232
        body.append(f'<g transform="translate(296 {y})"><g class="m" style="animation-name:go{i};transform:translateX({rest}px)">{inner}</g></g>')
    body.append(f'<g class="o" style="animation-name:stop">{text("Blocked", 652, 132, 62, c["ink"], 800, 96)}{text("1 failed, 1 unverified", 654, 170, 24, c["muted"])}</g>')
    body.append(f'<g class="o" style="animation-name:clear;opacity:0">{text("Cleared", 652, 132, 62, c["mint"], 800, 96)}{text("Every check proved", 654, 170, 24, c["muted"])}</g>')
    svg('before-you-ship', theme, 242, 'Before You Ship: a failed check and a check that is not verified both stop at the gate. The release is cleared only when every check is proved.', ''.join(css), ''.join(body))

# ---------------------------------------------------------------- BitBridge: files travel one way, from the locked drive to the Mac
def bridge(theme, c):
    css = ['.x{animation:10s cubic-bezier(.5,0,.2,1) infinite}'
           '@keyframes shackle{0%,10%{transform:translate(0,0)}16%,94%{transform:translate(0,-11px)}to{transform:translate(0,0)}}'
           '@keyframes arch{0%,16%{stroke-dashoffset:1;opacity:1}32%,92%{stroke-dashoffset:0;opacity:1}97%,to{stroke-dashoffset:0;opacity:0}}'
           '@keyframes hang{0%,28%{opacity:0}36%,92%{opacity:1}97%,to{opacity:0}}']
    A = 'M236 176 Q440 -60 644 176'
    body = [f'<g fill="none" stroke="{c["ink"]}" stroke-width="7" stroke-linejoin="round"><path d="M4 62H212V176H4z"/><path d="M684 34H876V176H684z"/><path d="M684 66H876"/></g>',
            f'<g transform="translate(108 119)"><g class="x" style="animation-name:shackle;transform:translate(0,-11px)"><path d="M-13-6V-15a13 13 0 0 1 26 0V-6" fill="none" stroke="{c["blue"]}" stroke-width="7"/></g><path d="M-23-7H23V29H-23z" fill="{c["blue"]}"/></g>',
            f'<path d="M228 176H668" stroke="{c["ink"]}" stroke-width="7"/>',
            f'<path class="x" style="animation-name:arch" pathLength="1" stroke-dasharray="1" d="{A}" fill="none" stroke="{c["blue"]}" stroke-width="7"/>']
    yA = lambda x: (lambda t: (1 - t) ** 2 * 176 + 2 * t * (1 - t) * -60 + t * t * 176)((x - 236) / 408)
    body.append(f'<path class="x" style="animation-name:hang" d="{"".join(f"M{x} {yA(x) + 4:.0f}V173" for x in range(287, 644, 51))}" stroke="{c["line"]}" stroke-width="3"/>')
    for i in range(7):
        s, e = 36 + i * 6.2, 50 + i * 6.2
        css.append(f'@keyframes f{i}{{0%,{s:.1f}%{{transform:translateX(0);opacity:0}}{s + 1.5:.1f}%{{opacity:1}}{e - 1:.1f}%{{opacity:1}}{e:.1f}%,to{{transform:translateX(424px);opacity:0}}}}@keyframes l{i}{{0%,{e:.1f}%{{opacity:0}}{e + 1.5:.1f}%,93%{{opacity:1}}97%,to{{opacity:0}}}}')
        body.append(f'<path class="x" style="animation-name:f{i};animation-timing-function:linear;opacity:0" d="M224 150h16v16h-16z" fill="{c["orange"]}"/>')
        if i < 6: body.append(f'<path class="x" style="animation-name:l{i}" d="M{704 + (i % 3) * 54} {82 + (i // 3) * 42}h38v28h-38z" fill="{c["orange"]}"/>')
    for s, x in (('BitLocker drive', 108), ('Read-only bridge', 440), ('Finder', 780)): body.append(text(s, x, 222, 30, c['muted'], 500, 24, 'middle'))
    svg('bitbridge', theme, 234, 'BitBridge: a BitLocker drive is unlocked and its files cross a bridge to the Mac Finder, in one direction only.', ''.join(css), ''.join(body))

# ---------------------------------------------------------------- Qufla: the pieces of a file go in, and the star closes on them
def qufla(theme, c):
    import math
    rnd = random.Random(11); X, Y, R = 634, 121, 104
    notch, rad = math.cos(math.radians(45)) / math.cos(math.radians(22.5)), math.radians
    at = lambda r, d: (r * math.sin(rad(d)), -r * math.cos(rad(d)))
    pt = lambda q: f'{q[0]:.1f} {q[1]:.1f}'
    # One of the eight pieces is a kite: from the centre to two notches and a point. Its right half is a little darker.
    kite = lambda k: f'M0 0L{pt(at(notch * R, 45 * k - 22.5))}L{pt(at(R, 45 * k))}L{pt(at(notch * R, 45 * k + 22.5))}Z'
    half = lambda k: f'M0 0L{pt(at(R, 45 * k))}L{pt(at(notch * R, 45 * k + 22.5))}Z'
    key = 'M-11 8A25 25 0 1 1 11 8L20 38Q21 42 17 42H-17Q-21 42 -20 38Z'
    css = ['.q{animation:12s cubic-bezier(.5,0,.2,1) infinite}.c{transform-box:fill-box;transform-origin:center}'
           '@keyframes dark{0%,45%{opacity:0}48%,86%{opacity:1}89%,to{opacity:0}}'
           '@keyframes key{0%,46%{transform:scale(0)}51%{transform:scale(1.18)}54%,85%{transform:scale(1)}88%,to{transform:scale(0)}}'
           '@keyframes before{0%,43%{opacity:1}47%,88%{opacity:0}92%,to{opacity:1}}@keyframes after{0%,45%{opacity:0}49%,86%{opacity:1}90%,to{opacity:0}}']
    kinds, body = ['circle', 'square', 'triangle'], []
    pts = []
    while len(pts) < 33:
        pool = [q for q in ((rnd.uniform(392, W - 12), rnd.uniform(12, 230)) for _ in range(60)) if math.hypot(q[0] - X, q[1] - Y) > R + 30]
        pts.append(max(pool[:12], key=lambda q: min((math.hypot(q[0] - a, q[1] - b) for a, b in pts), default=1e9)))
    pts.sort(key=lambda q: math.hypot(q[0] - X, q[1] - Y))
    for i, (x, y) in enumerate(pts):
        kind, s, turn = kinds[i % 3], 5 + i * .55, rnd.uniform(-120, 120)
        dx, dy = X - x, Y - y
        css.append(f'@keyframes g{i}{{0%,{s:.1f}%{{transform:translate(0,0) rotate(0deg);opacity:1}}{s + 11:.1f}%{{transform:translate({dx:.0f}px,{dy:.0f}px) rotate({turn:.0f}deg) scale(.5);opacity:1}}{s + 11.5:.1f}%,88%{{transform:translate({dx:.0f}px,{dy:.0f}px) scale(.5);opacity:0}}88.5%{{opacity:1}}97%,to{{transform:translate(0,0) rotate(0deg);opacity:1}}}}')
        body.append(f'<g transform="translate({x:.0f} {y:.0f})"><g class="q" style="animation-name:g{i};opacity:0" fill="{c[COLOR[kind]]}">{SHAPES[kind]}</g></g>')
    star = []
    for k in range(8):
        ox, oy = at(15, 45 * k); a = 24 + k * 2.6
        css.append(f'@keyframes k{k}{{0%,{a:.1f}%{{transform:translate({ox:.1f}px,{oy:.1f}px) rotate(9deg)}}{a + 3:.1f}%,86%{{transform:none}}91%,to{{transform:translate({ox:.1f}px,{oy:.1f}px) rotate(9deg)}}}}')
        star.append(f'<g class="q" style="animation-name:k{k}"><path fill="{c["mint"]}" d="{kite(k)}"/><path fill="#000" fill-opacity=".14" d="{half(k)}"/><g class="q" style="animation-name:dark"><path fill="{c["ink"]}" stroke="{c["ink"]}" d="{kite(k)}"/><path fill="{c["shade"]}" fill-opacity=".2" d="{half(k)}"/></g></g>')
    body.append(f'<g transform="translate({X} {Y})">{"".join(star)}<g transform="translate(0 -4)"><path class="q c" style="animation-name:key" fill="{c["key"]}" d="{key}"/></g></g>')
    def state(cls, label, big, unit, small, hidden):
        g = text(label, 0, 26, 27, c['muted']) + text(big, 0, 116, 92, c['ink'], 800, 96) + (text(unit, width(big, 92, 800, 96) + 12, 116, 40, c['ink'], 700, 40) if unit else '') + text(small, 0, 166, 27, c['muted'])
        return f'<g class="q" style="animation-name:{cls};animation-timing-function:linear{";opacity:0" if hidden else ""}">{g}</g>'
    body += [state('before', 'A file you send', 'Open', '', 'Anyone can read a copy', True), state('after', 'The same file, locked', '0.56', 's', 'for 1 GiB. age takes 1.09 s', False)]
    body.append(text('Mac, Windows, Linux, browser', 0, 232, 27, c['muted']))
    svg('qufla', theme, 242, 'Qufla. The pieces of a file go into a star with eight points, the star closes on them, and the file is locked. 1 GiB takes 0.56 seconds, age takes 1.09.', ''.join(css), ''.join(body))

# ---------------------------------------------------------------- Ronde: the lamp walks past every file, and the bad one is shut in
def ronde(theme, c):
    import math
    X, Y, R, n, bad = 634, 121, 93, 18, 11
    lamp = '#ffc247' if theme == 'dark' else '#e8a200'
    kinds, start, turn = ['circle', 'square', 'triangle'], 4, 52   # percent of the time: when the walk starts, how long it lasts
    css = ['.r{animation:12s linear infinite}.c{transform-box:fill-box;transform-origin:center}'
           f'@keyframes walk{{0%,{start}%{{transform:rotate(0deg)}}{start + turn}%,to{{transform:rotate(360deg)}}}}'
           '@keyframes before{0%,54%{opacity:1}57%,95%{opacity:0}98%,to{opacity:1}}@keyframes after{0%,56%{opacity:0}59%,92%{opacity:1}95%,to{opacity:0}}']
    box, body = '', [f'<circle cx="{X}" cy="{Y}" r="{R}" fill="none" stroke="{c["line"]}" stroke-width="3" stroke-dasharray="0 9.74" stroke-linecap="round"/>']
    for i in range(n):
        d = 360 / n * (i + .5); x, y = X + R * math.sin(math.radians(d)), Y - R * math.cos(math.radians(d))
        kind, seen = ('triangle' if i == bad else kinds[i % 3]), start + turn * d / 360
        css.append(f'@keyframes n{i}{{0%,{seen:.1f}%{{opacity:0}}{seen + 1:.1f}%,92%{{opacity:1}}96%,to{{opacity:0}}}}')
        found = c['orange'] if i == bad else c['mint']
        body.append(f'<g transform="translate({x:.1f} {y:.1f})"><g stroke="{c["page"]}" stroke-width="8" fill="{c["line"]}" paint-order="stroke">{SHAPES[kind]}</g><g class="r" style="animation-name:n{i}" fill="{found}">{SHAPES[kind]}</g></g>')
        if i == bad:
            css.append(f'@keyframes shut{{0%,{seen + 2:.1f}%{{opacity:0;transform:scale(2)}}{seen + 5:.1f}%,92%{{opacity:1;transform:scale(1)}}96%,to{{opacity:0;transform:scale(1)}}}}')
            box = (f'<g transform="translate({x:.1f} {y:.1f})"><path class="r c" style="animation-name:shut" d="M-19-19H19V19H-19z" fill="none" stroke="{c["ink"]}" stroke-width="6"/></g>')
    body.append(f'<path transform="translate({X} {Y - 5}) scale(.42)" fill="{c["ink"]}" d="M0-110a70 70 0 0 1 35.5 130.3l26.7 88.5a18.5 18.5 0 0 1-17.7 23.8h-89a18.5 18.5 0 0 1-17.7-23.8l26.7-88.5A70 70 0 0 1 0-110z"/>')
    body.append(box + f'<g transform="translate({X} {Y})"><g class="r" style="animation-name:walk"><circle cy="-{R}" r="27" fill="{lamp}" fill-opacity=".22"/><circle cy="-{R}" r="16" fill="{lamp}"/></g></g>')
    def state(cls, label, big, unit, small, hidden):
        g = text(label, 0, 26, 27, c['muted']) + text(big, 0, 116, 92, c['ink'], 800, 96) + text(unit, width(big, 92, 800, 96) + 12, 116, 40, c['ink'], 700, 40) + text(small, 0, 166, 27, c['muted'])
        return f'<g class="r" style="animation-name:{cls}{";opacity:0" if hidden else ""}">{g}</g>'
    body += [state('before', 'A folder to check', '546', 'MB', '15,744 files', True), state('after', 'Read whole in', '1.6', 's', 'ClamAV, on one core: 43.8 s', False)]
    body.append(text('Free antivirus for the Mac', 0, 232, 27, c['muted']))
    svg('ronde', theme, 242, 'Ronde. A lamp walks past every file, and the bad one is shut in. A folder of 546 MB is read whole in 1.6 seconds with every core, where ClamAV takes 43.8 with one.', ''.join(css), ''.join(body))

# ---------------------------------------------------------------- Keras: the gradient stopped at inv, then goes all the way back
def keras(theme, c):
    xs, Y, H = [404, 516, 630, 744, 856], 104, 33
    nodes = [[(xs[k], Y + (j - (n - 1) / 2) * 42) for j in range(n)] for k, n in enumerate((5, 4, 0, 4, 5))]
    left, right = (xs[2] - H - 4, Y), (xs[2] + H + 4, Y)
    lines = lambda a, b: ''.join(f'M{x:.0f} {y:.0f}L{u:.0f} {v:.0f}' for x, y in a for u, v in b)
    gaps = [lines(nodes[0], nodes[1]), lines(nodes[1], [left]), lines([right], nodes[3]), lines(nodes[3], nodes[4])]
    layer = lambda k, col: f'<g fill="{col}">' + ''.join(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="10"/>' for x, y in nodes[k]) + '</g>'
    wires = lambda k, col, w: f'<path fill="none" stroke="{col}" stroke-width="{w}" d="{gaps[k]}"/>'
    block = lambda fill, ink, edge: f'<path d="M{xs[2] - H} {Y - H}h{2 * H}v{2 * H}h-{2 * H}z" fill="{fill}" stroke="{edge}" stroke-width="7"/>' + text('inv', xs[2], Y + 10, 34, ink, 700, 40, 'middle')
    # What the signal crosses, from the first layer to the last one.
    way = [(layer, 0), (wires, 0), (layer, 1), (wires, 1), None, (wires, 2), (layer, 3), (wires, 3), (layer, 4)]
    css = ['.k{animation:12s linear infinite}.c{transform-box:fill-box;transform-origin:center}'
           '@keyframes hit{0%,23%{opacity:0;transform:none}24%{opacity:1;transform:translateX(-7px)}25%{transform:translateX(6px)}26%{transform:translateX(-4px)}27%,46%{opacity:1;transform:none}48%,to{opacity:0}}'
           '@keyframes idle{0%,23%{opacity:1}24%,92%{opacity:0}96%,to{opacity:1}}'
           '@keyframes fixed{0%,46%{opacity:0;transform:scale(1)}48%{opacity:1;transform:scale(1.16)}51%,92%{opacity:1;transform:scale(1)}96%,to{opacity:0;transform:scale(1)}}'
           '@keyframes before{0%,43%{opacity:1}46%,95%{opacity:0}98%,to{opacity:1}}@keyframes after{0%,46%{opacity:0}49%,92%{opacity:1}95%,to{opacity:0}}']
    still, moving = [], []
    for i, step in enumerate(way):
        if not step: continue
        draw, k = step; wire = draw is wires
        paint = lambda col: draw(k, col, 3) if wire else draw(k, col)
        still.insert(0 if wire else len(still), draw(k, c['faint'], 2) if wire else draw(k, c['line']))
        a, b = 2 + i * 1.3, 53 + i * 1.3
        css.append(f'@keyframes f{i}{{0%,{a:.1f}%{{opacity:0}}{a + 1.3:.1f}%,{a + 2.6:.1f}%{{opacity:1}}{a + 5:.1f}%,{b:.1f}%{{opacity:0}}{b + 1.3:.1f}%,{b + 2.6:.1f}%{{opacity:1}}{b + 5:.1f}%,to{{opacity:0}}}}')
        moving.append((wire, f'<g class="k" style="animation-name:f{i};opacity:0">{paint(c["blue"])}</g>'))
        if i > 4:
            t = 16 + (8 - i) * 1.8
            css.append(f'@keyframes o{i}{{0%,{t:.1f}%{{opacity:0}}{t + 1.8:.1f}%,43%{{opacity:1}}46%,to{{opacity:0}}}}')
            moving.append((wire, f'<g class="k" style="animation-name:o{i};opacity:0">{paint(c["orange"])}</g>'))
        t = 67 + (8 - i) * 1.8
        css.append(f'@keyframes m{i}{{0%,{t:.1f}%{{opacity:0}}{t + 1.8:.1f}%,92%{{opacity:1}}96%,to{{opacity:0}}}}')
        moving.append((wire, f'<g class="k" style="animation-name:m{i}">{paint(c["mint"])}</g>'))
    body = [g for g in still if '<path' in g] + [g for w, g in moving if w] + [g for g in still if '<path' not in g] + [g for w, g in moving if not w]
    body.append(f'<g class="k" style="animation-name:idle;opacity:0">{block(c["page"], c["ink"], c["ink"])}</g>')
    body.append(f'<g class="k" style="animation-name:hit;opacity:0">{block(c["orange"], c["page"], c["orange"])}</g>')
    body.append(f'<g class="k c" style="animation-name:fixed">{block(c["mint"], c["page"], c["mint"])}</g>')
    def state(cls, label, big, small, hidden):
        g = text(label, 0, 26, 27, c['muted']) + text(big, 0, 116, 92, c['ink'], 800, 96) + text(small, 0, 166, 27, c['muted'])
        return f'<g class="k" style="animation-name:{cls}{";opacity:0" if hidden else ""}">{g}</g>'
    body += [state('before', 'Before, training', 'Stops', 'No way back through inv', True), state('after', 'With the fix, it', 'Learns', 'The gradient gets through', False)]
    body.append(text('Merged into Keras, December 2026', 0, 232, 27, c['muted']))
    svg('keras', theme, 242, 'A small neural network with a layer that inverts a matrix. Before, the gradient stopped at that layer and training failed. With the fix, it goes all the way back and the model learns. Merged into Keras in December 2026.', ''.join(css), ''.join(body))

# ---------------------------------------------------------------- Work: three results, one mark for each unit
def work(theme, c):
    css = ['.u{animation:12s ease-out infinite}@keyframes come{0%{opacity:0;transform:scale(.2)}5%,90%{opacity:1;transform:none}96%,to{opacity:0;transform:scale(.2)}}@keyframes gone{0%,24%{opacity:1;transform:none}32%,92%{opacity:0;transform:scale(.2)}98%,to{opacity:1;transform:none}}.u path,.u circle{transform-box:fill-box}']
    cols = [(0, 'square', 35, 'come', '35', 'years', ('of business software,', 'made NF525 compliant')), (308, 'circle', 40, 'come', '40+', '', ('fast-food restaurants', 'equipped in France')), (616, 'triangle', 40, 'gone', '\u221280', '%', ('errors in an electric', 'motor plant'))]
    keep, body = {3, 9, 14, 18, 22, 27, 31, 36}, []
    for x, kind, n, move, big, unit, lines in cols:
        for i in range(n):
            px, py = x + 10 + (i % 10) * 25.6, 12 + (i // 10) * 25.6
            still = move == 'gone' and i in keep
            if move == 'gone': body.append(f'<g transform="translate({px:.1f} {py:.1f})" fill="{c["faint"]}">{SHAPES[kind]}</g>')
            delay = (i % 10 + i // 10 * 3) * .05 if move == 'gone' else i * .045
            body.append(f'<g transform="translate({px:.1f} {py:.1f})" fill="{c[COLOR[kind]]}">' + (SHAPES[kind] if still else f'<g class="u" style="animation-name:{move};animation-delay:{delay:.2f}s{";opacity:0" if move == "gone" else ""}">{SHAPES[kind]}</g>') + '</g>')
        body.append(text(big, x, 188, 80, c['ink'], 800, 96))
        if unit: body.append(text(unit, x + width(big, 80, 800, 96) + (10 if unit != '%' else 4), 188, 36 if unit != '%' else 48, c['ink'], 700, 40))
        for j, line in enumerate(lines): body.append(text(line, x, 226 + j * 30, 24, c['muted']))
    svg('work', theme, 262, 'Three results. 35 years of business software, made compliant with NF525, the French fiscal standard. More than 40 fast-food restaurants equipped in France. 80% fewer errors in an electric motor plant.', ''.join(css), ''.join(body))

# ---------------------------------------------------------------- Links, drawn like the rest
def button(theme, c, name, label, kind, solid=False):
    # 9 empty pixels under the button keep two rows apart on a phone
    h, size = 60, 27; w = round(width(label, size, 600) + 92)
    fill, ink = (c['ink'], c['page']) if solid else ('none', c['ink'])
    mark = SHAPES[kind]
    (OUT / f'{name}-{theme}.svg').write_text(
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h + 9}" width="{w}" height="{h + 9}" role="img" aria-label="{label}"><title>{label}</title>'
        f'<rect x="2" y="2" width="{w - 4}" height="{h - 4}" fill="{fill}" stroke="{c["ink"]}" stroke-width="4"/>'
        f'<g transform="translate(35 {h / 2})" fill="{(THEMES["dark" if theme == "light" else "light"] if solid else c)[COLOR[kind]]}">{mark}</g>{text(label, 58, h / 2 + 9.5, size, ink, 600)}</svg>\n')

LINKS = [('portfolio', 'Portfolio', 'square', True), ('try-qufla', 'Try Qufla', 'circle', False), ('linkedin', 'LinkedIn', 'triangle', False)]
for t, c in THEMES.items():
    banner(t, c); silex(t, c); gate(t, c); bridge(t, c); qufla(t, c); ronde(t, c); keras(t, c); work(t, c)
    for link in LINKS: button(t, c, *link)
