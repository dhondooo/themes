---
name: Feature-coded Dashboard
id: feature
version: 1.0.0
modes: [light, dark]
fonts: {display: 'DM Sans 700', body: 'DM Sans', mono: 'DM Mono'}
variants: [primary, midnight-gold, ocean-depths, forest-ember, neon-dark, arctic-cool]
origin: FIRE Tracker
url: https://themes.dhondooo.com/feature/
---

# Feature-coded Dashboard

> Every area of the app owns a colour, and that colour follows you: its icon tile, its charts, its screen header. Rounded and friendly, but organised around six distinct hues.

## At a glance

| | |
|---|---|
| Type | DM Sans 700 for titles and figures, 500 for body. DM Mono for amounts in tables. |
| Shape | 12px controls, 16px cards, rounded-square icon tiles. |
| Depth | Light cards on white with a hairline; on black, cards step up one grey. |
| Colour | Six feature colours that must stay distinct (dashboard, stocks, funds, calculator, journey, goals) plus one navigation colour. |
| Motion | Tiles scale 1.03 on hover; screens slide in from their tile. |
| Texture | None. |
| Layout | A tile grid as the home screen; each feature's colour leads its own screen. |

**Use it for:** Multi-area apps where people need to know where they are at a glance.

**Avoid:** Using a feature colour outside its feature; two features sharing a hue.

## Typography

| Role | Family | Notes |
|---|---|---|
| Display | `"DM Sans", system-ui, sans-serif` | 700 weight, tracking -0.02em, size `clamp(1.8rem, 1.4rem + 1.6vw, 2.3rem)` |
| Body | `"DM Sans", system-ui, sans-serif` | 15-17px, line height 1.55 |
| Mono | `"DM Mono", ui-monospace, monospace` | Code, figures in tables, labels where the language uses them |

Load: `https://fonts.googleapis.com/css2?family=DM+Sans:opsz,wght@9..40,400;9..40,500;9..40,700&family=DM+Mono:wght@400;500&display=swap`

## Colour

Every token exists in light and dark. Text tokens are checked against the grounds they sit on; the numbers are in the contrast table below.

| Token | Role | Light | Dark |
|---|---|---|---|
| `--bg` | Page ground | `#ffffff` | `#000000` |
| `--surface` | Cards and panels | `#f5f5f5` | `#171717` |
| `--surface-raised` | Raised, hovered or selected surface | `#fafafa` | `#262626` |
| `--surface-inset` | Inputs and code wells | `#ffffff` | `#0a0a0a` |
| `--text` | Body text | `#171717` | `#f5f5f5` |
| `--text-2` | Secondary text | `#404040` | `#d4d4d4` |
| `--text-3` | Hints and placeholders: large or auxiliary text only | `#6b6b6b` | `#a3a3a3` |
| `--line` | Hairline dividers | `#e5e5e5` | `#262626` |
| `--line-strong` | Outlines of controls | `#8d8d8d` | `#646464` |
| `--accent` | Primary fill | `#d97706` | `#f59e0b` |
| `--accent-hover` | Primary fill on hover | `#bf690a` | `#feb75e` |
| `--accent-subtle` | Tinted background for accent tags | `#f3e6dd` | `#392d1f` |
| `--accent-text` | Accent used as text: links, tags | `#9a5616` | `#f59e0b` |
| `--on-accent` | Label on the primary fill | `#000000` | `#000000` |
| `--accent-2` | Secondary fill | `#0284c7` | `#38bdf8` |
| `--on-accent-2` | Label on the secondary fill | `#000000` | `#000000` |
| `--success` | Success text | `#126d33` | `#89e29d` |
| `--success-subtle` | Success background | `#dfe7e0` | `#28322a` |
| `--warning` | Warning text | `#865c15` | `#fdcb84` |
| `--warning-subtle` | Warning background | `#ebe5de` | `#363027` |
| `--danger` | Danger text | `#9e2d28` | `#feb6ad` |
| `--danger-subtle` | Danger background | `#efe1df` | `#362d2c` |
| `--info` | Info text | `#155d9c` | `#a5cffb` |
| `--info-subtle` | Info background | `#dfe5ed` | `#2b3035` |
| `--focus` | Focus ring | `#d97706` | `#f59e0b` |
| `--selection` | Text selection | `#f7dac4` | `#271500` |

Feature colours (the same in both modes, and each must stay visually distinct from the others):

