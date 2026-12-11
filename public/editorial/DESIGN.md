---
name: Editorial
id: editorial
version: 1.0.0
modes: [light, dark]
fonts: {display: 'Newsreader 600', body: 'Source Serif 4', mono: 'JetBrains Mono'}
variants: [primary, market-daily, gallery-white, thought-canvas]
origin: Gallan Baatan, Mehngai, Memoria, Epiphany (concepts)
url: https://themes.dhondooo.com/editorial/
---

# Editorial

> A well-set newspaper or a family archive. Serif headlines, drop caps, column rules instead of cards, small caps for labels. Reading comes first.

## At a glance

| | |
|---|---|
| Type | Newsreader 600 headlines up to 40px; Source Serif 4 body at 16px; small caps for labels; Public Sans only inside controls. |
| Shape | 0px corners. Containers are defined by rules: a 2px rule above, 1px below. |
| Depth | None. Paper is flat. |
| Colour | Paper and ink. One accent (sepia, crimson or sage) for links and the main action; a second only for data. |
| Motion | Links thicken their underline on hover. Nothing else moves. |
| Texture | Paper tone only. |
| Layout | Columns with a vertical rule between them; a drop cap on the first paragraph. |

**Use it for:** Stories, archives, reports, price bulletins, long reading.

**Avoid:** Cards with shadows, pills, sans-serif headlines.

## Typography

| Role | Family | Notes |
|---|---|---|
| Display | `Newsreader, Georgia, serif` | 600 weight, tracking -0.01em, size `clamp(2.2rem, 1.6rem + 2.6vw, 3.2rem)` |
| Body | `"Source Serif 4", Georgia, serif` | 15-17px, line height 1.55 |
| Mono | `"JetBrains Mono", ui-monospace, monospace` | Code, figures in tables, labels where the language uses them |

Load: `https://fonts.googleapis.com/css2?family=Newsreader:opsz,wght@6..72,500;6..72,600&family=Source+Serif+4:opsz,wght@8..60,400;8..60,600&family=Public+Sans:wght@500;600&family=JetBrains+Mono:wght@400&display=swap`

## Colour

Every token exists in light and dark. Text tokens are checked against the grounds they sit on; the numbers are in the contrast table below.

| Token | Role | Light | Dark |
|---|---|---|---|
| `--bg` | Page ground | `#faf5ef` | `#17110b` |
| `--surface` | Cards and panels | `#fffdf9` | `#211910` |
| `--surface-raised` | Raised, hovered or selected surface | `#f3eadf` | `#2b2116` |
| `--surface-inset` | Inputs and code wells | `#fffdf9` | `#1b140d` |
| `--text` | Body text | `#2a1a0c` | `#f6ecdf` |
| `--text-2` | Secondary text | `#5c4532` | `#d2c0aa` |
| `--text-3` | Hints and placeholders: large or auxiliary text only | `#7d6853` | `#a8927a` |
| `--line` | Hairline dividers | `#e6d7c3` | `#3a2d1f` |
| `--line-strong` | Outlines of controls | `#2a1a0c` | `#f6ecdf` |
| `--accent` | Primary fill | `#92400e` | `#e0894a` |
| `--accent-hover` | Primary fill on hover | `#7a3305` | `#f59c5d` |
| `--accent-subtle` | Tinted background for accent tags | `#f3e6dd` | `#3f2b1a` |
| `--accent-text` | Accent used as text: links, tags | `#92400e` | `#e0894a` |
| `--on-accent` | Label on the primary fill | `#ffffff` | `#000000` |
| `--accent-2` | Secondary fill | `#166534` | `#6fbf8a` |
| `--on-accent-2` | Label on the secondary fill | `#ffffff` | `#000000` |
| `--success` | Success text | `#126d33` | `#89e29d` |
| `--success-subtle` | Success background | `#e8eee4` | `#323423` |
| `--warning` | Warning text | `#8d5e01` | `#fdcb84` |
| `--warning-subtle` | Warning background | `#f4ece2` | `#3f3120` |
| `--danger` | Danger text | `#9e2d28` | `#feb6ad` |
| `--danger-subtle` | Danger background | `#f7e8e3` | `#3f2f25` |
| `--info` | Info text | `#155d9c` | `#a5cffb` |
| `--info-subtle` | Info background | `#e8edf0` | `#343230` |
| `--focus` | Focus ring | `#92400e` | `#e0894a` |
| `--selection` | Text selection | `#dfc1b1` | `#482f1c` |

