"""Full token sets for each language and variant, in OKLCH, with contrast fixes.

Every fix is recorded, so the review page can say what the engine changed
instead of silently passing a palette that the source did not pass.
"""
import copy, math

# ---------------------------------------------------------------- colour maths
def hex2rgb(h):
    h = h.lstrip("#")
    return [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]

def rgb2hex(c):
    return "#%02x%02x%02x" % tuple(round(max(0, min(1, v)) * 255) for v in c)

def _lin(c):  return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4
def _gam(c):  return 12.92 * c if c <= 0.0031308 else 1.055 * c ** (1 / 2.4) - 0.055

def to_oklch(h):
    r, g, b = (_lin(c) for c in hex2rgb(h))
    l = 0.4122214708 * r + 0.5363325363 * g + 0.0514459929 * b
    m = 0.2119034982 * r + 0.6806995451 * g + 0.1073969566 * b
    s = 0.0883024619 * r + 0.2817188376 * g + 0.6299787005 * b
    l, m, s = (math.copysign(abs(x) ** (1 / 3), x) for x in (l, m, s))
    L = 0.2104542553 * l + 0.7936177850 * m - 0.0040720468 * s
    a = 1.9779984951 * l - 2.4285922050 * m + 0.4505937099 * s
    bb = 0.0259040371 * l + 0.7827717662 * m - 0.8086757660 * s
    return L, math.hypot(a, bb), math.degrees(math.atan2(bb, a)) % 360

def _oklch2rgb(L, C, H):
    a, b = C * math.cos(math.radians(H)), C * math.sin(math.radians(H))
    l = (L + 0.3963377774 * a + 0.2158037573 * b) ** 3
    m = (L - 0.1055613458 * a - 0.0638541728 * b) ** 3
    s = (L - 0.0894841775 * a - 1.2914855480 * b) ** 3
    return [_gam(4.0767416621 * l - 3.3077115913 * m + 0.2309699292 * s),
            _gam(-1.2684380046 * l + 2.6097574011 * m - 0.3413193965 * s),
            _gam(-0.0041960863 * l - 0.7034186147 * m + 1.7076147010 * s)]

def from_oklch(L, C, H):
    L = max(0, min(1, L))
    for _ in range(40):                      # reduce chroma until in gamut
        c = _oklch2rgb(L, C, H)
        if all(-0.0005 <= v <= 1.0005 for v in c):
            return rgb2hex(c)
        C *= 0.9
    return rgb2hex(_oklch2rgb(L, 0, H))

def lum(h):
    r, g, b = (_lin(c) for c in hex2rgb(h))
    return 0.2126 * r + 0.7152 * g + 0.0722 * b

def cr(a, b):
    x, y = sorted((lum(a), lum(b)), reverse=True)
    return (x + 0.05) / (y + 0.05)

def _lab(h):
    L, C, H = to_oklch(h)
    return L, C * math.cos(math.radians(H)), C * math.sin(math.radians(H))

def mix(a, b, t):
    """t of a, (1-t) of b, in OKLab, so a bright colour does not swamp a dark one."""
    A, B = _lab(a), _lab(b)
    L, x, y = (p * t + q * (1 - t) for p, q in zip(A, B))
    return from_oklch(L, math.hypot(x, y), math.degrees(math.atan2(y, x)) % 360)

def shift(h, dL):
    L, C, H = to_oklch(h)
    return from_oklch(L + dL, C, H)

def ensure(c, ground, target):
    """Move c's lightness away from the ground until it reaches target contrast."""
    if cr(c, ground) >= target:
        return c, False
    L, C, H = to_oklch(c)
    up = lum(ground) < 0.18
    for _ in range(60):
        L = min(1, L + 0.012) if up else max(0, L - 0.012)
        c2 = from_oklch(L, C, H)
        if cr(c2, ground) >= target:
            return c2, True
    return c2, True

def on(c):
    return "#000000" if cr(c, "#000000") >= cr(c, "#ffffff") else "#ffffff"

# ------------------------------------------------------------- token building
NEUTRAL = ["bg", "s1", "s2", "s3", "fg", "fg2", "fg3", "b1", "b2"]
SEM = dict(ok=150, warn=75, bad=27, info=250)

def retint(base, tint):
    """Give every neutral the variant's hue, keeping lightness."""
    if not tint:
        return base
    _, C0, H0 = to_oklch(tint)
    out = dict(base)
    for k in NEUTRAL:
        L, C, H = to_oklch(base[k])
        cap = 0.03 if k.startswith("fg") else 0.045
        out[k] = from_oklch(L, min(max(C, C0 * 0.5), cap), H0)
    return out

