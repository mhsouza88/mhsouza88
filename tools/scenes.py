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


# ------------------------------------------------------------------ workstation
def workstation():
    c = Canvas(200, 84, 4, title="Helena at her enchanted workstation",
               desc="Helena, seen from behind, works at a desk under a floating crystal screen of code, with an "
                    "orb lamp, a candle, a plant and a stack of books.")
    c.css += [FLICKER, GLOW, FLOAT, TW]
    c.frame(0, 0, 200, 84, fill="navy")
    sky(c, 4, 4, 192, 76)
    bookshelf(c, 150, 10, 40, rows=4, gap=15)
    vine(c, 154, 4, 26)
    # floating crystal screen
    c.rect(58, 10, 84, 44, "gold2"); c.rect(59, 11, 82, 42, "#0B1A2E")
    c.rect(58, 10, 84, 1, "gold"); c.rect(58, 10, 1, 44, "gold")
    lines = [(4, 18, "teal"), (8, 30, "lav"), (8, 24, "gold"), (12, 20, "teal3"), (8, 34, "lav2"),
             (4, 10, "teal"), (4, 26, "lav"), (8, 16, "gold"), (8, 30, "teal3")]
    for i, (ind, ln, col) in enumerate(lines):
        c.rect(63 + ind, 15 + i * 4, ln, 2, col)
    c.begin("gl"); c.rect(63 + 8 + 30 + 2, 15 + 8 * 4, 2, 2, "white"); c.end()  # cursor
    c.diamond(100, 58, 2, "teal2"); c.begin("gl"); c.diamond(100, 58, 1, "teal3"); c.end()
    runes(c, [(48, 30, "{", "teal3") if False else (48, 30, "+", "teal3"), (146, 40, "<", "lav"), (52, 48, "/", "gold3")])
    # desk
    c.rect(30, 62, 140, 4, "#5A4030"); c.rect(30, 66, 140, 2, "#3B2A20")
    c.rect(36, 68, 4, 12, "#3B2A20"); c.rect(160, 68, 4, 12, "#3B2A20")
    # books, plant, lamp, candle on the desk
    for i, col in enumerate(("#6B2333", "#2A6F75", "#4B3F72")):
        c.rect(36 + i, 58 - i * 3, 18 - i * 2, 3, col); c.rect(36 + i, 58 - i * 3, 18 - i * 2, 1, "#BFAF8A")
    c.rect(152, 54, 8, 8, "#8A5E4A"); c.rect(152, 54, 8, 1, "#B97D6C")
    for x, y in ((150, 50), (154, 47), (158, 50), (156, 44), (151, 46), (160, 46)):
        c.rect(x, y, 3, 3, "#4F8A63"); c.px(x + 1, y + 2, "#2F5E4A")
    orb_lamp(c, 140, 62)
    candle(c, 60, 56)
    # Helena from behind, seated
    b, _, _ = C.body("back", "seated")
    crop = b.rows()[:46]
    put(c, 78, 30, crop)
    book = Grid(44, 80); C.grimoire_open(book, 0, 0)
    c.begin("bob"); put(c, 120, 44, book.rows()[:8]); c.end()
    c.rect(84, 76, 32, 4, "#3B2A20")  # chair
    c.rect(4, 80, 192, 0, "navy")
    return c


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
