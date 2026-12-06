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
from painter import Grid

W, H = 48, 60
CX = 24


def hairline(x):
    dx = abs(x + .5 - CX)
    return 15.5 + 0.13 * dx * dx


def portrait_front() -> tuple[Grid, Grid, Grid]:
    """Returns (base, eyes_open, eyes_closed). Symmetry axis between x=23 and x=24."""
    g = Grid(W, H)
    M = lambda pts: [(47 - x, y) for x, y in pts]  # mirror
    # --- back hair silhouette
    back = [(9, 14), (13, 8.5), (19, 6), (29, 6), (35, 8.5), (39, 14), (41, 21), (41, 33), (42, 41),
            (44, 47), (43, 51), (38, 50.5), (35, 48), (13, 48), (10, 50.5), (5, 51), (4, 47), (6, 41), (7, 33), (7, 21)]
    g.poly(back, "h")
    # --- robe and shoulders
    g.poly([(1, 60), (3, 52), (8, 47), (17, 43.5), (31, 43.5), (40, 47), (45, 52), (47, 60)], "v")
    g.poly([(17, 43.5), (31, 43.5), (31, 60), (17, 60)], "n")
    g.poly([(10, 47), (18, 44), (21, 52), (19, 60), (8, 60)], "r")
    g.poly(M([(10, 47), (18, 44), (21, 52), (19, 60), (8, 60)]), "r")
    for y in range(44, 60):
        t = (y - 44) / 8
        xl = round(18 + 3 * min(t, 1) - (2 * max(0, (y - 52) / 8)))
        g.set(xl, y, "g"); g.set(47 - xl, y, "g")
    g.row(44, 19, "NNNNNNNNNN")
    g.pts("d", [(23, 45), (24, 45), (23, 46), (24, 46)])
    g.stamp(22, 47, [" tt ", "tTTt", "kttk", " kk "])
    g.recolor("v", "u", lambda x, y: x > 36 or y > 56)
    g.recolor("v", "V", lambda x, y: x < 10 and y < 52)
    for x in range(2, 46):
        if g.get(x, 57) in "vu":
            g.set(x, 57, "d" if x % 3 else "g")
    for x in (5, 9):
        for xx in (x, 47 - x):
            g.pts("g", [(xx, 54), (xx - 1, 55), (xx + 1, 55), (xx, 56)])
    # --- neck
    g.rect(20, 36, 27, 44, "s")
    g.rect(20, 36, 27, 40, "S")
    g.recolor("s", "S", lambda x, y: x >= 26)
    # --- face: broad and soft, full cheeks
    for y in range(H):
        for x in range(W):
            dx, dy = abs(x + .5 - 24) / 12.3, (y + .5 - 27.0) / 12.4
            pw = 2.0 if dy < 0 else 2.5  # fuller lower face and cheeks
            if dx ** pw + abs(dy) ** pw <= 1:
                g.set(x, y, "s")
    g.recolor("s", "S", lambda x, y: (x >= 33 and y >= 22) or (x >= 31 and y >= 34) or y >= 38)
    g.recolor("s", "S", lambda x, y: x <= 13 and y >= 31)
    g.recolor("S", "z", lambda x, y: y >= 40 and 20 <= x <= 27)
    g.outline("sSxz", "m", " h")
    # --- hair: cap with centre part, curtains framing the face
    g.ellipse(24, 21.0, 15.4, 15.3, "H", where=lambda x, y: y + .5 < 15 + 0.105 * (x + .5 - 24) ** 2 and y < 31)
    left = [(8, 17), (13, 15), (15.5, 21), (13.2, 27), (12.4, 33), (13.6, 38), (16, 42), (16.5, 47), (14.5, 51.5),
            (10, 50.5), (5, 51.5), (6, 46), (7, 40), (7, 29)]
    g.poly(left, "H")
    g.poly(M(left), "H")
    # shading: deep tone at the part, along the face and at the underside
    for y in range(7, 15):
        g.set(23, y, "h")
    g.recolor("H", "h", lambda x, y: y >= 49 or (min(x, 47 - x) in (12, 13) and 26 <= y <= 42))
    # anime shine band across the crown, broken into strands
    shine = [(16, 12), (17, 11), (18, 11), (19, 10), (20, 10), (14, 14), (15, 13),
             (27, 10), (28, 10), (29, 11), (30, 11), (31, 12), (32, 13)]
    g.pts("J", shine)
    g.pts("j", [(x, y + 1) for x, y in shine] + [(13, 16), (12, 18), (34, 15), (35, 17)])
    # long strands down each curtain (continuous, not dotted)
    for (x0, y0, x1, y1, c) in ((11, 20, 9, 47, "j"), (12, 30, 11, 49, "J"), (36, 20, 38, 47, "j"), (35, 30, 36, 48, "j")):
        n = max(abs(y1 - y0), 1)
        for k in range(n + 1):
            g.set(round(x0 + (x1 - x0) * k / n), y0 + k, c)
    # flicked-out ends
    g.pts("H", [(4, 50), (5, 51), (3, 49), (43, 50), (42, 51), (44, 49)])
    g.pts("J", [(6, 50), (7, 50)])
    # violet rim light on the right edge (the purple room light in the photo)
    for y in range(8, 52):
        for x in range(W - 1, 0, -1):
            if g.get(x, y) in "hHjJ":
                g.set(x, y, "q")
                break
    g.outline("hHjJq", "K", " ")
    # --- brows, nose, mouth, blush
    brow = [(15, 22), (16, 22), (17, 22), (18, 22), (19, 22), (20, 22), (14, 23), (20, 23), (21, 23)]
    g.pts("B", brow); g.pts("B", M(brow))
    g.pts("S", [(24, 28), (24, 29), (24, 30), (24, 31)])
    g.pts("z", [(22, 33), (25, 33)])
    g.pts("S", [(23, 33), (24, 32)])
    g.pts("x", [(23, 32)])
    g.row(36, 21, "LLLLLL")
    g.pts("S", [(20, 35), (27, 35)])
    g.row(37, 22, "llll")
    g.pts("b", [(16, 33), (17, 33), (18, 33), (29, 33), (30, 33), (31, 33)])

    eo, ec = Grid(W, H), Grid(W, H)
    eye = [
        "  eeee ",
        " eeeeee",
        "eWiwiiW",
        " WiIIiW",
        "       ",
    ]
    eo.stamp(14, 25, eye)
    eo.stamp(27, 25, [r[::-1] for r in eye])
    # keep the highlight on the same side in both eyes (one light source)
    eo.set(31, 27, "i"); eo.set(30, 27, "w")
    closed = ["       ", "       ", " eeeeee", "  SSSS ", "       "]
    ec.stamp(14, 25, closed)
    ec.stamp(27, 25, [r[::-1] for r in closed])
    return g, eo, ec