def finish(p, mode):
    """Eleven base roles in, the full token set out, plus a list of fixes made."""
    t, fixes = dict(p), []
    dark = mode == "dark"

    def fix(key, ground_keys, target, why, record=True):
        for g in ground_keys:
            new, changed = ensure(t[key], t[g], target)
            if changed and not record:
                t[key] = new
            elif changed:
                fixes.append(f"{key} {'lightened' if dark else 'darkened'} to reach {target}:1 on {g} ({why})")
                t[key] = new

    fix("fg", ["bg", "s1"], 7.0, "body text, AAA")
    fix("fg2", ["bg", "s1", "s2"], 4.5, "secondary text, AA")
    fix("fg3", ["s1"], 3.0, "hint text, large or auxiliary only")
    fix("b2", ["s1"], 3.0, "outlines of controls, non-text AA")

    t["ac_h"] = shift(t["ac"], 0.06 if dark else -0.06)
    t["ac_s"] = mix(t["ac"], t["s1"], 0.18 if dark else 0.12)
    t["ac_tx"] = t["ac"]
    fix("ac_tx", ["s1", "bg", "ac_s"], 4.5, "", record=False)
    t["on_ac"], t["on_ac2"] = on(t["ac"]), on(t["ac2"])
    for k in ("ac", "ac2"):
        c = cr(t["on_" + k], t[k])
        if c < 4.5:
            fixes.append(f"label on {k} only reaches {c:.1f}:1; use bold 18px+ labels on it")

    for name, hue in SEM.items():
        L, C = (0.84, 0.13) if dark else (0.47, 0.15)
        if name == "warn":
            L = 0.87 if dark else 0.52
        col = from_oklch(L, C, hue)
        t[name + "_s"] = mix(col, t["s1"], 0.16 if dark else 0.10)
        t[name] = col
        fix(name, [name + "_s", "s1"], 4.5, "", record=False)

    t["focus"] = t["ac"] if cr(t["ac"], t["bg"]) >= 3 else t["ac_tx"]
    t["sel"] = mix(t["ac"], t["bg"], 0.28)
    t["scrim"] = "#000000b3" if dark else "#0f172a66"
    return t, fixes

def checks(t):
    rows = [
        ("Body text on page", "fg", "bg", 7.0),
        ("Body text on card", "fg", "s1", 7.0),
        ("Secondary text on card", "fg2", "s1", 4.5),
        ("Secondary text on raised", "fg2", "s2", 4.5),
        ("Hint text on card", "fg3", "s1", 3.0),
        ("Link / accent text on card", "ac_tx", "s1", 4.5),
        ("Label on primary button", "on_ac", "ac", 4.5),
        ("Label on secondary fill", "on_ac2", "ac2", 4.5),
        ("Control outline on card", "b2", "s1", 3.0),
        ("Focus ring on page", "focus", "bg", 3.0),
        ("Success text on its tint", "ok", "ok_s", 4.5),
        ("Warning text on its tint", "warn", "warn_s", 4.5),
        ("Danger text on its tint", "bad", "bad_s", 4.5),
        ("Info text on its tint", "info", "info_s", 4.5),
    ]
    return [[n, a, b, round(cr(t[a], t[b]), 2), m] for n, a, b, m in rows]

def build(lang):
    out = []
    prim = dict(id="primary", name=lang.get("primary_name", "Primary"), src=lang["origin"], client=False,
                feat=lang.get("feat"), note="")
    entries = [(prim, {m: copy.deepcopy(lang[m]) for m in ("light", "dark")})]
    for v in lang["variants"]:
        base = {}
        for i, m in enumerate(("light", "dark")):
            p = retint(lang[m], v["tint"])
            p.update(v["over"].get(m, {}))
            p["ac"], p["ac2"] = v["ac"][i], v["ac2"][i]
            base[m] = p
        entries.append((v, base))
    for meta, base in entries:
        modes, fx, ck = {}, {}, {}
        for m in ("light", "dark"):
            modes[m], fx[m] = finish(base[m], m)
            ck[m] = checks(modes[m])
        out.append(dict(id=meta["id"], name=meta["name"], src=meta["src"], client=meta["client"],
                        feat=meta.get("feat") or lang.get("feat"), note=meta.get("note", ""),
                        tokens=modes, fixes=fx, checks=ck))
    return out
