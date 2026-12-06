"""Helena, the Code Mage: locked character design.

Reference: the photo Helena approved (Dec 2026). Locked traits:
- dark-brown, shoulder-length hair, centre part, soft layers that flick
  outward at the ends, warm caramel lights
- fair, warm skin; soft rounded face with full cheeks; defined dark brows
- brown eyes, no glasses; calm closed-mouth smile
- dark crew-neck top under a midnight-indigo robe and violet cloak with
  antique-gold trim; teal crystal pendant
"""
from __future__ import annotations
import math
from painter import Grid

W, H = 48, 60
CX = 24


def hairline(x):
    dx = abs(x + .5 - CX)
    return 15.5 + 0.13 * dx * dx


def portrait_front() -> tuple[Grid, Grid, Grid]:
    """Returns (base, eyes_open, eyes_closed). Face axis between x=23 and x=24.

    Matches Helena's character sheet: voluminous wavy dark-brown hair with
    caramel lights and a slightly off-centre part, almond brown eyes, high
    indigo collar, violet mantle with gold trim and a gold crescent clasp.
    """
    import math
    g = Grid(W, H)
    M = lambda pts: [(47 - x, y) for x, y in pts]
    part = 21  # slightly off-centre part (her left)

    # --- back hair: wide, wavy silhouette with curled ends
    for y in range(4, H):
        for x in range(W):
            dx = x + .5 - 24
            if y < 21:
                inside = (dx / 16.3) ** 2 + ((y + .5 - 21) / 16.5) ** 2 <= 1
            else:
                hw = 16.3 + 0.9 * math.sin(y / 2.7) + (y - 21) * 0.05
                bottom = 49.5 + 1.6 * math.sin((x + 1) / 2.3)
                inside = abs(dx) <= hw and y + .5 <= bottom
            if inside:
                g.set(x, y, "h")
    # --- mantle and collar
    g.poly([(0, 60), (1, 53), (6, 47.5), (15, 44.5), (33, 44.5), (42, 47.5), (47, 53), (48, 60)], "v")
    for x in range(W):  # folds: soft diagonal bands of light and shade
        for y in range(45, 60):
            if g.get(x, y) == "v":
                k = (x + (y - 45) // 2 * (1 if x < 24 else -1)) % 7
                g.set(x, y, "V" if k == 0 else ("u" if k in (3, 4) else "v"))
    g.recolor("v", "u", lambda x, y: x > 39 and (x + y) % 2 == 0)
    for x in range(W):
        if g.get(x, 56) in "vVu":
            g.set(x, 56, "g" if x % 4 else "G"); g.set(x, 57, "d")
    for x in range(W):
        for y in range(58, 60):
            if g.get(x, y) in "vVu":
                g.set(x, y, "r")
    # high collar
    g.poly([(17, 38), (30, 38), (31.5, 46), (16.5, 46)], "n")
    g.rect(17, 38, 30, 38, "g"); g.rect(18, 39, 29, 39, "N")
    g.pts("d", [(23, 40), (24, 40), (23, 41), (24, 41), (23, 42), (24, 42)])  # centre seam
    # crescent clasp + amethyst drop
    g.stamp(21, 44, [" GGg ", "Gd   ", "g    ", "gd   ", " ddd "])
    g.pts("g", [(25, 45), (25, 47)])
    g.stamp(23, 49, [" M", "QZM"[:2] + "", ""]) if False else g.pts("M", [(24, 49), (24, 50)])
    g.pts("Z", [(24, 49)]); g.pts("Q", [(24, 51)])
    # --- neck
    g.rect(20, 34, 27, 38, "S"); g.row(37, 20, "zzSSSSzz")
    # --- face
    for y in range(H):
        for x in range(W):
            dx, dy = abs(x + .5 - 24) / 12.0, (y + .5 - 26.0) / 12.2
            pw = 2.0 if dy < 0 else 2.5
            if dx ** pw + abs(dy) ** pw <= 1:
                g.set(x, y, "s")
    g.recolor("s", "S", lambda x, y: (x >= 33 and y >= 21) or (x >= 31 and y >= 33) or y >= 36)
    g.recolor("s", "S", lambda x, y: x <= 13 and y >= 30)
    g.outline("sSxz", "m", " h")
    # --- hair cap: off-centre part sweeping to both sides
    def hairline(x):
        d = x + .5 - part - .5
        return 14.0 + (0.11 if d < 0 else 0.075) * d * d
    for y in range(3, 31):
        for x in range(W):
            if (x + .5 - 24) ** 2 / 16.6 ** 2 + (y + .5 - 20.5) ** 2 / 16.6 ** 2 <= 1 and y + .5 < hairline(x):
                g.set(x, y, "H")
    # wavy curtains framing the face
    for y in range(14, 52):
        wave = 1.5 * math.sin(y / 2.4)
        inner_l = 13.4 + wave + (max(0, y - 36) * 0.25)
        inner_r = 34.6 + wave * .8 - (max(0, y - 36) * 0.25) - (0.6 if y < 26 else 0)
        for x in range(W):
            if g.get(x, y) == "h" or (x + .5 <= inner_l and g.get(x, y) not in " ") or (x + .5 >= inner_r and g.get(x, y) not in " "):
                if x + .5 <= inner_l or x + .5 >= inner_r:
                    if g.get(x, y) in "hsSmz" or (g.get(x, y) in "vVuGgdn" and y < 50):
                        g.set(x, y, "H")
    # part line
    for y in range(5, 14):
        g.set(part, y, "h")
    # strands that follow the waves, with caramel lights
    def strand(x_at, y0, y1, col):
        for y in range(y0, y1):
            x = round(x_at(y))
            if g.get(x, y) in "Hh":
                g.set(x, y, col)
    for side in (-1, 1):
        base = (lambda y: 24 + side * (14.5 + 1.5 * math.sin(y / 2.4)))
        strand(lambda y, b=base: b(y) - side * 0.0, 18, 50, "J")
        strand(lambda y, b=base: b(y) + side * 2.0, 16, 49, "j")
        strand(lambda y, b=base: b(y) + side * 1.0, 26, 47, "X" if side < 0 else "J")
        strand(lambda y, b=base: b(y) - side * 1.3, 30, 50, "j")
    # crown shine sweeping from the part
    for i in range(9):
        g.set(part - 1 - i, 8 + i // 2 + (i // 4), "X" if i < 5 else "J")
        g.set(part + 2 + i, 7 + i // 2 + (i // 5), "J" if i < 6 else "j")
    for i in range(6):
        g.set(part - 2 - i, 10 + i // 2 + (i // 3), "J")
        g.set(part + 3 + i, 10 + i // 2, "j")
    # deep tone under the layers and along the face
    g.recolor("H", "h", lambda x, y: y >= 48 or (abs(x + .5 - 24) in (10.5, 11.5) and 24 <= y <= 40))
    # curled ends
    g.pts("H", [(6, 50), (5, 49), (41, 50), (42, 49)])
    g.pts("J", [(7, 49), (40, 49), (10, 48), (37, 48)])
    # violet rim light on the right edge
    for y in range(6, 51):
        for x in range(W - 1, 0, -1):
            if g.get(x, y) in "hHjJX":
                g.set(x, y, "q"); break
    g.outline("hHjJXq", "K", " ")
    # --- brows, nose, mouth, blush
    brow = [(15, 20), (16, 20), (17, 20), (18, 20), (19, 20), (14, 21), (15, 21), (19, 21), (20, 21), (21, 21)]
    g.pts("B", brow); g.pts("B", M(brow))
    g.pts("S", [(24, 27), (24, 28), (24, 29), (24, 30)])
    g.pts("z", [(22, 32), (25, 32)]); g.pts("S", [(23, 32), (24, 31)]); g.pts("x", [(23, 31)])
    g.row(35, 21, "L    L"); g.row(35, 22, "llll"); g.row(36, 22, "LLLL")
    g.pts("S", [(20, 34), (27, 34)])
    g.pts("b", [(16, 32), (17, 32), (18, 32), (29, 32), (30, 32), (31, 32)])

    eo, ec = Grid(W, H), Grid(W, H)
    eye = [            # almond shape, outer corner lifted (left eye)
        "   eeeee",
        " eeeeeee",
        "e Wiweie",
        "  WiIIiW",
        "   mmmm ",
    ]
    eo.stamp(13, 23, eye)
    eo.stamp(27, 23, [r[::-1] for r in eye])
    eo.set(31, 25, "e"); eo.set(30, 25, "i"); eo.set(29, 25, "w") if False else None
    closed = ["        ", "        ", " eeeeeee", "   mmmm ", "        "]
    ec.stamp(13, 23, closed)
    ec.stamp(27, 23, [r[::-1] for r in closed])
    return g, eo, ec


# ---------------------------------------------------------------- full body
BW, BH = 44, 80
CODE_GLYPH = [  # tiny "</>" for the tabard and the grimoire
    "     g   ",
    " g  g  g ",
    "g   g   g",
    " g g   g ",
    "   g     ",
]


def _staff(g: Grid, x: int, top: int, bottom: int):
    for y in range(top + 8, bottom):
        g.set(x, y, "g"); g.set(x + 1, y, "d")
    for y in (top + 14, top + 30, bottom - 6):
        g.pts("G", [(x - 1, y), (x + 2, y)])
    # ring with an amethyst crystal (geometric rings around the crystal)
    cx, cy = x + .5, top + 4.5
    for yy in range(top, top + 10):
        for xx in range(x - 5, x + 7):
            d = (xx + .5 - cx - .5) ** 2 + (yy + .5 - cy - .5) ** 2
            if 13 <= d <= 22:
                g.set(xx, yy, "g" if yy < cy else "d")
    g.stamp(x - 1, top + 2, [" Z  ", "ZMM ", "MMQ ", " Q  "])
    g.pts("G", [(x - 4, top + 1), (x + 5, top + 8)])


def body(view: str = "front", pose: str = "hold") -> tuple[Grid, Grid, Grid]:
    """Full-body sprite. view: front | three_quarter | side | back. pose: hold | cast | seated.

    Returns (base, eyes_open, eyes_closed). Eyes are separate layers so they can blink.
    """
    g, eo, ec = Grid(BW, BH), Grid(BW, BH), Grid(BW, BH)
    s = {"front": 0, "three_quarter": 1, "side": 2, "back": 0}[view]
    back = view == "back"
    C = 22
    nr = (0, 1, 3)[s]
    fx = C + (0, 1.5, 2.5)[s]
    if pose != "seated":
        g.ellipse(C, 77.5, 13, 1.6, "c")
    # hood hanging behind the head
    g.poly([(11 + nr, 11), (33 - nr, 11), (35 - nr, 26), (9 + nr, 26)], "u")
    # cloak (behind) and robe
    g.poly([(13 + nr, 22), (31 - nr, 22), (37 - nr, 76), (7 + nr + s, 76)], "R")
    g.poly([(14 + nr, 21), (30 - nr, 21), (29 - nr, 34), (34 - nr, 74), (10 + nr + s, 74), (15 + nr, 34)], "r")
    g.recolor("r", "R", lambda x, y: x >= 29 - nr + (y - 21) * 5 / 53 - 3 and y > 34)
    # layered hem
    for x in range(BW):
        for y in (72, 73):
            if g.get(x, y) in "rR":
                g.set(x, y, "g" if y == 72 and x % 3 else "d")
    tx = C + (0, 3, 6)[s]
    if not back:
        # front tabard with the </> sigil
        g.poly([(tx - 4 + s, 35), (tx + 4 - s // 2, 35), (tx + 6 - s, 64), (tx + 0.5, 70), (tx - 6 + s * 2, 64)], "v")
        g.outline("v", "g", "rR")
        if s < 2:
            g.stamp(tx - 4, 47, CODE_GLYPH)
            for y in (40, 58):
                g.pts("g", [(tx, y), (tx - 1, y + 1), (tx + 1, y + 1), (tx, y + 2)])
    # belt with buckle, pouch and amethyst orb
    for x in range(BW):
        if g.get(x, 34) in "rRvg" or g.get(x, 33) in "rRvg":
            g.set(x, 33, "U"); g.set(x, 34, "O")
    if not back:
        g.rect(tx - 1, 33, tx + 1, 34, "g")
        px = 13 + s * 2
        g.rect(px, 36, px + 4, 41, "O"); g.rect(px, 36, px + 4, 37, "U"); g.set(px + 2, 38, "g")
        g.pts("M", [(px + 6, 39), (px + 6, 40)]); g.set(px + 6, 38, "d"); g.set(px + 7, 39, "Z")
    # boots
    if s < 2:
        for bx in (16 + s, 24 + s):
            g.rect(bx, 74, bx + 3, 76, "R"); g.rect(bx, 74, bx + 3, 74, "O"); g.set(bx + 1, 75, "O")
    else:
        g.rect(23, 74, 28, 76, "R"); g.rect(23, 74, 28, 74, "O")
    # sleeves and hands
    if back or pose == "seated":
        g.poly([(13 + nr, 22), (16, 24), (17, 36), (16, 42), (9, 42), (10, 30)], "r")
        g.poly([(31 - nr, 22), (28, 24), (27, 36), (28, 42), (35, 42), (34, 30)], "R")
    elif pose == "hold":
        g.poly([(13 + nr, 22), (16 + s, 24), (15 + s, 36), (14 + s, 43), (6 + s, 43), (9 + nr, 30)], "r")
        for x in range(BW):
            if g.get(x, 42) in "rR":
                g.set(x, 42, "g")
        if s < 2:
            g.poly([(31 - nr, 22), (28 + s, 24), (30, 36), (32, 43), (38 - nr, 43), (34 - nr, 30)], "R")
            for x in range(26, BW):
                if g.get(x, 42) in "rR":
                    g.set(x, 42, "g")
            g.pts("s", [(34, 44), (35, 44), (34, 45)])
    elif pose == "cast":
        # left arm raised toward the arcane circle, right hand guiding the grimoire
        g.poly([(13, 22), (17, 23), (13, 15), (9, 9), (5, 11), (8, 19)], "r")
        g.pts("g", [(5, 11), (6, 10), (7, 10), (8, 10), (9, 9)])
        g.pts("s", [(6, 8), (7, 8), (7, 7), (8, 7), (8, 8)])
        g.poly([(31, 22), (28, 24), (31, 34), (35, 38), (39, 36), (35, 28)], "R")
        g.pts("g", [(35, 38), (36, 38), (37, 37), (38, 37)])
        g.pts("s", [(38, 38), (39, 38)])
    # mantle over the shoulders with gold trim
    g.ellipse(C + s * .5, 23.0, 10.5 - nr * .8, 4.4, "v", where=lambda x, y: y >= 19)
    g.recolor("v", "V", lambda x, y: x < C - 3 + s and y <= 23)
    g.recolor("v", "u", lambda x, y: x >= C + 6 - nr // 2 and y <= 27)
    for x in range(BW):
        if g.get(x, 27) in "vVu" and g.get(x, 28) not in "vVu":
            g.set(x, 27, "g")
    # neck, collar and crescent clasp
    g.rect(20 + s, 17, 23 + s, 20, "S")
    g.rect(18 + s, 19, 25 + s, 21, "n"); g.rect(18 + s, 19, 25 + s, 19, "g")
    if not back:
        g.pts("G", [(21 + s, 22), (20 + s, 23)]); g.pts("g", [(20 + s, 24), (21 + s, 25)]); g.set(22 + s, 25, "d")
    # --- head and wavy hair
    hb = [(14, 6), (17, 2.5), (27, 2.5), (30, 6), (31, 12), (31.5, 19), (32.5, 24), (33, 27.5), (29, 27), (27, 24),
          (17, 24), (15, 27), (11, 27.5), (11.5, 24), (12.5, 19), (13, 12)]
    if s == 1:
        hb = [(x - 1 if x < C else x, y) for x, y in hb]
    if s == 2:
        hb = [(14, 6), (18, 2.5), (27, 2.5), (30, 6), (30, 12), (28.5, 18), (26, 24), (19, 26.5), (13, 28), (11.5, 23), (12, 12)]
    g.poly(hb, "h")
    g.rect(20 + s, 17, 23 + s, 18, "S")
    if not back:
        if s < 2:
            g.ellipse(fx, 12.5, 5.6 - s * .5, 6.0, "s")
        else:
            g.ellipse(fx, 12.5, 4.6, 6.0, "s")
            g.pts("s", [(29, 13), (29, 14)])
        g.recolor("s", "S", lambda x, y: y >= 17 or (s == 0 and x >= 26) or (s == 1 and x <= 19))
        g.outline("sS", "m", " h")
        g.ellipse(C + (0, .8, 1.2)[s], 10.5, 8.4, 8.4, "H",
                  where=lambda x, y: y + .5 < 7.2 + 0.2 * (x + .5 - fx + 1) ** 2 and y < 15)
        if s == 0:
            cl = [(13, 9), (16, 8), (16.5, 12), (15.2, 15), (16.4, 18), (15.6, 21), (17.2, 25), (14, 27.5), (11, 27.5), (11.5, 21), (12, 14)]
            g.poly(cl, "H"); g.poly([(43 - x, y) for x, y in cl], "H")
        elif s == 1:
            g.poly([(12, 9), (16, 8), (17, 12), (16.2, 15), (17.4, 18), (16.6, 21), (18, 25), (14, 27.5), (10.5, 27.5), (11, 21), (11.5, 14)], "H")
            g.poly([(30, 9), (27.5, 8), (27.6, 12), (27, 16), (28, 20), (28.5, 24), (31, 26), (31, 18)], "H")
        else:
            g.poly([(12, 8), (22, 4), (28, 6), (26, 8), (23, 9), (22, 15), (23, 20), (21, 25), (14, 27.5), (11.5, 22), (11.5, 13)], "H")
        for y in range(3, 8):
            g.set(round(fx) - 2 if s < 2 else 24, y, "h")
        g.pts("X", [(17, 5), (18, 4), (19, 4)]); g.pts("J", [(25, 4), (26, 4), (27, 5), (13, 14), (14, 19), (12, 23), (30, 16), (31, 21)])
        g.pts("X", [(13, 17), (13, 24)])
        g.recolor("H", "j", lambda x, y: y >= 25)
        if s == 0:
            g.pts("B", [(18, 10), (19, 10), (24, 10), (25, 10)])
            g.pts("S", [(22, 14)]); g.row(16, 21, "LL"); g.pts("b", [(17, 15), (26, 15)])
            eo.pts("e", [(18, 12), (19, 12), (24, 12), (25, 12), (17, 12)]); eo.pts("i", [(18, 13), (25, 13)]); eo.pts("e", [(19, 13), (24, 13)])
            eo.pts("w", [(18, 12) if False else (19, 12), (25, 12)])
            ec.pts("e", [(18, 13), (19, 13), (24, 13), (25, 13)])
        elif s == 1:
            g.pts("B", [(19, 10), (20, 10), (25, 10), (26, 10)])
            g.pts("S", [(24, 14)]); g.row(16, 23, "LL"); g.pts("b", [(19, 15), (27, 15)])
            eo.pts("e", [(19, 12), (20, 12), (25, 12), (26, 12), (18, 12)]); eo.pts("i", [(19, 13), (25, 13)]); eo.pts("e", [(20, 13), (26, 13)])
            eo.pts("w", [(20, 12), (26, 12)])
            ec.pts("e", [(19, 13), (20, 13), (25, 13), (26, 13)])
        else:
            g.pts("B", [(26, 10), (27, 10)]); g.pts("L", [(28, 16)]); g.pts("b", [(25, 15)])
            eo.pts("e", [(26, 12), (27, 12), (27, 13)]); eo.pts("i", [(26, 13)])
            ec.pts("e", [(26, 13), (27, 13)])
    else:
        g.ellipse(C, 11, 8.4, 8.6, "H", where=lambda x, y: y < 18)
        g.poly([(13, 10), (31, 10), (31.5, 19), (33, 27.5), (11, 27.5), (12.5, 19)], "H")
        g.pts("X", [(17, 5), (18, 4), (19, 4)]); g.pts("J", [(25, 4), (26, 4), (27, 5)])
        for x0 in (15, 19, 25, 29):
            for y in range(8, 26):
                g.set(x0 + round(math.sin(y / 2.5)), y, "j" if x0 in (19, 29) else "J")
        g.recolor("H", "j", lambda x, y: y >= 26)
    # rim light
    for y in range(2, 28):
        for x in range(BW - 1, 0, -1):
            if g.get(x, y) in "hHjJX":
                g.set(x, y, "q"); break
    if pose == "hold" and not back and s < 2:
        _staff(g, 9 + s, 0, 77)
        g.pts("s", [(8 + s, 43), (9 + s, 43), (10 + s, 43), (11 + s, 43), (9 + s, 44), (10 + s, 44)])
    g.outline("hHjJXqrRuvVgGdpPsSmctTOUMQZnNB", "K", " ")
    return g, eo, ec


def arcane_circle(g: Grid, cx: float, cy: float, r: float = 7.5):
    """Arcane circle with a </> sigil and digital particles; drawn on its own layer."""
    for y in range(int(cy - r - 2), int(cy + r + 3)):
        for x in range(int(cx - r - 2), int(cx + r + 3)):
            d = ((x + .5 - cx) ** 2 + (y + .5 - cy) ** 2) ** .5
            if r - 1 <= d <= r:
                g.set(x, y, "M")
            elif r - 3.2 <= d <= r - 2.4 and (x + y) % 2 == 0:
                g.set(x, y, "T")
    sig = ["g   g g", "  g g  ", "g g   g"]
    sig = [" M  M  M ", "M  M    M", " M M  M  "]
    g.stamp(round(cx) - 4, round(cy) - 1, sig)
    for dx, dy in ((r + 2, -3), (-r - 2, 2), (2, -r - 2), (-3, r + 2)):
        g.set(round(cx + dx), round(cy + dy), "Z")


def grimoire_open(g: Grid, x: int, y: int):
    g.stamp(x, y, [
        "  ppppp ppppp  ",
        " pPototpotoPPp ",
        " ppottppptoPpp ",
        " pPotopppottPp ",
        "  ppppPOPpppp  ",
        "  UOOOOOOOOOU  ",
        "   UUUUUUUUU   ",
    ])
    g.pts("T", [(x + 4, y - 2), (x + 7, y - 4), (x + 10, y - 2), (x + 6, y - 6)])


# kept for the hero/sheet code that still calls it
def spell_ring(g: Grid, cx: int, cy: int):
    arcane_circle(g, cx, cy, 6)


# ---------------------------------------------------------------- HD portrait
# Dialogue-portrait resolution (2x the sprite grid), as JRPGs do for portraits.
PW, PH = 96, 120


def portrait_hd() -> tuple[Grid, Grid, Grid]:
    import math
    g = Grid(PW, PH)
    part = 42
    # --- back hair
    for y in range(8, PH):
        for x in range(PW):
            dx = x + .5 - 48
            if y < 42:
                inside = (dx / 33.0) ** 2 + ((y + .5 - 42) / 33.5) ** 2 <= 1
            else:
                hw = 33.0 + 2.2 * math.sin(y / 5.2) + (y - 42) * 0.06
                bottom = 99.5 + 3.0 * math.sin((x + 2) / 4.6)
                inside = abs(dx) <= hw and y + .5 <= bottom
            if inside:
                g.set(x, y, "h")
    # --- mantle with soft folds and gold trim
    g.poly([(0, 120), (2, 104), (10, 95), (24, 89), (34, 85), (62, 85), (72, 89), (86, 95), (94, 104), (96, 120)], "v")
    for x in range(PW):
        for y in range(89, PH):
            if g.get(x, y) == "v":
                side = 1 if x < 48 else -1
                k = (x + side * (y - 89) * 0.9) % 16
                g.set(x, y, "V" if k < 2 else ("u" if 8 <= k < 11 else "v"))
                if x > 80 and (x + y) % 2 == 0:
                    g.set(x, y, "u")
    for x in range(PW):
        for y in range(111, 114):
            if g.get(x, y) in "vVu":
                g.set(x, y, "G" if y == 111 else ("g" if y == 112 else "d"))
        if g.get(x, 109) in "vVu" and x % 6 == 0:  # embroidered stars
            g.pts("g", [(x, 108), (x - 1, 109), (x + 1, 109), (x, 110)])
        for y in range(114, PH):
            if g.get(x, y) in "vVu":
                g.set(x, y, "r" if (x // 3 + y) % 5 else "R")
    # --- high collar
    g.poly([(34, 77), (62, 77), (65, 92), (31, 92)], "n")
    g.rect(34, 77, 61, 77, "g"); g.rect(35, 78, 60, 79, "N")
    for y in range(79, 92):
        g.set(47, y, "d"); g.set(48, y, "g")
    for y in (82, 86):
        g.pts("G", [(44, y), (51, y)])
    # gold edge where collar meets mantle
    for x in range(30, 66):
        if g.get(x, 92) in "vVu" or g.get(x, 91) == "n":
            pass
    g.rect(31, 91, 64, 91, "d")
    # --- crescent clasp and amethyst drop
    for y in range(86, 100):
        for x in range(40, 57):
            o = (x + .5 - 48) ** 2 + (y + .5 - 93) ** 2 <= 30
            i = (x + .5 - 50.5) ** 2 + (y + .5 - 91.5) ** 2 <= 22
            if o and not i:
                g.set(x, y, "G" if x < 45 else ("d" if y > 96 else "g"))
    g.stamp(46, 99, [" M ", "MZM", "QMQ", " Q "])
    # --- neck
    g.rect(41, 66, 54, 78, "S")
    g.rect(41, 66, 54, 74, "z")
    g.recolor("S", "z", lambda x, y: x >= 53 and 66 <= y <= 76)
    # --- face
    for y in range(PH):
        for x in range(PW):
            dx, dy = abs(x + .5 - 48), (y + .5 - 50.5) / 24.0
            if dy < 0:
                ok = (dx / 22.8) ** 2 + dy * dy <= 1
            else:  # softly tapering jaw to a rounded chin
                ok = dy <= 1 and dx <= 22.8 * (1 - dy * dy) ** .5 * (1 - 0.28 * dy ** 2.2)
            if ok:
                g.set(x, y, "s")
    g.recolor("s", "S", lambda x, y: (x >= 66 and y >= 42) or (x >= 62 and y >= 66) or y >= 73)
    g.recolor("s", "S", lambda x, y: x <= 27 and y >= 60)
    g.recolor("s", "x", lambda x, y: 31 <= x <= 38 and 57 <= y <= 59 and (x + y) % 2 == 0)
    g.outline("sSx", "m", " hz")
    # --- hair cap with off-centre part
    def hairline(x):
        d = x + .5 - part - .5
        return 28.0 + (0.055 if d < 0 else 0.036) * d * d
    for y in range(6, 62):
        for x in range(PW):
            if (x + .5 - 48) ** 2 + (y + .5 - 41) ** 2 <= 33.2 ** 2 and y + .5 < hairline(x):
                g.set(x, y, "H")
    # --- wavy curtains
    def inner_l(y):
        return 28.0 + 3.0 * math.sin(y / 4.8) + max(0, y - 72) * 0.5

    def inner_r(y):
        return 68.0 + 2.4 * math.sin(y / 4.8 + .6) - max(0, y - 72) * 0.5 - (1.5 if y < 52 else 0)
    for y in range(28, 106):
        for x in range(PW):
            c = g.get(x, y)
            if c == " ":
                continue
            if (x + .5 <= inner_l(y) or x + .5 >= inner_r(y)) and (c in "hsSmzx" or (c in "vVuGgdnN" and y < 101)):
                g.set(x, y, "H")
    for y in range(9, 28):
        g.set(part, y, "h")
    # --- strands following the waves, with caramel lights
    def strand(fx, y0, y1, col, w=1):
        for y in range(y0, y1):
            x = round(fx(y))
            for k in range(w):
                if g.get(x + k, y) in "Hhj":
                    g.set(x + k, y, col)
    L = lambda o, ph=0: (lambda y: inner_l(y) - o + 1.2 * math.sin(y / 3.1 + ph))
    R = lambda o, ph=0: (lambda y: inner_r(y) + o + 1.2 * math.sin(y / 3.1 + ph))
    for f, a, b, col in ((L(2), 30, 100, "j"), (L(5, 1), 34, 102, "J"), (L(9, 2), 40, 100, "j"), (L(13, .5), 46, 98, "X"),
                         (L(4, 2), 52, 86, "X"), (L(17, 1), 54, 96, "j"),
                         (R(2), 30, 100, "j"), (R(5, 1), 36, 100, "X"), (R(9, 2), 40, 98, "j"), (R(13, .5), 48, 96, "J"),
                         (R(16, 1.5), 56, 94, "j")):
        strand(f, a, b, col)
    # crown: shine arcs sweeping from the part
    for i in range(20):
        g.set(part - 2 - i, round(15 + i * 0.62 + 0.012 * i * i), "X" if 3 < i < 13 else "J")
        g.set(part - 3 - i, round(19 + i * 0.66 + 0.012 * i * i), "J" if i < 15 else "j")
        g.set(part + 3 + i, round(14 + i * 0.5 + 0.01 * i * i), "J" if 2 < i < 14 else "j")
        g.set(part + 4 + i, round(18 + i * 0.55 + 0.01 * i * i), "j")
    for i in range(10):
        g.set(part - 4 - i, round(24 + i * 0.7), "X" if i < 6 else "J")
        g.set(part + 6 + i, round(23 + i * 0.6), "J")
    # deep tone along the face and under the layers
    g.recolor("H", "h", lambda x, y: y >= 96 or (abs(x + .5 - 48) <= 24 and abs(x + .5 - 48) >= 20.5 and 48 <= y <= 84))
    # curled ends
    for cx, cy, d in ((14, 99, 1), (82, 99, -1), (22, 101, 1), (74, 101, -1)):
        g.pts("H", [(cx, cy), (cx - d, cy - 1), (cx - 2 * d, cy - 2), (cx - 2 * d, cy - 3)])
        g.pts("J", [(cx + d, cy - 1), (cx, cy - 2)])
    # violet rim light (right edge, two pixels thick near the top)
    for y in range(9, 102):
        n = 0
        for x in range(PW - 1, 0, -1):
            if g.get(x, y) in "hHjJX":
                g.set(x, y, "q"); n += 1
                if n == (2 if y < 60 else 1):
                    break
    g.outline("hHjJXq", "K", " ")
    # --- brows
    for (x0, x1, y) in ((31, 39, 40), (29, 41, 41), (28, 31, 42), (39, 42, 42), (41, 43, 43)):
        for x in range(x0, x1 + 1):
            g.set(x, y, "B"); g.set(95 - x, y, "B")
    # --- nose, mouth, blush
    for y in range(53, 62):
        g.set(50, y, "S")
    g.pts("S", [(49, 62), (50, 62), (51, 63), (49, 64), (48, 64)])
    g.pts("z", [(45, 64), (51, 64), (50, 64)])
    g.pts("x", [(47, 61), (47, 62)])
    for x in range(42, 54):
        g.set(x, 70, "L")
    g.pts("L", [(41, 69), (54, 69)])
    for x in range(44, 52):
        g.set(x, 71, "l")
    for x in range(45, 51):
        g.set(x, 72, "S")
    g.pts("S", [(40, 68), (55, 68)])
    for x in range(29, 37):
        for y in (63, 64):
            if (x + y) % 2 == 0:
                g.set(x, y, "b"); g.set(95 - x, y, "b")
    # --- eyes (separate layers for blinking)
    eo, ec = Grid(PW, PH), Grid(PW, PH)

    def eye(gr: Grid, mirror: bool, closed: bool):
        X = (lambda x: 95 - x) if mirror else (lambda x: x)
        top = lambda x: 47.2 + 0.055 * (x - 35.5) ** 2
        bot = lambda x: 55.0 - 0.06 * (x - 34) ** 2
        if closed:
            for x in range(27, 43):
                y = round(bot(x)) - 2
                gr.set(X(x), y, "e"); gr.set(X(x), y - 1 if x < 30 else y, "e")
            gr.set(X(26), round(bot(27)) - 4, "e")
            return
        for x in range(27, 43):
            for y in range(44, 58):
                if top(x) < y + .5 < bot(x):
                    d = (x + .5 - 35) ** 2 + (y + .5 - 51.5) ** 2
                    if d <= 4.6 ** 2:
                        c = "e" if d <= 2.2 ** 2 else ("I" if y >= 52 else "i")
                    else:
                        c = "W"
                    gr.set(X(x), y, c)
        for x in range(26, 44):
            t = round(top(x))
            gr.set(X(x), t, "e"); gr.set(X(x), t - 1, "e") if 28 <= x <= 41 else None
        gr.pts("e", [(X(25), round(top(26)) - 1), (X(24), round(top(26)) - 2)])   # lifted outer corner
        for x in range(29, 41):
            gr.set(X(x), round(bot(x)), "m")
        gr.pts("w", [(X(33), 49), (X(34), 49), (X(33), 50), (X(37), 53)])
    eye(eo, False, False); eye(eo, True, False)
    eye(ec, False, True); eye(ec, True, True)
    return g, eo, ec
