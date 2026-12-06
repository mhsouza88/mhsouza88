"""Builds every SVG in assets/ from the sprites in tools/.

Run:  python3 tools/build_assets.py
Standard library only; output is deterministic.
"""
from __future__ import annotations
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from pixelkit import Canvas, PALETTE, text_width  # noqa: E402
import sprites as S  # noqa: E402

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
OUT = os.path.join(ROOT, "assets")


def save(rel: str, canvas: Canvas, display_w: int | None = None):
    path = os.path.join(OUT, rel)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(canvas.svg(display_w))
    print(f"{rel:40s} {os.path.getsize(path):6d} B")


GLOW = (
    "@keyframes glow{0%,100%{opacity:.35}50%{opacity:1}}"
    ".glow{animation:glow 4s ease-in-out infinite}"
    ".d1{animation-delay:-.7s}.d2{animation-delay:-1.4s}.d3{animation-delay:-2.1s}"
    ".d4{animation-delay:-2.8s}.d5{animation-delay:-3.5s}"
)
TWINKLE = (
    "@keyframes tw{0%,100%{opacity:.2}50%{opacity:.9}}"
    ".tw{animation:tw 5s steps(4) infinite}"
)

# ---------------------------------------------------------------- dividers
ROMAN = ["I", "II", "III", "IV", "V", "VI", "VII"]


