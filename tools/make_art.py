"""Draws the profile's SVGs. Text is converted to outlines so it looks the same on every device.
Usage: python tools/make_art.py <folder with name.ttf, bold.ttf, text.ttf (Archivo)> <output folder>"""
import sys, math, random, pathlib
import numpy as np, uharfbuzz as hb
from scipy.spatial import Voronoi
from shapely.geometry import Polygon, LineString, Point, box

FONTS, OUT = map(pathlib.Path, sys.argv[1:3])
hbf = {}
for k in ("name", "bold", "text"):
    face = hb.Face(hb.Blob.from_file_path(str(FONTS / f"{k}.ttf")))
    hbf[k] = (hb.Font(face), face.upem)

def shape(s, f):
    b = hb.Buffer(); b.add_str(s); b.guess_segment_properties(); hb.shape(hbf[f][0], b)
    return b
def width(s, size, f="text"):
    return sum(p.x_advance for p in shape(s, f).glyph_positions) * size / hbf[f][1]
def text(s, x, y, size, fill, f="text", anchor="start", extra=""):
    font, upem = hbf[f]; k = size / upem; b = shape(s, f)
    w = sum(p.x_advance for p in b.glyph_positions) * k
    x -= {"start": 0, "middle": w / 2, "end": w}[anchor]
    d, cx = [], x
    for g, p in zip(b.glyph_infos, b.glyph_positions):
        X = lambda v: f"{cx + (p.x_offset + v) * k:.1f}"
        Y = lambda v: f"{y - (p.y_offset + v) * k:.1f}"
        fn = hb.DrawFuncs()
        fn.set_move_to_func(lambda a, b, _: d.append(f"M{X(a)} {Y(b)}"))
        fn.set_line_to_func(lambda a, b, _: d.append(f"L{X(a)} {Y(b)}"))
        fn.set_quadratic_to_func(lambda a, b, c, e, _: d.append(f"Q{X(a)} {Y(b)} {X(c)} {Y(e)}"))
        fn.set_cubic_to_func(lambda a, b, c, e, g, h, _: d.append(f"C{X(a)} {Y(b)} {X(c)} {Y(e)} {X(g)} {Y(h)}"))
        fn.set_close_path_func(lambda _: d.append("Z"))
        font.draw_glyph(g.codepoint, fn)
        cx += p.x_advance * k
    return f'<path fill="{fill}" d="{"".join(d)}"{" " + extra if extra else ""}/>'

# Temper colours: what polished steel turns as it is heated.
TEMPER = dict(straw="#e9bf62", bronze="#c9763a", purple="#8b4a86", blue="#3565b0", pale="#86b9d6")
ON = dict(straw="#1b1720", bronze="#ffffff", purple="#ffffff", blue="#ffffff", pale="#14202b")
THEMES = {
    "dark": dict(bg="#15171d", ink="#f3f1ea", mute="#b0b4c0", line="#3a3e4a", grey=(27, 41), edge="#0c0d11", panel="#1c1f27", accent="#e9bf62", soft="#2a2e39", hatch="#ffffff"),
    "light": dict(bg="#e4e7ea", ink="#16181f", mute="#474c58", line="#b4bac3", grey=(214, 232), edge="#f8f9fa", panel="#eceff1", accent="#2c559a", soft="#d3d8de", hatch="#1a2030"),
}
STILL = "@media (prefers-reduced-motion:reduce){*{animation:none!important}}"
def svg(w, h, body, css="", label=""):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="{label}">'
            f"<title>{label}</title><style>{css}{STILL}</style>{body}</svg>")
FROM = {"x": "transform:scaleX(0)", "y": "transform:scaleY(0)", "pop": "opacity:0;transform:scale(.8)", "draw": "stroke-dashoffset:1", "fade": "opacity:0", "up": "opacity:0;transform:translateY(14px)"}
ORIGIN = {"x": "left center", "y": "center bottom", "pop": "center"}
def loops(items, T=9):
    """items: (class, kind, start second). Each part shows, clears at 2.4s, then returns at its own second."""
    out = ""
    for c, kind, t in items:
        a, b = (2.4 + t) / T * 100, (2.4 + t + .55) / T * 100
        out += (f"@keyframes {c}{{0%,24%{{opacity:1;transform:none{';stroke-dashoffset:0' if kind == 'draw' else ''}}}26.6%,{max(a, 26.7):.1f}%{{{FROM[kind]};animation-timing-function:cubic-bezier(.2,.8,.3,1)}}{max(b, 32):.1f}%,100%{{opacity:1;transform:none{';stroke-dashoffset:0' if kind == 'draw' else ''}}}}}"
                f".{c}{{animation:{c} {T}s infinite;transform-box:fill-box;transform-origin:{ORIGIN.get(kind, 'center')}{';stroke-dasharray:1' if kind == 'draw' else ''}}}")
    return out
