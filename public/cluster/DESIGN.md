---
name: Instrument Cluster
id: cluster
version: 1.0.0
modes: [light, dark]
fonts: {display: 'Chakra Petch 600', body: 'Barlow', mono: 'JetBrains Mono'}
variants: [primary, neon-cyber]
origin: Car Logs (AutoPulse)
url: https://themes.dhondooo.com/cluster/
---

# Instrument Cluster

> A luxury car's dashboard at night. Glowing arc gauges, tabular numerals in a technical face, glass cards with a cyan glow and an orange redline for warnings.

## At a glance

| | |
|---|---|
| Type | Numbers and headlines in Chakra Petch 600, always tabular. Body in Barlow. |
| Shape | 14px controls, 18px panels. |
| Depth | Panels are a top-lit gradient. Active elements glow in the accent (24px, 25%). |
| Colour | Deep space ground; electric cyan for live readings; orange is the redline (over budget, overdue). |
| Motion | Gauges sweep in on load (600ms ease-out). Glow brightens on hover. |
| Texture | A soft cyan bloom at the top of the screen. |
| Layout | The reading leads: a gauge beside the headline, figures before prose. |

**Use it for:** Trackers, telemetry, health and vehicle data.

**Avoid:** Serif type, flat panels, more than two glows on screen.

## Typography

| Role | Family | Notes |
|---|---|---|
| Display | `"Chakra Petch", system-ui, sans-serif` | 600 weight, tracking 0, size `clamp(1.9rem, 1.4rem + 2vw, 2.6rem)` |
| Body | `Barlow, system-ui, sans-serif` | 15-17px, line height 1.55 |
| Mono | `"JetBrains Mono", ui-monospace, monospace` | Code, figures in tables, labels where the language uses them |

Load: `https://fonts.googleapis.com/css2?family=Chakra+Petch:wght@500;600;700&family=Barlow:wght@400;500;600&family=JetBrains+Mono:wght@400&display=swap`

## Colour

Every token exists in light and dark. Text tokens are checked against the grounds they sit on; the numbers are in the contrast table below.

| Token | Role | Light | Dark |
|---|---|---|---|
| `--bg` | Page ground | `#f4f6fa` | `#0a0a0f` |
| `--surface` | Cards and panels | `#ffffff` | `#12131a` |
| `--surface-raised` | Raised, hovered or selected surface | `#e9eef6` | `#1a1b24` |
| `--surface-inset` | Inputs and code wells | `#fdfefe` | `#0d0e14` |
| `--text` | Body text | `#10151f` | `#ffffff` |
| `--text-2` | Secondary text | `#4a5468` | `#a0a3bd` |
| `--text-3` | Hints and placeholders: large or auxiliary text only | `#677184` | `#7d81a0` |
| `--line` | Hairline dividers | `#dfe3ea` | `#1f2438` |
| `--line-strong` | Outlines of controls | `#8c95a5` | `#5a6381` |
| `--accent` | Primary fill | `#00a3c6` | `#00e5ff` |
| `--accent-hover` | Primary fill on hover | `#078fae` | `#99f0fe` |
| `--accent-subtle` | Tinted background for accent tags | `#e8f4f8` | `#1e333d` |
| `--accent-text` | Accent used as text: links, tags | `#1d768e` | `#00e5ff` |
| `--on-accent` | Label on the primary fill | `#000000` | `#000000` |
| `--accent-2` | Secondary fill | `#e5582a` | `#ff6b35` |
| `--on-accent-2` | Label on the secondary fill | `#000000` | `#000000` |
| `--success` | Success text | `#126d33` | `#89e29d` |
| `--success-subtle` | Success background | `#e8f0e9` | `#232f2d` |
| `--warning` | Warning text | `#8d5e01` | `#fdcb84` |
| `--warning-subtle` | Warning background | `#f4eee7` | `#312c2b` |
| `--danger` | Danger text | `#9e2d28` | `#feb6ad` |
| `--danger-subtle` | Danger background | `#f8eae8` | `#31292f` |
| `--info` | Info text | `#155d9c` | `#a5cffb` |
| `--info-subtle` | Info background | `#e8eef6` | `#262c38` |
| `--focus` | Focus ring | `#1d768e` | `#00e5ff` |
| `--selection` | Text selection | `#c0dfec` | `#1c3e48` |

