"""Design languages: themes that differ in structure, not only colour.

Each language has a hand-tuned PRIMARY palette for light and dark (eleven base
roles) and optional colour VARIANTS. A variant that differs only in colour is
not a theme of its own: it re-tints the language's neutrals and swaps accents.

Base roles: bg s1 s2 s3 fg fg2 fg3 b1 b2 ac ac2
  bg  page ground        s1 card       s2 raised / hover   s3 inset / input
  fg  text               fg2 secondary  fg3 hint
  b1  hairline divider   b2 strong outline
  ac  primary fill       ac2 secondary fill
"""

def M(bg, s1, s2, s3, fg, fg2, fg3, b1, b2, ac, ac2):
    return dict(bg=bg, s1=s1, s2=s2, s3=s3, fg=fg, fg2=fg2, fg3=fg3, b1=b1, b2=b2, ac=ac, ac2=ac2)

def V(id, name, src, ac, ac2, tint=None, over=None, client=False, feat=None, note=""):
    """ac / ac2: one hex for both modes, or (light, dark)."""
    pair = lambda x: x if isinstance(x, tuple) else (x, x)
    return dict(id=id, name=name, src=src, ac=pair(ac), ac2=pair(ac2), tint=tint,
                over=over or {}, client=client, feat=feat, note=note)