def save(name, s): (OUT / name).write_text(s)

# ---------- hero ----------
def cells(w, h, big, r_small, seed):
    """Voronoi grains with a few larger ones, given as (x, y, radius)."""
    rnd = random.Random(seed); pts = [(x, y) for x, y, _ in big]
    for _ in range(9000):
        p = (rnd.uniform(-60, w + 60), rnd.uniform(-60, h + 60))
        if any(math.dist(p, (x, y)) < r for x, y, r in big): continue
        if all(math.dist(p, q) > r_small for q in pts[len(big):]): pts.append(p)
    far = [(-999, -999), (w + 999, -999), (-999, h + 999), (w + 999, h + 999)]
    v = Voronoi(np.array(pts + far)); frame = box(-2, -2, w + 2, h + 2); out = []
    for i in range(len(pts)):
        reg = v.regions[v.point_region[i]]
        if -1 in reg or not reg: continue
        g = Polygon(v.vertices[reg]).intersection(frame)
        if not g.is_empty: out.append((i, g))
    return pts, out
def poly(g): return "M" + "L".join(f"{x:.0f} {y:.0f}" for x, y in list(g.exterior.coords)[:-1]) + "Z"

LINES = [("RAG that shows its sources", "Qdrant, BM25, cross-encoders"), ("agents that call real tools", "LangGraph, Pydantic, GRPO"),
         ("APIs that stream live", "FastAPI, WebSockets, Docker"), ("databases you can question", "Postgres, Neo4j, SQLite"),
         ("vision models, fine-tuned", "PyTorch, LoRA, U-Net"), ("full-stack apps, shipped", "React, Next.js, TypeScript"),
         ("tests that catch my models", "evals, benchmarks, pytest")]
