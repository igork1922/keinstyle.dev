"""Small animated SVG scenes for the "Next step" block of each service page.
Colours come from CSS variables, so they follow the light/dark theme. Animation lives in pages.css (.ns-*)."""

OPEN = '<svg class="ns ns-{n}" viewBox="0 0 480 360" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">'
CLOSE = "</svg>"


def win(x, y, w, h):
    return (f'<rect class="bx" x="{x}" y="{y}" width="{w}" height="{h}" rx="9"/>'
            f'<path class="ln soft" d="M{x} {y + 26}H{x + w}"/>'
            f'<circle class="acc" cx="{x + 16}" cy="{y + 13}" r="3.5"/>'
            f'<circle class="dot" cx="{x + 30}" cy="{y + 13}" r="3.5"/>'
            f'<circle class="dot" cx="{x + 44}" cy="{y + 13}" r="3.5"/>')


def store():
    tiles = "".join(
        f'<g class="ns-pop" style="animation-delay:{-i * 1.1}s"><rect class="mut" x="{x}" y="92" width="92" height="64" rx="6"/>'
        f'<rect class="acc" x="{x + 8}" y="166" width="34" height="5" rx="2.5"/><rect class="dot" x="{x + 8}" y="176" width="60" height="4" rx="2"/></g>'
        for i, x in enumerate((80, 194, 308)))
    boxes = "".join(
        f'<g class="ns-slide" style="animation-delay:{-i * 2}s"><rect class="bx" x="30" y="256" width="38" height="34" rx="4"/>'
        f'<path class="ln soft" d="M30 270H68M49 256V270"/></g>' for i in range(3))
    return (OPEN.format(n="store") + win(60, 40, 360, 170) + tiles +
            '<path class="ln" d="M20 292H380"/><path class="ln soft ns-belt" d="M20 302H380"/>' + boxes +
            '<path class="ln" d="M384 236h14l10 54h52l9-38h-66"/><circle class="fillt" cx="416" cy="304" r="6"/><circle class="fillt" cx="452" cy="304" r="6"/>'
            + CLOSE)


def cms():
    return (OPEN.format(n="cms") + win(70, 30, 340, 270) +
            '<g class="ns-drop" style="animation-delay:0s"><rect class="mut" x="94" y="76" width="170" height="16" rx="4"/></g>'
            '<g class="ns-drop" style="animation-delay:.5s"><rect class="dot" x="94" y="104" width="280" height="6" rx="3"/><rect class="dot" x="94" y="118" width="230" height="6" rx="3"/></g>'
            '<g class="ns-drop" style="animation-delay:1s"><rect class="mut" x="94" y="140" width="292" height="70" rx="6"/><circle class="acc" cx="130" cy="166" r="9"/><path class="ln" d="M110 202l30-22 24 16 22-14 40 20"/></g>'
            '<g class="ns-drop" style="animation-delay:1.5s"><rect class="acc" x="94" y="228" width="84" height="24" rx="5"/></g>'
            '<g class="ns-cursor"><path class="fillt" d="M0 0l0 18 5-4 4 9 3-1.5-4-9 7 0z"/></g>' + CLOSE)


def code():
    rows = [(96, 150, 0), (96, 210, .4), (120, 130, .8), (120, 180, 1.2), (96, 90, 1.6), (96, 200, 2.0)]
    lines = "".join(
        f'<rect class="ns-type {"acc" if i == 2 else "mut"}" style="animation-delay:{d}s" x="{x}" y="{82 + i * 26}" width="{w}" height="9" rx="4.5"/>'
        for i, (x, w, d) in enumerate(rows))
    return (OPEN.format(n="code") + win(40, 36, 290, 232) + lines +
            '<rect class="acc ns-blink" x="96" y="242" width="9" height="14" rx="1"/>'
            '<path class="ln dash ns-flow" d="M330 150H382"/>'
            '<path class="bx" d="M390 110v100c0 12 24 18 44 18s44-6 44-18V110"/>'
            '<ellipse class="bx" cx="434" cy="110" rx="44" ry="14"/>'
            '<path class="ln soft" d="M390 150c0 12 24 18 44 18s44-6 44-18M390 186c0 12 24 18 44 18s44-6 44-18"/>'
            '<circle class="acc ns-pulse" cx="434" cy="110" r="4"/>'
            '<text class="glyph" x="170" y="318" text-anchor="middle">{ }</text>' + CLOSE)


