---
name: Neon Arcade
id: arcade
version: 1.0.0
modes: [light, dark]
fonts: {display: 'Bungee', body: 'Space Grotesk', mono: 'JetBrains Mono'}
variants: [primary]
origin: Neon Rodeo
url: https://themes.dhondooo.com/arcade/
---

# Neon Arcade

> A cyber-western pinball table. Glowing outlines and text, a perspective grid floor, a chunky display face and a sunset of hot pink, cyan and purple.

## At a glance

| | |
|---|---|
| Type | Bungee for headlines and scores; Space Grotesk for everything else. |
| Shape | 8px corners, 2px outlines. |
| Depth | Light, not shadow: outlines and text glow in their own colour (two-layer text-shadow). |
| Colour | Night purple ground; cyan is the player, hot pink is the table. In light mode glows become solid outlines. |
| Motion | Outlined buttons fill with neon on hover; scores tick up. Respect reduced motion. |
| Texture | A vanishing-point grid floor behind the hero. |
| Layout | Centred, symmetrical, score-first. |

**Use it for:** Games, events, launches, anything after midnight.

**Avoid:** Long reading, small text on glow, light mode as the default.

## Typography

| Role | Family | Notes |
|---|---|---|
| Display | `Bungee, Impact, sans-serif` | 400 weight, tracking 0, size `clamp(1.9rem, 1.4rem + 2vw, 2.6rem)` |
| Body | `"Space Grotesk", system-ui, sans-serif` | 15-17px, line height 1.55 |
| Mono | `"JetBrains Mono", ui-monospace, monospace` | Code, figures in tables, labels where the language uses them |

Load: `https://fonts.googleapis.com/css2?family=Bungee&family=Space+Grotesk:wght@500;700&family=JetBrains+Mono:wght@400&display=swap`

## Colour

Every token exists in light and dark. Text tokens are checked against the grounds they sit on; the numbers are in the contrast table below.

| Token | Role | Light | Dark |
|---|---|---|---|
| `--bg` | Page ground | `#fff5fb` | `#0a0a0f` |
| `--surface` | Cards and panels | `#ffffff` | `#170b29` |
| `--surface-raised` | Raised, hovered or selected surface | `#fde4f2` | `#22113a` |
| `--surface-inset` | Inputs and code wells | `#ffffff` | `#0f0818` |
| `--text` | Body text | `#1a0a2e` | `#ffffff` |
| `--text-2` | Secondary text | `#4a3566` | `#d4c6f0` |
| `--text-3` | Hints and placeholders: large or auxiliary text only | `#6f5d8c` | `#a596c8` |
| `--line` | Hairline dividers | `#f3cde4` | `#2f1a4d` |
| `--line-strong` | Outlines of controls | `#c2127a` | `#ff1493` |
| `--accent` | Primary fill | `#0e7490` | `#00ffff` |
| `--accent-hover` | Primary fill on hover | `#05627a` | `#cffffe` |
| `--accent-subtle` | Tinted background for accent tags | `#e4eef1` | `#26314b` |
| `--accent-text` | Accent used as text: links, tags | `#0e7490` | `#00ffff` |
| `--on-accent` | Label on the primary fill | `#ffffff` | `#000000` |
| `--accent-2` | Secondary fill | `#db2777` | `#ff1493` |
| `--on-accent-2` | Label on the secondary fill | `#ffffff` | `#000000` |
| `--success` | Success text | `#126d33` | `#89e29d` |
| `--success-subtle` | Success background | `#e8f0e9` | `#282a3c` |
| `--warning` | Warning text | `#8d5e01` | `#fdcb84` |
| `--warning-subtle` | Warning background | `#f4eee7` | `#34273a` |
| `--danger` | Danger text | `#9e2d28` | `#feb6ad` |
| `--danger-subtle` | Danger background | `#f8eae8` | `#35233e` |
| `--info` | Info text | `#155d9c` | `#a5cffb` |
| `--info-subtle` | Info background | `#e8eef6` | `#2b2646` |
| `--focus` | Focus ring | `#0e7490` | `#00ffff` |
| `--selection` | Text selection | `#c2d0dd` | `#1d4448` |

### Contrast

| Pair | Light | Dark | Needs |
|---|---|---|---|
| Body text on page | 17.49:1 | 19.75:1 | 7.0:1 |
| Body text on card | 18.64:1 | 18.81:1 | 7.0:1 |
| Secondary text on card | 10.54:1 | 11.77:1 | 4.5:1 |
| Secondary text on raised | 8.81:1 | 10.86:1 | 4.5:1 |
| Hint text on card | 5.8:1 | 6.98:1 | 3.0:1 |
| Link / accent text on card | 5.36:1 | 15.0:1 | 4.5:1 |
| Label on primary button | 5.36:1 | 16.75:1 | 4.5:1 |
| Label on secondary fill | 4.6:1 | 5.77:1 | 4.5:1 |
| Control outline on card | 5.74:1 | 5.17:1 | 3.0:1 |
| Focus ring on page | 5.03:1 | 15.75:1 | 3.0:1 |
| Success text on its tint | 5.54:1 | 9.03:1 | 4.5:1 |
| Warning text on its tint | 4.88:1 | 9.38:1 | 4.5:1 |
| Danger text on its tint | 6.27:1 | 8.56:1 | 4.5:1 |
| Info text on its tint | 5.85:1 | 8.8:1 | 4.5:1 |

## Shape, depth and motion

| Token | Value |
|---|---|
| `--radius` | `8px` |
| `--radius-lg` | `10px` |
| `--radius-tag` | `4px` |
| `--border-width` | `2px` |
| `--shadow` | `0 0 0 1px var(--line-strong), 0 0 18px color-mix(in srgb, var(--line-strong) 30%, transparent)` |
| `--shadow-button` | `0 0 12px color-mix(in srgb, var(--accent) 45%, transparent)` |
| `--duration` | `160ms` |
| `--ease` | `ease-out` |

Motion is turned off under `prefers-reduced-motion`; `tokens.css` sets `--duration: 0ms` there.

## Components

- **Button.** Outlined in --accent with an outer and inner glow, Bungee label. Hover fills with --accent and the glow doubles.
- **Input.** Inset surface, 1px outline in --line-strong; focus glows.
- **Card.** 2px --line-strong outline with its own glow, surface at 85% so the floor grid shows through.
- **Tag.** Bungee 10px in a 1px currentColor outline.
- **Alert.** Transparent with a 2px outline in the message colour.
- **Code.** Inset surface at 85%.
- **Nav.** A glowing ball logo; a 2px neon rule under the bar; a perspective grid floor behind the hero.

### States

Every interactive element has five: default, hover, pressed, focus and disabled. Focus is always a visible 2px ring in `--focus`; disabled uses `--surface-raised` with `--text-3` and loses its shadow. Hover and pressed are described per component above.

## Using it

```html
<link rel="stylesheet" href="https://themes.dhondooo.com/arcade/tokens.css">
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

Files: [`tokens.css`](tokens.css) · [`tokens.json`](tokens.json) · live specimen at https://themes.dhondooo.com/arcade/
