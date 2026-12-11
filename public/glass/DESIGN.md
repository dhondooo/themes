---
name: Glass Luxury
id: glass
version: 1.0.0
modes: [light, dark]
fonts: {display: 'Instrument Serif', body: 'Manrope', mono: 'JetBrains Mono'}
variants: [primary, mystic]
origin: apps.dhondooo.com (Dark Luxury)
url: https://themes.dhondooo.com/glass/
---

# Glass Luxury

> Private banking at night. Frosted glass panels float over a slow emerald and champagne glow; a serif display face gives it the feel of a printed statement.

## At a glance

| | |
|---|---|
| Type | Display in Instrument Serif with one italic word. Body and UI in Manrope 500-700. Figures tabular. |
| Shape | 12px corners on controls, 18px on panels, pills for tags. |
| Depth | Translucent panels with 14px backdrop blur, a 1px inner highlight and a long soft shadow. |
| Colour | Near-black (or ivory) ground. Emerald for the main action, champagne gold for status and prestige details. |
| Motion | Buttons lift 2px and their glow widens on hover. 240ms ease-out-expo. |
| Texture | Two radial glows, emerald top-centre and gold lower-right. |
| Layout | Calm, centred hero; wide margins; few elements per row. |

**Use it for:** Finance, premium products, portfolios.

**Avoid:** Hard shadows, saturated backgrounds, dense tables in the hero.

## Typography

| Role | Family | Notes |
|---|---|---|
| Display | `"Instrument Serif", Georgia, serif` | 400 weight, tracking -0.01em, size `clamp(2.3rem, 1.6rem + 3vw, 3.4rem)` |
| Body | `Manrope, system-ui, sans-serif` | 15-17px, line height 1.55 |
| Mono | `"JetBrains Mono", ui-monospace, monospace` | Code, figures in tables, labels where the language uses them |

Load: `https://fonts.googleapis.com/css2?family=Instrument+Serif:ital@0;1&family=Manrope:wght@400;500;700&family=JetBrains+Mono:wght@400&display=swap`

## Colour

Every token exists in light and dark. Text tokens are checked against the grounds they sit on; the numbers are in the contrast table below.

| Token | Role | Light | Dark |
|---|---|---|---|
| `--bg` | Page ground | `#f7f5f0` | `#07080c` |
| `--surface` | Cards and panels | `#ffffff` | `#11141c` |
| `--surface-raised` | Raised, hovered or selected surface | `#f1eee6` | `#181c27` |
| `--surface-inset` | Inputs and code wells | `#fbfaf7` | `#0c0e14` |
| `--text` | Body text | `#12141a` | `#f3f4f6` |
| `--text-2` | Secondary text | `#4b5160` | `#aeb4c0` |
| `--text-3` | Hints and placeholders: large or auxiliary text only | `#6f7585` | `#868d9c` |
| `--line` | Hairline dividers | `#e6e1d5` | `#22262f` |
| `--line-strong` | Outlines of controls | `#9c937f` | `#5e6472` |
| `--accent` | Primary fill | `#047857` | `#10b981` |
| `--accent-hover` | Primary fill on hover | `#156349` | `#37cd93` |
| `--accent-subtle` | Tinted background for accent tags | `#e4eee9` | `#192e2d` |
| `--accent-text` | Accent used as text: links, tags | `#047857` | `#10b981` |
| `--on-accent` | Label on the primary fill | `#ffffff` | `#000000` |
| `--accent-2` | Secondary fill | `#a8862b` | `#d4af37` |
| `--on-accent-2` | Label on the secondary fill | `#000000` | `#000000` |
| `--success` | Success text | `#126d33` | `#89e29d` |
| `--success-subtle` | Success background | `#e8f0e9` | `#22302f` |
| `--warning` | Warning text | `#8d5e01` | `#fdcb84` |
| `--warning-subtle` | Warning background | `#f4eee7` | `#302d2d` |
| `--danger` | Danger text | `#9e2d28` | `#feb6ad` |
| `--danger-subtle` | Danger background | `#f8eae8` | `#312a31` |
| `--info` | Info text | `#155d9c` | `#a5cffb` |
| `--info-subtle` | Info background | `#e8eef6` | `#252d3a` |
| `--focus` | Focus ring | `#047857` | `#10b981` |
| `--selection` | Text selection | `#bbd1c3` | `#143229` |