def markup():
    return (OPEN.format(n="markup") + win(60, 30, 360, 240) +
            '<rect class="mut" x="82" y="68" width="316" height="22" rx="4"/>'
            '<rect class="acc ns-w" style="animation-delay:0s" x="82" y="104" width="140" height="92" rx="5"/>'
            '<rect class="mut ns-w" style="animation-delay:-1.3s" x="232" y="104" width="166" height="40" rx="5"/>'
            '<rect class="dot ns-w" style="animation-delay:-2.6s" x="232" y="154" width="166" height="42" rx="5"/>'
            '<rect class="dot" x="82" y="208" width="316" height="38" rx="5"/>'
            '<circle class="acc ns-pulse" cx="380" cy="79" r="4"/><circle class="dot" cx="364" cy="79" r="4"/><circle class="dot" cx="348" cy="79" r="4"/>'
            '<text class="glyph" x="240" y="326" text-anchor="middle">&lt;/&gt;</text>' + CLOSE)


def flow():
    node = lambda x, y, w, h, d: (f'<g class="ns-pop" style="animation-delay:{d}s"><rect class="bx" x="{x}" y="{y}" width="{w}" height="{h}" rx="10"/>'
                                   f'<rect class="mut" x="{x + 12}" y="{y + 14}" width="{w - 24}" height="7" rx="3.5"/><rect class="dot" x="{x + 12}" y="{y + 28}" width="{(w - 24) * .6:.0f}" height="7" rx="3.5"/></g>')
    return (OPEN.format(n="flow") +
            '<path class="ln dash ns-flow" d="M112 160H202"/><path class="ln dash ns-flow" d="M278 160H368"/>'
            '<path class="ln dash ns-flow" d="M240 84V128"/><path class="ln dash ns-flow" d="M240 192V276"/>'
            + node(30, 130, 82, 60, 0) + node(368, 130, 82, 60, -1) + node(198, 30, 84, 54, -2) + node(198, 276, 84, 54, -3) +
            '<g class="ns-spin" style="transform-origin:240px 160px"><circle class="gear" cx="240" cy="160" r="30"/><circle class="bx" cx="240" cy="160" r="22"/><circle class="acc" cx="240" cy="160" r="7"/></g>'
            + CLOSE)


def _net(shield):
    cols = [(90, [80, 180, 280]), (240, [50, 130, 210, 290]), (390, [110, 250])]
    nodes = [(x, y) for x, ys in cols for y in ys]
    edges = ""
    for (x1, ys1), (x2, ys2) in zip(cols, cols[1:]):
        edges += "".join(f'<path class="ln soft" d="M{x1} {a}L{x2} {b}"/>' for a in ys1 for b in ys2)
    dots = "".join(
        f'<circle class="{"acc" if i % 4 == 0 else "bx"} ns-node" style="animation-delay:{-i * .45}s;transform-origin:{x}px {y}px" cx="{x}" cy="{y}" r="13"/>'
        for i, (x, y) in enumerate(nodes))
    extra = ""
    if shield:
        extra = ('<path class="accs dash ns-flow" d="M240 14L410 54V180C410 262 336 318 240 346C144 318 70 262 70 180V54Z"/>'
                 '<path class="accs" style="stroke-width:5" d="M214 176l20 20 36-42" transform="translate(0 0)"/>')
    return edges + dots + extra


def ai():
    return OPEN.format(n="ai") + _net(False) + CLOSE


