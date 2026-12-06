"""Illustrated scenes: hero banner, animated portrait, workstation, character sheet."""
from __future__ import annotations
from pixelkit import Canvas, text_width
from painter import Grid, CHAR_KEY
import character as C

BLINK = (
    "@keyframes eo{0%,93%{opacity:1}94%,96%{opacity:0}97%,100%{opacity:1}}"
    "@keyframes ec{0%,93%{opacity:0}94%,96%{opacity:1}97%,100%{opacity:0}}"
    ".eo{animation:eo 7s steps(1) infinite}.ec{opacity:0;animation:ec 7s steps(1) infinite}"
)
BREATHE = "@keyframes br{0%,100%{transform:translateY(0)}50%{transform:translateY(1px)}}.br{animation:br 5s steps(1) infinite}"
FLOAT = (
    "@keyframes fl{0%{transform:translateY(0);opacity:0}15%{opacity:1}85%{opacity:1}100%{transform:translateY(-14px);opacity:0}}"
    ".fl{animation:fl 6s steps(14) infinite}.f1{animation-delay:-2s}.f2{animation-delay:-4s}"
)
FLICKER = (
    "@keyframes fk{0%,100%{opacity:1}30%{opacity:.75}55%{opacity:.95}80%{opacity:.7}}"
    ".fk{animation:fk 1.6s steps(1) infinite}"
)
GLOW = ("@keyframes gl{0%,100%{opacity:.45}50%{opacity:1}}.gl{animation:gl 3.5s ease-in-out infinite}"
        "@keyframes bob{0%,100%{transform:translateY(0)}50%{transform:translateY(-2px)}}.bob{animation:bob 4s steps(2) infinite}")
TW = "@keyframes tw{0%,100%{opacity:.25}50%{opacity:.9}}.tw{animation:tw 5s steps(4) infinite}.t2{animation-delay:-2.5s}"


def put(c: Canvas, x, y, grid: Grid | list[str]):
    rows = grid.rows() if isinstance(grid, Grid) else grid
    c.sprite(x, y, rows, CHAR_KEY)


def sky(c: Canvas, x0, y0, w, h):
    """Night gradient using ordered dithering between navy and indigo."""
    c.rect(x0, y0, w, h, "navy")
    for y in range(h):
        t = y / h
        for x in range(w):
            if (x * 7 + y * 3) % 8 < int(t * 6):
                pass
        if t > .45:
            c.rect(x0, y0 + y, w, 1, "navy2")
        if t > .8:
            c.rect(x0, y0 + y, w, 1, "#171C47")


def bookshelf(c: Canvas, x0, y0, w, rows=4, gap=15):
    spines = ["#4B3F72", "#2A6F75", "#8A6D2B", "#6B2333", "#BFAF8A", "#262B68", "#6F5FA0", "#3B2A20"]
    c.rect(x0 - 2, y0 - 2, w + 4, rows * gap + 3, "#2A1E1A")
    for r in range(rows):
        sy = y0 + r * gap
        c.rect(x0, sy, w, gap - 3, "#120E18")
        # violet under-shelf light (as in the photo)
        c.rect(x0, sy, w, 1, "#6A4C86")
        x, k = x0 + 1, r * 3
        while x < x0 + w - 2:
            bw = 2 + (k * 5) % 3
            bh = gap - 5 - (k * 7) % 4
            if x + bw > x0 + w - 1:
                break
            col = spines[(k * 3 + r) % len(spines)]
            c.rect(x, sy + gap - 3 - bh, bw, bh, col)
            if bw >= 3:
                c.rect(x + 1, sy + gap - 3 - bh + 2, 1, 1, "#C9A54C")
            x += bw + (1 if k % 4 == 3 else 0)
            k += 1
        c.rect(x0 - 2, sy + gap - 3, w + 4, 2, "#5A4030")
        c.rect(x0 - 2, sy + gap - 2, w + 4, 1, "#3B2A20")


