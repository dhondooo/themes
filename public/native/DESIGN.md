---
name: Native iOS
id: native
version: 1.0.0
modes: [light, dark]
fonts: {display: 'system-ui (SF Pro)', body: 'system-ui (SF Pro)', mono: 'SF Mono / JetBrains Mono'}
variants: [primary, secure-ledger]
origin: IRL Camera Tools (System Scanner)
url: https://themes.dhondooo.com/native/
---

# Native iOS

> Feels like it shipped with the phone. Grouped inset lists, large titles, hairline separators, a segmented control and the system switch. True black at night, true white by day.

## At a glance

| | |
|---|---|
| Type | The platform face (SF Pro on Apple, Inter fallback). 30px bold large title, 17px body, 13px footnotes. |
| Shape | 10px controls, 12px grouped sections, full pills for segmented controls. |
| Depth | None. Grouping is done by the grey canvas showing between white (or #1C1C1E) sections. |
| Colour | System blue for actions, system green for 'on'. Greys from the platform ramp. |
| Motion | Press fades to 60% opacity. Switches slide 200ms with the platform spring. |
| Texture | None. |
| Layout | Single column of grouped sections, chevrons on rows that drill in. |

**Use it for:** Mobile-first tools, utilities, settings-heavy apps.

**Avoid:** Custom fonts, borders around sections, drop shadows.

## Typography

| Role | Family | Notes |
|---|---|---|
| Display | `-apple-system, BlinkMacSystemFont, "SF Pro Display", Inter, sans-serif` | 700 weight, tracking -0.02em, size `clamp(1.9rem, 1.6rem + 1.2vw, 2.1rem)` |
| Body | `-apple-system, BlinkMacSystemFont, "SF Pro Text", Inter, sans-serif` | 15-17px, line height 1.55 |
| Mono | `ui-monospace, "SF Mono", Menlo, monospace` | Code, figures in tables, labels where the language uses them |

Load: `https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap`

## Colour

Every token exists in light and dark. Text tokens are checked against the grounds they sit on; the numbers are in the contrast table below.

| Token | Role | Light | Dark |
|---|---|---|---|
| `--bg` | Page ground | `#f2f2f7` | `#000000` |
| `--surface` | Cards and panels | `#ffffff` | `#1c1c1e` |
| `--surface-raised` | Raised, hovered or selected surface | `#e5e5ea` | `#2c2c2e` |
| `--surface-inset` | Inputs and code wells | `#ffffff` | `#1c1c1e` |
| `--text` | Body text | `#000000` | `#ffffff` |
| `--text-2` | Secondary text | `#3c3c43` | `#c7c7cc` |
| `--text-3` | Hints and placeholders: large or auxiliary text only | `#6c6c70` | `#8e8e93` |
| `--line` | Hairline dividers | `#d1d1d6` | `#38383a` |
| `--line-strong` | Outlines of controls | `#8e8e93` | `#6a6a6d` |
| `--accent` | Primary fill | `#007aff` | `#0a84ff` |
| `--accent-hover` | Primary fill on hover | `#0069de` | `#4b9afe` |
| `--accent-subtle` | Tinted background for accent tags | `#e7f0fe` | `#212e41` |
| `--accent-text` | Accent used as text: links, tags | `#1767cf` | `#4796f9` |
| `--on-accent` | Label on the primary fill | `#000000` | `#000000` |
| `--accent-2` | Secondary fill | `#34c759` | `#30d158` |
| `--on-accent-2` | Label on the secondary fill | `#000000` | `#000000` |
| `--success` | Success text | `#126d33` | `#89e29d` |
| `--success-subtle` | Success background | `#e8f0e9` | `#2d3730` |
| `--warning` | Warning text | `#8d5e01` | `#fdcb84` |
| `--warning-subtle` | Warning background | `#f4eee7` | `#3a342e` |
| `--danger` | Danger text | `#9e2d28` | `#feb6ad` |
| `--danger-subtle` | Danger background | `#f8eae8` | `#3b3232` |
| `--info` | Info text | `#155d9c` | `#a5cffb` |
| `--info-subtle` | Info background | `#e8eef6` | `#2f353c` |
| `--focus` | Focus ring | `#007aff` | `#0a84ff` |
| `--selection` | Text selection | `#b9d3fd` | `#001029` |

### Contrast

| Pair | Light | Dark | Needs |
|---|---|---|---|
| Body text on page | 18.82:1 | 21.0:1 | 7.0:1 |
| Body text on card | 21.0:1 | 17.01:1 | 7.0:1 |
| Secondary text on card | 10.94:1 | 10.1:1 | 4.5:1 |
| Secondary text on raised | 8.71:1 | 8.28:1 | 4.5:1 |
| Hint text on card | 5.23:1 | 5.22:1 | 3.0:1 |
| Link / accent text on card | 5.42:1 | 5.67:1 | 4.5:1 |
| Label on primary button | 5.23:1 | 5.76:1 | 4.5:1 |
| Label on secondary fill | 9.46:1 | 10.39:1 | 4.5:1 |
| Control outline on card | 3.26:1 | 3.16:1 | 3.0:1 |
| Focus ring on page | 3.6:1 | 5.76:1 | 3.0:1 |
| Success text on its tint | 5.54:1 | 7.9:1 | 4.5:1 |
| Warning text on its tint | 4.88:1 | 8.21:1 | 4.5:1 |
| Danger text on its tint | 6.27:1 | 7.41:1 | 4.5:1 |
| Info text on its tint | 5.85:1 | 7.62:1 | 4.5:1 |

Changed from the source palette to pass:

- Dark: b2 lightened to reach 3.0:1 on s1 (outlines of controls, non-text AA)

## Shape, depth and motion

| Token | Value |
|---|---|
| `--radius` | `10px` |
| `--radius-lg` | `12px` |
| `--radius-tag` | `999px` |
| `--border-width` | `0px` |
| `--shadow` | `none` |
| `--shadow-button` | `none` |
| `--duration` | `200ms` |
| `--ease` | `cubic-bezier(.25, .1, .25, 1)` |

Motion is turned off under `prefers-reduced-motion`; `tokens.css` sets `--duration: 0ms` there.

## Components

- **Button.** Filled --accent, 12px radius, 600 weight. Hover drops to 85% opacity; press to 55%. Secondary: --accent-subtle fill with --accent-text label.
- **Input.** --surface-raised fill, no border, 10px radius.
- **Card.** Grouped inset section: --surface on the grey --bg, no border, no shadow.
- **Tag.** Pill, --accent-subtle fill.
- **Alert.** Borderless tinted row, 12px radius.
- **Code.** Borderless inset, 12px radius.
- **Nav.** Segmented control: a --surface-raised track with the current segment as a raised --surface pill.

### States

Every interactive element has five: default, hover, pressed, focus and disabled. Focus is always a visible 2px ring in `--focus`; disabled uses `--surface-raised` with `--text-3` and loses its shadow. Hover and pressed are described per component above.

## Colour variants

A variant changes colour only; type, shape, depth, motion and layout stay the language's own. Set `data-variant` on `<html>` to use one.

| Variant | `data-variant` | Source | Accent (light / dark) | Ground (light / dark) |
|---|---|---|---|---|
| Secure Ledger | `secure-ledger` | id-master · concept | `#1b365d` / `#6b9bff` | `#ecf3fe` / `#000001` |

## Using it

```html
<link rel="stylesheet" href="https://themes.dhondooo.com/native/tokens.css">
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

Files: [`tokens.css`](tokens.css) · [`tokens.json`](tokens.json) · live specimen at https://themes.dhondooo.com/native/