### Contrast

| Pair | Light | Dark | Needs |
|---|---|---|---|
| Body text on page | 16.89:1 | 19.75:1 | 7.0:1 |
| Body text on card | 18.28:1 | 18.52:1 | 7.0:1 |
| Secondary text on card | 7.61:1 | 7.47:1 | 4.5:1 |
| Secondary text on raised | 6.53:1 | 6.91:1 | 4.5:1 |
| Hint text on card | 4.92:1 | 4.87:1 | 3.0:1 |
| Link / accent text on card | 5.21:1 | 12.04:1 | 4.5:1 |
| Label on primary button | 7.05:1 | 13.65:1 | 4.5:1 |
| Label on secondary fill | 5.76:1 | 7.41:1 | 4.5:1 |
| Control outline on card | 3.02:1 | 3.12:1 | 3.0:1 |
| Focus ring on page | 4.81:1 | 12.84:1 | 3.0:1 |
| Success text on its tint | 5.54:1 | 8.86:1 | 4.5:1 |
| Warning text on its tint | 4.88:1 | 9.21:1 | 4.5:1 |
| Danger text on its tint | 6.27:1 | 8.4:1 | 4.5:1 |
| Info text on its tint | 5.85:1 | 8.61:1 | 4.5:1 |

Changed from the source palette to pass:

- Light: b2 darkened to reach 3.0:1 on s1 (outlines of controls, non-text AA)
- Dark: b2 lightened to reach 3.0:1 on s1 (outlines of controls, non-text AA)

## Shape, depth and motion

| Token | Value |
|---|---|
| `--radius` | `14px` |
| `--radius-lg` | `18px` |
| `--radius-tag` | `999px` |
| `--border-width` | `1px` |
| `--shadow` | `0 0 0 1px var(--line), 0 10px 30px -12px rgb(0 0 0 / .5)` |
| `--shadow-button` | `0 0 18px color-mix(in srgb, var(--accent) 35%, transparent)` |
| `--duration` | `220ms` |
| `--ease` | `cubic-bezier(.2, .8, .2, 1)` |

Motion is turned off under `prefers-reduced-motion`; `tokens.css` sets `--duration: 0ms` there.

## Components

- **Button.** Pill with a vertical gradient from --accent to --accent-hover, a 1px accent ring and an accent glow that widens on hover.
- **Input.** 12px radius, inset surface; focus ring glows.
- **Card.** Top-lit gradient from --surface-raised to --surface, no border, a 1px --line ring in the shadow.
- **Tag.** Transparent pill, 45% currentColor outline, Chakra Petch.
- **Alert.** Tinted; warnings carry a 3px --accent-2 redline on the left.
- **Code.** Inset surface, 14px radius.
- **Nav.** A ring logo that glows in --accent; no rule under the bar.

### States

Every interactive element has five: default, hover, pressed, focus and disabled. Focus is always a visible 2px ring in `--focus`; disabled uses `--surface-raised` with `--text-3` and loses its shadow. Hover and pressed are described per component above.

## Colour variants

A variant changes colour only; type, shape, depth, motion and layout stay the language's own. Set `data-variant` on `<html>` to use one.

| Variant | `data-variant` | Source | Accent (light / dark) | Ground (light / dark) |
|---|---|---|---|---|
| Neon Cyber | `neon-cyber` | speed-pulse · concept | `#0891b2` / `#00ffff` | `#f3f6ff` / `#0a0e27` |

## Using it

```html
<link rel="stylesheet" href="https://themes.dhondooo.com/cluster/tokens.css">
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

Files: [`tokens.css`](tokens.css) · [`tokens.json`](tokens.json) · live specimen at https://themes.dhondooo.com/cluster/
