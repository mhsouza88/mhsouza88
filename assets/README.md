# Assets: The Developer's Codex

Every image in this folder is **original pixel art generated from code**. No stock images, AI-generated images, game sprites or logos are used. The certification seals use issuer colours only, never trademarks.

## Rebuild

```sh
python3 tools/build_assets.py
```

You only need Python 3.8 or later, with no packages. The output is the same on every run, so a diff shows exactly what changed. Edit the generator, not the SVG files.

| File | What it holds |
|---|---|
| `tools/pixelkit.py` | SVG canvas, palette, 5x7 pixel font, frames and ornaments |
| `tools/painter.py` | Grid painter (shapes and hand-placed pixels) and the character palette |
| `tools/character.py` | Locked design of Helena, the Code Mage: portrait and full-body sprites |
| `tools/sprites.py` | 16x16 icons, skill-school glyphs and quest emblems |
| `tools/scenes.py` | Hero banner, animated portrait, workstation, character sheet |
| `tools/build_assets.py` | Builds everything into `assets/` |

## Folders

| Folder | Contents |
|---|---|
| `hero/` | Title-screen banner |
| `character/` | Animated portrait, workstation scene, character sheet |
| `skills/` | Skill tree |
| `quests/` | Quest-card headers for featured projects |
| `seals/` | Certification seals |
| `ui/` | Navigation buttons, chapter dividers, journey map |

## Rules the art follows

- **One pixel grid.** Every shape is a whole-number rectangle, and `shape-rendering="crispEdges"` keeps the edges sharp at any size. Wide assets are 200 or 240 art pixels wide and shown at about 4x. The navigation buttons and seals are shown at 3x.
- **One palette.** Midnight navy `#0E1230`, indigo `#1E2257`, violet `#4B3F72`, lavender `#B8A9D9`, antique gold `#C9A54C`, charcoal `#1A1A22` and teal `#3FA7A3`, plus parchment `#E9DFC4` for text. Every panel has a dark background, so it looks the same in GitHub's light and dark themes.
- **No web fonts.** GitHub's image proxy blocks them, so every letter is drawn as rectangles from the built-in 5x7 font.
- **Restrained motion.** The animations are CSS keyframes inside the SVG: a blink, slow breathing, candle flicker, floating code runes and crystal glow. Each SVG has `@media (prefers-reduced-motion: reduce)`, which stops all of it, and the static frame still makes sense.
- **No JavaScript, no external requests, no tracking.**

## Character reference

Helena's design comes from a photo she approved, and these traits are locked: shoulder-length dark-brown hair with a centre part and warm caramel lights, fair warm skin, a soft rounded face, defined dark brows, brown eyes with no glasses, and a calm closed-mouth smile. Her outfit is a dark top under a midnight robe and violet mantle with antique-gold trim, plus a teal crystal pendant. `character/character-sheet.svg` is the reference for any new pose.