if __name__ == "__main__":
    b, o, c = portrait_front()
    for r1, r2 in zip(b.rows(), o.rows()):
        print("".join(e if e != " " else a for a, e in zip(r1, r2)))


# ---------------------------------------------------------------- full body
BW, BH = 40, 78


def body(view: str = "front", pose: str = "hold") -> tuple[Grid, Grid, Grid]:
    """Full-body sprite. view: front | three_quarter | side | back. pose: hold | cast.

    Returns (base, eyes_open, eyes_closed). Eyes are separate so they can blink.
    """
    g, eo, ec = Grid(BW, BH), Grid(BW, BH), Grid(BW, BH)
    s = {"front": 0, "three_quarter": 1, "side": 2, "back": 0}[view]
    back = view == "back"
    fx = 20 + (0, 1.5, 2.5)[s]          # face centre
    narrow = (0, 1, 3)[s]                # how much the silhouette narrows
    # shadow
    g.ellipse(20, 75.5, 11, 1.6, "c")
    # cloak (behind)
    g.poly([(12 + narrow, 22), (28 - narrow, 22), (27 - narrow, 34), (35 - narrow, 73), (5 + narrow + s, 73), (13 + narrow, 34)], "u")
    # robe
    g.poly([(13 + narrow, 21), (27 - narrow, 21), (26 - narrow, 34), (31 - narrow, 73), (9 + narrow + s, 73), (14 + narrow, 34)], "r")
    g.recolor("r", "R", lambda x, y: x >= 27 - narrow + (y - 21) * 4 / 52 - 3)
    tx = 20 + (0, 3, 6)[s]               # trim line position
    if not back:
        g.poly([(tx, 40), (tx - 4 + s, 73), (tx + 4 - s // 2, 73)], "v")
        for y in range(22, 74):
            if y < 40:
                g.set(tx, y, "g")
            else:
                k = (y - 40) / 33
                g.set(round(tx - 4 * k + s * k), y, "g"); g.set(round(tx + (4 - s // 2) * k), y, "g")
    # hem embroidery
    for x in range(0, BW):
        if g.get(x, 71) in "rRuv":
            g.set(x, 71, "g" if x % 3 == 0 else "d")
    # boots
    if s < 2:
        g.rect(15 + s, 73, 18 + s, 74, "c"); g.rect(21 + s, 73, 24 + s, 74, "c")
    else:
        g.rect(21, 73, 26, 74, "c")
    # belt
    for x in range(BW):
        if g.get(x, 33) in "rRvg":
            g.set(x, 33, "d"); g.set(x, 34, "g")
    if not back:
        g.pts("t", [(tx, 33), (tx, 34)]); g.set(tx - 1 if s < 2 else tx + 1, 34, "T")
    # sleeves and hands
    if pose == "hold" and not back:
        bx = 15 + (0, 3, 7)[s]
        g.poly([(11 + narrow, 22), (15 + s, 24), (bx + 1, 35), (bx + 2, 39), (9 + narrow + s, 39), (10 + narrow, 30)], "r")
        if s < 2:
            g.poly([(29 - narrow, 22), (25 + s, 24), (bx + 9, 35), (bx + 8, 39), (31 - narrow + s // 2, 39), (30 - narrow, 30)], "R")
        for x in range(BW):
            if g.get(x, 38) in "rR":
                g.set(x, 38, "g")
        # grimoire
        bw = (10, 9, 4)[s]
        g.rect(bx, 31, bx + bw - 1, 39, "v")
        g.rect(bx, 31, bx + bw - 1, 31, "p"); g.rect(bx + bw - 1, 31, bx + bw - 1, 39, "P" if s < 2 else "p")
        g.pts("g", [(bx, 32), (bx, 39), (bx + bw - 2, 39), (bx + bw - 2, 32)])
        if bw >= 9:
            g.stamp(bx + bw // 2 - 2, 33, [" gG ", "gtTg", " gd ", "  d "][:3] + [" dd "])
        g.pts("s", [(bx - 1, 35), (bx - 1, 36), (bx + bw, 35), (bx + bw, 36)] if s < 2 else [(bx - 1, 35), (bx - 1, 36)])
    elif pose == "cast":
        # right sleeve hangs, holding an open book at the hip; left arm raised casting
        g.poly([(29 - narrow, 22), (26, 24), (28, 35), (29, 39), (33, 39), (31, 30)], "R")
        g.rect(28, 38, 33, 38, "g")
        g.pts("s", [(31, 40), (32, 40)])
        g.poly([(12, 22), (16, 23), (12, 16), (9, 10), (6, 11), (8, 18)], "r")
        g.pts("g", [(6, 11), (7, 10), (8, 10), (9, 10)])
        g.pts("s", [(7, 9), (8, 9), (7, 8), (8, 8), (9, 8)])
        # open book floating at the hip
        g.stamp(29, 41, ["pppPppp", "potoPop", "ppoPppp", " vvvvv "])
    elif back:
        g.poly([(11 + narrow, 22), (15, 24), (16, 35), (15, 39), (10, 39), (10, 30)], "r")
        g.poly([(29 - narrow, 22), (25, 24), (24, 35), (25, 39), (30, 39), (30, 30)], "R")
    # mantle over the shoulders
    g.ellipse(20 + s * .5, 23.0, 9.6 - narrow * .8, 3.6, "V", where=lambda x, y: y >= 20)
    g.recolor("V", "v", lambda x, y: x >= 23 + s)
    g.recolor("Vv", "u", lambda x, y: x >= 27 - narrow // 2)
    for x in range(BW):
        if g.get(x, 26) in "Vvu":
            g.set(x, 26, "g" if x % 2 else "d")
    # collar
    g.rect(16 + s, 20, 23 + s, 21, "v"); g.rect(16 + s, 21, 23 + s, 21, "g")
    if not back:
        g.pts("t", [(19 + s, 22), (20 + s, 22)])
    # --- head
    hx = 20 + (0, .8, 1.2)[s]
    hair_back = [(13, 6), (16, 2.5), (24, 2.5), (27, 6), (28, 12), (28.5, 22), (30, 26), (26, 25.5), (24, 23),
                 (16, 23), (14, 25.5), (10, 26), (11.5, 22), (12, 12)]
    if s == 1:
        hair_back = [(x - 1 if x < 20 else x, y) for x, y in hair_back]
    if s == 2:
        hair_back = [(13, 6), (17, 2.5), (24, 2.5), (27, 6), (27.5, 12), (26, 18), (24, 23), (17, 25), (12, 26.5),
                     (10.5, 22), (11, 12)]
    g.poly(hair_back, "h")
    g.rect(18 + s, 17, 21 + s, 20, "S")
    if not back:
        if s < 2:
            g.ellipse(fx, 12.5, 5.6 - s * .5, 6.0, "s")
        else:
            g.ellipse(fx, 12.5, 4.6, 6.0, "s")
            g.pts("s", [(27, 13), (27, 14)])   # nose in profile
            g.pts("s", [(26, 16), (26, 17)])
        g.recolor("s", "S", lambda x, y: y >= 17 or (s == 0 and x >= 24) or (s == 1 and x <= 17))
        g.outline("sS", "m", " h")
        # hair cap and curtains
        g.ellipse(hx, 10.5, 8.2, 8.3, "H", where=lambda x, y: y + .5 < 7.4 + 0.22 * (x + .5 - fx) ** 2 and y < 15)
        if s == 0:
            cl = [(12, 9), (15, 8), (15.3, 12), (14.5, 16), (15.5, 20), (16.2, 24), (13, 26), (10, 26.5), (11, 21), (11.5, 14)]
            g.poly(cl, "H"); g.poly([(39 - x, y) for x, y in cl], "H")
        elif s == 1:
            g.poly([(11, 9), (15, 8), (16, 12), (15.5, 16), (16.5, 20), (17, 24), (13, 26), (9.5, 26.5), (10, 21), (10.5, 14)], "H")
            g.poly([(28, 9), (25.5, 8), (25.6, 12), (25.4, 16), (25.8, 20), (26.5, 24), (28.5, 25), (28.5, 18)], "H")
        else:
            g.poly([(11, 8), (20, 4), (26, 6), (24, 8), (21, 9), (20, 15), (20.5, 20), (19, 24.5), (13, 26), (10.5, 22), (10.5, 13)], "H")
        for y in range(3, 8):
            g.set(round(fx) - 1 if s < 2 else 22, y, "h")
        g.pts("J", [(16, 5), (17, 4), (18, 4), (22, 4), (23, 4), (24, 5), (13, 15), (13, 19), (12, 23)])
        g.recolor("H", "j", lambda x, y: y >= 22)
        # face features
        if s == 0:
            g.pts("B", [(16, 10), (17, 10), (22, 10), (23, 10)])
            g.pts("S", [(20, 14)]); g.row(16, 19, "LL"); g.pts("b", [(15, 15), (24, 15)])
            eo.pts("e", [(16, 12), (17, 12), (22, 12), (23, 12)]); eo.pts("i", [(16, 13), (23, 13)]); eo.pts("e", [(17, 13), (22, 13)])
            eo.pts("w", [(16, 12)]); eo.pts("w", [(22, 12)])
            ec.pts("e", [(16, 13), (17, 13), (22, 13), (23, 13)])
        elif s == 1:
            g.pts("B", [(17, 10), (18, 10), (23, 10), (24, 10)])
            g.pts("S", [(22, 14)]); g.row(16, 21, "LL"); g.pts("b", [(17, 15), (25, 15)])
            eo.pts("e", [(17, 12), (18, 12), (23, 12), (24, 12)]); eo.pts("i", [(17, 13), (23, 13)]); eo.pts("e", [(18, 13), (24, 13)])
            eo.pts("w", [(17, 12), (23, 12)])
            ec.pts("e", [(17, 13), (18, 13), (23, 13), (24, 13)])
        else:
            g.pts("B", [(24, 10), (25, 10)])
            g.pts("L", [(26, 16)]); g.pts("b", [(23, 15)])
            eo.pts("e", [(24, 12), (25, 12), (25, 13)]); eo.pts("i", [(24, 13)])
            ec.pts("e", [(24, 13), (25, 13)])
    else:
        g.ellipse(20, 11, 8.2, 8.4, "H", where=lambda x, y: y < 18)
        g.poly([(12, 10), (28, 10), (28.5, 22), (30, 26), (10, 26), (11.5, 22)], "H")
        g.pts("J", [(16, 5), (17, 4), (18, 4), (22, 4), (23, 4), (24, 5)])
        for x0 in (14, 17, 23, 26):
            for y in range(8, 24):
                g.set(x0 + (1 if y > 18 and x0 < 20 else 0) - (1 if y > 18 and x0 > 20 else 0), y, "j")
        for y in range(9, 22):
            g.set(15 if y < 18 else 16, y, "J")
        g.recolor("H", "j", lambda x, y: y >= 24)
    # rim light and outline
    for y in range(2, 27):
        for x in range(BW - 1, 0, -1):
            if g.get(x, y) in "hHjJ":
                g.set(x, y, "q"); break
    g.outline("hHjJqrRuvgdpPsSmctTVoB", "K", " ")
    return g, eo, ec


def spell_ring(g: Grid, cx: int, cy: int):
    """Teal casting ring with code glyphs, drawn on its own layer for animation."""
    g.ellipse(cx, cy, 5.5, 5.5, "t", where=lambda x, y: ((x + .5 - cx) ** 2 + (y + .5 - cy) ** 2) >= 20)
    g.pts("T", [(cx - 2, cy - 6), (cx + 4, cy - 4), (cx - 5, cy + 2), (cx + 2, cy + 5)])