### Contrast

| Pair | Light | Dark | Needs |
|---|---|---|---|
| Body text on page | 16.9:1 | 18.19:1 | 7.0:1 |
| Body text on card | 18.41:1 | 16.73:1 | 7.0:1 |
| Secondary text on card | 7.94:1 | 8.85:1 | 4.5:1 |
| Secondary text on raised | 6.85:1 | 8.17:1 | 4.5:1 |
| Hint text on card | 4.61:1 | 5.53:1 | 3.0:1 |
| Link / accent text on card | 5.48:1 | 7.26:1 | 4.5:1 |
| Label on primary button | 5.48:1 | 8.28:1 | 4.5:1 |
| Label on secondary fill | 6.11:1 | 9.99:1 | 4.5:1 |
| Control outline on card | 3.05:1 | 3.11:1 | 3.0:1 |
| Focus ring on page | 5.03:1 | 7.89:1 | 3.0:1 |
| Success text on its tint | 5.54:1 | 8.77:1 | 4.5:1 |
| Warning text on its tint | 4.88:1 | 9.13:1 | 4.5:1 |
| Danger text on its tint | 6.27:1 | 8.31:1 | 4.5:1 |
| Info text on its tint | 5.85:1 | 8.53:1 | 4.5:1 |

Changed from the source palette to pass:

- Light: b2 darkened to reach 3.0:1 on s1 (outlines of controls, non-text AA)
- Dark: b2 lightened to reach 3.0:1 on s1 (outlines of controls, non-text AA)

## Shape, depth and motion

| Token | Value |
|---|---|
| `--radius` | `12px` |
| `--radius-lg` | `18px` |
| `--radius-tag` | `999px` |
| `--border-width` | `1px` |
| `--shadow` | `inset 0 1px 0 rgb(255 255 255 / .10), 0 20px 50px -20px rgb(0 0 0 / .45)` |
| `--shadow-button` | `0 6px 20px -6px color-mix(in srgb, var(--accent) 60%, transparent)` |
| `--duration` | `240ms` |
| `--ease` | `cubic-bezier(.16, 1, .3, 1)` |

Motion is turned off under `prefers-reduced-motion`; `tokens.css` sets `--duration: 0ms` there.

## Components

- **Button.** Pill with a diagonal gradient from --accent to --accent-hover and a soft accent glow. Hover: translateY(-2px), glow widens. Secondary is a transparent pill with a faint outline.
- **Input.** 12px radius, translucent inset surface, faint outline. Focus: 2px --focus ring.
- **Card.** Surface at 70% opacity with a 14px backdrop blur, a 1px faint outline, an inner top highlight and a long soft shadow.
- **Tag.** Transparent pill with a 40% currentColor outline.
- **Alert.** 12px radius, tinted, with a light blur.
- **Code.** 12px radius, translucent inset surface.
- **Nav.** No rule under it; a round gradient logo from --accent to --accent-2.

### States

Every interactive element has five: default, hover, pressed, focus and disabled. Focus is always a visible 2px ring in `--focus`; disabled uses `--surface-raised` with `--text-3` and loses its shadow. Hover and pressed are described per component above.

## Colour variants

A variant changes colour only; type, shape, depth, motion and layout stay the language's own. Set `data-variant` on `<html>` to use one.

| Variant | `data-variant` | Source | Accent (light / dark) | Ground (light / dark) |
|---|---|---|---|---|
| Mystic Night | `mystic` | my-reading · concept | `#7b2cbf` / `#a66be0` | `#f5f4fe` / `#0d0b18` |

## Using it

```html
<link rel="stylesheet" href="https://themes.dhondooo.com/glass/tokens.css">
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

Files: [`tokens.css`](tokens.css) · [`tokens.json`](tokens.json) · live specimen at https://themes.dhondooo.com/glass/