def hero(theme, mobile):
    t = THEMES[theme]; w, h = (640, 860) if mobile else (1280, 500)
    if mobile:
        big = [(130, 500, 118, "RAG", "blue"), (425, 500, 142, "Agents", "straw"), (250, 665, 134, "Vision", "bronze"),
               (515, 700, 124, "Evals", "purple"), (95, 800, 90, "RL", "pale"),
               (282, 458, 78, "SQL", "purple"), (590, 445, 78, "Docker", "blue"), (395, 622, 78, "APIs", "pale"), (72, 645, 78, "Neo4j", "straw"), (350, 800, 84, "React", "blue")]
        lit = lambda x, y: y > 405
    else:
        big = [(818, 118, 118, "RAG", "blue"), (1050, 135, 142, "Agents", "straw"), (915, 345, 138, "Vision", "bronze"),
               (1152, 372, 128, "Evals", "purple"), (722, 410, 84, "RL", "pale"),
               (700, 262, 74, "SQL", "purple"), (940, 222, 74, "APIs", "pale"), (1222, 62, 80, "Docker", "blue"), (1216, 238, 80, "Neo4j", "bronze"), (1020, 462, 78, "React", "blue")]
        lit = lambda x, y: x > 672 + (0 if y > 250 else 45)
    pts, cs = cells(w, h, [b[:3] for b in big], 46, 11 if mobile else 5)
    rnd = random.Random(3); names = list(TEMPER); grey, col, lab = [], [], []
    for i, g in cs:
        c = g.centroid; x, y = pts[i]; inner = g.buffer(-1.6, join_style=2)
        if inner.is_empty or inner.geom_type != "Polygon": continue
        on = i < len(big) or lit(x, y)
        if not on:
            v = rnd.randint(*t["grey"])
            grey.append(f'<path d="{poly(inner)}" fill="rgb({v},{v+2},{v+7})"/>')
            if rnd.random() < .42: grey.append(f'<path d="{poly(inner)}" fill="url(#h{rnd.randrange(5)})"/>')
        else:
            if i < len(big): n = big[i][4]
            else: n = min(big, key=lambda b: math.dist((x, y), b[:2]) * rnd.uniform(.6, 1.5))[4]
            delay = (y / h if mobile else (x - 600) / 680) * 2.2
            op = 1 if i < len(big) else rnd.uniform(.5, .95)
            col.append(f'<g class="g" style="animation-delay:{delay:.2f}s"><path d="{poly(inner)}" fill="{TEMPER[n]}" fill-opacity="{op:.2f}"/>'
                       + (f'<path d="{poly(inner)}" fill="url(#h{rnd.randrange(5)})"/>' if i >= len(big) and rnd.random() < .5 else "") + "</g>")
            if i < len(big):
                b = big[i]; p = g.representative_point() if not g.contains(c) else c
                lab.append(text(b[3], p.x, p.y + (11 if i < 5 else 8), 33 if i < 5 else 25, ON[n], "bold", "middle", f'class="g" style="animation-delay:{delay:.2f}s"'))
    pats = "".join(f'<pattern id="h{k}" width="7" height="7" patternUnits="userSpaceOnUse" patternTransform="rotate({a})"><path d="M0 0H7" stroke="{t["hatch"]}" stroke-opacity=".13" stroke-width="3"/></pattern>'
                   for k, a in enumerate((12, 48, 85, 122, 158)))
    axis, a0, a1 = ("Y", 400, 870) if mobile else ("X", 610, 1290)
    css = ("@keyframes g{0%{opacity:.14}5%,86%{opacity:1}92%,100%{opacity:.14}}.g{animation:g 13s ease-out infinite backwards}"
           f"@keyframes s{{0%{{transform:translate{axis}({a0}px);opacity:1}}18%{{transform:translate{axis}({a1}px);opacity:1}}18.1%,100%{{transform:translate{axis}({a1}px);opacity:0}}}}.s{{opacity:0;animation:s 13s linear infinite}}"
           f"@keyframes p{{0%{{opacity:0;transform:translateY(14px)}}2%,{100/len(LINES)-1.5:.1f}%{{opacity:1;transform:none}}{100/len(LINES)+.3:.1f}%,100%{{opacity:0;transform:translateY(-14px)}}}}"
           f".p{{opacity:0;animation:p {len(LINES)*3.2:.1f}s infinite backwards}}.p0{{opacity:1}}")
    scan = f'<rect class="s" width="{w}" height="5" fill="{t["ink"]}"/>' if mobile else f'<rect class="s" width="5" height="{h}" fill="{t["ink"]}"/>'
    # calm ground behind the words
    if mobile: veil = f'<linearGradient id="v" x2="0" y2="1"><stop offset=".6" stop-color="{t["bg"]}" stop-opacity=".84"/><stop offset="1" stop-color="{t["bg"]}" stop-opacity="0"/></linearGradient>'; vr = f'<rect width="{w}" height="420" fill="url(#v)"/>'
    else: veil = f'<linearGradient id="v"><stop offset=".55" stop-color="{t["bg"]}" stop-opacity=".84"/><stop offset="1" stop-color="{t["bg"]}" stop-opacity="0"/></linearGradient>'; vr = f'<rect width="700" height="{h}" fill="url(#v)"/>'
    x = 40 if mobile else 60
    words, y0 = ([text("Virendra", x-4, 118, 104, t["ink"], "name"), text("Singh", x-4, 216, 104, t["ink"], "name")], 276) if mobile else (
                 [text("Virendra", x-5, 150, 118, t["ink"], "name"), text("Singh", x-5, 260, 118, t["ink"], "name")], 320)
    words.append(text("I build", x, y0, 28, t["mute"]))
    for k, (what, tools) in enumerate(LINES):
        words.append(f'<g class="p p{k}" style="animation-delay:{k*3.2:.1f}s">' + text(what, x, y0 + 44, 37, t["ink"], "bold") + text(tools, x, y0 + 82, 27, t["accent"]) + "</g>")
    if not mobile: words.append(text("IIT (BHU) Varanasi, class of 2029", x, 456, 22, t["mute"]))
    body = f'<defs>{pats}{veil}<clipPath id="r"><rect width="{w}" height="{h}" rx="14"/></clipPath></defs><g clip-path="url(#r)"><rect width="{w}" height="{h}" fill="{t["edge"]}"/>{"".join(grey)}{vr}{"".join(col)}{scan}{"".join(lab)}{"".join(words)}</g>'
    save(f"hero-{'mobile-' if mobile else ''}{theme}.svg", svg(w, h, body, css, "Virendra Singh. I build RAG that shows its sources, agents that call real tools, streaming APIs, databases you can question, vision models and full-stack apps, with tests for all of it."))