def vine(c: Canvas, x0, y0, length):
    for i in range(length):
        x = x0 + (1 if (i // 4) % 2 else 0)
        c.px(x, y0 + i, "#2F5E4A")
        if i % 3 == 0:
            side = -1 if (i // 3) % 2 else 1
            c.rect(x + side * 2 if side > 0 else x - 3, y0 + i, 2, 2, "#4F8A63")
            c.px(x + side, y0 + i, "#2F5E4A")


def orb_lamp(c: Canvas, cx, base_y):
    c.begin("fk")
    c.ellipse_glow = None
    for r, col in ((9, "#3A2A3E"), (7, "#5A3E48"), (5, "#8A5E4A")):
        g = Grid(r * 2 + 1, r * 2 + 1)
        g.ellipse(r + .5, r + .5, r + .5, r + .5, "y")
        rows = [row.replace("y", "#") for row in g.rows()]
        c.sprite(cx - r, base_y - 6 - r, rows, {"#": col})
    c.end()
    g = Grid(7, 7); g.ellipse(3.5, 3.5, 3.6, 3.6, "y"); g.ellipse(3, 3, 1.6, 1.6, "Y")
    put(c, cx - 3, base_y - 9, g)
    c.rect(cx - 3, base_y - 2, 7, 2, "#5A4030"); c.rect(cx - 4, base_y, 9, 1, "#3B2A20")


def candle(c: Canvas, x, y):
    c.rect(x, y, 2, 5, "#E9DFC4"); c.rect(x + 1, y, 1, 5, "#BFAF8A")
    c.begin("fk"); c.px(x, y - 2, "#F3C969"); c.px(x, y - 1, "#FFF1C1"); c.px(x + 1, y - 1, "#F3C969"); c.end()
    c.rect(x - 1, y + 5, 4, 1, "#8A6D2B")


def runes(c: Canvas, pts):
    for i, (x, y, s, col) in enumerate(pts):
        c.begin(f"fl f{i % 3}" if i % 3 else "fl")
        c.text(x, y, s, col)
        c.end()


# ------------------------------------------------------------------ hero
def hero():
    c = Canvas(240, 96, 4, title="Maria Helena Souza, Application Developer and Software Engineer",
               desc="Pixel-art title screen: Helena, the Code Mage, casts a ring of code in a moonlit library "
                    "beside a glowing orb lamp and a violet-lit bookshelf.")
    c.css += [BLINK, BREATHE, FLOAT, FLICKER, GLOW, TW]
    c.frame(0, 0, 240, 96, fill="navy")
    sky(c, 4, 4, 232, 88)
    # stars
    c.begin("tw")
    for x, y in ((14, 10), (40, 7), (75, 12), (95, 22), (128, 8), (170, 9), (226, 14), (205, 82), (110, 86)):
        c.star(x, y, "lav2")
    c.end()
    c.begin("tw t2")
    for x, y in ((60, 18), (150, 6), (218, 7)):
        c.star(x, y, "lav", big=True)
    c.end()
    # moon window (arched) behind Helena
    win = Grid(26, 34)
    win.rect(0, 8, 25, 33, "R"); win.ellipse(13, 9, 13, 9, "R", where=lambda x, y: y < 9)
    win.rect(2, 9, 23, 33, "#1C2258"); win.ellipse(13, 10, 11, 8, "#1C2258", where=lambda x, y: y < 10)
    win.rect(12, 2, 13, 33, "R"); win.rect(2, 18, 23, 18, "R")
    win.ellipse(19, 8, 3.5, 3.5, "p"); win.ellipse(20.5, 7, 3, 3, "#1C2258")
    put(c, 40, 10, win)
    # bookshelf with violet light
    bookshelf(c, 8, 12, 24, rows=5, gap=15)
    vine(c, 10, 4, 34); vine(c, 26, 4, 22)
    # floor
    c.rect(4, 84, 232, 8, "#120E18"); c.rect(4, 84, 232, 1, "#2A1E1A")
    for x in range(6, 228, 12):
        c.rect(x, 86, 6, 1, "#1E1828")
    # side table with orb lamp (the warm lamp from the photo)
    c.rect(74, 72, 14, 2, "#5A4030"); c.rect(76, 74, 2, 10, "#3B2A20"); c.rect(84, 74, 2, 10, "#3B2A20")
    orb_lamp(c, 81, 72)
    candle(c, 75, 66)
    # Helena (casting)
    b, eo, ec = C.body("front", "cast")
    ring = Grid(44, 80); C.arcane_circle(ring, 7, 7)
    book = Grid(44, 80); C.grimoire_open(book, 30, 40)
    c.begin("br")
    put(c, 30, 8, b)
    c.begin("eo"); put(c, 30, 8, eo); c.end()
    c.begin("ec"); put(c, 30, 8, ec); c.end()
    c.end()
    c.begin("gl"); put(c, 30, 8, ring); c.end()
    c.begin("bob"); put(c, 30, 8, book); c.end()
    runes(c, [(66, 36, "<", "teal3"), (72, 30, "/>", "lav"), (20, 30, "+", "gold3")])
    # text panel
    px0 = 93
    c.frame(px0, 11, 141, 70, fill="#10143A")
    c.text(px0 + 8, 20, "HELENA'S QUEST", "lav")
    c.text(px0 + 8, 32, "MARIA HELENA SOUZA", "gold3", shadow="gold2")
    for x in range(px0 + 8, px0 + 133):
        c.px(x, 43, "gold2" if x % 2 else "gold")
    c.diamond(px0 + 70, 43, 2, "gold"); c.px(px0 + 70, 43, "teal3")
    c.text(px0 + 8, 49, "APPLICATION DEVELOPER", "parch")
    c.text(px0 + 8, 59, "SOFTWARE ENGINEER", "parch2")
    c.text(px0 + 8, 69, "THE CODE MAGE", "teal3")
    return c


# ------------------------------------------------------------------ portrait
def portrait():
    b, eo, ec = C.portrait_hd()
    c = Canvas(104, 128, 2, title="Animated pixel portrait of Helena, the Code Mage",
               desc="Anime-style pixel portrait: wavy shoulder-length dark-brown hair with caramel lights, almond "
                    "brown eyes, a calm smile, a high indigo collar, a violet mantle and a gold crescent clasp.")
    c.css += [BLINK, BREATHE, TW]
    c.rect(0, 0, 104, 128, "#1A1530")
    for i, col in enumerate(("#211A3C", "#2A2048", "#332656")):
        c.rect(78 + i * 6, 0, 26 - i * 6, 128, col)
    c.rect(4, 86, 18, 38, "#2A2040"); c.rect(4, 94, 12, 30, "#3A2A3E")   # warm lamp glow, as in the photo
    c.begin("tw"); c.star(16, 18, "lav", big=True); c.star(90, 26, "lav2"); c.star(84, 60, "lav2"); c.end()
    c.begin("br")
    put(c, 4, 6, b)
    c.begin("eo"); put(c, 4, 6, eo); c.end()
    c.begin("ec"); put(c, 4, 6, ec); c.end()
    c.end()
    c.rect(0, 0, 104, 4, "navy"); c.rect(0, 124, 104, 4, "navy"); c.rect(0, 0, 4, 128, "navy"); c.rect(100, 0, 4, 128, "navy")
    _border(c, 104, 128)
    return c


def _border(c: Canvas, w, h):
    c.rect(2, 0, w - 4, 1, "gold"); c.rect(2, h - 1, w - 4, 1, "gold2")
    c.rect(0, 2, 1, h - 4, "gold"); c.rect(w - 1, 2, 1, h - 4, "gold2")
    c.px(1, 1, "gold"); c.px(w - 2, 1, "gold"); c.px(1, h - 2, "gold2"); c.px(w - 2, h - 2, "gold2")
    c.rect(3, 3, w - 6, 1, "gold2"); c.rect(3, h - 4, w - 6, 1, "gold2")
    c.rect(3, 3, 1, h - 6, "gold2"); c.rect(w - 4, 3, 1, h - 6, "gold2")
    for (x, y) in ((3, 3), (w - 6, 3), (3, h - 6), (w - 6, h - 6)):
        c.rect(x, y, 3, 3, "gold"); c.px(x + 1, y + 1, "gold3")


# ------------------------------------------------------------------ character sheet
def character_sheet():
    c = Canvas(270, 160, 4, title="Character sheet: Helena, the Code Mage",
               desc="Reference sheet locking the character design: high-resolution portrait, full body in front, "
                    "three-quarter, side and back views, a casting pose with the arcane circle and grimoire, "
                    "accessory studies and the colour palette.")
    c.css += [BLINK, GLOW]
    c.frame(0, 0, 270, 160, fill="navy")
    c.text(8, 8, "HELENA", "gold3", shadow="gold2")
    c.text(8 + text_width("HELENA "), 8, "THE CODE MAGE", "lav")
    c.text(262 - text_width("ARCANE ENGINEER"), 8, "ARCANE ENGINEER", "parch2")
    # portrait panel (portrait is drawn at 2x density, as JRPG dialogue portraits are)
    b, eo, ec = C.portrait_hd()
    c.rect(8, 19, 50, 62, "gold2"); c.rect(9, 20, 48, 60, "#1A1530")
    c.begin("", 'transform="translate(9 20) scale(0.5)"')
    put(c, 0, 0, b)
    c.begin("eo"); put(c, 0, 0, eo); c.end(); c.begin("ec"); put(c, 0, 0, ec); c.end()
    c.end()
    c.text(8, 85, "PORTRAIT", "lav")
    # turnaround and casting
    views = [("front", "hold", "FRONT"), ("three_quarter", "hold", "3/4"), ("side", "hold", "SIDE"),
             ("back", "hold", "BACK"), ("front", "cast", "CAST")]
    for i, (v, p, label) in enumerate(views):
        x = 62 + i * 40
        bb, o, e = C.body(v, p)
        put(c, x, 18, [r[2:42] for r in bb.rows()])
        if v != "back":
            put(c, x, 18, [r[2:42] for r in o.rows()])
        if p == "cast":
            ring = Grid(44, 80); C.arcane_circle(ring, 7, 7)
            book = Grid(44, 80); C.grimoire_open(book, 28, 40)
            c.begin("gl"); put(c, x, 18, [r[2:42] for r in ring.rows()]); c.end()
            put(c, x, 18, [r[2:42] for r in book.rows()])
        c.text_center(x + 20, 100, label, "lav")
    # accessory studies
    c.text(8, 112, "ARTEFACTS", "lav")
    st = Grid(14, 40); C._staff(st, 6, 0, 40)
    put(c, 10, 120, st.rows()[:34])
    gr = Grid(16, 14)
    gr.stamp(0, 0, [
        " UUUUUUUUUUUU  ",
        "UOOOOOOOOOOOOU ",
        "UOgOOOOOOOOgOUp",
        "UOOOOMOOOMOOOUp",
        "UOOOMOOMOOMOOUp",
        "UOOMOOOMOOOMOUp",
        "UOOOMOMOOOMOOUp",
        "UOOOOMOOOMOOOUp",
        "UOgOOOOOOOOgOUp",
        "UOOOOOOOOOOOOUP",
        " UUUUUUUUUUUUP ",
    ])
    put(c, 28, 124, gr)
    pd = Grid(8, 10); pd.stamp(0, 0, ["d    d", " d  d ", "  dd  ", "  MM  ", " MZMM ", " MMMQ ", "  MQ  ", "   Q  "])
    put(c, 50, 124, pd)
    circ = Grid(20, 20); C.arcane_circle(circ, 10, 10, 8)
    put(c, 62, 120, circ)
    # palette
    c.text(92, 112, "PALETTE", "lav")
    sw = ["#101426", "#292044", "#624589", "#AA8DCC", "#D4B477", "#69B6B1", "#3A2117", "#8C522B", "#F1C6A8", "#6A3A1F"]
    for i, col in enumerate(sw):
        c.rect(92 + i * 11, 122, 9, 9, "gold2"); c.rect(93 + i * 11, 123, 7, 7, col)
    c.text(92, 136, "MAGIC   HAIR SKIN EYES", "parch2") if False else None
    # locked traits
    c.text(200, 112, "LOCKED", "lav")
    for i, t in enumerate(("WAVY HAIR", "DARK BROWN", "BROWN EYES", "NO HAT")):
        c.text(200, 121 + i * 9, t, "parch2")
    return c


# ------------------------------------------------------------------ workstation (animated, 2x density)
WS_CSS = (
    # screen light on her face: a slow, soft pulse
    "@keyframes sg{0%,100%{opacity:.16}40%{opacity:.30}70%{opacity:.22}}.sg{animation:sg 4.5s ease-in-out infinite}"
    # coffee steam: three wisps rising and fading
    "@keyframes st{0%{transform:translateY(0);opacity:0}20%{opacity:.85}100%{transform:translateY(-14px);opacity:0}}"
    ".st{animation:st 3.6s steps(7) infinite}.s2{animation-delay:-1.2s}.s3{animation-delay:-2.4s}"
    # lantern: irregular, gentle flicker
    "@keyframes lf{0%,100%{opacity:1}18%{opacity:.82}22%{opacity:.95}47%{opacity:.88}63%{opacity:1}81%{opacity:.78}86%{opacity:.93}}"
    ".lf{animation:lf 2.3s steps(1) infinite}"
    "@keyframes fa{0%,49%{opacity:1}50%,100%{opacity:0}}@keyframes fb{0%,49%{opacity:0}50%,100%{opacity:1}}"
    ".fa{animation:fa .9s steps(1) infinite}.fb{opacity:0;animation:fb .9s steps(1) infinite}"
    # stars
    "@keyframes sw{0%,100%{opacity:.25}50%{opacity:1}}.sw{animation:sw 3.2s steps(3) infinite}"
    ".w1{animation-delay:-.8s}.w2{animation-delay:-1.6s}.w3{animation-delay:-2.4s}"
    # cat: slow breathing, an ear twitch now and then, tail tip
    "@keyframes cb{0%,100%{transform:translateY(0)}50%{transform:translateY(-1px)}}.cb{animation:cb 3.8s steps(1) infinite}"
    "@keyframes ea{0%,88%{opacity:1}89%,92%{opacity:0}93%,100%{opacity:1}}"
    "@keyframes eb{0%,88%{opacity:0}89%,92%{opacity:1}93%,100%{opacity:0}}"
    ".ea{animation:ea 6.5s steps(1) infinite}.eb{opacity:0;animation:eb 6.5s steps(1) infinite}"
    "@keyframes ta{0%,60%{opacity:1}61%,80%{opacity:0}81%,100%{opacity:1}}"
    "@keyframes tb{0%,60%{opacity:0}61%,80%{opacity:1}81%,100%{opacity:0}}"
    ".ta{animation:ta 5s steps(1) infinite}.tb{opacity:0;animation:tb 5s steps(1) infinite}"
    # holographic code panels drift
    "@keyframes hp{0%,100%{transform:translateY(0)}50%{transform:translateY(-3px)}}.hp{animation:hp 5s steps(3) infinite}"
    "@keyframes lg{0%,100%{opacity:.7}50%{opacity:1}}.lg{animation:lg 3s ease-in-out infinite}"
)


def _disc(c: Canvas, cx, cy, r, col):
    g = Grid(int(r * 2) + 2, int(r * 2) + 2)
    g.ellipse(r + 1, r + 1, r, r, "#")
    c.sprite(int(cx - r - 1), int(cy - r - 1), g.rows(), {"#": col})


def _shelf2(c: Canvas, x0, y0, w, rows, gap):
    spines = ["#4B3F72", "#2A6F75", "#8A6D2B", "#6B2333", "#BFAF8A", "#292044", "#7E5BAA", "#3B2A20", "#5A3E78"]
    c.rect(x0 - 4, y0 - 4, w + 8, rows * gap + 6, "#24191A")
    for r in range(rows):
        sy = y0 + r * gap
        c.rect(x0, sy, w, gap - 5, "#100C17")
        c.rect(x0, sy, w, 2, "#7A55A6"); c.rect(x0, sy + 2, w, 1, "#4A3470")   # violet shelf light
        x, k = x0 + 2, r * 5
        while x < x0 + w - 4:
            bw = 4 + (k * 5) % 5
            bh = gap - 10 - (k * 7) % 7
            if x + bw > x0 + w - 2:
                break
            col = spines[(k * 3 + r) % len(spines)]
            c.rect(x, sy + gap - 5 - bh, bw, bh, col)
            c.rect(x, sy + gap - 5 - bh, 1, bh, "#00000000" if False else col)
            c.rect(x + bw - 1, sy + gap - 5 - bh, 1, bh, "#15111F")
            if bw >= 6:
                c.rect(x + 2, sy + gap - 5 - bh + 3, bw - 4, 1, "#D4B477")
                c.rect(x + 2, sy + gap - 9, bw - 4, 1, "#D4B477")
            x += bw + (2 if k % 5 == 4 else 0)
            k += 1
        c.rect(x0 - 4, sy + gap - 5, w + 8, 3, "#6A4A34"); c.rect(x0 - 4, sy + gap - 2, w + 8, 2, "#3B2A20")


def _vine2(c: Canvas, x0, y0, length, flip=1):
    for i in range(length):
        x = x0 + flip * round(2 * __import__("math").sin(i / 6))
        c.rect(x, y0 + i, 1, 1, "#2F5E4A")
        if i % 6 == 0:
            side = 1 if (i // 6) % 2 else -1
            lx = x + (2 if side > 0 else -6)
            c.rect(lx, y0 + i - 1, 4, 3, "#4F8A63"); c.rect(lx + (3 if side > 0 else 0), y0 + i, 1, 1, "#7FB27A")
            c.rect(lx + 1, y0 + i + 1, 2, 1, "#2F5E4A")


def workstation():
    W2, H2 = 384, 214
    c = Canvas(W2, H2, 2, title="Helena at her enchanted workstation",
               desc="Animated pixel-art scene: Helena, the Code Mage, works at a laptop marked with a </> sigil in a "
                    "violet-lit library at night. Light from the screen softly reflects on her face, she blinks, steam "
                    "rises from a crescent-moon coffee mug, the lantern beside her flickers, stars twinkle outside the "
                    "arched window and a black cat sleeps on the desk, breathing and twitching an ear.")
    c.css += [BLINK, WS_CSS]
    # wall with a soft vertical gradient
    for i, col in enumerate(("#120F22", "#16122A", "#1A1532", "#1E1838")):
        c.rect(0, i * 45, W2, H2 - i * 45, col)
    # warm lantern light on the wall (flickers with the flame)
    c.begin("lf")
    for r, col in ((46, "#241B30"), (34, "#2E2132"), (22, "#3D2A33")):
        _disc(c, 52, 78, r, col)
    c.end()
    # bookshelf
    _shelf2(c, 92, 14, 150, 5, 28)
    # arched window with night sky, moon, stars and a distant castle
    wx, wy, ww, wh = 262, 14, 96, 124
    win = Grid(ww, wh)
    win.rect(0, 30, ww - 1, wh - 1, "A"); win.ellipse(ww / 2, 32, ww / 2, 32, "A", where=lambda x, y: y < 32)
    win.rect(5, 32, ww - 6, wh - 6, "R"); win.ellipse(ww / 2, 33, ww / 2 - 5, 28, "R", where=lambda x, y: y < 33)
    sky = Grid(ww, wh)
    for y in range(wh):
        for x in range(ww):
            if win.get(x, y) == "R":
                sky.set(x, y, "n" if y < 50 else ("N" if y < 85 else "v"))
    c.sprite(wx, wy, win.rows(), {"A": "#3B2A20"})
    c.sprite(wx, wy, sky.rows(), {"n": "#151A44", "N": "#1F2358", "v": "#2B2463"})
    _disc(c, wx + 66, wy + 30, 9, "#E9D9F5"); _disc(c, wx + 71, wy + 26, 8, "#151A44")   # crescent moon
    # castle silhouette with lit windows
    sil = [(0, 100), (14, 96), (22, 88), (26, 70), (30, 88), (40, 92), (46, 80), (52, 92), (62, 86), (66, 66), (70, 86),
           (80, 94), (ww, 98), (ww, wh), (0, wh)]
    sg = Grid(ww, wh); sg.poly(sil, "#")
    sg2 = Grid(ww, wh)
    for y in range(wh):
        for x in range(ww):
            if sg.get(x, y) == "#" and win.get(x, y) == "R":
                sg2.set(x, y, "#")
    c.sprite(wx, wy, sg2.rows(), {"#": "#0E0B1C"})
    for (x, y) in ((26, 80), (45, 88), (66, 76), (67, 82), (18, 100), (82, 102), (55, 96)):
        c.rect(wx + x, wy + y, 1, 2, "#F3C969")
    # window mullions
    c.rect(wx + ww // 2 - 1, wy + 6, 3, wh - 10, "#3B2A20"); c.rect(wx + 5, wy + 62, ww - 10, 3, "#3B2A20")
    # stars, in four twinkle groups
    stars = [(14, 40), (30, 22), (44, 12), (54, 34), (82, 48), (20, 56), (38, 50), (60, 54), (76, 14), (88, 70), (12, 74), (70, 40)]
    for gi in range(4):
        c.begin("sw" + (f" w{gi}" if gi else ""))
        for j, (x, y) in enumerate(stars):
            if j % 4 == gi:
                c.rect(wx + x, wy + y, 1, 1, "#F7F3FB")
                if j % 3 == 0:
                    c.rect(wx + x - 1, wy + y, 3, 1, "#AA8DCC"); c.rect(wx + x, wy + y - 1, 1, 3, "#AA8DCC")
                    c.rect(wx + x, wy + y, 1, 1, "#F7F3FB")
        c.end()
    # vines
    _vine2(c, 8, 0, 70); _vine2(c, 30, 0, 44, -1); _vine2(c, 368, 0, 120, -1); _vine2(c, 252, 0, 40)
    # hanging lantern
    c.rect(51, 0, 2, 52, "#3B2A20")
    lan = [
        "    oooo    ",
        "   oggggo   ",
        "  oddddddo  ",
        " oooooooooo ",
        " odyyyyyydo ",
        " odyyyyyydo ",
        " odyyYYyydo ",
        " odyyYYyydo ",
        " odyyyyyydo ",
        " odyyyyyydo ",
        " oooooooooo ",
        "  oddddddo  ",
        "   oooooo   ",
    ]
    key = {"o": "#15111F", "g": "#D4B477", "d": "#9C7F45", "y": "#F3C969", "Y": "#FFF1C1"}
    big = ["".join(ch * 2 for ch in r) for r in lan for _ in (0, 1)]
    c.sprite(40, 52, big, key)
    c.begin("fa"); c.rect(50, 64, 3, 6, "#FFF8E0"); c.end()
    c.begin("fb"); c.rect(52, 66, 3, 5, "#FFF8E0"); c.end()
    # holographic code panels near the window
    for (hx, hy, n, d) in ((292, 70, 4, ""), (232, 48, 3, " d2")):
        c.begin("hp" + d)
        c.rect(hx, hy, 44, 26, "#1C4A55"); c.rect(hx, hy, 44, 1, "#ADE3DE"); c.rect(hx, hy + 25, 44, 1, "#3F7F7B")
        for i in range(n):
            c.rect(hx + 4 + (i % 2) * 4, hy + 5 + i * 5, 20 + (i * 7) % 14, 2, "#69B6B1" if i % 2 else "#ADE3DE")
        c.end()
    # chair back
    ch = Grid(84, 110); ch.ellipse(42, 30, 40, 30, "#", where=lambda x, y: y < 30); ch.rect(2, 30, 81, 109, "#")
    c.sprite(118, 84, ch.rows(), {"#": "#3A3550"})
    ch2 = Grid(84, 110); ch2.ellipse(42, 30, 36, 26, "#", where=lambda x, y: y < 30); ch2.rect(6, 30, 77, 109, "#")
    c.sprite(118, 84, ch2.rows(), {"#": "#4A4562"})
    # Helena (HD portrait grid, same density as the scene)
    b, eo, ec = C.portrait_hd()
    rows = b.rows()[:112]
    hx, hy = 112, 74
    put(c, hx, hy, rows)
    c.begin("eo"); put(c, hx, hy, eo.rows()[:112]); c.end()
    c.begin("ec"); put(c, hx, hy, ec.rows()[:112]); c.end()
    # screen light reflecting on her face (right side, toward the laptop)
    glow = []
    for y, r in enumerate(rows):
        glow.append("".join("#" if ch_ in "sSxzbm" and x >= 44 else " " for x, ch_ in enumerate(r)))
    c.begin("sg"); c.sprite(hx, hy, glow, {"#": "#C8D8FF"}); c.end()
    # desk
    c.rect(0, 182, W2, 6, "#6A4A34"); c.rect(0, 182, W2, 1, "#8A6448"); c.rect(0, 188, W2, 52, "#3B2A20")
    for x in range(0, W2, 24):
        c.rect(x, 192, 14, 1, "#4A3528")
    # laptop: lid seen from behind, glowing sigil
    c.rect(226, 120, 92, 60, "#2A2048"); c.rect(228, 122, 88, 56, "#3E2B5E")
    c.rect(226, 120, 92, 1, "#AA8DCC"); c.rect(226, 120, 1, 60, "#8467AE")
    c.begin("lg")
    c.text(272 - text_width("</>", 2) // 2, 143, "</>", "#C9B3EC", scale=2)
    c.end()
    c.rect(214, 178, 116, 5, "#4A3C66"); c.rect(214, 178, 116, 1, "#8467AE")
    # her hand on the keyboard, sleeve leading in
    c.rect(200, 170, 18, 10, "#624589"); c.rect(200, 170, 18, 1, "#D4B477")
    c.rect(216, 174, 8, 5, "#F1C6A8"); c.rect(216, 178, 8, 1, "#DCA386")
    # books on the desk
    for i, (col, w) in enumerate((("#6B2333", 40), ("#292044", 36), ("#2A6F75", 32))):
        c.rect(334 + i * 2, 176 - i * 5, w, 5, col); c.rect(334 + i * 2, 176 - i * 5, w, 1, "#C5B596")
    # coffee mug with a crescent, steam
    c.rect(4, 172, 44, 10, "#4B3F72"); c.rect(4, 172, 44, 1, "#8467AE")   # book under the mug
    c.rect(12, 150, 22, 22, "#624589"); c.rect(12, 150, 22, 2, "#8467AE"); c.rect(14, 152, 18, 2, "#3A2117")
    c.rect(34, 155, 5, 2, "#624589"); c.rect(38, 157, 2, 8, "#624589"); c.rect(34, 165, 5, 2, "#624589")
    _disc(c, 23, 161, 5, "#D4B477"); _disc(c, 25, 159.5, 4.5, "#624589")
    for i, (sx, d) in enumerate(((18, ""), (23, " s2"), (28, " s3"))):
        c.begin("st" + d)
        for k in range(8):
            c.rect(sx + round(1.5 * __import__("math").sin(k / 1.5 + i)), 146 - k * 2, 1, 2, "#C9BEDF")
        c.end()
    # black cat sleeping on the desk
    cat = Grid(72, 36)
    cat.ellipse(40, 24, 28, 11, "k")            # curled body
    cat.ellipse(14, 23, 11, 9.5, "k")           # head resting on the paws
    cat.ellipse(20, 31, 7, 3, "k")              # paws
    # rim light along the top of the back and head (violet room light)
    for x in range(72):
        for y in range(36):
            if cat.get(x, y) == "k":
                cat.set(x, y, "K"); break
    for x in range(72):
        for y in range(36):
            if cat.get(x, y) == "K":
                if cat.get(x, y + 1) == "k" and x % 3 == 0:
                    cat.set(x, y + 1, "K")
                break
    cat.pts("g", [(8, 23), (9, 24), (10, 24), (11, 23), (16, 23), (17, 24), (18, 24), (19, 23)])   # closed eyes
    cat.pts("p", [(13, 26), (14, 26)])
    cat.pts("K", [(17, 31), (20, 31), (23, 31)])  # toe gaps
    keyc = {"k": "#2A2338", "K": "#6A5C8E", "g": "#E2C47E", "p": "#C98C7A"}
    c.begin("cb"); c.sprite(54, 148, cat.rows(), keyc); c.end()
    ears_up = ["  K         K   ", " kK        Kk   ", " kkK      Kkk   ", "kkkk      kkkk  ", "kkkkk    kkkkk  "]
    ears_tw = ["  K             ", " kK             ", " kkK       KKk  ", "kkkk      kkkkk ", "kkkkk    kkkkk  "]
    c.begin("ea"); c.sprite(59, 158, ears_up, keyc); c.end()
    c.begin("eb"); c.sprite(59, 158, ears_tw, keyc); c.end()
    # tail wrapped in front of the body; the tip lifts now and then
    tail = Grid(72, 40)
    for x in range(24, 66):
        tail.set(x, 34, "k"); tail.set(x, 35, "k")
        if x % 4 == 0:
            tail.set(x, 34, "K")
    c.sprite(54, 148, tail.rows(), keyc)
    c.begin("ta"); c.sprite(54, 148, ["".ljust(66) + "kk", "".ljust(65) + "kk", "".ljust(64) + "kk"][::-1], keyc) if False else c.sprite(118, 179, ["kk", "kk"], keyc); c.end()
    c.begin("tb"); c.sprite(118, 175, ["  K", " kk", "kk ", "kk "], keyc); c.end()
    # frame
    _border(c, W2, H2)
    return c