def divider(numeral: str | None, name: str):
    c = Canvas(200, 13, 4, title="Ornamental divider" + (f", chapter {numeral}" if numeral else ""))
    c.css.append(GLOW)
    mid = 100
    # tapering rule
    for side in (-1, 1):
        def seg(a, b, col):
            x0, x1 = sorted((mid + side * a, mid + side * b))
            c.rect(x0, 6, x1 - x0 + 1, 1, col)
        seg(12, 61, "gold"); seg(62, 87, "gold2"); seg(88, 92, "violet")
        for i in range(0, 40, 4):
            c.px(mid + side * (16 + i), 4 if i % 8 else 8, "gold2")
        # end finial
        c.diamond(mid + side * 92, 6, 1, "gold2")
    if numeral:
        w = text_width(numeral) + 8
        c.frame(mid - w // 2 - 2, 0, w + 4, 13, fill="navy2", corners=False)
        c.text_center(mid, 3, numeral, "gold3")
    else:
        c.diamond(mid, 6, 4, "gold2"); c.diamond(mid, 6, 3, "teal2"); c.diamond(mid, 6, 1, "teal")
        c.begin("glow"); c.diamond(mid, 6, 2, "teal3"); c.end()
    save(f"ui/{name}.svg", c, 800)


# ---------------------------------------------------------------- navigation
NAV = [
    ("profile", "ABOUT", S.HAT, "Character sheet: about Helena"),
    ("skills", "SKILLS", S.TREE, "Skill tree: technical skills"),
    ("quests", "QUESTS", S.SCROLL, "Quest log: featured projects"),
    ("seals", "SEALS", S.SEAL, "Seals: education and certifications"),
    ("map", "MAP", S.MAP, "World map: professional journey"),
    ("contact", "CONTACT", S.LETTER, "Open a new quest: contact"),
]


def nav_button(slug, label, sprite, desc):
    c = Canvas(48, 34, 3, title=desc)
    c.frame(0, 0, 48, 34, fill="navy2", corners=False, inner=False)
    c.rect(4, 4, 40, 19, "indigo")
    c.sprite(16, 5, sprite, S.KEY)
    c.text_center(24, 25, label, "parch")
    save(f"ui/nav-{slug}.svg", c, 132)


# ---------------------------------------------------------------- skill tree
SCHOOLS = [  # (key, line1, line2, side, row)
    ("frontend", "FRONTEND", "", "L", 0),
    ("testing", "TESTING &", "QUALITY", "L", 1),
    ("design", "DESIGN &", "A11Y", "L", 2),
    ("backend", "BACKEND", "", "R", 0),
    ("cloud", "CLOUD &", "DEVOPS", "R", 1),
    ("ai", "AI &", "EMERGING", "R", 2),
]


def skill_tree():
    c = Canvas(200, 112, 4, title="Skill tree",
               desc="Six schools of engineering magic branch from one codex: Frontend, Testing and Quality, "
                    "Design and Accessibility, Backend, Cloud and DevOps, AI and Emerging technologies.")
    c.css.append(GLOW + TWINKLE)
    c.frame(0, 0, 200, 112, fill="navy")
    # starfield
    c.begin("tw")
    for (x, y) in ((12, 10), (60, 14), (140, 9), (186, 18), (70, 60), (132, 64), (18, 98), (182, 96), (50, 86), (150, 88)):
        c.star(x, y, "lav2")
    c.end()
    c.begin("tw d3")
    for (x, y) in ((44, 30), (156, 36), (84, 100), (118, 26)):
        c.star(x, y, "lav", big=True)
    c.end()
    cx = 100
    # trunk
    c.rect(cx - 1, 16, 3, 76, "gold2"); c.rect(cx - 1, 16, 1, 76, "gold")
    # crown crystal
    c.diamond(cx, 10, 5, "teal2"); c.diamond(cx, 10, 3, "teal")
    c.begin("glow"); c.diamond(cx, 9, 1, "teal3"); c.end()
    # codex at the root
    c.sprite(cx - 8, 91, [
        "  oooooo oooooo ",
        " oppppppopppppPo",
        " opiiiipopiiipPo",
        " opppppPoPppppPo",
        " opiiipPoPiiipPo",
        " oppppPPoPPpppPo",
        " oPPPPddoddPPPPo",
        "  oooddddddooo  ",
        "     oooooo     ",
    ], S.KEY)
    for i, (key, l1, l2, side, row) in enumerate(SCHOOLS):
        ny = 12 + row * 30
        nx = 22 if side == "L" else 163
        midy = ny + 7
        # branch
        x0, x1 = (nx + 15, cx - 2) if side == "L" else (cx + 2, nx - 1)
        for x in range(x0, x1 + 1):
            c.px(x, midy, "gold" if (x // 2) % 2 == 0 else "gold2")
        c.diamond(cx, midy, 2, "gold"); c.px(cx, midy, "gold3")
        # node frame
        c.rect(nx, ny, 15, 15, "gold2"); c.rect(nx + 1, ny + 1, 13, 13, "indigo")
        c.rect(nx, ny, 15, 1, "gold"); c.rect(nx, ny, 1, 15, "gold")
        c.begin(f"glow d{i % 6}" if i % 6 else "glow")
        c.rect(nx + 1, ny + 1, 13, 13, "violet")
        c.end()
        c.sprite(nx + 2, ny + 2, S.SCHOOLS[key], S.KEY)
        # labels sit beside the node, toward the trunk
        lx = nx + 18 if side == "L" else nx - 3
        anchor = (lambda s: lx) if side == "L" else (lambda s: lx - text_width(s))
        c.text(anchor(l1), ny - 2, l1, "parch")
        if l2:
            c.text(anchor(l2), ny + 9, l2, "lav")
    save("skills/skill-tree.svg", c, 800)


# ---------------------------------------------------------------- quest cards
QUESTS = [
    ("paraiso-dos-cupcakes", "PARAISO DOS CUPCAKES", "I · ACADEMIC · 2025", S.CUPCAKE),
    ("cadastro-clientes", "CLIENT REGISTRY", "II · ANGULAR · 2023", S.LEDGER),
    ("wired-women", "WIRED WOMEN", "III · HACKATHON · 2022", S.CONSTELLATION),
    ("hackifood", "HACK IFOOD", "IV · HACKATHON · 2022", S.BOWL),
]


def quest_card(slug, title, sub, emblem):
    c = Canvas(200, 30, 4, title=f"Quest card: {title.title()}")
    c.css.append(TWINKLE)
    c.frame(0, 0, 200, 30, fill="navy2")
    c.rect(7, 6, 20, 18, "indigo"); c.rect(7, 6, 20, 1, "gold2"); c.rect(7, 23, 20, 1, "gold2")
    c.sprite(9, 7, emblem, S.KEY)
    c.text(33, 7, title, "gold3", shadow="gold2")
    c.text(33, 18, sub, "lav")
    c.begin("tw"); c.star(188, 9, "lav", big=True); c.end()
    c.begin("tw d2"); c.star(180, 20, "lav2"); c.end()
    save(f"quests/{slug}.svg", c, 800)


# ---------------------------------------------------------------- seals
SEAL_COLOURS = {  # wax colours per issuer; no logos are used
    "google": {"r": "teal", "R": "teal2"},
    "microsoft": {"r": "lav2", "R": "violet"},
    "oracle": {"r": "red", "R": "red2"},
}
SEALS = [
    ("gemini-agent-development", "google", "GOOGLE", "GEMINI", "AGENT DEV"),
    ("gemini-deployment", "google", "GOOGLE", "GEMINI", "DEPLOYMENT"),
    ("az-900", "microsoft", "MICROSOFT", "AZURE", "AZ-900"),
    ("oci-foundations-2025", "oracle", "ORACLE", "OCI 2025", "1Z0-1085-25"),
    ("oracle-data-platform-2025", "oracle", "ORACLE", "DATA 2025", "1Z0-1195-25"),
    ("agentic-ai-foundations", "oracle", "ORACLE", "AGENTIC AI", "1Z0-1157-26"),
]


def seal(slug, issuer, issuer_label, line1, line2):
    w = 76
    c = Canvas(w, 54, 3, title=f"Seal: {issuer_label.title()} {line1.title()} {line2} certification")
    c.css.append(GLOW)
    c.frame(0, 0, w, 54, fill="navy2", corners=False)
    key = dict(S.KEY); key.update(SEAL_COLOURS[issuer])
    c.sprite(w // 2 - 8, 4, S.SEAL, key)
    c.begin("glow"); c.px(w // 2 + 1, 9, "gold3"); c.end()
    c.text_center(w // 2, 23, issuer_label, "lav")
    c.text_center(w // 2, 33, line1, "parch")
    c.text_center(w // 2, 42, line2, "parch2")
    save(f"seals/{slug}.svg", c, w * 3)


# ---------------------------------------------------------------- journey map
JOURNEY = [
    (S.GLOBE, "IR DEGREE", "UFRRJ", "top"),
    (S.SCHOOLS["design"], "BOOTCAMPS", "HACKATHONS", "bottom"),
    (S.SCHOOLS["backend"], "SOFTWARE ENG", "BSC + MBA", "top"),
    (S.HALL, "IBM", "APP DEVELOPER", "bottom"),
    (S.SCHOOLS["ai"], "NEXT QUEST", "AGENTIC AI", "top"),
]


def journey_map():
    c = Canvas(240, 76, 4, title="Journey map",
               desc="A path through five waypoints: International Relations, bootcamps and hackathons, "
                    "Software Engineering bachelor's and MBA, Application Developer at IBM, and the next quest, agentic AI.")
    c.css.append(GLOW + TWINKLE)
    c.frame(0, 0, 240, 76, fill="navy")
    c.begin("tw")
    for (x, y) in ((40, 12), (96, 58), (150, 10), (200, 58), (12, 56), (230, 30)):
        c.star(x, y, "lav2")
    c.end()
    xs = [24, 72, 120, 168, 216]
    ys = {"top": 23, "bottom": 39}
    pts = [(x, ys[pos] + 6) for x, (_, _, _, pos) in zip(xs, JOURNEY)]
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        n = x1 - x0
        for k in range(0, n, 2):
            c.px(x0 + k, round(y0 + (y1 - y0) * k / n), "gold" if (k // 2) % 2 == 0 else "gold2")
    for i, (x, (spr, l1, l2, pos)) in enumerate(zip(xs, JOURNEY)):
        y = ys[pos]
        last = i == len(JOURNEY) - 1
        c.rect(x - 7, y - 1, 15, 15, "gold2"); c.rect(x - 6, y, 13, 13, "teal2" if last else "indigo")
        if last:
            c.begin("glow"); c.rect(x - 6, y, 13, 13, "teal"); c.end()
        c.sprite(x - 5, y + 1, spr, S.KEY)

        def place(txt, ty, col):
            w = text_width(txt)
            tx = min(max(x - w // 2, 6), 234 - w)
            c.text(tx, ty, txt, col)
        if pos == "top":
            place(l1, 6, "parch"); place(l2, 14, "lav")
        else:
            place(l1, 56, "parch"); place(l2, 64, "lav")
    save("ui/journey-map.svg", c, 840)


def main():
    for i, n in enumerate(ROMAN):
        divider(n, f"divider-{i + 1}")
    divider(None, "divider")
    for n in NAV:
        nav_button(*n)
    skill_tree()
    for q in QUESTS:
        quest_card(*q)
    for s in SEALS:
        seal(*s)
    journey_map()


def build_scenes():
    import scenes
    save("hero/hero-banner.svg", scenes.hero(), 840)
    save("character/portrait.svg", scenes.portrait(), 224)
    save("character/workstation.svg", scenes.workstation(), 800)
    save("character/character-sheet.svg", scenes.character_sheet(), 840)


if __name__ == "__main__":
    main()
    build_scenes()