# ---------- buttons ----------
def button(theme, name, colour, a, b, delay):
    fill, on = TEMPER[colour], ON[colour]; shape_ = "M14 0H478L520 46V114a14 14 0 0 1-14 14H42L0 82V14A14 14 0 0 1 14 0Z"
    css = (f"@keyframes s{{0%{{transform:translateX(-160px) skewX(-20deg)}}22%,100%{{transform:translateX(700px) skewX(-20deg)}}}}.s{{transform:translateX(-160px);animation:s 5s ease-in-out {delay}s infinite backwards}}"
           "@keyframes d{50%{transform:translateY(9px)}}.d{animation:d 1.7s ease-in-out infinite}")
    save(f"go-{name}-{theme}.svg", svg(520, 128, f'<defs><clipPath id="c"><path d="{shape_}"/></clipPath></defs><path d="{shape_}" fill="{fill}"/><g clip-path="url(#c)"><rect class="s" width="80" height="128" fill="#fff" fill-opacity=".38"/></g>'
         f'<path class="d" d="M462 60v34m-14-14l14 14 14-14" fill="none" stroke="{on}" stroke-width="6"/>' + text(a, 34, 58, 38, on, "bold") + text(b, 34, 98, 27, on), css, f"{a} {b}"))

# ---------- project pictures, 760 x 460 ----------
W, H = 760, 460
def panel(theme, name, body, css, label):
    t = THEMES[theme]
    save(f"{name}-{theme}.svg", svg(W, H, f'<defs><clipPath id="r"><rect width="{W}" height="{H}" rx="14"/></clipPath></defs><g clip-path="url(#r)"><rect width="{W}" height="{H}" fill="{t["panel"]}"/>{body}</g>', css, label))

def orders(theme):
    t = THEMES[theme]; o = []; vals = [("Orders", 100), ("Delivered", 86), ("Invoiced", 83), ("Still valid", 3)]
    base, top, bw, gap, x0 = 384, 300, 128, 50, 49
    for i, (n, v) in enumerate(vals):
        x = x0 + i * (bw + gap); hh = v / 100 * top; c = TEMPER["straw"] if i == 3 else TEMPER["blue"]
        if i < 3:
            h2 = vals[i + 1][1] / 100 * top
            o.append(f'<path d="M{x+bw} {base-hh}L{x+bw+gap} {base-h2}V{base}H{x+bw}Z" fill="{TEMPER["blue"]}" fill-opacity=".3" class="f{i}"/>')
        o.append(f'<rect class="b{i}" x="{x}" y="{base-hh:.0f}" width="{bw}" height="{hh:.0f}" fill="{c}"/>')
        o.append(text(str(v), x + bw/2, base - hh + (50 if i < 3 else -18), 44 if i < 3 else 76, "#fff" if i < 3 else t["ink"], "bold", "middle", f'class="n{i}"'))
        o.append(text(n, x + bw/2, 426, 27, t["ink"], "text", "middle"))
    panel(theme, "orders", "".join(o), loops([(f"b{i}", "y", .3 + i * .5) for i in range(4)] + [(f"n{i}", "pop", .6 + i * .5) for i in range(4)] + [(f"f{i}", "fade", .7 + i * .5) for i in range(3)]),
          "Of 100 orders, 86 were delivered, 83 were invoiced and 3 invoices are still valid")

