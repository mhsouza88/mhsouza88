"""Pixel-art SVG toolkit for the Developer's Codex profile.

Standard library only. Every shape is a rectangle on an integer grid,
so the artwork stays crisp at any scale and needs no web fonts.
"""
from __future__ import annotations

PALETTE = {
    # Core palette from Helena's character sheet (Dec 2026)
    "navy": "#101426",     # midnight navy (background)
    "navy2": "#171B33",    # panel fill
    "indigo": "#292044",   # arcane indigo
    "violet": "#624589",   # mystic violet
    "lav": "#AA8DCC",      # moonlight lavender
    "lav2": "#8467AE",
    "gold": "#D4B477",     # ancient gold
    "gold2": "#9C7F45",    # gold shadow
    "gold3": "#F0DDAA",    # gold highlight
    "char": "#15111F",     # outline
    "teal": "#69B6B1",     # digital magic teal
    "teal2": "#3F7F7B",
    "teal3": "#ADE3DE",
    "parch": "#EFE4CC",    # parchment text
    "parch2": "#C5B596",
    "ink": "#2B2238",
    "white": "#F7F3FB",
    "red": "#9E3B4A",
    "red2": "#6B2333",
}

# 5x7 pixel font (original glyph set). '#' = ink.
FONT = {
 "A":[" ### ","#   #","#   #","#####","#   #","#   #","#   #"],
 "B":["#### ","#   #","#   #","#### ","#   #","#   #","#### "],
 "C":[" ####","#    ","#    ","#    ","#    ","#    "," ####"],
 "D":["#### ","#   #","#   #","#   #","#   #","#   #","#### "],
 "E":["#####","#    ","#    ","#### ","#    ","#    ","#####"],
 "F":["#####","#    ","#    ","#### ","#    ","#    ","#    "],
 "G":[" ####","#    ","#    ","#  ##","#   #","#   #"," ####"],
 "H":["#   #","#   #","#   #","#####","#   #","#   #","#   #"],
 "I":["#####","  #  ","  #  ","  #  ","  #  ","  #  ","#####"],
 "J":["  ###","   # ","   # ","   # ","   # ","#  # "," ##  "],
 "K":["#   #","#  # ","# #  ","##   ","# #  ","#  # ","#   #"],
 "L":["#    ","#    ","#    ","#    ","#    ","#    ","#####"],
 "M":["#   #","## ##","# # #","# # #","#   #","#   #","#   #"],
 "N":["#   #","##  #","# # #","#  ##","#   #","#   #","#   #"],
 "O":[" ### ","#   #","#   #","#   #","#   #","#   #"," ### "],
 "P":["#### ","#   #","#   #","#### ","#    ","#    ","#    "],
 "Q":[" ### ","#   #","#   #","#   #","# # #","#  # "," ## #"],
 "R":["#### ","#   #","#   #","#### ","# #  ","#  # ","#   #"],
 "S":[" ####","#    ","#    "," ### ","    #","    #","#### "],
 "T":["#####","  #  ","  #  ","  #  ","  #  ","  #  ","  #  "],
 "U":["#   #","#   #","#   #","#   #","#   #","#   #"," ### "],
 "V":["#   #","#   #","#   #","#   #","#   #"," # # ","  #  "],
 "W":["#   #","#   #","#   #","# # #","# # #","## ##","#   #"],
 "X":["#   #","#   #"," # # ","  #  "," # # ","#   #","#   #"],
 "Y":["#   #","#   #"," # # ","  #  ","  #  ","  #  ","  #  "],
 "Z":["#####","    #","   # ","  #  "," #   ","#    ","#####"],
 "0":[" ### ","#   #","#  ##","# # #","##  #","#   #"," ### "],
 "1":["  #  "," ##  ","  #  ","  #  ","  #  ","  #  "," ### "],
 "2":[" ### ","#   #","    #","   # ","  #  "," #   ","#####"],
 "3":["#### ","    #","    #"," ### ","    #","    #","#### "],
 "4":["#   #","#   #","#   #","#####","    #","    #","    #"],
 "5":["#####","#    ","#    ","#### ","    #","    #","#### "],
 "6":[" ### ","#    ","#    ","#### ","#   #","#   #"," ### "],
 "7":["#####","    #","   # ","  #  ","  #  ","  #  ","  #  "],
 "8":[" ### ","#   #","#   #"," ### ","#   #","#   #"," ### "],
 "9":[" ### ","#   #","#   #"," ####","    #","    #"," ### "],
 " ":["     "]*7,
 ".":["     ","     ","     ","     ","     ","     ","  #  "],
 ",":["     ","     ","     ","     ","     ","  #  "," #   "],
 ":":["     ","  #  ","     ","     ","     ","  #  ","     "],
 "-":["     ","     ","     ","#####","     ","     ","     "],
 "'":["  #  ","  #  ","     ","     ","     ","     ","     "],
 "&":[" ##  ","#  # ","#  # "," ##  ","# # #","#  # "," ## #"],
 "/":["    #","    #","   # ","  #  "," #   ","#    ","#    "],
 "+":["     ","  #  ","  #  ","#####","  #  ","  #  ","     "],
 "!":["  #  ","  #  ","  #  ","  #  ","  #  ","     ","  #  "],
 "?":[" ### ","#   #","    #","   # ","  #  ","     ","  #  "],
 "<":["   # ","  #  "," #   ","#    "," #   ","  #  ","   # "],
 ">":[" #   ","  #  ","   # ","    #","   # ","  #  "," #   "],
 "·":["     ","     ","     ","  #  ","     ","     ","     "],
 "(":["   # ","  #  "," #   "," #   "," #   ","  #  ","   # "],
 ")":[" #   ","  #  ","   # ","   # ","   # ","  #  "," #   "],
 "*":["     ","# # #"," ### ","#####"," ### ","# # #","     "],
}
GLYPH_W, GLYPH_H, GAP = 5, 7, 1


