"""Small raster painter for hand-directed pixel art.

Shapes are filled on an integer grid; individual pixels are then placed
by hand. The result is a list of strings consumed by pixelkit.Canvas.sprite.
"""
from __future__ import annotations
import math

# Character palette (Helena, the Code Mage). Taken from the approved photo:
# dark-brown hair with warm caramel lights, fair warm skin, brown eyes.
CHAR_KEY = {
    "K": "#1B1020",  # deep outline
    "h": "#24161A",  # hair deep
    "H": "#3A2320",  # hair base
    "j": "#53322A",  # hair mid
    "J": "#7A4C37",  # hair caramel light
    "q": "#6A4C86",  # violet rim light on hair
    "s": "#EFC4AA",  # skin
    "S": "#DBA38B",  # skin shade
    "z": "#B97D6C",  # skin deep shade
    "x": "#FADFCC",  # skin light
    "b": "#EDB3A2",  # blush
    "m": "#8C5246",  # skin line
    "e": "#2A1613",  # lash / pupil
    "i": "#6E3F27",  # iris
    "I": "#A26A43",  # iris light
    "w": "#FFF8F2",  # eye white / highlight
    "W": "#E2D2CC",  # eye white shade
    "B": "#3A2320",  # brow
    "l": "#CB8180",  # lip
    "L": "#A55E60",  # lip line
    "r": "#262B68",  # robe indigo
    "R": "#171A45",  # robe dark
    "v": "#4B3F72",  # cloak violet
    "V": "#6F5FA0",  # cloak light
    "u": "#352C57",  # cloak shade
    "g": "#C9A54C",  # gold
    "G": "#E8CF86",  # gold light
    "d": "#8A6D2B",  # gold dark
    "t": "#3FA7A3",  # teal
    "T": "#8FE0D6",  # teal light
    "k": "#2A6F75",  # teal dark
    "n": "#141119",  # inner top
    "N": "#25202D",  # inner top light
    "p": "#E9DFC4",  # parchment
    "P": "#BFAF8A",  # parchment shade
    "o": "#2B2238",  # ink
    "c": "#1A1A22",  # charcoal
    "y": "#F3C969",  # candle light
    "Y": "#FFF1C1",  # flame core
    "a": "#5A4030",  # wood
    "A": "#3B2A20",  # wood dark
    "f": "#2F5E4A",  # leaf
    "F": "#4F8A63",  # leaf light
}


class Grid:
    def __init__(self, w: int, h: int):
        self.w, self.h = w, h
        self.g = [[" "] * w for _ in range(h)]

    def set(self, x, y, c):
        if 0 <= x < self.w and 0 <= y < self.h:
            self.g[y][x] = c

    def get(self, x, y):
        return self.g[y][x] if 0 <= x < self.w and 0 <= y < self.h else " "

    def pts(self, c, pts):
        for x, y in pts:
            self.set(x, y, c)

    def row(self, y, x0, s):
        for i, ch in enumerate(s):
            if ch != " ":
                self.set(x0 + i, y, ch)

    def stamp(self, x0, y0, rows):
        for dy, r in enumerate(rows):
            self.row(y0 + dy, x0, r)

    def rect(self, x0, y0, x1, y1, c):
        for y in range(y0, y1 + 1):
            for x in range(x0, x1 + 1):
                self.set(x, y, c)

    def ellipse(self, cx, cy, rx, ry, c, where=None):
        for y in range(self.h):
            for x in range(self.w):
                if ((x + .5 - cx) / rx) ** 2 + ((y + .5 - cy) / ry) ** 2 <= 1 and (where is None or where(x, y)):
                    self.set(x, y, c)

    def poly(self, P, c, where=None):
        for y in range(self.h):
            yy = y + .5
            xs = []
            for (x1, y1), (x2, y2) in zip(P, P[1:] + P[:1]):
                if (y1 <= yy < y2) or (y2 <= yy < y1):
                    xs.append(x1 + (yy - y1) * (x2 - x1) / (y2 - y1))
            xs.sort()
            for a, b in zip(xs[::2], xs[1::2]):
                for x in range(math.ceil(a - .5), math.floor(b - .5) + 1):
                    if where is None or where(x, y):
                        self.set(x, y, c)

    def outline(self, inside: str, edge: str, over: str = " "):
        """Put `edge` on cells in `over` that touch a cell in `inside` (4-neighbour)."""
        todo = []
        for y in range(self.h):
            for x in range(self.w):
                if self.g[y][x] in over and any(
                        self.get(x + dx, y + dy) in inside for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1))):
                    todo.append((x, y))
        for x, y in todo:
            self.g[y][x] = edge

    def recolor(self, frm: str, to: str, where):
        for y in range(self.h):
            for x in range(self.w):
                if self.g[y][x] in frm and where(x, y):
                    self.g[y][x] = to

    def mirror_x(self, pts, w=None):
        w = self.w if w is None else w
        return [(w - 1 - x, y) for x, y in pts]

    def rows(self):
        return ["".join(r) for r in self.g]