### Contrast

| Pair | Light | Dark | Needs |
|---|---|---|---|
| Body text on page | 15.48:1 | 16.03:1 | 7.0:1 |
| Body text on card | 16.52:1 | 14.85:1 | 7.0:1 |
| Secondary text on card | 8.79:1 | 9.79:1 | 4.5:1 |
| Secondary text on raised | 7.5:1 | 8.91:1 | 4.5:1 |
| Hint text on card | 5.2:1 | 5.83:1 | 3.0:1 |
| Link / accent text on card | 6.98:1 | 6.48:1 | 4.5:1 |
| Label on primary button | 7.09:1 | 7.85:1 | 4.5:1 |
| Label on secondary fill | 7.13:1 | 9.5:1 | 4.5:1 |
| Control outline on card | 16.52:1 | 14.85:1 | 3.0:1 |
| Focus ring on page | 6.54:1 | 7.0:1 | 3.0:1 |
| Success text on its tint | 5.45:1 | 8.13:1 | 4.5:1 |
| Warning text on its tint | 4.81:1 | 8.41:1 | 4.5:1 |
| Danger text on its tint | 6.16:1 | 7.61:1 | 4.5:1 |
| Info text on its tint | 5.78:1 | 7.85:1 | 4.5:1 |

## Shape, depth and motion

| Token | Value |
|---|---|
| `--radius` | `0px` |
| `--radius-lg` | `0px` |
| `--radius-tag` | `0px` |
| `--border-width` | `1px` |
| `--shadow` | `none` |
| `--shadow-button` | `none` |
| `--duration` | `120ms` |
| `--ease` | `ease` |

Motion is turned off under `prefers-reduced-motion`; `tokens.css` sets `--duration: 0ms` there.

## Components

- **Button.** Primary: square accent fill, Public Sans 600. Secondary: no box at all, just a 1px rule under the label.
- **Input.** No box: a 1px --line-strong rule under the field. Focus thickens it to 2px in --focus.
- **Card.** No box: a 2px --line-strong rule above and a 1px --line rule below. Adjacent columns are split by a vertical hairline.
- **Tag.** Italic text with a leading em dash, no fill.
- **Alert.** Italic, with a 2px rule on the left in the message colour.
- **Code.** No box: a 2px rule on the left.
- **Nav.** A centred masthead under a double rule; italic brand; small links below a hairline.
- **Dropcap.** The first paragraph opens with a 3-line drop cap in --accent-text.

### States

Every interactive element has five: default, hover, pressed, focus and disabled. Focus is always a visible 2px ring in `--focus`; disabled uses `--surface-raised` with `--text-3` and loses its shadow. Hover and pressed are described per component above.

## Colour variants

A variant changes colour only; type, shape, depth, motion and layout stay the language's own. Set `data-variant` on `<html>` to use one.

| Variant | `data-variant` | Source | Accent (light / dark) | Ground (light / dark) |
|---|---|---|---|---|
| Market Daily | `market-daily` | mehngai-inflation-tracking · concept | `#111111` / `#f5f5f5` | `#ffffff` / `#0a0a0a` |
| Gallery White | `gallery-white` | memoria · concept | `#111111` / `#f5f5f5` | `#ffffff` / `#0a0a0a` |
| Thought Canvas | `thought-canvas` | epiphany · concept | `#4d7c66` / `#7fb59a` | `#ffffff` / `#0b0a08` |

## Using it

```html
<link rel="stylesheet" href="https://themes.dhondooo.com/editorial/tokens.css">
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

Files: [`tokens.css`](tokens.css) · [`tokens.json`](tokens.json) · live specimen at https://themes.dhondooo.com/editorial/
