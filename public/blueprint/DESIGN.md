---
name: Blueprint
id: blueprint
version: 1.0.0
modes: [light, dark]
fonts: {display: 'IBM Plex Sans Condensed 600', body: 'IBM Plex Sans', mono: 'IBM Plex Mono'}
variants: [primary]
origin: apps.dhondooo.com (Blueprint)
url: https://themes.dhondooo.com/blueprint/
---

# Blueprint

> A technical drawing you can click. Drafting grid with major and minor lines, corner registration ticks on every panel, mono annotations and an amber callout for anything that needs attention.

In use on [skills.dhondooo.com](https://skills.dhondooo.com).

## At a glance

| | |
|---|---|
| Type | Headlines in IBM Plex Sans Condensed 600. Body in IBM Plex Sans. Every label is a mono annotation ('FIG. 02 — SAVINGS'). |
| Shape | 2px corners. 1px lines. Panels carry corner ticks rather than full borders. |
| Depth | No drop shadows. A faint glow in the accent marks the focused or active element. |
| Colour | Blue sheet and cyan ink. Amber is reserved for callouts, warnings and changes. |
| Motion | Outlines draw on hover (border brightens, 160ms). Focus gets a cyan glow. |
| Texture | Two-scale drafting grid: 10px minor, 50px major. |
| Layout | Annotated: a dimension line under the headline, numbered figures. |

**Use it for:** Specs, docs, infrastructure tools, anything that explains how something is built.

**Avoid:** Rounded cards, gradients, more than two accent hues.

## Typography

| Role | Family | Notes |
|---|---|---|
| Display | `"IBM Plex Sans Condensed", system-ui, sans-serif` | 600 weight, tracking 0, size `clamp(1.9rem, 1.4rem + 2vw, 2.7rem)` |
| Body | `"IBM Plex Sans", system-ui, sans-serif` | 15-17px, line height 1.55 |
| Mono | `"IBM Plex Mono", ui-monospace, monospace` | Code, figures in tables, labels where the language uses them |

Load: `https://fonts.googleapis.com/css2?family=IBM+Plex+Sans+Condensed:wght@600&family=IBM+Plex+Sans:wght@400;600&family=IBM+Plex+Mono:wght@400;600&display=swap`

## Colour

Every token exists in light and dark. Text tokens are checked against the grounds they sit on; the numbers are in the contrast table below.

| Token | Role | Light | Dark |
|---|---|---|---|
| `--bg` | Page ground | `#eef5fb` | `#081626` |
| `--surface` | Cards and panels | `#fbfdff` | `#0c223a` |
| `--surface-raised` | Raised, hovered or selected surface | `#e2eef8` | `#113052` |
| `--surface-inset` | Inputs and code wells | `#ffffff` | `#0a1c31` |
| `--text` | Body text | `#0b2540` | `#eaf6ff` |
| `--text-2` | Secondary text | `#34587a` | `#a9c8e2` |
| `--text-3` | Hints and placeholders: large or auxiliary text only | `#58779a` | `#7a9cbc` |
| `--line` | Hairline dividers | `#c4dbee` | `#1c4268` |
| `--line-strong` | Outlines of controls | `#2f6fa3` | `#38bdf8` |
| `--accent` | Primary fill | `#0369a1` | `#38bdf8` |
| `--accent-hover` | Primary fill on hover | `#135783` | `#70cfff` |
| `--accent-subtle` | Tinted background for accent tags | `#e0ebf4` | `#143b58` |
| `--accent-text` | Accent used as text: links, tags | `#0369a1` | `#38bdf8` |
| `--on-accent` | Label on the primary fill | `#ffffff` | `#000000` |
| `--accent-2` | Secondary fill | `#c2410c` | `#f59e0b` |
| `--on-accent-2` | Label on the secondary fill | `#ffffff` | `#000000` |
| `--success` | Success text | `#126d33` | `#89e29d` |
| `--success-subtle` | Success background | `#e4eee9` | `#1c3d4b` |
| `--warning` | Warning text | `#8d5e01` | `#fdcb84` |
| `--warning-subtle` | Warning background | `#f0ece7` | `#2f3b48` |
| `--danger` | Danger text | `#9e2d28` | `#feb6ad` |
| `--danger-subtle` | Danger background | `#f4e8e8` | `#30384c` |
| `--info` | Info text | `#155d9c` | `#a5cffb` |
| `--info-subtle` | Info background | `#e4ecf6` | `#213a56` |
| `--focus` | Focus ring | `#0369a1` | `#38bdf8` |
| `--selection` | Text selection | `#b3cde3` | `#163f5a` |

### Contrast

| Pair | Light | Dark | Needs |
|---|---|---|---|
| Body text on page | 14.11:1 | 16.59:1 | 7.0:1 |
| Body text on card | 15.22:1 | 14.65:1 | 7.0:1 |
| Secondary text on card | 7.3:1 | 9.23:1 | 4.5:1 |
| Secondary text on raised | 6.31:1 | 7.68:1 | 4.5:1 |
| Hint text on card | 4.56:1 | 5.6:1 | 3.0:1 |
| Link / accent text on card | 5.82:1 | 7.51:1 | 4.5:1 |
| Label on primary button | 5.93:1 | 9.8:1 | 4.5:1 |
| Label on secondary fill | 5.18:1 | 9.78:1 | 4.5:1 |
| Control outline on card | 5.25:1 | 7.51:1 | 3.0:1 |
| Focus ring on page | 5.39:1 | 8.5:1 | 3.0:1 |
| Success text on its tint | 5.43:1 | 7.38:1 | 4.5:1 |
| Warning text on its tint | 4.78:1 | 7.64:1 | 4.5:1 |
| Danger text on its tint | 6.14:1 | 6.97:1 | 4.5:1 |
| Info text on its tint | 5.73:1 | 7.16:1 | 4.5:1 |

## Shape, depth and motion

| Token | Value |
|---|---|
| `--radius` | `2px` |
| `--radius-lg` | `2px` |
| `--radius-tag` | `2px` |
| `--border-width` | `1px` |
| `--shadow` | `none` |
| `--shadow-button` | `none` |
| `--duration` | `160ms` |
| `--ease` | `ease-out` |

Motion is turned off under `prefers-reduced-motion`; `tokens.css` sets `--duration: 0ms` there.

## Components

- **Button.** Primary is outlined: 1.5px --accent border, --accent-text mono label, no fill. Hover fills with --accent and gains a 14px glow. Secondary is dashed.
- **Input.** Transparent with a dashed 1px --line-strong outline. Focus: solid 2px --focus.
- **Card.** No border box: four 12px corner ticks in --line-strong plus a 1px --line hairline, and a mono figure label ('FIG. 02 — FORM') in the top-left.
- **Tag.** Transparent, 1px currentColor outline, mono 400.
- **Alert.** No fill, a 1px outline in the message colour, mono text.
- **Code.** Transparent with a dashed outline, so it sits on the drafting grid.
- **Nav.** Mono brand beside a registration-mark logo; plain links.

### States

Every interactive element has five: default, hover, pressed, focus and disabled. Focus is always a visible 2px ring in `--focus`; disabled uses `--surface-raised` with `--text-3` and loses its shadow. Hover and pressed are described per component above.

## Using it

```html
<link rel="stylesheet" href="https://themes.dhondooo.com/blueprint/tokens.css">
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

Files: [`tokens.css`](tokens.css) · [`tokens.json`](tokens.json) · live specimen at https://themes.dhondooo.com/blueprint/
