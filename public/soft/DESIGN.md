---
name: Soft Rounded
id: soft
version: 1.0.0
modes: [light, dark]
fonts: {display: 'Nunito 800', body: 'Nunito', mono: 'JetBrains Mono'}
variants: [primary, mint-guard, atmosphere]
origin: Fur Family, Bill Buddy, Mausam (concepts)
url: https://themes.dhondooo.com/soft/
---

# Soft Rounded

> Warm, safe and a bit playful. Big radii, chunky rounded type, pastel washes, blobs of colour behind content and springy buttons.

## At a glance

| | |
|---|---|
| Type | Nunito 800 headlines, 500 body. Generous line height (1.6). |
| Shape | 16px controls, 24px cards, full pills for tags and buttons. |
| Depth | One long, tinted soft shadow (0 10px 30px in the accent at 18%). |
| Colour | A warm wash ground, one friendly accent, one fresh secondary. Never pure black text. |
| Motion | Buttons grow 4% on hover with an overshoot spring (cubic-bezier .34,1.56,.64,1, 260ms). |
| Texture | A large blurred blob of the secondary colour behind the hero. |
| Layout | Roomy single focus per row, big touch targets. |

**Use it for:** Pets, family, personal finance for beginners, weather, wellbeing.

**Avoid:** Hard edges, dense tables, mono type outside code.

## Typography

| Role | Family | Notes |
|---|---|---|
| Display | `Nunito, system-ui, sans-serif` | 800 weight, tracking -0.01em, size `clamp(2rem, 1.5rem + 2vw, 2.6rem)` |
| Body | `Nunito, system-ui, sans-serif` | 15-17px, line height 1.55 |
| Mono | `"JetBrains Mono", ui-monospace, monospace` | Code, figures in tables, labels where the language uses them |

Load: `https://fonts.googleapis.com/css2?family=Nunito:wght@500;700;800&family=JetBrains+Mono:wght@400&display=swap`

## Colour

Every token exists in light and dark. Text tokens are checked against the grounds they sit on; the numbers are in the contrast table below.

| Token | Role | Light | Dark |
|---|---|---|---|
| `--bg` | Page ground | `#fff8f0` | `#1d1612` |
| `--surface` | Cards and panels | `#ffffff` | `#281f19` |
| `--surface-raised` | Raised, hovered or selected surface | `#fdeee0` | `#33281f` |
| `--surface-inset` | Inputs and code wells | `#ffffff` | `#221a15` |
| `--text` | Body text | `#3b2a20` | `#fbeee2` |
| `--text-2` | Secondary text | `#6b5444` | `#d9c4b2` |
| `--text-3` | Hints and placeholders: large or auxiliary text only | `#86705f` | `#ab9482` |
| `--line` | Hairline dividers | `#f0dfcf` | `#3d3027` |
| `--line-strong` | Outlines of controls | `#a88f77` | `#7d685b` |
| `--accent` | Primary fill | `#d97443` | `#ee9466` |
| `--accent-hover` | Primary fill on hover | `#c56230` | `#fdaa81` |
| `--accent-subtle` | Tinted background for accent tags | `#fceee9` | `#473226` |
| `--accent-text` | Accent used as text: links, tags | `#b04f1a` | `#ee9466` |
| `--on-accent` | Label on the primary fill | `#000000` | `#000000` |
| `--accent-2` | Secondary fill | `#7cbfa0` | `#8fd1b2` |
| `--on-accent-2` | Label on the secondary fill | `#000000` | `#000000` |
| `--success` | Success text | `#126d33` | `#89e29d` |
| `--success-subtle` | Success background | `#e8f0e9` | `#383a2b` |
| `--warning` | Warning text | `#8d5e01` | `#fdcb84` |
| `--warning-subtle` | Warning background | `#f4eee7` | `#453728` |
| `--danger` | Danger text | `#9e2d28` | `#feb6ad` |
| `--danger-subtle` | Danger background | `#f8eae8` | `#46342d` |
| `--info` | Info text | `#155d9c` | `#a5cffb` |
| `--info-subtle` | Info background | `#e8eef6` | `#3b3838` |
| `--focus` | Focus ring | `#d97443` | `#ee9466` |
| `--selection` | Text selection | `#f7d3c0` | `#503628` |

