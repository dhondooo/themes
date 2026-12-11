# Dhondooo Themes

Thirteen design languages from my apps and sites, each in light and dark: **[themes.dhondooo.com](https://themes.dhondooo.com)**

A language here is more than a palette. Each has its own type, shape, depth, motion, texture and layout, and themes
that differed only in colour are kept as colour variants of one language. Every palette has 26 colour tokens per mode,
checked for contrast (14 pairs in each mode, all passing), and every language has a `DESIGN.md` that says how to use it.

| Language | In one line | Palettes | Files |
|---|---|---|---|
| [Neobrutal](https://themes.dhondooo.com/neobrutal/) | Loud, honest, printed. | 3 | [DESIGN.md](public/neobrutal/DESIGN.md) · [tokens.css](public/neobrutal/tokens.css) |
| [Terminal HUD](https://themes.dhondooo.com/hud/) | A heads-up display for people who live in the terminal. | 1 | [DESIGN.md](public/hud/DESIGN.md) · [tokens.css](public/hud/tokens.css) |
| [Blueprint](https://themes.dhondooo.com/blueprint/) | A technical drawing you can click. | 1 | [DESIGN.md](public/blueprint/DESIGN.md) · [tokens.css](public/blueprint/tokens.css) |
| [Glass Luxury](https://themes.dhondooo.com/glass/) | Private banking at night. | 2 | [DESIGN.md](public/glass/DESIGN.md) · [tokens.css](public/glass/tokens.css) |
| [Panaflex Poster](https://themes.dhondooo.com/poster/) | The hand-painted sale banner outside a Pakistani bazaar. | 2 | [DESIGN.md](public/poster/DESIGN.md) · [tokens.css](public/poster/tokens.css) |
| [Instrument Cluster](https://themes.dhondooo.com/cluster/) | A luxury car's dashboard at night. | 2 | [DESIGN.md](public/cluster/DESIGN.md) · [tokens.css](public/cluster/tokens.css) |
| [Native iOS](https://themes.dhondooo.com/native/) | Feels like it shipped with the phone. | 2 | [DESIGN.md](public/native/DESIGN.md) · [tokens.css](public/native/tokens.css) |
| [Slate Product](https://themes.dhondooo.com/slate/) | The quiet, competent product UI most of your apps share: slate neutrals, 10-12px corners, soft shadows and one bright accent. | 6 | [DESIGN.md](public/slate/DESIGN.md) · [tokens.css](public/slate/tokens.css) |
| [Feature-coded Dashboard](https://themes.dhondooo.com/feature/) | Every area of the app owns a colour, and that colour follows you: its icon tile, its charts, its screen header. | 6 | [DESIGN.md](public/feature/DESIGN.md) · [tokens.css](public/feature/tokens.css) |
| [Editorial](https://themes.dhondooo.com/editorial/) | A well-set newspaper or a family archive. | 4 | [DESIGN.md](public/editorial/DESIGN.md) · [tokens.css](public/editorial/tokens.css) |
| [Soft Rounded](https://themes.dhondooo.com/soft/) | Warm, safe and a bit playful. | 3 | [DESIGN.md](public/soft/DESIGN.md) · [tokens.css](public/soft/tokens.css) |
| [Neon Arcade](https://themes.dhondooo.com/arcade/) | A cyber-western pinball table. | 1 | [DESIGN.md](public/arcade/DESIGN.md) · [tokens.css](public/arcade/tokens.css) |
| [Material Product](https://themes.dhondooo.com/material/) | The familiar Material layout: a coloured app bar, elevated cards, an extended floating action button and uppercase text buttons. | 1 | [DESIGN.md](public/material/DESIGN.md) · [tokens.css](public/material/tokens.css) |

[Neobrutal](https://themes.dhondooo.com/neobrutal/) styles [apps.dhondooo.com](https://apps.dhondooo.com) and
[Blueprint](https://themes.dhondooo.com/blueprint/) styles [skills.dhondooo.com](https://skills.dhondooo.com).

## Use one

```html
<link rel="stylesheet" href="https://themes.dhondooo.com/neobrutal/tokens.css">
```

The file follows the system's light or dark setting. Pin a mode with `<html data-mode="dark">`, and pick a colour
variant with `<html data-variant="kirkut">`. The token names are the same in every language (`--bg`, `--surface`,
`--text`, `--accent`, `--focus` and so on), so switching language is switching one file; what changes is how the
components are built, which each `DESIGN.md` describes.

## Build

Standard-library Python, no dependencies. Colour is in `generator/langs.py`, everything else about a language
(fonts, radii, shadows, motion, component rules) in `generator/system.py`, and `generator/tokens.py` turns the
eleven hand-picked roles of each palette into the full token set in OKLCH, fixing and recording any contrast failure.

```bash
python3 generator/build.py          # write public/
python3 generator/build.py --check  # fail if public/ is stale
```

`public/` is committed and served as-is by Cloudflare Pages with no build step. `public/assets/site.css`,
`mode.js`, `app.js`, `favicon.svg` and `_headers` are hand-written; everything else in `public/` is generated.
Pages carry no inline style attributes, because the Content-Security-Policy in `_headers` would drop them.

## Support

Free to use. If it helped and you feel like saying thanks, there's a [Patreon](https://patreon.com/dhondooo). Entirely optional.

## Licence

MIT
