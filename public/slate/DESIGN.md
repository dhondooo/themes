---
name: Slate Product
id: slate
version: 1.0.0
modes: [light, dark]
fonts: {display: 'Inter 700', body: 'Inter', mono: 'JetBrains Mono'}
variants: [primary, night-ledger, audit-ledger, dsp-studio, studio-flow, true-hue]
origin: OpenRay, Touch Grass, Apni Awaz, Credit Card Analyzer
url: https://themes.dhondooo.com/slate/
---

# Slate Product

> The quiet, competent product UI most of your apps share: slate neutrals, 10-12px corners, soft shadows and one bright accent. It gets out of the way.

## At a glance

| | |
|---|---|
| Type | Inter throughout: 28px/700 titles with -0.02em, 15px body, 12px labels. |
| Shape | 10px controls, 12px cards, 6px tags. |
| Depth | Two soft elevations: cards (0 1px 2px + 0 4px 12px) and popovers. |
| Colour | Slate ground, one accent for actions and focus, one secondary for success-like highlights. |
| Motion | Background shifts on hover, 150ms ease. Nothing moves position. |
| Texture | None. |
| Layout | Conventional app layout: header, content cards in a two-column grid. |

**Use it for:** Assistants, trackers, utilities: the default when the product should not be the story.

**Avoid:** Decoration for its own sake.

## Typography

| Role | Family | Notes |
|---|---|---|
| Display | `Inter, system-ui, sans-serif` | 700 weight, tracking -0.02em, size `clamp(1.8rem, 1.4rem + 1.6vw, 2.3rem)` |
| Body | `Inter, system-ui, sans-serif` | 15-17px, line height 1.55 |
| Mono | `"JetBrains Mono", ui-monospace, monospace` | Code, figures in tables, labels where the language uses them |

Load: `https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=JetBrains+Mono:wght@400&display=swap`

## Colour

Every token exists in light and dark. Text tokens are checked against the grounds they sit on; the numbers are in the contrast table below.

| Token | Role | Light | Dark |
|---|---|---|---|
| `--bg` | Page ground | `#f8fafc` | `#0a0e17` |
| `--surface` | Cards and panels | `#ffffff` | `#111827` |
| `--surface-raised` | Raised, hovered or selected surface | `#f1f5f9` | `#1a2333` |
| `--surface-inset` | Inputs and code wells | `#ffffff` | `#0d1420` |
| `--text` | Body text | `#0f172a` | `#f8fafc` |
| `--text-2` | Secondary text | `#334155` | `#cbd5e1` |
| `--text-3` | Hints and placeholders: large or auxiliary text only | `#5b6b82` | `#94a3b8` |
| `--line` | Hairline dividers | `#e2e8f0` | `#1e293b` |
| `--line-strong` | Outlines of controls | `#8b95a0` | `#5a697e` |
| `--accent` | Primary fill | `#0891b2` | `#06b6d4` |
| `--accent-hover` | Primary fill on hover | `#077e9b` | `#35c9e8` |
| `--accent-subtle` | Tinted background for accent tags | `#e6f2f6` | `#183142` |
| `--accent-text` | Accent used as text: links, tags | `#19758f` | `#06b6d4` |
| `--on-accent` | Label on the primary fill | `#000000` | `#000000` |
| `--accent-2` | Secondary fill | `#059669` | `#10b981` |
| `--on-accent-2` | Label on the secondary fill | `#000000` | `#000000` |
| `--success` | Success text | `#126d33` | `#89e29d` |
| `--success-subtle` | Success background | `#e8f0e9` | `#213439` |
| `--warning` | Warning text | `#8d5e01` | `#fdcb84` |
| `--warning-subtle` | Warning background | `#f4eee7` | `#303137` |
| `--danger` | Danger text | `#9e2d28` | `#feb6ad` |
| `--danger-subtle` | Danger background | `#f8eae8` | `#312e3b` |
| `--info` | Info text | `#155d9c` | `#a5cffb` |
| `--info-subtle` | Info background | `#e8eef6` | `#253144` |
| `--focus` | Focus ring | `#0891b2` | `#06b6d4` |
| `--selection` | Text selection | `#c1dde8` | `#163745` |