def careflow(theme):
    t = THEMES[theme]; o = []; rnd = random.Random(8)
    for i in range(46):
        a = 8 + 44 * abs(math.sin(i * .52)) * rnd.uniform(.45, 1); c = TEMPER["straw"] if 3 <= i < 19 else TEMPER["pale"] if 21 <= i < 37 else t["line"]
        o.append(f'<rect class="w" style="animation-delay:{i*.05:.2f}s" x="{42+i*14.8:.0f}" y="{92-a:.0f}" width="8" height="{2*a:.0f}" rx="4" fill="{c}"/>')
    size = 47; x = 42; y = 226
    for s, c in (("do din se", "straw"), ("tez bukhar", "pale"), ("hai", None)):
        w = width(s, size, "bold")
        k = "a" if c == "straw" else "b"
        if c: o.append(f'<rect class="h{k}" x="{x-10:.0f}" y="{y-46}" width="{w+20:.0f}" height="64" rx="6" fill="{TEMPER[c]}"/>'); 
        o.append(text(s, x, y, size, t["ink"], "bold") + (text(s, x, y, size, ON[c], "bold", "start", f'class="t{k}"') if c else ""))
        if c:
            tx, ww, head, sub = (42, 300, "2 days", "duration") if c == "straw" else (398, 320, "High fever", "symptom")
            mx = x + w / 2
            o.append(f'<g class="c{k}"><path class="l" d="M{mx:.0f} 246C{mx:.0f} 288 {tx+70} 276 {tx+70} 318" fill="none" stroke="{TEMPER[c]}" stroke-width="5" stroke-dasharray="9 9"/>')
            o.append(f'<rect x="{tx}" y="318" width="{ww}" height="104" rx="8" fill="{t["soft"]}"/><rect x="{tx}" y="318" width="10" height="104" fill="{TEMPER[c]}"/>')
            o.append(text(head, tx + 32, 365, 36, t["ink"], "bold") + text(sub, tx + 32, 402, 26, t["mute"]) + "</g>")
        x += w + 27
    panel(theme, "careflow", "".join(o), "@keyframes l{to{stroke-dashoffset:-36}}.l{animation:l 1.6s linear infinite}@keyframes w{50%{opacity:.45}}.w{animation:w 1.5s ease-in-out infinite}" + loops([("ha","x",.3),("ta","fade",.3),("ca","up",.9),("hb","x",1.7),("tb","fade",1.7),("cb","up",2.3)]),
          "The spoken words 'do din se tez bukhar hai' linked to the extracted facts: 2 days, high fever")

def rag(theme):
    t = THEMES[theme]; o = []; row = lambda y, i: y + i * 74
    left = [("A", "blue"), ("B", "bronze"), ("C", "pale"), ("D", "purple")]; mid = [("C", "pale"), ("A", "blue"), ("E", "straw"), ("B", "bronze")]
    out = [("A", "blue"), ("C", "pale"), ("B", "bronze")]
    y0 = 96
    for lst, x in ((left, 40), (mid, 212)):
        for i, (n, c) in enumerate(lst):
            for j, (m, _) in enumerate(out):
                if m == n: o.append(f'<path class="l" d="M{x+132} {row(y0,i)+28}C{x+240} {row(y0,i)+28} {400} {row(y0+8,0)+j*98+40} {478} {row(y0+8,0)+j*98+40}" fill="none" stroke="{TEMPER[c]}" stroke-width="5" stroke-dasharray="10 8"/>')
    for lst, x, title in ((left, 40, "BM25"), (mid, 212, "Dense")):
        o.append(text(title, x, 62, 30, t["ink"], "bold"))
        for i, (n, c) in enumerate(lst):
            o.append(f'<g class="{title[0]}{i}"><rect x="{x}" y="{row(y0,i)}" width="132" height="56" rx="5" fill="{TEMPER[c]}"/>' + text(n, x + 66, row(y0, i) + 39, 31, ON[c], "bold", "middle") + "</g>")
    o.append(text("Re-ranked", 478, 62, 30, t["ink"], "bold"))
    for j, (n, c) in enumerate(out):
        w = 242 - j * 40; y = y0 + 8 + j * 98
        o.append(f'<rect class="r{j}" x="478" y="{y}" width="{w}" height="80" rx="5" fill="{TEMPER[c]}"/>' + text(n, 502, y + 53, 40, ON[c], "bold", "start", f'class="q{j}"'))
    o.append(text("Two searches, one ranked answer list", 40, 430, 27, t["mute"]))
    panel(theme, "rag", "".join(o), "@keyframes l{to{stroke-dashoffset:-36}}.l{animation:l .9s linear infinite}" + loops([(f"{k}{i}", "up", .2 + i * .22) for k in "BD" for i in range(4)] + [(f"r{i}", "x", 1.7 + i * .5) for i in range(3)] + [(f"q{i}", "fade", 1.9 + i * .5) for i in range(3)]), "BM25 and dense search results merged into one re-ranked list")

