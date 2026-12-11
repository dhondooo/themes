---
name: Panaflex Poster
id: poster
version: 1.0.0
modes: [light, dark]
fonts: {display: 'Anton', body: 'Archivo 600', mono: 'JetBrains Mono'}
variants: [primary, chaupar]
origin: Shandaar Sale
url: https://themes.dhondooo.com/poster/
---

# Panaflex Poster

> The hand-painted sale banner outside a Pakistani bazaar. Condensed shouting type, starburst stickers, blocks of sign-yellow and poster-red on royal blue. Built to be read from across the street.

## At a glance

| | |
|---|---|
| Type | Display in Anton, uppercase, with a hard red offset shadow. Body in Archivo 600 at a large size. Short lines only. |
| Shape | 2px corners, 3px outlines in sign-yellow (dark) or royal blue (light). |
| Depth | Offset colour shadows: red under headlines, ink under blocks. |
| Colour | Royal blue, poster red, sign yellow. Each block is one solid colour; no tints. |
| Motion | Buttons tilt -1° and grow 3% on hover, like a sign catching the wind. |
| Texture | None: flat paint. |
| Layout | Stacked blocks, a starburst on the hero, the price or number as the biggest thing on screen. |

**Use it for:** Deals, promotions, local commerce, anything that has to shout.

**Avoid:** Thin type, greys, subtle anything.

## Typography

| Role | Family | Notes |
|---|---|---|
| Display | `Anton, Impact, sans-serif` | 400 weight, tracking 0.01em, size `clamp(2.6rem, 1.8rem + 3.6vw, 4rem)` |
| Body | `Archivo, system-ui, sans-serif` | 15-17px, line height 1.55 |
| Mono | `"JetBrains Mono", ui-monospace, monospace` | Code, figures in tables, labels where the language uses them |

Load: `https://fonts.googleapis.com/css2?family=Anton&family=Archivo:wght@500;600;800&family=JetBrains+Mono:wght@400&display=swap`

## Colour

Every token exists in light and dark. Text tokens are checked against the grounds they sit on; the numbers are in the contrast table below.

| Token | Role | Light | Dark |
|---|---|---|---|
| `--bg` | Page ground | `#fff8d6` | `#002244` |
| `--surface` | Cards and panels | `#ffffff` | `#0a2e5c` |
| `--surface-raised` | Raised, hovered or selected surface | `#fff1a8` | `#123a6d` |
| `--surface-inset` | Inputs and code wells | `#ffffff` | `#001a33` |
| `--text` | Body text | `#001a33` | `#ffffff` |
| `--text-2` | Secondary text | `#24405f` | `#c9d6e8` |
| `--text-3` | Hints and placeholders: large or auxiliary text only | `#4a6280` | `#9fb0c6` |
| `--line` | Hairline dividers | `#f0d97a` | `#1f4573` |
| `--line-strong` | Outlines of controls | `#002244` | `#fff200` |
| `--accent` | Primary fill | `#d7141c` | `#ed1c24` |
| `--accent-hover` | Primary fill on hover | `#b90c15` | `#fa4c45` |
| `--accent-subtle` | Tinted background for accent tags | `#ffe7e4` | `#3d3759` |
| `--accent-text` | Accent used as text: links, tags | `#d30817` | `#f8887d` |
| `--on-accent` | Label on the primary fill | `#ffffff` | `#000000` |
| `--accent-2` | Secondary fill | `#0054a6` | `#fff200` |
| `--on-accent-2` | Label on the secondary fill | `#ffffff` | `#000000` |
| `--success` | Success text | `#126d33` | `#89e29d` |
| `--success-subtle` | Success background | `#e8f0e9` | `#194a69` |
| `--warning` | Warning text | `#8d5e01` | `#fdcb84` |
| `--warning-subtle` | Warning background | `#f4eee7` | `#314767` |
| `--danger` | Danger text | `#9e2d28` | `#feb6ad` |
| `--danger-subtle` | Danger background | `#f8eae8` | `#33446a` |
| `--info` | Info text | `#155d9c` | `#a5cffb` |
| `--info-subtle` | Info background | `#e8eef6` | `#224674` |
| `--focus` | Focus ring | `#d7141c` | `#ed1c24` |
| `--selection` | Text selection | `#fcc2a3` | `#493145` |

### Contrast

| Pair | Light | Dark | Needs |
|---|---|---|---|
| Body text on page | 16.44:1 | 16.0:1 | 7.0:1 |
| Body text on card | 17.56:1 | 13.48:1 | 7.0:1 |
| Secondary text on card | 10.64:1 | 9.16:1 | 4.5:1 |
| Secondary text on raised | 9.32:1 | 7.7:1 | 4.5:1 |
| Hint text on card | 6.27:1 | 6.1:1 | 3.0:1 |
| Link / accent text on card | 5.5:1 | 5.65:1 | 4.5:1 |
| Label on primary button | 5.24:1 | 4.79:1 | 4.5:1 |
| Label on secondary fill | 7.45:1 | 17.95:1 | 4.5:1 |
| Control outline on card | 16.0:1 | 11.52:1 | 3.0:1 |
| Focus ring on page | 4.9:1 | 3.65:1 | 3.0:1 |
| Success text on its tint | 5.54:1 | 6.04:1 | 4.5:1 |
| Warning text on its tint | 4.88:1 | 6.31:1 | 4.5:1 |
| Danger text on its tint | 6.27:1 | 5.75:1 | 4.5:1 |
| Info text on its tint | 5.85:1 | 5.88:1 | 4.5:1 |

## Shape, depth and motion

| Token | Value |
|---|---|
| `--radius` | `2px` |
| `--radius-lg` | `2px` |
| `--radius-tag` | `2px` |
| `--border-width` | `3px` |
| `--shadow` | `6px 6px 0 color-mix(in srgb, var(--text) 22%, transparent)` |
| `--shadow-button` | `none` |
| `--duration` | `160ms` |
| `--ease` | `ease-out` |

Motion is turned off under `prefers-reduced-motion`; `tokens.css` sets `--duration: 0ms` there.

## Components

- **Button.** Anton uppercase, 18px, accent fill, 3px --line-strong outline. Hover: rotate(-1.5deg) scale(1.04).
- **Input.** Surface with a 3px outline; focus in --focus.
- **Card.** 3px --line-strong outline and an offset ink shadow. The headline figure sits on a solid --accent-2 block.
- **Tag.** Solid --accent or --line-strong blocks, uppercase 800.
- **Alert.** Uppercase 800 with a 3px outline.
- **Code.** Inset surface; kept plain so the poster stays loud elsewhere.
- **Nav.** Anton uppercase brand, a 3px rule in --line-strong, a diamond logo.

### States

Every interactive element has five: default, hover, pressed, focus and disabled. Focus is always a visible 2px ring in `--focus`; disabled uses `--surface-raised` with `--text-3` and loses its shadow. Hover and pressed are described per component above.

## Colour variants

A variant changes colour only; type, shape, depth, motion and layout stay the language's own. Set `data-variant` on `<html>` to use one.

| Variant | `data-variant` | Source | Accent (light / dark) | Ground (light / dark) |
|---|---|---|---|---|
| Chaupar Festive | `chaupar` | dosti-games · concept | `#b45309` / `#f59e0b` | `#fdf2e3` / `#2c1810` |

## Using it

```html
<link rel="stylesheet" href="https://themes.dhondooo.com/poster/tokens.css">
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

Files: [`tokens.css`](tokens.css) · [`tokens.json`](tokens.json) · live specimen at https://themes.dhondooo.com/poster/
