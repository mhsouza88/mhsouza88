"""Small raster painter for hand-directed pixel art.

Shapes are filled on an integer grid; individual pixels are then placed
by hand. The result is a list of strings consumed by pixelkit.Canvas.sprite.
"""
from __future__ import annotations
import math

# Character palette (Helena, the Code Mage). Taken from the approved photo:
# dark-brown hair with warm caramel lights, fair warm skin, brown eyes.
CHAR_KEY = {
    "K": "#150F1E",  # deep outline
    "h": "#21120F",  # hair deep
    "H": "#3A2117",  # hair base
    "j": "#5C3320",  # hair mid
    "J": "#8C522B",  # hair caramel
    "X": "#C2813F",  # hair caramel shine
    "q": "#7A55A6",  # violet rim light on hair
    "s": "#F1C6A8",  # skin
    "S": "#DCA386",  # skin shade
    "z": "#B97A63",  # skin deep shade
    "x": "#FBE0CB",  # skin light
    "b": "#EFAF9C",  # blush
    "m": "#8A4E40",  # skin line
    "e": "#24120E",  # lash / pupil
    "i": "#6A3A1F",  # iris
    "I": "#A9683A",  # iris amber
    "w": "#FFF8F2",  # highlight
    "W": "#E6D7D2",  # eye white
    "B": "#3A1F17",  # brow
    "l": "#D48A84",  # lip
    "L": "#A85F5E",  # lip line
    "r": "#3E2B5E",  # robe purple
    "R": "#292044",  # robe indigo (shade)
    "v": "#624589",  # mantle violet
    "V": "#8565AE",  # mantle light
    "u": "#4A3470",  # mantle shade
    "g": "#D4B477",  # gold
    "G": "#F0DDAA",  # gold light
    "d": "#9C7F45",  # gold dark
    "t": "#69B6B1",  # teal
    "T": "#ADE3DE",  # teal light
    "k": "#3F7F7B",  # teal dark
    "M": "#AA8DCC",  # amethyst
    "Q": "#6E4A9E",  # amethyst deep
    "Z": "#E7DAF7",  # amethyst glint
    "O": "#80522F",  # leather
    "U": "#4E301C",  # leather dark
    "n": "#1B1530",  # high collar
    "N": "#2E2550",  # collar light
    "p": "#EFE4CC",  # parchment
    "P": "#C5B596",  # parchment shade
    "o": "#2B2238",  # ink
    "c": "#15111F",  # charcoal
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