def rlvr(theme):
    t = THEMES[theme]; o = [text("Goal: add 3 tasks, finish the second", 42, 66, 30, t["ink"], "bold")]
    for i, n in enumerate(("Send report", "Book train", "Call home")):
        y = 104 + i * 88; done = i == 1; c = TEMPER["bronze"]
        o.append(f'<g class="i{i}"><rect x="42" y="{y}" width="378" height="72" rx="6" fill="{t["soft"]}"/>')
        o.append(f'<rect x="60" y="{y+18}" width="36" height="36" rx="5" fill="none" stroke="{t["mute"]}" stroke-width="4"/>')
        if done: o.append(f'<rect class="kb" x="58" y="{y+16}" width="40" height="40" rx="6" fill="{c}"/><path class="k" pathLength="1" d="M68 {y+36}l8 9 14-18" fill="none" stroke="#fff" stroke-width="6"/>')
        o.append(text(n, 118, y + 47, 32, t["ink"]) + "</g>")
    cx, cy, r = 588, 226, 104; L = 2 * math.pi * r
    o.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{t["soft"]}" stroke-width="26"/><circle class="r" cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{TEMPER["bronze"]}" stroke-width="26" pathLength="1" transform="rotate(-90 {cx} {cy})"/>')
    o.append(text("1.0", cx, cy + 24, 70, t["ink"], "name", "middle", 'class="v"') + text("reward", cx, 386, 30, t["ink"], "text", "middle") + text("Python checks the final list, not the wording", 42, 430, 27, t["mute"]))
    panel(theme, "rlvr", "".join(o), loops([(f"i{i}", "up", .2 + i * .4) for i in range(3)] + [("kb", "pop", 1.6), ("k", "draw", 1.8), ("r", "draw", 2.4), ("v", "pop", 2.8)]) + ".r{transform-box:view-box;transform-origin:0 0;stroke-dasharray:1}",
          "A to-do list whose final state earns a reward of 1.0")

def solar(theme):
    t = THEMES[theme]; cx, cy, r = 380, 330, 300; sun = "#e08a3c"; dark = "#4a1c22"
    lines = [([(150,250),(190,226),(235,232),(280,205),(330,212)],9),([(190,232),(182,262)],4),([(236,232),(250,264)],4),([(285,207),(276,176)],4),
             ([(180,370),(225,392),(290,380),(345,400)],7),([(292,380),(300,352)],4),([(250,120),(290,108),(335,122)],5)]
    mir = lambda p: (760 - p[0], p[1]); o = [f'<circle cx="{cx}" cy="{cy}" r="{r+34}" fill="{sun}" fill-opacity=".2" class="halo"/><circle cx="{cx}" cy="{cy}" r="{r}" fill="{sun}"/>']
    def smooth(ps):
        s = f"M{ps[0][0]} {ps[0][1]}"
        for i in range(1, len(ps) - 1): s += f"Q{ps[i][0]} {ps[i][1]} {(ps[i][0]+ps[i+1][0])/2} {(ps[i][1]+ps[i+1][1])/2}"
        return s + f"L{ps[-1][0]} {ps[-1][1]}"
    for n, (ps, sw) in enumerate(lines): o.append(f'<path class="d{n}" pathLength="1" d="{smooth(ps)}" fill="none" stroke="{dark}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round"/>')
    q = 22; geo = [LineString([mir(p) for p in ps]).buffer(sw / 2) for ps, sw in lines]
    for gx in range(18):
        for gy in range(21):
            b = box(380 + gx*q, gy*q, 380 + gx*q + q, gy*q + q); a = sum(g.intersection(b).area for g in geo) / q / q
            if a > .12: o.append(f'<rect class="x{gx//3}" x="{380+gx*q}" y="{gy*q}" width="{q+.5}" height="{q+.5}" fill="{dark}" fill-opacity="{min(1,a*1.7):.2f}"/>')
    o.append(f'<path d="M380 0V{H}" stroke="{t["panel"]}" stroke-width="8"/>')
    o.append(text("2048 px", 28, 52, 32, t["ink"], "bold") + text("512 px", 732, 52, 32, t["ink"], "bold", "end"))
    o.append(f'<rect class="sc" x="0" width="6" height="{H}" fill="#fff" fill-opacity=".75"/>')
    panel(theme, "solar", "".join(o), "@keyframes halo{50%{transform:scale(1.07)}}.halo{transform-origin:380px 330px;animation:halo 4s ease-in-out infinite}@keyframes sc{0%,26%{transform:none;opacity:0}27%{opacity:1}62%{transform:translateX(760px);opacity:1}63%,100%{transform:translateX(760px);opacity:0}}.sc{opacity:0;animation:sc 9s linear infinite}" + loops([(f"d{n}", "draw", .7 + n * .1) for n in range(len(lines))] + [(f"x{n}", "fade", 1.7 + n * .24) for n in range(6)]), "The same solar filaments drawn at 2048 pixels, crisp, and at 512 pixels, blurred into blocks")

