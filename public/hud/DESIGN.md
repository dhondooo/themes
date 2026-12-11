---
name: Terminal HUD
id: hud
version: 1.0.0
modes: [light, dark]
fonts: {display: 'JetBrains Mono 700', body: 'JetBrains Mono', mono: 'JetBrains Mono'}
variants: [primary]
origin: apps.dhondooo.com (Monochrome)
url: https://themes.dhondooo.com/hud/
---

# Terminal HUD

> A heads-up display for people who live in the terminal. Monospace everything, hairline rules, a faint microgrid and one phosphor status light. Colour is almost absent, so state is shown by inversion.

## At a glance

| | |
|---|---|
| Type | JetBrains Mono at every level. Headlines uppercase with a blinking block caret. Numbers tabular. |
| Shape | 0px corners. 1px hairlines. Buttons wear [ brackets ]. |
| Depth | Flat. Panels separate by hairline and by a one-step surface change, not by shadow. |
| Colour | Monochrome. The primary action is the text colour itself, shown inverted. Phosphor green is the only hue and means 'live' or 'OK'. |
| Motion | Hover inverts instantly (no tween). The caret blinks at 1Hz. Nothing slides. |
| Texture | 14px microgrid at 4% opacity behind everything. |
| Layout | Dense three-column console. Every panel has a label. |

**Use it for:** Developer tools, logs, CLIs on the web, status pages.

**Avoid:** Proportional fonts, rounded corners, more than one hue, decorative motion.

## Typography

| Role | Family | Notes |
|---|---|---|
| Display | `"JetBrains Mono", ui-monospace, monospace` | 700 weight, tracking 0, size `clamp(1.5rem, 1.2rem + 1.4vw, 2.1rem)` |
| Body | `"JetBrains Mono", ui-monospace, monospace` | 15-17px, line height 1.55 |
| Mono | `"JetBrains Mono", ui-monospace, monospace` | Code, figures in tables, labels where the language uses them |

Load: `https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@400;600;700&display=swap`

## Colour

Every token exists in light and dark. Text tokens are checked against the grounds they sit on; the numbers are in the contrast table below.

| Token | Role | Light | Dark |
|---|---|---|---|
| `--bg` | Page ground | `#f2f3f5` | `#050608` |
| `--surface` | Cards and panels | `#ffffff` | `#0b0d12` |
| `--surface-raised` | Raised, hovered or selected surface | `#e9ebee` | `#12151b` |
| `--surface-inset` | Inputs and code wells | `#f7f8fa` | `#07080b` |
| `--text` | Body text | `#0b0c0e` | `#e5e7eb` |
| `--text-2` | Secondary text | `#3b3f46` | `#a1a6b0` |
| `--text-3` | Hints and placeholders: large or auxiliary text only | `#666b74` | `#7a808c` |
| `--line` | Hairline dividers | `#d5d8dd` | `#22262e` |
| `--line-strong` | Outlines of controls | `#0b0c0e` | `#e5e7eb` |
| `--accent` | Primary fill | `#0b0c0e` | `#f5f5f5` |
| `--accent-hover` | Primary fill on hover | `#020304` | `#ffffff` |
| `--accent-subtle` | Tinted background for accent tags | `#ddddde` | `#2d2f34` |
| `--accent-text` | Accent used as text: links, tags | `#0b0c0e` | `#f5f5f5` |
| `--on-accent` | Label on the primary fill | `#ffffff` | `#000000` |
| `--accent-2` | Secondary fill | `#15803d` | `#4ade80` |
| `--on-accent-2` | Label on the secondary fill | `#ffffff` | `#000000` |
| `--success` | Success text | `#126d33` | `#89e29d` |
| `--success-subtle` | Success background | `#e8f0e9` | `#1c2926` |
| `--warning` | Warning text | `#8d5e01` | `#fdcb84` |
| `--warning-subtle` | Warning background | `#f4eee7` | `#2a2623` |
| `--danger` | Danger text | `#9e2d28` | `#feb6ad` |
| `--danger-subtle` | Danger background | `#f8eae8` | `#2b2427` |
| `--info` | Info text | `#155d9c` | `#a5cffb` |
| `--info-subtle` | Info background | `#e8eef6` | `#202630` |
| `--focus` | Focus ring | `#0b0c0e` | `#f5f5f5` |
| `--selection` | Text selection | `#a9aaac` | `#3c3d3f` |