### Contrast

| Pair | Light | Dark | Needs |
|---|---|---|---|
| Body text on page | 12.96:1 | 15.68:1 | 7.0:1 |
| Body text on card | 13.65:1 | 14.17:1 | 7.0:1 |
| Secondary text on card | 7.05:1 | 9.61:1 | 4.5:1 |
| Secondary text on raised | 6.21:1 | 8.53:1 | 4.5:1 |
| Hint text on card | 4.67:1 | 5.61:1 | 3.0:1 |
| Link / accent text on card | 5.28:1 | 6.97:1 | 4.5:1 |
| Label on primary button | 6.53:1 | 9.06:1 | 4.5:1 |
| Label on secondary fill | 9.82:1 | 11.93:1 | 4.5:1 |
| Control outline on card | 3.06:1 | 3.08:1 | 3.0:1 |
| Focus ring on page | 3.05:1 | 7.71:1 | 3.0:1 |
| Success text on its tint | 5.54:1 | 7.43:1 | 4.5:1 |
| Warning text on its tint | 4.88:1 | 7.68:1 | 4.5:1 |
| Danger text on its tint | 6.27:1 | 6.99:1 | 4.5:1 |
| Info text on its tint | 5.85:1 | 7.14:1 | 4.5:1 |

Changed from the source palette to pass:

- Light: b2 darkened to reach 3.0:1 on s1 (outlines of controls, non-text AA)
- Dark: b2 lightened to reach 3.0:1 on s1 (outlines of controls, non-text AA)

## Shape, depth and motion

| Token | Value |
|---|---|
| `--radius` | `16px` |
| `--radius-lg` | `24px` |
| `--radius-tag` | `999px` |
| `--border-width` | `0px` |
| `--shadow` | `0 12px 32px -12px color-mix(in srgb, var(--accent) 35%, transparent)` |
| `--shadow-button` | `none` |
| `--duration` | `260ms` |
| `--ease` | `cubic-bezier(.34, 1.56, .64, 1)` |

Motion is turned off under `prefers-reduced-motion`; `tokens.css` sets `--duration: 0ms` there.

## Components

- **Button.** Pill, 800 weight, generous padding. Hover: scale(1.05) on the overshoot spring.
- **Input.** 16px radius, 2px --line outline. Focus: --focus outline plus a 4px halo at 25%.
- **Card.** Borderless, 24px radius, the long accent-tinted shadow.
- **Tag.** Pill, 700 weight.
- **Alert.** Borderless tinted pill-ish box, 16px radius.
- **Code.** --surface-raised, 16px radius, no border.
- **Nav.** Round logo, no rule; a blurred --accent-2 blob sits behind the hero.

### States

Every interactive element has five: default, hover, pressed, focus and disabled. Focus is always a visible 2px ring in `--focus`; disabled uses `--surface-raised` with `--text-3` and loses its shadow. Hover and pressed are described per component above.

## Colour variants

A variant changes colour only; type, shape, depth, motion and layout stay the language's own. Set `data-variant` on `<html>` to use one.

| Variant | `data-variant` | Source | Accent (light / dark) | Ground (light / dark) |
|---|---|---|---|---|
| Mint Guard | `mint-guard` | bill-buddy · concept | `#059669` / `#34d399` | `#f4fbf7` / `#0f1b15` |
| Atmosphere | `atmosphere` | mausam · concept | `#0284c7` / `#38bdf8` | `#f0f9ff` / `#0d1922` |

## Using it

```html
<link rel="stylesheet" href="https://themes.dhondooo.com/soft/tokens.css">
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

Files: [`tokens.css`](tokens.css) · [`tokens.json`](tokens.json) · live specimen at https://themes.dhondooo.com/soft/