def vlm(theme):
    t = THEMES[theme]; c = TEMPER; s = "#d9dde3" if theme == "dark" else "#9aa3af"
    o = [f'<rect width="380" height="{H}" fill="{c["purple"]}"/><ellipse cx="172" cy="244" rx="122" ry="122" fill="#000" opacity=".22"/><circle cx="162" cy="230" r="122" fill="#f4f1ea"/><circle cx="162" cy="230" r="82" fill="#e2ddd2"/><path d="M80 230a82 82 0 0 1 82-82" fill="none" stroke="#cfc8ba" stroke-width="5"/>',
         '<path d="M322 104c26 34 30 92 18 144h-18z" fill="#dfe3e8"/><path d="M322 104c10 40 12 96 8 144h-8z" fill="#b9c0c9"/><rect x="320" y="248" width="20" height="112" rx="8" fill="#2b1b2a"/>',
         text("Is there a fork?", 412, 98, 39, t["ink"], "bold", extra='class="ask"'), '<g class="look"><circle cx="162" cy="230" r="58" fill="#fff" fill-opacity=".25" stroke="#1b1720" stroke-width="9"/><path d="M204 272l46 46" stroke="#1b1720" stroke-width="14" stroke-linecap="round"/></g>',
         f'<g class="y">{text("Yes", 412, 206, 66, t["mute"], "name")}<path d="M404 184H{412+width("Yes",66,"name")+8:.0f}" stroke="{c["bronze"]}" stroke-width="8" pathLength="1" class="st"/></g>', text("before", 594, 202, 28, t["mute"], extra='class="y"'),
         text("No", 412, 316, 92, t["ink"], "name", extra='class="no"'), text("after LoRA", 594, 312, 28, t["mute"], extra='class="no2"'), text("False positives", 412, 386, 28, t["mute"]), text("0.20 to 0.16", 412, 424, 34, t["ink"], "bold")]
    panel(theme, "vlm", "".join(o), "@keyframes look{0%,50%,100%{opacity:0;transform:translate(-60px,-60px)}55%{opacity:1;transform:translate(-40px,-50px)}67%{transform:translate(50px,-20px)}78%{opacity:1;transform:translate(120px,20px)}84%{opacity:0;transform:translate(120px,20px)}}.look{opacity:0;animation:look 9s ease-in-out infinite}" + loops([("ask","up",.2),("y","pop",1),("st","draw",2.6),("no","pop",3.2),("no2","fade",3.5)]), "A plate and a knife. Asked whether there is a fork, the model used to say yes and now says no")

STEPS = [("May", "First live chatbot", "FastAPI, streamed replies", None), ("June", "Hybrid RAG", "97.83% Recall@10", "straw"),
         ("September", "Two vision studies", "Inter IIT Prepathon", "bronze"), ("October", "CareFlow AI", "3rd through round 2", "#a8455f"),
         ("October", "RLVR agent", "a 1.5B tool user", "purple"),
         ("December", "Inter IIT 15.0", "RL, PPO, MuJoCo", "blue"), ("December", "Context graph", "Neo4j and LangGraph", "pale")]