def text_width(s: str, scale: int = 1, gap: int = GAP) -> int:
    return (len(s) * (GLYPH_W + gap) - gap) * scale if s else 0


class Canvas:
    """Collects rectangles on an art-pixel grid and serialises them as SVG."""

    def __init__(self, w: int, h: int, scale: int = 4, title: str = "", desc: str = ""):
        self.w, self.h, self.scale = w, h, scale
        self.title, self.desc = title, desc
        self.layers: list[str] = []
        self.defs: list[str] = []
        self.css: list[str] = []
        self._group_stack: list[list[str]] = []

    # --- primitives -----------------------------------------------------
    def _out(self) -> list[str]:
        return self._group_stack[-1] if self._group_stack else self.layers

    def rect(self, x, y, w, h, color):
        if w <= 0 or h <= 0:
            return
        c = PALETTE.get(color, color)
        self._out().append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{c}"/>')

    def px(self, x, y, color):
        self.rect(x, y, 1, 1, color)

    def begin(self, cls: str = "", extra: str = ""):
        self._group_stack.append([f'<g{f" class=\"{cls}\"" if cls else ""}{(" " + extra) if extra else ""}>'])

    def end(self):
        g = self._group_stack.pop()
        g.append("</g>")
        self._out().append("".join(g))

    def sprite(self, x0, y0, rows: list[str], key: dict[str, str]):
        """Draw a sprite given as strings. Runs are merged across rows and
        columns (the cells of one sprite never overlap, so order is free)."""
        open_runs: dict[tuple, list] = {}
        done = []
        for dy, row in enumerate(rows + [""]):
            runs = []
            run_c, run_x = None, 0
            for dx, ch in enumerate(row + " "):
                c = key.get(ch) if ch != " " else None
                if c != run_c:
                    if run_c:
                        runs.append((run_x, dx - run_x, run_c))
                    run_c, run_x = c, dx
            nxt = {}
            for r in runs:
                if r in open_runs:
                    open_runs[r][3] += 1
                    nxt[r] = open_runs.pop(r)
                else:
                    nxt[r] = [r[0], dy, r[1], 1, r[2]]
            done.extend(open_runs.values())
            open_runs = nxt
        for x, y, w, h, c in done:
            self.rect(x0 + x, y0 + y, w, h, c)
        return self

    def text(self, x, y, s: str, color="gold", scale: int = 1, shadow: str | None = None, gap: int = GAP):
        s = s.upper()
        if shadow:
            self.text(x + scale, y + scale, s, shadow, scale, None, gap)
        if scale == 1:
            rows = ["" for _ in range(GLYPH_H)]
            for ch in s:
                g = FONT.get(ch, FONT["?"])
                for i in range(GLYPH_H):
                    rows[i] += g[i] + " " * gap
            self.sprite(x, y, rows, {"#": color})
            return x + len(s) * (GLYPH_W + gap)
        cx = x
        for ch in s:
            g = FONT.get(ch, FONT["?"])
            for gy, row in enumerate(g):
                run = None
                for gx, b in enumerate(row + " "):
                    if b == "#" and run is None:
                        run = gx
                    elif b != "#" and run is not None:
                        self.rect(cx + run * scale, y + gy * scale, (gx - run) * scale, scale, color)
                        run = None
            cx += (GLYPH_W + gap) * scale
        return cx

    def text_center(self, cx, y, s, color="gold", scale=1, shadow=None, gap=GAP):
        return self.text(cx - text_width(s.upper(), scale, gap) // 2, y, s, color, scale, shadow, gap)

    # --- ornaments ------------------------------------------------------
    def frame(self, x, y, w, h, fill="navy2", edge="gold", shade="gold2", hi="gold3", corners=True, inner=True):
        """Double gold border with notched pixel corners."""
        self.rect(x + 2, y + 2, w - 4, h - 4, fill)
        # outer line (notched corners)
        self.rect(x + 2, y, w - 4, 1, edge); self.rect(x + 2, y + h - 1, w - 4, 1, shade)
        self.rect(x, y + 2, 1, h - 4, edge); self.rect(x + w - 1, y + 2, 1, h - 4, shade)
        self.px(x + 1, y + 1, edge); self.px(x + w - 2, y + 1, edge)
        self.px(x + 1, y + h - 2, shade); self.px(x + w - 2, y + h - 2, shade)
        # inner hairline
        if not inner:
            return
        self.rect(x + 3, y + 3, w - 6, 1, shade); self.rect(x + 3, y + h - 4, w - 6, 1, shade)
        self.rect(x + 3, y + 3, 1, h - 6, shade); self.rect(x + w - 4, y + 3, 1, h - 6, shade)
        if corners:
            for (cx, cy) in ((x + 3, y + 3), (x + w - 6, y + 3), (x + 3, y + h - 6), (x + w - 6, y + h - 6)):
                self.rect(cx, cy, 3, 3, edge); self.px(cx + 1, cy + 1, hi)

    def diamond(self, cx, cy, r, color, core=None):
        for i in range(-r, r + 1):
            span = r - abs(i)
            self.rect(cx - span, cy + i, span * 2 + 1, 1, color)
        if core:
            self.px(cx, cy, core)

    def star(self, x, y, color="lav", big=False):
        self.px(x, y, color)
        if big:
            for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                self.px(x + dx, y + dy, color)

    # --- output ---------------------------------------------------------
    def svg(self, display_w: int | None = None) -> str:
        W, H = self.w * self.scale, self.h * self.scale
        if display_w:
            W, H = display_w, round(display_w * self.h / self.w)
        css = "".join(self.css)
        style = (
            "<style>" + css +
            "@media (prefers-reduced-motion: reduce){*{animation:none!important}}</style>"
        )
        t = f"<title>{esc(self.title)}</title>" if self.title else ""
        d = f"<desc>{esc(self.desc)}</desc>" if self.desc else ""
        return (
            f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {self.w} {self.h}" width="{W}" height="{H}" '
            f'shape-rendering="crispEdges" role="img">{t}{d}{style}'
            + "".join(self.defs) + "".join(self.layers) + "</svg>\n"
        )


def esc(s: str) -> str:
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace('"', "&quot;")
