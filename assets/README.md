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

- **One pixel grid.** Every shape is a whole-number rectangle, and `shape-rendering="crispEdges"` keeps the edges sharp at any size. Wide assets are 200 to 270 art pixels wide and shown at about 3x to 4x. The navigation buttons and seals are shown at 3x. As in JRPG dialogue portraits, the portrait uses twice the sprite resolution.
- **One palette,** taken from Helena's character sheet: midnight navy `#101426`, arcane indigo `#292044`, mystic violet `#624589`, moonlight lavender `#AA8DCC`, ancient gold `#D4B477` and digital-magic teal `#69B6B1`, plus parchment `#EFE4CC` for text. Every panel has a dark background, so it looks the same in GitHub's light and dark themes.
- **No web fonts.** GitHub's image proxy blocks them, so every letter is drawn as rectangles from the built-in 5x7 font.
- **Restrained motion.** The animations are CSS keyframes inside the SVG: a blink, slow breathing, candle flicker, floating code runes and crystal glow. Each SVG has `@media (prefers-reduced-motion: reduce)`, which stops all of it, and the static frame still makes sense.
- **No JavaScript, no external requests, no tracking.**

## Character reference

Helena's design follows her approved photo and the character sheet she supplied ("Helena, the Code Mage"). These traits are locked:

- **Hair:** wavy, shoulder-length dark brown with warm caramel lights, a near-centre part and softly curled ends.
- **Face:** light skin with warm undertones, a soft rounded face, naturally full dark brows, brown almond-shaped eyes and a calm, welcoming smile.
- **Costume:** a high indigo collar with gold edging, a gold crescent-moon clasp, an amethyst pendant and a violet mantle and hood over purple robes. The front panel carries the `</>` sigil. She wears a leather belt with a pouch and dark boots, and no hat.
- **Artefacts:** an amethyst staff inside geometric gold rings, a floating grimoire and an arcane circle with a `</>` sigil.

`character/character-sheet.svg` is the reference for any new pose.
