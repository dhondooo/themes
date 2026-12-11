---
name: Material Product
id: material
version: 1.0.0
modes: [light, dark]
fonts: {display: 'Roboto 500', body: 'Roboto', mono: 'Roboto Mono'}
variants: [primary]
origin: MintMyTweet
url: https://themes.dhondooo.com/material/
---

# Material Product

> The familiar Material layout: a coloured app bar, elevated cards, an extended floating action button and uppercase text buttons. Predictable on purpose.

## At a glance

| | |
|---|---|
| Type | Roboto: 24px/500 titles, 14-16px body, 14px/500 uppercase buttons with 0.04em tracking. |
| Shape | 4px controls, 8px cards, 16px chips, a round or extended FAB. |
| Depth | Material elevation levels 1-3 (layered umbra and penumbra shadows); dark mode raises with lighter surfaces instead. |
| Colour | Primary on the app bar and main actions; secondary on the FAB and selection. |
| Motion | Ripple-style press shade, 200ms standard easing; elevation rises on hover. |
| Texture | None. |
| Layout | App bar, content cards, FAB bottom-right. |

**Use it for:** Line-of-business apps and admin tools, where familiarity wins.

**Avoid:** Mixing in other systems' components.

## Typography

| Role | Family | Notes |
|---|---|---|
| Display | `Roboto, system-ui, sans-serif` | 500 weight, tracking 0, size `clamp(1.6rem, 1.3rem + 1.2vw, 2rem)` |
| Body | `Roboto, system-ui, sans-serif` | 15-17px, line height 1.55 |
| Mono | `"Roboto Mono", ui-monospace, monospace` | Code, figures in tables, labels where the language uses them |

Load: `https://fonts.googleapis.com/css2?family=Roboto:wght@400;500;700&family=Roboto+Mono&display=swap`

## Colour

Every token exists in light and dark. Text tokens are checked against the grounds they sit on; the numbers are in the contrast table below.

| Token | Role | Light | Dark |
|---|---|---|---|
| `--bg` | Page ground | `#f6f8fa` | `#0f1113` |
| `--surface` | Cards and panels | `#ffffff` | `#1a1d21` |
| `--surface-raised` | Raised, hovered or selected surface | `#eef1f4` | `#24282d` |
| `--surface-inset` | Inputs and code wells | `#ffffff` | `#15181b` |
| `--text` | Body text | `#1f2328` | `#f0f3f6` |
| `--text-2` | Secondary text | `#4b545d` | `#c2c9d1` |
| `--text-3` | Hints and placeholders: large or auxiliary text only | `#6a737d` | `#8b949e` |
| `--line` | Hairline dividers | `#d0d7de` | `#30363d` |
| `--line-strong` | Outlines of controls | `#8a939b` | `#626a73` |
| `--accent` | Primary fill | `#0564d4` | `#4493f8` |
| `--accent-hover` | Primary fill on hover | `#1456ad` | `#69a7fa` |
| `--accent-subtle` | Tinted background for accent tags | `#e3edfc` | `#233043` |
| `--accent-text` | Accent used as text: links, tags | `#0564d4` | `#4897fc` |
| `--on-accent` | Label on the primary fill | `#ffffff` | `#000000` |
| `--accent-2` | Secondary fill | `#ff6a00` | `#ff8a3d` |
| `--on-accent-2` | Label on the secondary fill | `#000000` | `#000000` |
| `--success` | Success text | `#126d33` | `#89e29d` |
| `--success-subtle` | Success background | `#e8f0e9` | `#2a3833` |
| `--warning` | Warning text | `#8d5e01` | `#fdcb84` |
| `--warning-subtle` | Warning background | `#f4eee7` | `#393531` |
| `--danger` | Danger text | `#9e2d28` | `#feb6ad` |
| `--danger-subtle` | Danger background | `#f8eae8` | `#393335` |
| `--info` | Info text | `#155d9c` | `#a5cffb` |
| `--info-subtle` | Info background | `#e8eef6` | `#2d353f` |
| `--focus` | Focus ring | `#0564d4` | `#4493f8` |
| `--selection` | Text selection | `#b8d0f3` | `#1f324b` |

### Contrast

| Pair | Light | Dark | Needs |
|---|---|---|---|
| Body text on page | 14.84:1 | 16.99:1 | 7.0:1 |
| Body text on card | 15.8:1 | 15.19:1 | 7.0:1 |
| Secondary text on card | 7.71:1 | 10.12:1 | 4.5:1 |
| Secondary text on raised | 6.8:1 | 8.87:1 | 4.5:1 |
| Hint text on card | 4.82:1 | 5.5:1 | 3.0:1 |
| Link / accent text on card | 5.56:1 | 5.72:1 | 4.5:1 |
| Label on primary button | 5.56:1 | 6.77:1 | 4.5:1 |
| Label on secondary fill | 7.31:1 | 8.95:1 | 4.5:1 |
| Control outline on card | 3.12:1 | 3.08:1 | 3.0:1 |
| Focus ring on page | 5.22:1 | 6.1:1 | 3.0:1 |
| Success text on its tint | 5.54:1 | 7.84:1 | 4.5:1 |
| Warning text on its tint | 4.88:1 | 8.13:1 | 4.5:1 |
| Danger text on its tint | 6.27:1 | 7.36:1 | 4.5:1 |
| Info text on its tint | 5.85:1 | 7.63:1 | 4.5:1 |

Changed from the source palette to pass:

- Light: b2 darkened to reach 3.0:1 on s1 (outlines of controls, non-text AA)
- Dark: b2 lightened to reach 3.0:1 on s1 (outlines of controls, non-text AA)

## Shape, depth and motion

| Token | Value |
|---|---|
| `--radius` | `4px` |
| `--radius-lg` | `8px` |
| `--radius-tag` | `16px` |
| `--border-width` | `0px` |
| `--shadow` | `0 1px 3px rgb(0 0 0 / .14), 0 1px 2px rgb(0 0 0 / .20)` |
| `--shadow-button` | `0 2px 2px rgb(0 0 0 / .2)` |
| `--duration` | `200ms` |
| `--ease` | `cubic-bezier(.4, 0, .2, 1)` |

Motion is turned off under `prefers-reduced-motion`; `tokens.css` sets `--duration: 0ms` there.

## Components

- **Button.** Contained: accent fill, uppercase 500 with 0.04em tracking, elevation 1, rising to elevation 2 on hover. Text button: no fill, --accent-text label.
- **Input.** Filled field: --surface-raised fill, 4px top corners, a 2px --line-strong underline that turns --accent on focus.
- **Card.** Borderless, 8px radius, elevation 1; elevation 2 on hover.
- **Tag.** 16px-radius chip, --surface-raised fill.
- **Alert.** Borderless tinted bar with elevation 1.
- **Code.** Inset surface, 4px radius.
- **Nav.** Light mode: a top app bar filled with --accent. Dark mode: the bar is --surface-raised (Material lifts with lighter surfaces, not colour). Uppercase tabs with a 2px indicator.
- **Fab.** An --accent-2 floating action button, 42-56px, elevation 3.

### States

Every interactive element has five: default, hover, pressed, focus and disabled. Focus is always a visible 2px ring in `--focus`; disabled uses `--surface-raised` with `--text-3` and loses its shadow. Hover and pressed are described per component above.

## Using it

```html
<link rel="stylesheet" href="https://themes.dhondooo.com/material/tokens.css">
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

Files: [`tokens.css`](tokens.css) · [`tokens.json`](tokens.json) · live specimen at https://themes.dhondooo.com/material/