LANGS = [
  dict(id="neobrutal", name="Neobrutal", origin="apps.dhondooo.com; Kirkut",
    summary="Loud, honest, printed. Thick ink outlines, hard offset shadows that never blur, square corners and sticker-yellow labels. Everything looks like it could be cut out and stuck on a laptop.",
    fonts=dict(display="Space Grotesk 700", body="Plus Jakarta Sans", mono="JetBrains Mono"),
    spec=dict(
      type="Display in Space Grotesk 700, tight tracking. Body in Plus Jakarta Sans. Labels and tags in JetBrains Mono. Big jumps between sizes, no in-between weights.",
      shape="0px corners. 2.5px solid outlines on every container, button and tag.",
      depth="One elevation only: a hard offset shadow (5px on cards, 3px on buttons) in the outline colour. No blur, ever.",
      color="Ink and paper carry the page. Green is a fill for the main action, never text. Yellow is for stickers and tags.",
      motion="Buttons lift up-left on hover (shadow grows), and snap flat into the shadow on press. 120ms, linear.",
      texture="None. Flat paper.",
      layout="Blocky grid, generous gutters, one tilted sticker per screen.",
      use="Directories, catalogues, tools with personality.",
      avoid="Soft shadows, gradients, rounded corners, thin borders, green text."),
    light=M("#fffbeb","#ffffff","#fef3c7","#ffffff","#0a0a0a","#3f3f46","#6b6b73","#d9d2bd","#0a0a0a","#4ade80","#fde047"),
    dark=M("#16140f","#221f18","#2c2820","#1b1913","#fffbeb","#d6d0bd","#a39e8f","#4a4538","#fffbeb","#4ade80","#fde047"),
    variants=[
      V("kirkut","Tape-Ball","Kirkut · app/theme/colors.ts + colorsDark.ts",("#15d74f","#22c55e"),("#ffd700","#ccad00"),
        tint="#f2ffd6", over=dict(light=dict(bg="#f2ffd6", s2="#e9ffaa"), dark=dict(bg="#0d120a", s1="#171f12", s2="#1f2a18", s3="#111709"))),
      V("khakay","Ink Flow","khakay · concept",("#ef4444","#f87171"),("#1a237e","#8c9eff"),
        over=dict(light=dict(bg="#ffffff", s2="#f4f4f5"), dark=dict(bg="#09090b", s1="#18181b", s2="#222226", s3="#111113")),
        note="Manga reader concept: ink and paper with vermilion."),
    ]),

  dict(id="hud", name="Terminal HUD", origin="apps.dhondooo.com (Monochrome)",
    summary="A heads-up display for people who live in the terminal. Monospace everything, hairline rules, a faint microgrid and one phosphor status light. Colour is almost absent, so state is shown by inversion.",
    fonts=dict(display="JetBrains Mono 700", body="JetBrains Mono", mono="JetBrains Mono"),
    spec=dict(
      type="JetBrains Mono at every level. Headlines uppercase with a blinking block caret. Numbers tabular.",
      shape="0px corners. 1px hairlines. Buttons wear [ brackets ].",
      depth="Flat. Panels separate by hairline and by a one-step surface change, not by shadow.",
      color="Monochrome. The primary action is the text colour itself, shown inverted. Phosphor green is the only hue and means 'live' or 'OK'.",
      motion="Hover inverts instantly (no tween). The caret blinks at 1Hz. Nothing slides.",
      texture="14px microgrid at 4% opacity behind everything.",
      layout="Dense three-column console. Every panel has a label.",
      use="Developer tools, logs, CLIs on the web, status pages.",
      avoid="Proportional fonts, rounded corners, more than one hue, decorative motion."),
    light=M("#f2f3f5","#ffffff","#e9ebee","#f7f8fa","#0b0c0e","#3b3f46","#666b74","#d5d8dd","#0b0c0e","#0b0c0e","#15803d"),
    dark=M("#050608","#0b0d12","#12151b","#07080b","#e5e7eb","#a1a6b0","#7a808c","#22262e","#e5e7eb","#f5f5f5","#4ade80"),
    variants=[]),

  dict(id="blueprint", name="Blueprint", origin="apps.dhondooo.com (Blueprint)",
    summary="A technical drawing you can click. Drafting grid with major and minor lines, corner registration ticks on every panel, mono annotations and an amber callout for anything that needs attention.",
    fonts=dict(display="IBM Plex Sans Condensed 600", body="IBM Plex Sans", mono="IBM Plex Mono"),
    spec=dict(
      type="Headlines in IBM Plex Sans Condensed 600. Body in IBM Plex Sans. Every label is a mono annotation ('FIG. 02 — SAVINGS').",
      shape="2px corners. 1px lines. Panels carry corner ticks rather than full borders.",
      depth="No drop shadows. A faint glow in the accent marks the focused or active element.",
      color="Blue sheet and cyan ink. Amber is reserved for callouts, warnings and changes.",
      motion="Outlines draw on hover (border brightens, 160ms). Focus gets a cyan glow.",
      texture="Two-scale drafting grid: 10px minor, 50px major.",
      layout="Annotated: a dimension line under the headline, numbered figures.",
      use="Specs, docs, infrastructure tools, anything that explains how something is built.",
      avoid="Rounded cards, gradients, more than two accent hues."),
    light=M("#eef5fb","#fbfdff","#e2eef8","#ffffff","#0b2540","#34587a","#58779a","#c4dbee","#2f6fa3","#0369a1","#c2410c"),
    dark=M("#081626","#0c223a","#113052","#0a1c31","#eaf6ff","#a9c8e2","#7a9cbc","#1c4268","#38bdf8","#38bdf8","#f59e0b"),
    variants=[]),

  dict(id="glass", name="Glass Luxury", origin="apps.dhondooo.com (Dark Luxury)",
    summary="Private banking at night. Frosted glass panels float over a slow emerald and champagne glow; a serif display face gives it the feel of a printed statement.",
    fonts=dict(display="Instrument Serif", body="Manrope", mono="JetBrains Mono"),
    spec=dict(
      type="Display in Instrument Serif with one italic word. Body and UI in Manrope 500-700. Figures tabular.",
      shape="12px corners on controls, 18px on panels, pills for tags.",
      depth="Translucent panels with 14px backdrop blur, a 1px inner highlight and a long soft shadow.",
      color="Near-black (or ivory) ground. Emerald for the main action, champagne gold for status and prestige details.",
      motion="Buttons lift 2px and their glow widens on hover. 240ms ease-out-expo.",
      texture="Two radial glows, emerald top-centre and gold lower-right.",
      layout="Calm, centred hero; wide margins; few elements per row.",
      use="Finance, premium products, portfolios.",
      avoid="Hard shadows, saturated backgrounds, dense tables in the hero."),
    light=M("#f7f5f0","#ffffff","#f1eee6","#fbfaf7","#12141a","#4b5160","#6f7585","#e6e1d5","#c9c0ab","#047857","#a8862b"),
    dark=M("#07080c","#11141c","#181c27","#0c0e14","#f3f4f6","#aeb4c0","#868d9c","#22262f","#3a404d","#10b981","#d4af37"),
    variants=[
      V("mystic","Mystic Night","my-reading · concept",("#7b2cbf","#a66be0"),("#b8860b","#ffd700"),tint="#1a1530",
        over=dict(dark=dict(bg="#0d0b18", s1="#17132a", s2="#211b3a", s3="#110e1f")), note="Horoscope concept: violet night, gold stars."),
    ]),

  dict(id="poster", name="Panaflex Poster", origin="Shandaar Sale",
    summary="The hand-painted sale banner outside a Pakistani bazaar. Condensed shouting type, starburst stickers, blocks of sign-yellow and poster-red on royal blue. Built to be read from across the street.",
    fonts=dict(display="Anton", body="Archivo 600", mono="JetBrains Mono"),
    spec=dict(
      type="Display in Anton, uppercase, with a hard red offset shadow. Body in Archivo 600 at a large size. Short lines only.",
      shape="2px corners, 3px outlines in sign-yellow (dark) or royal blue (light).",
      depth="Offset colour shadows: red under headlines, ink under blocks.",
      color="Royal blue, poster red, sign yellow. Each block is one solid colour; no tints.",
      motion="Buttons tilt -1° and grow 3% on hover, like a sign catching the wind.",
      texture="None: flat paint.",
      layout="Stacked blocks, a starburst on the hero, the price or number as the biggest thing on screen.",
      use="Deals, promotions, local commerce, anything that has to shout.",
      avoid="Thin type, greys, subtle anything."),
    light=M("#fff8d6","#ffffff","#fff1a8","#ffffff","#001a33","#24405f","#4a6280","#f0d97a","#002244","#d7141c","#0054a6"),
    dark=M("#002244","#0a2e5c","#123a6d","#001a33","#ffffff","#c9d6e8","#9fb0c6","#1f4573","#fff200","#ed1c24","#fff200"),
    variants=[
      V("chaupar","Chaupar Festive","dosti-games · concept",("#b45309","#f59e0b"),("#15803d","#22c55e"),tint="#2c1810",
        over=dict(dark=dict(bg="#2c1810", s1="#3d2418", s2="#4a2d1f", s3="#24140d"), light=dict(bg="#fdf2e3", s2="#f8e3c4")),
        note="Board-games concept: carved wood, saffron, festive green."),
    ]),

  dict(id="cluster", name="Instrument Cluster", origin="Car Logs (AutoPulse)",
    summary="A luxury car's dashboard at night. Glowing arc gauges, tabular numerals in a technical face, glass cards with a cyan glow and an orange redline for warnings.",
    fonts=dict(display="Chakra Petch 600", body="Barlow", mono="JetBrains Mono"),
    spec=dict(
      type="Numbers and headlines in Chakra Petch 600, always tabular. Body in Barlow.",
      shape="14px controls, 18px panels.",
      depth="Panels are a top-lit gradient. Active elements glow in the accent (24px, 25%).",
      color="Deep space ground; electric cyan for live readings; orange is the redline (over budget, overdue).",
      motion="Gauges sweep in on load (600ms ease-out). Glow brightens on hover.",
      texture="A soft cyan bloom at the top of the screen.",
      layout="The reading leads: a gauge beside the headline, figures before prose.",
      use="Trackers, telemetry, health and vehicle data.",
      avoid="Serif type, flat panels, more than two glows on screen."),
    light=M("#f4f6fa","#ffffff","#e9eef6","#fdfefe","#10151f","#4a5468","#677184","#dfe3ea","#b8c2d3","#00a3c6","#e5582a"),
    dark=M("#0a0a0f","#12131a","#1a1b24","#0d0e14","#ffffff","#a0a3bd","#7d81a0","#1f2438","#2e3550","#00e5ff","#ff6b35"),
    variants=[
      V("neon-cyber","Neon Cyber","speed-pulse · concept",("#0891b2","#00ffff"),("#c026d3","#ff00ff"),tint="#0a0e27",
        over=dict(dark=dict(bg="#0a0e27", s1="#121735", s2="#1a2045", s3="#0d1130")), note="Network meter concept: cyan download, magenta upload."),
    ]),

  dict(id="native", name="Native iOS", origin="IRL Camera Tools (System Scanner)",
    summary="Feels like it shipped with the phone. Grouped inset lists, large titles, hairline separators, a segmented control and the system switch. True black at night, true white by day.",
    fonts=dict(display="system-ui (SF Pro)", body="system-ui (SF Pro)", mono="SF Mono / JetBrains Mono"),
    spec=dict(
      type="The platform face (SF Pro on Apple, Inter fallback). 30px bold large title, 17px body, 13px footnotes.",
      shape="10px controls, 12px grouped sections, full pills for segmented controls.",
      depth="None. Grouping is done by the grey canvas showing between white (or #1C1C1E) sections.",
      color="System blue for actions, system green for 'on'. Greys from the platform ramp.",
      motion="Press fades to 60% opacity. Switches slide 200ms with the platform spring.",
      texture="None.",
      layout="Single column of grouped sections, chevrons on rows that drill in.",
      use="Mobile-first tools, utilities, settings-heavy apps.",
      avoid="Custom fonts, borders around sections, drop shadows."),
    light=M("#f2f2f7","#ffffff","#e5e5ea","#ffffff","#000000","#3c3c43","#6c6c70","#d1d1d6","#8e8e93","#007aff","#34c759"),
    dark=M("#000000","#1c1c1e","#2c2c2e","#1c1c1e","#ffffff","#c7c7cc","#8e8e93","#38383a","#636366","#0a84ff","#30d158"),
    variants=[
      V("secure-ledger","Secure Ledger","id-master · concept",("#1b365d","#6b9bff"),("#007aff","#0a84ff"),tint="#1b365d", note="Document-vault concept: cobalt seals."),
    ]),

  dict(id="slate", name="Slate Product", origin="OpenRay, Touch Grass, Apni Awaz, Credit Card Analyzer",
    summary="The quiet, competent product UI most of your apps share: slate neutrals, 10-12px corners, soft shadows and one bright accent. It gets out of the way.",
    fonts=dict(display="Inter 700", body="Inter", mono="JetBrains Mono"),
    spec=dict(
      type="Inter throughout: 28px/700 titles with -0.02em, 15px body, 12px labels.",
      shape="10px controls, 12px cards, 6px tags.",
      depth="Two soft elevations: cards (0 1px 2px + 0 4px 12px) and popovers.",
      color="Slate ground, one accent for actions and focus, one secondary for success-like highlights.",
      motion="Background shifts on hover, 150ms ease. Nothing moves position.",
      texture="None.",
      layout="Conventional app layout: header, content cards in a two-column grid.",
      use="Assistants, trackers, utilities: the default when the product should not be the story.",
      avoid="Decoration for its own sake."),
    light=M("#f8fafc","#ffffff","#f1f5f9","#ffffff","#0f172a","#334155","#5b6b82","#e2e8f0","#cbd5e1","#0891b2","#059669"),
    dark=M("#0a0e17","#111827","#1a2333","#0d1420","#f8fafc","#cbd5e1","#94a3b8","#1e293b","#334155","#06b6d4","#10b981"),
    variants=[
      V("night-ledger","Night Mode Ledger","touch-grass",("#0284c7","#38bdf8"),("#db2777","#ec4899"),tint="#0b0f19"),
      V("audit-ledger","Financial Audit Ledger","credit-card-statement-analyzer",("#4f46e5","#6366f1"),("#16a34a","#22c55e"),tint="#0a0b12"),
      V("dsp-studio","Audio DSP Studio","apni-awaz",("#e11d48","#f43f5e"),("#be123c","#fb7185"),tint="#1c1917"),
      V("studio-flow","Studio Flow","content-genie · concept",("#7c3aed","#8b5cf6"),("#0891b2","#22d3ee"),tint="#0f172a"),
      V("true-hue","True Hue","color-snap · concept",("#9333ea","#a855f7"),("#0891b2","#22d3ee"),
        over=dict(dark=dict(bg="#121212", s1="#1e1e1e", s2="#262626", s3="#171717"), light=dict(bg="#fafafa")), note="Neutral grey so picked colours read true."),
    ]),

  dict(id="feature", name="Feature-coded Dashboard", origin="FIRE Tracker",
    summary="Every area of the app owns a colour, and that colour follows you: its icon tile, its charts, its screen header. Rounded and friendly, but organised around six distinct hues.",
    fonts=dict(display="DM Sans 700", body="DM Sans", mono="DM Mono"),
    spec=dict(
      type="DM Sans 700 for titles and figures, 500 for body. DM Mono for amounts in tables.",
      shape="12px controls, 16px cards, rounded-square icon tiles.",
      depth="Light cards on white with a hairline; on black, cards step up one grey.",
      color="Six feature colours that must stay distinct (dashboard, stocks, funds, calculator, journey, goals) plus one navigation colour.",
      motion="Tiles scale 1.03 on hover; screens slide in from their tile.",
      texture="None.",
      layout="A tile grid as the home screen; each feature's colour leads its own screen.",
      use="Multi-area apps where people need to know where they are at a glance.",
      avoid="Using a feature colour outside its feature; two features sharing a hue."),
    light=M("#ffffff","#f5f5f5","#fafafa","#ffffff","#171717","#404040","#6b6b6b","#e5e5e5","#d4d4d4","#d97706","#0284c7"),
    dark=M("#000000","#171717","#262626","#0a0a0a","#f5f5f5","#d4d4d4","#a3a3a3","#262626","#404040","#f59e0b","#38bdf8"),
    feat=["#f97316","#0284c7","#059669","#eab308","#8b5cf6","#e11d48"],
    variants=[
      V("midnight-gold","Midnight Gold","fire-tracker · colorPalettes.ts",("#9a7c0f","#d4af37"),("#1d4ed8","#60a5fa"),tint="#0f172a",feat=["#f59e0b","#1d4ed8","#059669","#c2410c","#9333ea","#dc2626"]),
      V("ocean-depths","Ocean Depths","fire-tracker · colorPalettes.ts",("#0284c7","#38bdf8"),("#0369a1","#7dd3fc"),tint="#0c4a6e",feat=["#fb923c","#0369a1","#14b8a6","#f59e0b","#6366f1","#f472b6"]),
      V("forest-ember","Forest Ember","fire-tracker · colorPalettes.ts",("#c2410c","#ea580c"),("#16a34a","#4ade80"),tint="#181810",feat=["#f97316","#16a34a","#0d9488","#eab308","#a855f7","#dc2626"]),
      V("neon-dark","Neon Dark","fire-tracker · colorPalettes.ts",("#ea580c","#fb923c"),("#0891b2","#22d3ee"),tint="#18181b",feat=["#fb923c","#22d3ee","#84cc16","#fcd34d","#d946ef","#f43f5e"]),
      V("arctic-cool","Arctic Cool","fire-tracker · colorPalettes.ts",("#0284c7","#0ea5e9"),("#3b82f6","#60a5fa"),tint="#0f172a",feat=["#38bdf8","#3b82f6","#10b981","#fbbf24","#a78bfa","#fb7185"]),
    ]),

  dict(id="editorial", name="Editorial", origin="Gallan Baatan, Mehngai, Memoria, Epiphany (concepts)",
    summary="A well-set newspaper or a family archive. Serif headlines, drop caps, column rules instead of cards, small caps for labels. Reading comes first.",
    fonts=dict(display="Newsreader 600", body="Source Serif 4", mono="JetBrains Mono"),
    spec=dict(
      type="Newsreader 600 headlines up to 40px; Source Serif 4 body at 16px; small caps for labels; Public Sans only inside controls.",
      shape="0px corners. Containers are defined by rules: a 2px rule above, 1px below.",
      depth="None. Paper is flat.",
      color="Paper and ink. One accent (sepia, crimson or sage) for links and the main action; a second only for data.",
      motion="Links thicken their underline on hover. Nothing else moves.",
      texture="Paper tone only.",
      layout="Columns with a vertical rule between them; a drop cap on the first paragraph.",
      use="Stories, archives, reports, price bulletins, long reading.",
      avoid="Cards with shadows, pills, sans-serif headlines."),
    light=M("#faf5ef","#fffdf9","#f3eadf","#fffdf9","#2a1a0c","#5c4532","#7d6853","#e6d7c3","#2a1a0c","#92400e","#166534"),
    dark=M("#17110b","#211910","#2b2116","#1b140d","#f6ecdf","#d2c0aa","#a8927a","#3a2d1f","#f6ecdf","#e0894a","#6fbf8a"),
    variants=[
      V("market-daily","Market Daily","mehngai-inflation-tracking · concept",("#dc2626","#f87171"),("#4d7c0f","#a3e635"),
        over=dict(light=dict(bg="#f8fafc", s1="#ffffff", s2="#f1f5f9", s3="#ffffff"), dark=dict(bg="#0b0d10", s1="#13161b", s2="#1b1f26", s3="#0f1115")), note="Price bulletin: newsprint, crimson rises, olive falls."),
      V("gallery-white","Gallery White","memoria · concept",("#111111","#f5f5f5"),("#a8862b","#d4af37"),
        over=dict(light=dict(bg="#ffffff", s1="#ffffff", s2="#f5f5f5", s3="#fafafa"), dark=dict(bg="#0a0a0a", s1="#121212", s2="#1a1a1a", s3="#0f0f0f"))),
      V("thought-canvas","Thought Canvas","epiphany · concept",("#4d7c66","#7fb59a"),("#a16207","#d6a46b"),tint="#2d2a26"),
    ]),

  dict(id="soft", name="Soft Rounded", origin="Fur Family, Bill Buddy, Mausam (concepts)",
    summary="Warm, safe and a bit playful. Big radii, chunky rounded type, pastel washes, blobs of colour behind content and springy buttons.",
    fonts=dict(display="Nunito 800", body="Nunito", mono="JetBrains Mono"),
    spec=dict(
      type="Nunito 800 headlines, 500 body. Generous line height (1.6).",
      shape="16px controls, 24px cards, full pills for tags and buttons.",
      depth="One long, tinted soft shadow (0 10px 30px in the accent at 18%).",
      color="A warm wash ground, one friendly accent, one fresh secondary. Never pure black text.",
      motion="Buttons grow 4% on hover with an overshoot spring (cubic-bezier .34,1.56,.64,1, 260ms).",
      texture="A large blurred blob of the secondary colour behind the hero.",
      layout="Roomy single focus per row, big touch targets.",
      use="Pets, family, personal finance for beginners, weather, wellbeing.",
      avoid="Hard edges, dense tables, mono type outside code."),
    light=M("#fff8f0","#ffffff","#fdeee0","#ffffff","#3b2a20","#6b5444","#86705f","#f0dfcf","#e2c7ae","#d97443","#7cbfa0"),
    dark=M("#1d1612","#281f19","#33281f","#221a15","#fbeee2","#d9c4b2","#ab9482","#3d3027","#5a473a","#ee9466","#8fd1b2"),
    variants=[
      V("mint-guard","Mint Guard","bill-buddy · concept",("#059669","#34d399"),("#ea580c","#fb923c"),tint="#0f2a1f",over=dict(light=dict(bg="#f4fbf7"))),
      V("atmosphere","Atmosphere","mausam · concept",("#0284c7","#38bdf8"),("#d97706","#fbbf24"),tint="#0c2a3d",over=dict(light=dict(bg="#f0f9ff"))),
    ]),

  dict(id="arcade", name="Neon Arcade", origin="Neon Rodeo",
    summary="A cyber-western pinball table. Glowing outlines and text, a perspective grid floor, a chunky display face and a sunset of hot pink, cyan and purple.",
    fonts=dict(display="Bungee", body="Space Grotesk", mono="JetBrains Mono"),
    spec=dict(
      type="Bungee for headlines and scores; Space Grotesk for everything else.",
      shape="8px corners, 2px outlines.",
      depth="Light, not shadow: outlines and text glow in their own colour (two-layer text-shadow).",
      color="Night purple ground; cyan is the player, hot pink is the table. In light mode glows become solid outlines.",
      motion="Outlined buttons fill with neon on hover; scores tick up. Respect reduced motion.",
      texture="A vanishing-point grid floor behind the hero.",
      layout="Centred, symmetrical, score-first.",
      use="Games, events, launches, anything after midnight.",
      avoid="Long reading, small text on glow, light mode as the default."),
    light=M("#fff5fb","#ffffff","#fde4f2","#ffffff","#1a0a2e","#4a3566","#6f5d8c","#f3cde4","#c2127a","#0e7490","#db2777"),
    dark=M("#0a0a0f","#170b29","#22113a","#0f0818","#ffffff","#d4c6f0","#a596c8","#2f1a4d","#ff1493","#00ffff","#ff1493"),
    variants=[]),

  dict(id="material", name="Material Product", origin="MintMyTweet",
    summary="The familiar Material layout: a coloured app bar, elevated cards, an extended floating action button and uppercase text buttons. Predictable on purpose.",
    fonts=dict(display="Roboto 500", body="Roboto", mono="Roboto Mono"),
    spec=dict(
      type="Roboto: 24px/500 titles, 14-16px body, 14px/500 uppercase buttons with 0.04em tracking.",
      shape="4px controls, 8px cards, 16px chips, a round or extended FAB.",
      depth="Material elevation levels 1-3 (layered umbra and penumbra shadows); dark mode raises with lighter surfaces instead.",
      color="Primary on the app bar and main actions; secondary on the FAB and selection.",
      motion="Ripple-style press shade, 200ms standard easing; elevation rises on hover.",
      texture="None.",
      layout="App bar, content cards, FAB bottom-right.",
      use="Line-of-business apps and admin tools, where familiarity wins.",
      avoid="Mixing in other systems' components."),
    light=M("#f6f8fa","#ffffff","#eef1f4","#ffffff","#1f2328","#4b545d","#6a737d","#d0d7de","#afb8c1","#0564d4","#ff6a00"),
    dark=M("#0f1113","#1a1d21","#24282d","#15181b","#f0f3f6","#c2c9d1","#8b949e","#30363d","#484f58","#4493f8","#ff8a3d"),
    variants=[
    ]),
]