### Contrast

| Pair | Light | Dark | Needs |
|---|---|---|---|
| Body text on page | 17.06:1 | 18.45:1 | 7.0:1 |
| Body text on card | 17.85:1 | 16.96:1 | 7.0:1 |
| Secondary text on card | 10.35:1 | 11.95:1 | 4.5:1 |
| Secondary text on raised | 9.45:1 | 10.62:1 | 4.5:1 |
| Hint text on card | 5.43:1 | 6.92:1 | 3.0:1 |
| Link / accent text on card | 5.27:1 | 7.31:1 | 4.5:1 |
| Label on primary button | 5.7:1 | 8.65:1 | 4.5:1 |
| Label on secondary fill | 5.57:1 | 8.28:1 | 4.5:1 |
| Control outline on card | 3.04:1 | 3.17:1 | 3.0:1 |
| Focus ring on page | 3.52:1 | 7.95:1 | 3.0:1 |
| Success text on its tint | 5.54:1 | 8.32:1 | 4.5:1 |
| Warning text on its tint | 4.88:1 | 8.67:1 | 4.5:1 |
| Danger text on its tint | 6.27:1 | 7.89:1 | 4.5:1 |
| Info text on its tint | 5.85:1 | 8.07:1 | 4.5:1 |

Changed from the source palette to pass:

- Light: b2 darkened to reach 3.0:1 on s1 (outlines of controls, non-text AA)
- Dark: b2 lightened to reach 3.0:1 on s1 (outlines of controls, non-text AA)

## Shape, depth and motion

| Token | Value |
|---|---|
| `--radius` | `10px` |
| `--radius-lg` | `12px` |
| `--radius-tag` | `6px` |
| `--border-width` | `1px` |
| `--shadow` | `0 1px 2px rgb(0 0 0 / .06), 0 4px 12px rgb(0 0 0 / .06)` |
| `--shadow-button` | `none` |
| `--duration` | `150ms` |
| `--ease` | `ease` |

Motion is turned off under `prefers-reduced-motion`; `tokens.css` sets `--duration: 0ms` there.

## Components

- **Button.** Accent fill, 10px radius, 1px accent outline. Hover switches to --accent-hover. Nothing moves.
- **Input.** Inset surface, 1px --line-strong outline, 10px radius; focus ring in --focus.
- **Card.** Surface, 1px --line, 12px radius, the two-layer soft shadow.
- **Tag.** 6px radius, --accent-subtle fill, --accent-text label.
- **Alert.** Tinted fill with a 30% outline of the message colour.
- **Code.** Inset surface with a hairline.
- **Nav.** Brand left, links right, a hairline under the bar.

### States

Every interactive element has five: default, hover, pressed, focus and disabled. Focus is always a visible 2px ring in `--focus`; disabled uses `--surface-raised` with `--text-3` and loses its shadow. Hover and pressed are described per component above.

## Colour variants

A variant changes colour only; type, shape, depth, motion and layout stay the language's own. Set `data-variant` on `<html>` to use one.

| Variant | `data-variant` | Source | Accent (light / dark) | Ground (light / dark) |
|---|---|---|---|---|
| Night Mode Ledger | `night-ledger` | touch-grass | `#0284c7` / `#38bdf8` | `#f8faff` / `#0a0e17` |
| Financial Audit Ledger | `audit-ledger` | credit-card-statement-analyzer | `#4f46e5` / `#6366f1` | `#f8f9ff` / `#0c0d17` |
| Audio DSP Studio | `dsp-studio` | apni-awaz | `#e11d48` / `#f43f5e` | `#fcf9f8` / `#150c06` |
| Studio Flow | `studio-flow` | content-genie · concept | `#7c3aed` / `#8b5cf6` | `#f8faff` / `#0a0e17` |
| True Hue | `true-hue` | color-snap · concept | `#9333ea` / `#a855f7` | `#fafafa` / `#121212` |

## Using it

```html
<link rel="stylesheet" href="https://themes.dhondooo.com/slate/tokens.css">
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

Files: [`tokens.css`](tokens.css) · [`tokens.json`](tokens.json) · live specimen at https://themes.dhondooo.com/slate/