def shield():
    return OPEN.format(n="ai") + _net(True) + CLOSE


def audit():
    rows = "".join(f'<rect class="{"acc" if i == 2 else "mut"}" x="84" y="{78 + i * 28}" width="{w}" height="10" rx="5"/>'
                   for i, w in enumerate((180, 130, 100, 160, 120)))
    bars = "".join(f'<rect class="{"acc" if i == 3 else "mut"} ns-bar" style="animation-delay:{-i * .5}s;transform-origin:{352 + i * 28}px 318px" x="{340 + i * 28}" y="{[250, 220, 235, 190][i]}" width="20" height="{318 - [250, 220, 235, 190][i]}" rx="3"/>'
                   for i in range(4))
    return (OPEN.format(n="audit") + win(50, 30, 250, 200) + rows +
            '<g class="ns-scan"><circle class="accs" cx="0" cy="0" r="22" style="fill:color-mix(in srgb,var(--paper) 55%,transparent)"/><path class="accs" d="M16 16L34 34" style="stroke-width:5;stroke-linecap:round"/></g>'
            '<circle class="ring-bg" cx="390" cy="110" r="46"/><circle class="ring ns-ring" cx="390" cy="110" r="46"/>'
            '<path class="accs" style="stroke-width:5;stroke-linecap:round;stroke-linejoin:round" d="M370 110l15 15 28-32"/>'
            '<path class="ln" d="M330 318H466"/>' + bars + CLOSE)


def containers():
    cells = []
    k = 0
    for r in range(2):
        for c in range(3):
            x, y = 70 + c * 108, 214 - r * 60
            acc = (r + c) % 3 == 0
            cells.append(f'<g class="ns-stack" style="animation-delay:{-k * .6}s"><rect class="{"acc" if acc else "bx"}" x="{x}" y="{y}" width="100" height="52" rx="5"/>'
                         f'<path class="ln soft" d="M{x + 14} {y + 12}V{y + 40}M{x + 36} {y + 12}V{y + 40}M{x + 58} {y + 12}V{y + 40}M{x + 80} {y + 12}V{y + 40}"/></g>')
            k += 1
    return (OPEN.format(n="containers") + "".join(cells) + '<path class="ln" d="M40 272H440"/><path class="ln soft ns-belt" d="M40 282H440"/>'
            '<g class="db"><path class="bx" d="M382 50v70c0 10 20 15 36 15s36-5 36-15V50"/><ellipse class="bx" cx="418" cy="50" rx="36" ry="12"/>'
            '<path class="ln soft" d="M382 85c0 10 20 15 36 15s36-5 36-15"/><circle class="acc ns-pulse" cx="418" cy="50" r="4"/></g>' + CLOSE)


def components():
    orbit = "".join(f'<ellipse class="ln" cx="240" cy="180" rx="118" ry="44" transform="rotate({a} 240 180)"/>' for a in (0, 60, 120))
    tiles = "".join(
        f'<g class="ns-float" style="animation-delay:{-i * 1.4}s"><rect class="bx" x="{x}" y="{y}" width="76" height="52" rx="8"/><rect class="acc" x="{x + 10}" y="{y + 12}" width="30" height="6" rx="3"/><rect class="dot" x="{x + 10}" y="{y + 26}" width="54" height="5" rx="2.5"/></g>'
        for i, (x, y) in enumerate(((24, 34), (380, 54), (206, 290))))
    return (OPEN.format(n="components") + '<g class="ns-orbit" style="transform-origin:240px 180px">' + orbit + '</g>'
            '<circle class="acc" cx="240" cy="180" r="12"/><circle class="accs ns-pulse" cx="240" cy="180" r="22"/>' + tiles + CLOSE)


SCENES = {"store": store, "cms": cms, "code": code, "markup": markup, "flow": flow, "ai": ai, "shield": shield,
          "audit": audit, "containers": containers, "components": components}


def scene(name):
    return SCENES[name]()