| Token | Feature | Colour |
|---|---|---|
| `--feature-1` | Dashboard | `#f97316` |
| `--feature-2` | Stocks | `#0284c7` |
| `--feature-3` | Funds | `#059669` |
| `--feature-4` | Calculator | `#eab308` |
| `--feature-5` | Journey | `#8b5cf6` |
| `--feature-6` | Goals | `#e11d48` |

### Contrast

| Pair | Light | Dark | Needs |
|---|---|---|---|
| Body text on page | 17.93:1 | 19.26:1 | 7.0:1 |
| Body text on card | 16.44:1 | 16.44:1 | 7.0:1 |
| Secondary text on card | 9.51:1 | 12.09:1 | 4.5:1 |
| Secondary text on raised | 9.93:1 | 10.21:1 | 4.5:1 |
| Hint text on card | 4.89:1 | 7.11:1 | 3.0:1 |
| Link / accent text on card | 5.18:1 | 8.35:1 | 4.5:1 |
| Label on primary button | 6.59:1 | 9.78:1 | 4.5:1 |
| Label on secondary fill | 5.13:1 | 9.8:1 | 4.5:1 |
| Control outline on card | 3.04:1 | 3.03:1 | 3.0:1 |
| Focus ring on page | 3.19:1 | 9.78:1 | 3.0:1 |
| Success text on its tint | 5.1:1 | 8.5:1 | 4.5:1 |
| Warning text on its tint | 4.72:1 | 8.73:1 | 4.5:1 |
| Danger text on its tint | 5.77:1 | 7.97:1 | 4.5:1 |
| Info text on its tint | 5.38:1 | 8.19:1 | 4.5:1 |

Changed from the source palette to pass:

- Light: b2 darkened to reach 3.0:1 on s1 (outlines of controls, non-text AA)
- Dark: b2 lightened to reach 3.0:1 on s1 (outlines of controls, non-text AA)

## Shape, depth and motion

| Token | Value |
|---|---|
| `--radius` | `12px` |
| `--radius-lg` | `16px` |
| `--radius-tag` | `999px` |
| `--border-width` | `1px` |
| `--shadow` | `0 1px 2px rgb(0 0 0 / .06), 0 4px 12px rgb(0 0 0 / .06)` |
| `--shadow-button` | `none` |
| `--duration` | `180ms` |
| `--ease` | `cubic-bezier(.2, .8, .2, 1)` |

Motion is turned off under `prefers-reduced-motion`; `tokens.css` sets `--duration: 0ms` there.

## Components

- **Button.** Navigation-colour fill, 12px radius. Feature screens use their own feature colour instead.
- **Input.** Inset surface, 1px outline, 12px radius.
- **Card.** Surface, 16px radius, hairline, soft shadow.
- **Tag.** Pill.
- **Alert.** Tinted fill, 30% outline.
- **Code.** Inset surface; amounts in tables use DM Mono.
- **Nav.** A logo made of the six feature colours.
- **Tiles.** A 3x2 grid of feature tiles: each a 13% tint of its feature colour with a solid rounded-square icon. Tiles scale 1.03 on hover.

### States

Every interactive element has five: default, hover, pressed, focus and disabled. Focus is always a visible 2px ring in `--focus`; disabled uses `--surface-raised` with `--text-3` and loses its shadow. Hover and pressed are described per component above.

## Colour variants

A variant changes colour only; type, shape, depth, motion and layout stay the language's own. Set `data-variant` on `<html>` to use one.

| Variant | `data-variant` | Source | Accent (light / dark) | Ground (light / dark) |
|---|---|---|---|---|
| Midnight Gold | `midnight-gold` | fire-tracker · colorPalettes.ts | `#9a7c0f` / `#d4af37` | `#ffffff` / `#000000` |
| Ocean Depths | `ocean-depths` | fire-tracker · colorPalettes.ts | `#0284c7` / `#38bdf8` | `#ffffff` / `#000001` |
| Forest Ember | `forest-ember` | fire-tracker · colorPalettes.ts | `#c2410c` / `#ea580c` | `#fffffe` / `#000000` |
| Neon Dark | `neon-dark` | fire-tracker · colorPalettes.ts | `#ea580c` / `#fb923c` | `#ffffff` / `#000000` |
| Arctic Cool | `arctic-cool` | fire-tracker · colorPalettes.ts | `#0284c7` / `#0ea5e9` | `#ffffff` / `#000000` |

## Using it

```html
<link rel="stylesheet" href="https://themes.dhondooo.com/feature/tokens.css">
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

Files: [`tokens.css`](tokens.css) · [`tokens.json`](tokens.json) · live specimen at https://themes.dhondooo.com/feature/
