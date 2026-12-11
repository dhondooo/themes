---
name: Neobrutal
id: neobrutal
version: 1.0.0
modes: [light, dark]
fonts: {display: 'Space Grotesk 700', body: 'Plus Jakarta Sans', mono: 'JetBrains Mono'}
variants: [primary, kirkut, khakay]
origin: apps.dhondooo.com; Kirkut
url: https://themes.dhondooo.com/neobrutal/
---

# Neobrutal

> Loud, honest, printed. Thick ink outlines, hard offset shadows that never blur, square corners and sticker-yellow labels. Everything looks like it could be cut out and stuck on a laptop.

In use on [apps.dhondooo.com](https://apps.dhondooo.com).

## At a glance

| | |
|---|---|
| Type | Display in Space Grotesk 700, tight tracking. Body in Plus Jakarta Sans. Labels and tags in JetBrains Mono. Big jumps between sizes, no in-between weights. |
| Shape | 0px corners. 2.5px solid outlines on every container, button and tag. |
| Depth | One elevation only: a hard offset shadow (5px on cards, 3px on buttons) in the outline colour. No blur, ever. |
| Colour | Ink and paper carry the page. Green is a fill for the main action, never text. Yellow is for stickers and tags. |
| Motion | Buttons lift up-left on hover (shadow grows), and snap flat into the shadow on press. 120ms, linear. |
| Texture | None. Flat paper. |
| Layout | Blocky grid, generous gutters, one tilted sticker per screen. |

**Use it for:** Directories, catalogues, tools with personality.

**Avoid:** Soft shadows, gradients, rounded corners, thin borders, green text.

## Typography

| Role | Family | Notes |
|---|---|---|
| Display | `"Space Grotesk", system-ui, sans-serif` | 700 weight, tracking -0.03em, size `clamp(2rem, 1.4rem + 2.6vw, 3rem)` |
| Body | `"Plus Jakarta Sans", system-ui, sans-serif` | 15-17px, line height 1.55 |
| Mono | `"JetBrains Mono", ui-monospace, monospace` | Code, figures in tables, labels where the language uses them |

Load: `https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@500;700&family=Plus+Jakarta+Sans:wght@400;600;700;800&family=JetBrains+Mono:wght@400;600;700&display=swap`

## Colour

Every token exists in light and dark. Text tokens are checked against the grounds they sit on; the numbers are in the contrast table below.

| Token | Role | Light | Dark |
|---|---|---|---|
| `--bg` | Page ground | `#fffbeb` | `#16140f` |
| `--surface` | Cards and panels | `#ffffff` | `#221f18` |
| `--surface-raised` | Raised, hovered or selected surface | `#fef3c7` | `#2c2820` |
| `--surface-inset` | Inputs and code wells | `#ffffff` | `#1b1913` |
| `--text` | Body text | `#0a0a0a` | `#fffbeb` |
| `--text-2` | Secondary text | `#3f3f46` | `#d6d0bd` |
| `--text-3` | Hints and placeholders: large or auxiliary text only | `#6b6b73` | `#a39e8f` |
| `--line` | Hairline dividers | `#d9d2bd` | `#4a4538` |
| `--line-strong` | Outlines of controls | `#0a0a0a` | `#fffbeb` |
| `--accent` | Primary fill | `#4ade80` | `#4ade80` |
| `--accent-hover` | Primary fill on hover | `#2eca6d` | `#62f293` |
| `--accent-subtle` | Tinted background for accent tags | `#edfcf0` | `#2f3d29` |
| `--accent-text` | Accent used as text: links, tags | `#198245` | `#4ade80` |
| `--on-accent` | Label on the primary fill | `#000000` | `#000000` |
| `--accent-2` | Secondary fill | `#fde047` | `#fde047` |
| `--on-accent-2` | Label on the secondary fill | `#000000` | `#000000` |
| `--success` | Success text | `#126d33` | `#89e29d` |
| `--success-subtle` | Success background | `#e8f0e9` | `#323a2b` |
| `--warning` | Warning text | `#8d5e01` | `#fdcb84` |
| `--warning-subtle` | Warning background | `#f4eee7` | `#403728` |
| `--danger` | Danger text | `#9e2d28` | `#feb6ad` |
| `--danger-subtle` | Danger background | `#f8eae8` | `#40342d` |
| `--info` | Info text | `#155d9c` | `#a5cffb` |
| `--info-subtle` | Info background | `#e8eef6` | `#353837` |
| `--focus` | Focus ring | `#198245` | `#4ade80` |
| `--selection` | Text selection | `#d5f4cd` | `#2b452b` |

### Contrast

| Pair | Light | Dark | Needs |
|---|---|---|---|
| Body text on page | 19.09:1 | 17.75:1 | 7.0:1 |
| Body text on card | 19.8:1 | 15.86:1 | 7.0:1 |
| Secondary text on card | 10.44:1 | 10.66:1 | 4.5:1 |
| Secondary text on raised | 9.38:1 | 9.51:1 | 4.5:1 |
| Hint text on card | 5.28:1 | 6.14:1 | 3.0:1 |
| Link / accent text on card | 4.86:1 | 9.44:1 | 4.5:1 |
| Label on primary button | 12.05:1 | 12.05:1 | 4.5:1 |
| Label on secondary fill | 15.93:1 | 15.93:1 | 4.5:1 |
| Control outline on card | 19.8:1 | 15.86:1 | 3.0:1 |
| Focus ring on page | 4.69:1 | 10.56:1 | 3.0:1 |
| Success text on its tint | 5.54:1 | 7.56:1 | 4.5:1 |
| Warning text on its tint | 4.88:1 | 7.83:1 | 4.5:1 |
| Danger text on its tint | 6.27:1 | 7.16:1 | 4.5:1 |
| Info text on its tint | 5.85:1 | 7.29:1 | 4.5:1 |

## Shape, depth and motion

| Token | Value |
|---|---|
| `--radius` | `0px` |
| `--radius-lg` | `0px` |
| `--radius-tag` | `0px` |
| `--border-width` | `2.5px` |
| `--shadow` | `5px 5px 0 var(--line-strong)` |
| `--shadow-button` | `3px 3px 0 var(--line-strong)` |
| `--duration` | `120ms` |
| `--ease` | `linear` |

Motion is turned off under `prefers-reduced-motion`; `tokens.css` sets `--duration: 0ms` there.

## Components

- **Button.** Accent fill, 2.5px outline in --line-strong, 3px hard shadow. Hover: translate(-2px,-2px) and the shadow grows to 5px. Pressed: translate(3px,3px) with no shadow, so it sits in its own shadow. Label 700 weight, never accent-coloured text.
- **Input.** Surface fill, 2.5px --line-strong outline, square. Focus: 2px --focus outline offset 2px.
- **Card.** Surface fill, 2.5px --line-strong outline, 5px hard shadow. Hover lifts like a button.
- **Tag.** Mono 600, --accent-2 fill with near-black text and a 2px outline. Tilt one sticker per screen by 4-6 degrees.
- **Alert.** Tinted fill, 2.5px outline in the message colour, 3px hard shadow in the same colour.
- **Code.** Always ink (#0a0a0a) with cream text in both modes, a 2.5px outline and a 4px shadow in --accent.
- **Nav.** Surface bar with a 2.5px rule under it; links in mono 700.

### States

Every interactive element has five: default, hover, pressed, focus and disabled. Focus is always a visible 2px ring in `--focus`; disabled uses `--surface-raised` with `--text-3` and loses its shadow. Hover and pressed are described per component above.

## Colour variants

A variant changes colour only; type, shape, depth, motion and layout stay the language's own. Set `data-variant` on `<html>` to use one.

| Variant | `data-variant` | Source | Accent (light / dark) | Ground (light / dark) |
|---|---|---|---|---|
| Tape-Ball | `kirkut` | Kirkut · app/theme/colors.ts + colorsDark.ts | `#15d74f` / `#22c55e` | `#f2ffd6` / `#0d120a` |
| Ink Flow | `khakay` | khakay · concept | `#ef4444` / `#f87171` | `#ffffff` / `#09090b` |

## Using it

```html
<link rel="stylesheet" href="https://themes.dhondooo.com/neobrutal/tokens.css">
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

Files: [`tokens.css`](tokens.css) · [`tokens.json`](tokens.json) · live specimen at https://themes.dhondooo.com/neobrutal/