### Contrast

| Pair | Light | Dark | Needs |
|---|---|---|---|
| Body text on page | 17.62:1 | 16.37:1 | 7.0:1 |
| Body text on card | 19.57:1 | 15.7:1 | 7.0:1 |
| Secondary text on card | 10.58:1 | 7.96:1 | 4.5:1 |
| Secondary text on raised | 8.86:1 | 7.48:1 | 4.5:1 |
| Hint text on card | 5.36:1 | 4.9:1 | 3.0:1 |
| Link / accent text on card | 19.57:1 | 17.83:1 | 4.5:1 |
| Label on primary button | 19.57:1 | 19.26:1 | 4.5:1 |
| Label on secondary fill | 5.02:1 | 12.05:1 | 4.5:1 |
| Control outline on card | 19.57:1 | 15.7:1 | 3.0:1 |
| Focus ring on page | 17.62:1 | 18.59:1 | 3.0:1 |
| Success text on its tint | 5.54:1 | 9.63:1 | 4.5:1 |
| Warning text on its tint | 4.88:1 | 10.04:1 | 4.5:1 |
| Danger text on its tint | 6.27:1 | 9.04:1 | 4.5:1 |
| Info text on its tint | 5.85:1 | 9.35:1 | 4.5:1 |

## Shape, depth and motion

| Token | Value |
|---|---|
| `--radius` | `0px` |
| `--radius-lg` | `0px` |
| `--radius-tag` | `0px` |
| `--border-width` | `1px` |
| `--shadow` | `none` |
| `--shadow-button` | `none` |
| `--duration` | `0ms` |
| `--ease` | `step-end` |

Motion is turned off under `prefers-reduced-motion`; `tokens.css` sets `--duration: 0ms` there.

## Components

- **Button.** Text-colour fill with page-colour label, wrapped in [ brackets ]. Hover inverts instantly: transparent fill, text-colour outline and label.
- **Input.** Inset surface, 1px outline. Focus: 2px --focus outline. Placeholder in --text-3.
- **Card.** Surface, 1px --line, no shadow, no radius, with a 10px uppercase label in its top-left corner.
- **Tag.** Transparent with a 1px outline and a leading #. Status tags use --accent-2 (phosphor).
- **Alert.** No fill and no box: a 3px rule on the left in the message colour.
- **Code.** Inset surface with a hairline; the prompt in --accent-text.
- **Nav.** '~/' before the brand, a blinking phosphor status dot, links in plain mono.

### States

Every interactive element has five: default, hover, pressed, focus and disabled. Focus is always a visible 2px ring in `--focus`; disabled uses `--surface-raised` with `--text-3` and loses its shadow. Hover and pressed are described per component above.

## Using it

```html
<link rel="stylesheet" href="https://themes.dhondooo.com/hud/tokens.css">
<!-- follows the system; or pin it: <html data-mode="dark"> -->
```

```css
body { background: var(--bg); color: var(--text); font-family: var(--font-body); }
h1 { font: var(--display-weight) var(--display-size)/1.05 var(--font-display); letter-spacing: var(--display-tracking); }
.button { background: var(--accent); color: var(--on-accent); border-radius: var(--radius); box-shadow: var(--shadow-button); transition: all var(--duration) var(--ease); }
.button:hover { background: var(--accent-hover); }
.button:focus-visible { outline: 2px solid var(--focus); outline-offset: 2px; }
.card { background: var(--surface); border: var(--border-width) solid var(--line); border-radius: var(--radius-lg); box-shadow: var(--shadow); }
a { color: var(--accent-text); }
```

Files: [`tokens.css`](tokens.css) · [`tokens.json`](tokens.json) · live specimen at https://themes.dhondooo.com/hud/