def journey(theme, mobile):
    """A steel bar heated from raw grey through its temper colours, one project per stage."""
    t = THEMES[theme]; w, h = (640, 1165) if mobile else (1400, 470); last = len(STEPS) - 1; T = 12; raw = "#8d939e"; o = []
    cols = [raw] + [TEMPER.get(c, c) for *_, c in STEPS[1:]]
    stops = "".join(f'<stop offset="{i/last:.2f}" stop-color="{c}"/>' for i, c in enumerate(cols))
    if mobile: bar = 'x="56" y="50" width="56" height="1065" rx="8"'; clip = '<rect class="fill" x="56" y="50" width="56" height="1065"/>'
    else: bar = 'x="50" y="206" width="1300" height="58" rx="8"'; clip = '<rect class="fill" x="50" y="206" width="1300" height="58"/>'
    o.append(f'<rect {bar} fill="{t["soft"]}"/><g clip-path="url(#f)"><rect {bar} fill="url(#heat)"/><rect class="hot" {"x='56' y='0' width='56' height='150'" if mobile else "x='0' y='206' width='190' height='58'"} fill="url(#hot)"/></g>')
    css = []
    for i, (when, what, note, c) in enumerate(STEPS):
        col = cols[i]; start = .3 + i * .72
        if mobile: x, y = 84, 118 + i * 155; tx, ty, anchor = 160, y - 26, "start"; stem = f"M112 {y}H146"
        else:
            x, y = 84 + i * 205, 235; up = i % 2 == 0; anchor = "end" if i == last else "start"; tx = x - 14 if i < last else 1350; ty = 62 if up else 344
            stem = f"M{x} 206V158" if up else f"M{x} 264V312"
        o.append(f'<circle cx="{x}" cy="{y}" r="13" fill="{t["panel"]}"/><circle class="o{i}" cx="{x}" cy="{y}" r="13" fill="none" stroke="{t["ink"]}" stroke-width="4"/>')
        o.append(f'<g class="s{i}"><path d="{stem}" stroke="{col}" stroke-width="5"/>' + text(when, tx, ty, 25, t["mute"], "text", anchor) + text(what, tx, ty + 40, 34 if mobile else 32, t["ink"], "bold", anchor) + text(note, tx, ty + 74, 25, t["mute"], "text", anchor) + "</g>")
        a = (2.4 + start) / T * 100
        css.append(f"@keyframes s{i}{{0%,20%{{opacity:1;transform:none}}23%,{max(a,23.1):.1f}%{{opacity:.12;transform:translateY({12 if mobile or i%2 else -12}px)}}{a+5:.1f}%,100%{{opacity:1;transform:none}}}}.s{i}{{animation:s{i} {T}s infinite}}"
                   f"@keyframes o{i}{{0%,{a:.1f}%{{transform:none;opacity:1}}{a+7:.1f}%{{transform:scale(2.6);opacity:0}}{a+7.1:.1f}%{{transform:none;opacity:0}}{a+10:.1f}%,100%{{transform:none;opacity:1}}}}.o{i}{{animation:o{i} {T}s infinite;transform-box:fill-box;transform-origin:center}}")
    ax = "Y" if mobile else "X"; end = 1165 if mobile else 1420
    css.append(f"@keyframes fill{{0%,20%{{transform:none}}23%{{transform:scale{ax}(0);animation-timing-function:linear}}65%,100%{{transform:none}}}}.fill{{transform-box:fill-box;transform-origin:left top;animation:fill {T}s infinite}}"
               f"@keyframes hot{{0%,23%{{transform:translate{ax}(-200px);animation-timing-function:linear}}66%,72%{{transform:translate{ax}({end}px)}}72.1%{{transform:translate{ax}(-200px);animation-timing-function:linear}}98%,100%{{transform:translate{ax}({end}px)}}}}.hot{{transform:translate{ax}(-300px);animation:hot {T}s infinite}}")
    d2 = 'x2="0" y2="1"' if mobile else ""
    defs = f'<defs><linearGradient id="heat" {d2}>{stops}</linearGradient><linearGradient id="hot" {d2}><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".8" stop-color="#fff" stop-opacity=".75"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient><clipPath id="f">{clip}</clipPath></defs>'
    save(f"journey-{'mobile-' if mobile else ''}{theme}.svg", svg(w, h, defs + f'<rect width="{w}" height="{h}" rx="14" fill="{t["panel"]}"/>' + "".join(o), "".join(css),
         "May to December 2026: " + "; ".join(f"{a}, {b}, {c}" for a, b, c, _ in STEPS)))

for th in THEMES:
    journey(th, False); journey(th, True)
    hero(th, False); hero(th, True)
    button(th, "hiring", "straw", "Hiring?", "The 30-second version", 1); button(th, "code", "blue", "Here for the code?", "Six projects, explained", 1.5); button(th, "build", "bronze", "Got an idea?", "Build it with me", 2)
    for fn in (orders, careflow, rag, rlvr, solar, vlm): fn(th)
