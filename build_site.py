# Builds the fROM0 website (GitHub Pages): index.html + one page per emulator (<slug>/index.html).
# Run: python build_site.py   (writes next to this file)
import os, html, json, sys, urllib.request

DOMAIN = "from0.org"
ROOT = os.environ.get("OUT") or os.path.dirname(os.path.abspath(__file__))
DEPLOY = not os.environ.get("PREVIEW")  # PREVIEW=1 adds a fake address bar (for mockups)
GH = "https://github.com/SamuelArther"

EMUS = [
    # slug, name, console, year, color, status, image, tagline, stats, about
    ("sprite0", "Sprite0", "NES + Famicom Disk System", "1985", "#e4002b", "beta", "nes.png",
     "The 8-bit one. Where the whole family started.",
     [("147/147", "AccuracyCoin"), ("FDS", "with our own disk BIOS"), ("226/226", "mapper checks")],
     "Tested against the NES community's test ROMs, from nestest to AccuracyCoin, with exact scores for each. Plays Famicom Disk System games with our own clean-room disk BIOS. Zapper and Duck Hunt included."),
    ("mode7", "Mode7", "Super Nintendo", "1990", "#6b4fbb", "beta", "snes.png",
     "Named after the SNES trick that made Mario Kart spin.",
     [("142", "PeterLemon test ROMs match"), ("0", "failing (22 proven skips)"), ("Super FX", "SA-1, DSP, Cx4 chips too")],
     "Super FX, SA-1, DSP and Cx4 cartridge chips, MSU-1, rewind, fast-forward, save states, and own-view for the split screens in Super Mario Kart and Top Gear 3000: each player's half drawn from the console's real drawing commands, and a test proves it doesn't change the game's state."),
    ("nus0", "NUS0", "Nintendo 64", "1996", "#009b48", "beta", "n64.png",
     "Named after the N64's code name: NUS.",
     [("4637/4637", "n64-systemtest"), ("26/26", "Dillon tests"), ("124/129", "PeterLemon RDP (5 proven skips)")],
     "Draws its pictures the way the real RDP chip does, not with shortcuts. Save states, USB controllers, and own-view: in GoldenEye and Perfect Dark each player's view is drawn from the console's real drawing commands, and a test proves it doesn't change the game's state. Online play is in development."),
    ("psxp", "PSXP", "PlayStation", "1994", "#2b5fd9", "beta", "ps1.png",
     "The grey box. Real discs, straight from the drive.",
     [("34/34", "ps1-tests vs a real PS1"), ("2/2", "amidog CPU suites"), ("CHD", "disc images + real discs")],
     "Boots real discs straight from a CD drive. Has its own clean-room BIOS too."),
    ("gs2", "GS2", "PlayStation 2", "2000", "#1a1a6e", "wip", "ps2.png",
     "The big one. Seven processors, one console.",
     [("77/78", "ps2autotests"), ("Boots", "GTA III intro + credits"), ("247", "unit tests")],
     "The hardest console in the family: 7 processors working together. Already boots GTA III into its intro movie with sound. The last failing test needs measurements from a real PS2; the test program is ready, but Samuel doesn't own a PS2 yet, so it stays at 77/78 until he gets one."),
    ("mode3", "Mode3", "Game Boy Advance", "2001", "#7b2cbf", "wip", None,
     "Named after the GBA's bitmap graphics mode.", [("Started", "Dec 2026"), ("16/16", "CPU test ROMs")],
     "Being built now, alongside PS2."),
    ("dmg0", "DMG0", "Game Boy + Color", "1989", "#8b956d", "soon", None,
     "Named after the original Game Boy, the DMG-01.", [], "Next after GBA."),
    ("pvr2", "PVR2", "Dreamcast", "1999", "#f26b00", "soon", None, "Named after its PowerVR2 graphics chip.", [], ""),
    ("quad0", "Quad0", "Sega Saturn", "1994", "#555", "soon", None, "Named after the Saturn's quad-based 3D.", [], ""),
    ("asic0", "ASIC0", "Sega CD", "1991", "#c00", "soon", None, "", [], ""),
    ("va6", "VA6", "Sega Genesis", "1988", "#111", "soon", None, "", [], ""),
    ("psg0", "PSG0", "Master System + Game Gear", "1986", "#d4a017", "soon", None, "", [], ""),
]
# Each emulator's repo keeps its status and scores in status.json (one source of truth). The build
# fetches them from GitHub; if it can't (offline, OFFLINE=1), the hardcoded values above are used.
REPO = {"sprite0": "Sprite0", "mode7": "mode7", "nus0": "nus0", "psxp": "psxp", "gs2": "gs2", "mode3": "mode3"}
# which chip (by position) shows which suite: (suite name in status.json, number, label).
# {pass} {fail} {skip} {missing} {expected} {executed} come from that suite. A missing input is never a pass.
CHIPS = {
    "sprite0": {0: ("AccuracyCoin", "{pass}/{expected}", "AccuracyCoin"), 2: ("Mapper checks", "{pass}/{expected}", "mapper checks")},
    "mode7": {0: ("PeterLemon test ROMs", "{pass}", "PeterLemon test ROMs match"), 1: ("PeterLemon test ROMs", "{fail}", "failing ({skip} proven skips)")},
    "nus0": {0: ("n64-systemtest", "{pass}/{expected}", "n64-systemtest"), 1: ("Dillon's n64-tests", "{pass}/{expected}", "Dillon tests"),
             2: ("PeterLemon RDP", "{pass}/{expected}", "PeterLemon RDP ({skip} proven skips)")},
    "psxp": {0: ("ps1-tests (Sony's BIOS)", "{pass}/{expected}", "ps1-tests vs a real PS1"),
             1: ("amidog psxtest_cpu + psxtest_cpx (Sony's BIOS)", "{pass}/{expected}", "amidog CPU suites")},
    "gs2": {0: ("ps2autotests", "{pass}/{expected}", "ps2autotests"), 2: ("Unit tests", "{pass}", "unit tests")},
    "mode3": {1: ("CPU test ROMs", "{pass}/{expected}", "CPU test ROMs")},
}
STATE = {"beta": "beta", "wip": "wip", "planned": "soon"}
UPDATED = {}

def fetch_status(slug):
    if os.environ.get("OFFLINE") or slug not in REPO:
        return None
    url = f"https://raw.githubusercontent.com/SamuelArther/{REPO[slug]}/main/status.json"
    try:
        with urllib.request.urlopen(url, timeout=15) as r:
            return json.load(r)
    except Exception as ex:
        print(f"{slug}: couldn't get status.json ({ex}), using the built-in values", file=sys.stderr)
        return None

def with_status(e):
    slug, name, con, year, c, st, img, tag, stats, about = e
    s = fetch_status(slug)
    if not s:
        return e
    st = STATE.get(s.get("status"), st)
    stats = list(stats)
    suites = {t["name"]: t for t in s.get("suites", [])}
    for i, (suite, num, label) in CHIPS.get(slug, {}).items():
        t = suites.get(suite)
        try:
            stats[i] = (num.format(**t), label.format(**t))
        except (TypeError, KeyError, IndexError):  # no such suite, or an older status.json
            print(f"{slug}: no suite {suite!r} in status.json, keeping {stats[i]}", file=sys.stderr)
    UPDATED[slug] = s.get("updated", "")
    return (slug, name, con, year, c, st, img, tag, stats, about)

EMUS = [with_status(e) for e in EMUS]
LABEL = {"done": "Released", "beta": "Beta", "wip": "In development", "soon": "Coming soon"}
# release rule (Samuel): nothing is "Released" until it is fully, completely done; partly/almost done = Beta
TERM = {"sprite0": ("#000", "#fff", "#e4002b"), "mode7": ("#2d2546", "#e7e3f3", "#f5c400"), "nus0": ("#1a1a1a", "#fff", "#ffcc00"),
        "psxp": ("#111", "#d9d7d1", "#00a99d"), "gs2": ("#020824", "#7fb2ff", "#00d4ff"), "mode3": ("#2a1f6e", "#fff", "#ff6ad5"),
        "dmg0": ("#0f380f", "#9bbc0f", "#8bac0f"), "pvr2": ("#1c3f94", "#fff", "#f26b00"), "quad0": ("#14213d", "#fff", "#fbc02d"),
        "asic0": ("#111", "#fff", "#e11d2a"), "va6": ("#000", "#f5c400", "#e4002b"), "psg0": ("#000", "#fff", "#e11d2a")}
COPY = "&copy; fROM0, Samuel Arther 2026"

# Each console's own look: bg, panel, text, muted, 4 accents, heading font, corner radius, extra CSS
T = {
 "sprite0": dict(bg="#d8d7d2", panel="#f1f0ec", fg="#1c1c1c", mu="#555", a=["#e4002b","#1c1c1c","#8d8d8d","#e4002b"], font="Consolas,'Lucida Console',monospace", r="0", extra="""
  .hero-e{background:repeating-linear-gradient(0deg,#2a2a2a 0 6px,#353535 6px 12px);color:#fff;border:4px solid #1c1c1c}
  .hero-e .con,.hero-e p{color:#ddd} h1.t{text-transform:uppercase;color:#e4002b;text-shadow:4px 4px 0 #000}
  .sbox,.big,.gal div{border:3px solid #1c1c1c!important} .btn{border-radius:0;box-shadow:4px 4px 0 #000}
  .deco span{width:46px;height:46px;border-radius:50%;background:#e4002b;display:inline-block;margin-right:12px;box-shadow:inset -4px -4px 0 #9b001d}"""),
 "mode7": dict(bg="#e7e3f3", panel="#ffffff", fg="#2d2546", mu="#6a6385", a=["#6b4fbb","#d72828","#f5c400","#1d9a3e"], font="'Arial Rounded MT Bold','Segoe UI',sans-serif", r="22px", extra="""
  .hero-e{background:linear-gradient(135deg,#f6f4fb,#dcd6ef)} h1.t{color:#6b4fbb}
  .deco span{width:44px;height:44px;border-radius:50%;display:inline-block;margin-right:10px}
  .deco span:nth-child(1){background:#d72828}.deco span:nth-child(2){background:#f5c400}.deco span:nth-child(3){background:#1d9a3e}.deco span:nth-child(4){background:#2d5bd7}"""),
 "nus0": dict(bg="#ffffff", panel="#f4f6f8", fg="#1a1a1a", mu="#555", a=["#e60012","#009b48","#0067b8","#ffcc00"], font="'Arial Black','Segoe UI',sans-serif", r="14px", extra="""
  .hero-e{background:conic-gradient(from 45deg at 85% 30%,#e6001222,#009b4822,#0067b822,#ffcc0022,#e6001222)}
  h1.t{background:linear-gradient(90deg,#e60012,#ffcc00,#009b48,#0067b8);-webkit-background-clip:text;color:transparent}
  .deco span{width:38px;height:38px;display:inline-block;margin-right:8px;transform:rotate(45deg);border-radius:6px}
  .deco span:nth-child(1){background:#e60012}.deco span:nth-child(2){background:#009b48}.deco span:nth-child(3){background:#0067b8}.deco span:nth-child(4){background:#ffcc00}"""),
 "psxp": dict(bg="#d9d7d1", panel="#efeee9", fg="#222", mu="#5b5b5b", a=["#2b5fd9","#e60012","#f4b400","#00a99d"], font="'Segoe UI Light','Segoe UI',sans-serif", r="6px", extra="""
  .hero-e{background:linear-gradient(180deg,#e9e8e3,#cfcdc6);border-bottom:6px solid #8f8d86} h1.t{color:#222;font-weight:300;letter-spacing:6px}
  .deco span{display:inline-block;width:40px;height:40px;margin-right:10px;border:5px solid}
  .deco span:nth-child(1){border-color:#00a99d;border-radius:50%}.deco span:nth-child(2){border-color:#e60012;transform:rotate(45deg)}
  .deco span:nth-child(3){border:0;width:0;height:0;border-left:22px solid transparent;border-right:22px solid transparent;border-bottom:40px solid #f4b400;background:none}
  .deco span:nth-child(4){border-color:#2b5fd9}"""),
 "gs2": dict(bg="#0a1d6b", panel="#ffffff18", fg="#ffffff", mu="#b9c6ff", a=["#3d7bff","#7fb2ff","#ffffff","#00d4ff"], font="Bahnschrift,'Segoe UI',sans-serif", r="10px", extra="""
  body{background:radial-gradient(circle at 70% 20%,#2f6bff,#0a1d6b 55%,#050c33)}
  h1.t{color:#fff;letter-spacing:10px;font-weight:300;text-shadow:0 0 30px #5d9bff} .sbox{backdrop-filter:blur(6px)}
  .deco span{display:inline-block;width:70px;height:10px;margin-right:10px;border-radius:5px;background:linear-gradient(90deg,#00d4ff,#3d7bff);box-shadow:0 0 18px #3d7bff}"""),
 "mode3": dict(bg="#4b3bb5", panel="#ffffff", fg="#ffffff", mu="#d9d2ff", a=["#ff6ad5","#ffd23f","#7ce7ff","#ffffff"], font="'Segoe UI Black','Arial Black',sans-serif", r="28px", extra="""
  body{background:linear-gradient(160deg,#6a4fd8,#3a2b9c)} code{color:#2a1f6e} .sbox{color:#2a1f6e} .sbox span{color:#6a5fb0} h1.t{color:#fff}
  .deco span{display:inline-block;width:50px;height:50px;border-radius:50%;margin-right:10px;background:#ff6ad5}.deco span:nth-child(2){background:#ffd23f}"""),
 "dmg0": dict(bg="#c9cfb0", panel="#9bbc0f", fg="#0f380f", mu="#306230", a=["#9b2257","#306230","#8bac0f","#0f380f"], font="Consolas,'Lucida Console',monospace", r="8px", extra="""
  .big,.shot{background-color:#9bbc0f!important;color:#0f380f!important} h1.t{color:#0f380f;font-style:italic}
  .deco span{display:inline-block;width:44px;height:44px;border-radius:50%;background:#9b2257;margin-right:12px}"""),
 "pvr2": dict(bg="#ffffff", panel="#fff4ec", fg="#1c3f94", mu="#5a6f9e", a=["#f26b00","#1c3f94","#f26b00","#1c3f94"], font="'Segoe UI Semibold','Segoe UI',sans-serif", r="999px", extra="""
  h1.t{color:#f26b00} .deco span{display:inline-block;width:56px;height:56px;border-radius:50%;border:8px solid #f26b00;border-right-color:transparent;transform:rotate(-30deg)}"""),
 "quad0": dict(bg="#e9eefb", panel="#ffffff", fg="#14213d", mu="#4b5a80", a=["#1b4fb3","#e53935","#fbc02d","#43a047"], font="'Arial Black','Segoe UI',sans-serif", r="10px", extra="h1.t{color:#1b4fb3}"),
 "asic0": dict(bg="#f4f4f4", panel="#ffffff", fg="#111", mu="#555", a=["#e11d2a","#111","#e11d2a","#111"], font="'Arial Black',sans-serif", r="4px", extra="h1.t{color:#e11d2a;font-style:italic}"),
 "va6": dict(bg="#121212", panel="#1f1f1f", fg="#fff", mu="#aaa", a=["#e4002b","#f5c400","#e4002b","#f5c400"], font="Impact,'Arial Black',sans-serif", r="4px", extra="h1.t{color:#f5c400;font-style:italic;letter-spacing:2px} body{background:linear-gradient(180deg,#1a1a1a,#000)}"),
 "psg0": dict(bg="#151515", panel="#222", fg="#fff", mu="#aaa", a=["#e11d2a","#2196f3","#e11d2a","#2196f3"], font="'Arial Black',sans-serif", r="4px", extra="body{background-image:linear-gradient(#e11d2a22 1px,transparent 1px),linear-gradient(90deg,#e11d2a22 1px,transparent 1px);background-size:24px 24px} h1.t{color:#e11d2a}"),
}

CSS = """
*{box-sizing:border-box;margin:0;padding:0}
body{font-family:'Segoe UI',system-ui,sans-serif;line-height:1.5}
.bar{position:sticky;top:0;z-index:9;background:#2b2d36;padding:8px 14px;display:flex;gap:10px;align-items:center}
.dots span{display:inline-block;width:11px;height:11px;border-radius:50%;margin-right:5px}
.url{flex:1;background:#17181e;border-radius:8px;padding:5px 12px;font:13px Consolas,monospace;color:#9aa}.url b{color:#fff}
.wrap{max-width:1100px;margin:0 auto;padding:0 22px}
nav{display:flex;justify-content:space-between;align-items:center;padding:16px 0}
.logo{font-weight:900;font-size:24px;text-decoration:none;color:inherit;letter-spacing:.5px}.logo .rom{background:linear-gradient(90deg,#e4002b,#f5a400,#1d9a3e,#2b5fd9);color:#fff;padding:0 6px;border-radius:6px;margin:0 2px}
nav .links a{text-decoration:none;margin-left:18px;font-size:14px;color:inherit;opacity:.75}
h2{font-size:26px;margin:40px 0 16px}
footer{padding:26px 0 40px;font-size:13px;opacity:.7;border-top:1px solid #8884}
/* home */
.home{background:#fffaf2;color:#1d1b2e}
.home .hero{padding:60px 0 40px;position:relative}
.home .hero h1{font-size:62px;line-height:1.02;font-weight:900;letter-spacing:-1.5px}
.home .hero h1 span{background:linear-gradient(90deg,#e4002b,#f5a400,#1d9a3e,#2b5fd9,#9b4fd8);-webkit-background-clip:text;color:transparent}
.home .hero p{font-size:19px;color:#55506b;max-width:640px;margin-top:16px}
.blob{position:absolute;border-radius:50%;filter:blur(2px);opacity:.9;z-index:-1}
.pills{display:flex;gap:10px;margin-top:24px;flex-wrap:wrap}
.pill{border-radius:99px;padding:7px 15px;font-size:13.5px;font-weight:700;color:#fff}
.rainbow{height:8px;background:linear-gradient(90deg,#e4002b,#f5a400,#ffd23f,#1d9a3e,#00a99d,#2b5fd9,#9b4fd8)}
.grid{display:grid;grid-template-columns:repeat(3,1fr);gap:18px}
.card{border-radius:18px;overflow:hidden;text-decoration:none;display:flex;flex-direction:column;transition:transform .15s;box-shadow:0 6px 20px #0002}
.card:hover{transform:translateY(-4px) rotate(-.4deg)}
.shot{aspect-ratio:4/3;background:#000 center/cover;image-rendering:pixelated;position:relative}
.shot.none{display:flex;align-items:center;justify-content:center;font:900 34px 'Segoe UI',sans-serif}
.tag{position:absolute;top:10px;left:10px;font-size:11.5px;font-weight:800;padding:3px 10px;border-radius:99px;background:#fff;color:#222}
.tag.done{background:#22c55e;color:#fff}.tag.beta{background:#ff3d7f;color:#fff}.tag.wip{background:#ffb300;color:#222}.tag.soon{background:#fff;color:#555}
.meta{padding:14px 16px 16px;flex:1}
.meta h3{font-size:20px}.meta .con{font-size:13px;opacity:.75}.meta .sub{font-size:13.5px;margin-top:6px;opacity:.9}
.stripe{height:6px;display:flex}.stripe i{flex:1}
.stat{display:flex;gap:18px;margin-top:10px}.stat div{font-size:11px;opacity:.75}.stat b{display:block;font-size:16px}
.rules{display:grid;grid-template-columns:repeat(4,1fr);gap:14px;margin:8px 0 46px}
.rule{border-radius:16px;padding:18px;color:#fff}.rule b{display:block;margin-bottom:4px;font-size:17px}.rule span{font-size:13.5px;opacity:.95}
/* emulator pages */
.emu{background:var(--bg);color:var(--fg)}
.hero-e{border-radius:var(--r);padding:40px;margin-top:6px;display:grid;grid-template-columns:1.1fr 1fr;gap:34px;align-items:center}
h1.t{font-family:var(--font);font-size:68px;line-height:1;margin:10px 0 8px}
.hero-e .con{font-size:18px;font-weight:600}.hero-e p{color:var(--mu);margin-top:12px;font-size:17px}
.deco{margin:18px 0 4px;height:56px;display:flex;align-items:center}
.big{border-radius:var(--r);overflow:hidden;aspect-ratio:4/3;background:#000 center/cover;image-rendering:pixelated;box-shadow:0 10px 30px #0003}
.big.none{display:flex;align-items:center;justify-content:center;font:900 40px var(--font)}
.btns{margin-top:20px;display:flex;gap:10px;flex-wrap:wrap}
.btn{background:var(--a1);color:#fff;text-decoration:none;padding:11px 20px;border-radius:var(--r);font-weight:800;font-size:14px}
.btn.ghost{background:transparent;border:2px solid currentColor;color:inherit}
.btn.off{opacity:.55}
.sgrid{display:grid;grid-template-columns:repeat(3,1fr);gap:14px}
.sbox{background:var(--panel);border-radius:var(--r);padding:18px;border-top:6px solid var(--a1)}
.sbox:nth-child(2){border-top-color:var(--a2)}.sbox:nth-child(3){border-top-color:var(--a3)}
.sbox b{font-size:30px;display:block;font-family:var(--font)}.sbox span{color:var(--mu);font-size:13px}
.gal{display:grid;grid-template-columns:repeat(3,1fr);gap:12px}
.gal div{aspect-ratio:4/3;border-radius:var(--r);background:#000 center/cover;image-rendering:pixelated}
.term{border-radius:var(--r);overflow:hidden;margin:6px 0 40px;box-shadow:0 8px 24px #0003;font:15px Consolas,'Lucida Console',monospace}.term .tb{padding:8px 14px;font-size:12px;opacity:.8;border-bottom:1px solid #fff2}.term pre{padding:16px 18px;margin:0;white-space:pre-wrap}.term .pr{font-weight:700}.term .cm{opacity:.55}
"""

def bar(host):
    if DEPLOY: return ""
    return ('<div class="bar"><div class="dots"><span style="background:#ff5f57"></span><span style="background:#febc2e"></span>'
            f'<span style="background:#28c840"></span></div><div class="url">https://<b>{host}</b>/</div></div>')

def page(title, host, cls, style, extra, body, rel):
    return ('<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
            f'<title>{html.escape(title)}</title><link rel="stylesheet" href="{rel}style.css"><style>{extra}</style></head>'
            f'<body class="{cls}" style="{style}">{bar(host)}<div class="wrap"><nav><a class="logo" href="{rel}index.html">f<span class="rom">ROM</span>0</a><div class="links">'
            f'<a href="{rel}index.html#all">Emulators</a><a href="{rel}index.html#netplay">Netplay</a><a href="{rel}index.html#rules">How it\'s built</a><a href="{GH}/fROM0">GitHub</a></div></nav>'
            f'{body}<footer>{COPY}. Every emulator here is meant to be our own code, built from zero. A few parts that were not are being rewritten (see the README). '
            'Games and BIOS files are never included. Use your own. Nothing is released until it is completely done; until then it is a beta.</footer></div></body></html>')

def card(e):
    slug, name, con, year, c, st, img, tag, stats, _ = e
    t = T[slug]
    shot = (f'<div class="shot" style="background-image:url(img/{img})">' if img
            else f'<div class="shot none" style="background:{t["a"][0]};color:{t["bg"]}">{name}')
    s = "".join(f"<div><b>{a}</b>{b}</div>" for a, b in stats[:2])
    stripe = '<div class="stripe">' + "".join(f'<i style="background:{x}"></i>' for x in t["a"]) + "</div>"
    return (f'<a class="card" href="{slug}/index.html" style="background:{t["bg"]};color:{t["fg"]}">{shot}<span class="tag {st}">{LABEL[st]}</span></div>'
            f'{stripe}<div class="meta"><h3 style="font-family:{t["font"]}">{name}</h3><div class="con">{con} &middot; {year}</div>'
            f'<div class="sub">{tag}</div><div class="stat">{s}</div></div></a>')

def home():
    cards = "".join(card(e) for e in EMUS)
    pills = [("4 playable in beta", "#e4002b"), ("7 more coming", "#f5a400"), ("Online play: in development", "#1d9a3e"), ("Split-screen? Each player gets their own view", "#2b5fd9")]
    rules = [("Every test counts", "Exact scores for each test suite. A skip needs proof the test itself is wrong, and a missing test file never counts as a pass.", "#e4002b"),
             ("Our own code", "Written from public docs and test results. Never copied.", "#f5a400"),
             ("Clean-room BIOS", "Each console gets its own built-in BIOS, written from public documents, so it can run without one.", "#1d9a3e"),
             ("No filters", "Sharp pixels. 4:3 like a real TV, or square pixels. Flip any time.", "#2b5fd9")]
    net = [("Room codes", "One player makes a room, friends type the code. That's it.", "#9b4fd8"),
           ("Own-view", "In split-screen games each player's view is drawn from the console's real drawing commands, and tests prove it never changes the game's state. GoldenEye, Perfect Dark, Super Mario Kart, Top Gear 3000.", "#00a99d"),
           ("Rollback", "Inputs are predicted and corrected, so it can feel local.", "#e4002b"),
           ("No accounts", "Nothing to sign up for.", "#f5a400")]
    beyond = ('<h2 id="beyond">Accurate underneath, better on top</h2><div class="rules" style="grid-template-columns:1fr 1fr">'
            '<div class="rule" style="background:#2b5fd9"><b>Accurate underneath</b><span>First, every emulator is measured against the real console with the hardware test suites, and the exact scores are published.</span></div>'
            '<div class="rule" style="background:#e4002b"><b>Better on top</b><span>Then it goes beyond the original: glitch fixes, netplay, own-view split-screen. Every extra is a toggle, and has to prove it doesn\'t change the game\'s state.</span></div></div>')
    made = ('<h2 id="made">How it\'s made</h2><div class="rules" style="grid-template-columns:1fr 1fr">'
            '<div class="rule" style="background:#1d1b2e"><b>Samuel is the author</b><span>fROM0 is Samuel\'s project: the idea, the name, which consoles and in what order, '
            'every rule above, the features (like own-view split-screen netplay), the look of every emulator and this site. He reviews the results and catches the bugs.</span></div>'
            '<div class="rule" style="background:#5b3fd0"><b>Built with Claude Code</b><span>The code is written with Claude Code (AI coding agents), working under Samuel\'s rules: '
            'every line has to pass the real accuracy tests before it ships. <a style="color:#fff" href="https://github.com/SamuelArther/fROM0#readme">Read the full mission</a>.</span></div></div>')
    R = lambda xs: "".join(f'<div class="rule" style="background:{c}"><b>{a}</b><span>{b}</span></div>' for a, b, c in xs)
    blobs = ('<div class="blob" style="width:260px;height:260px;background:#ffd23f;right:40px;top:20px"></div>'
             '<div class="blob" style="width:160px;height:160px;background:#ff6ad5;right:250px;top:170px"></div>'
             '<div class="blob" style="width:120px;height:120px;background:#7ce7ff;right:10px;top:230px"></div>')
    body = (f'<section class="hero">{blobs}<h1>Every console.<br><span>Built from zero.</span></h1>'
            '<p>A family of emulators, each one written from zero and held to one rule: every accuracy test has to pass. NES to PS2, and more on the way.</p>'
            '<div class="pills">' + "".join(f'<span class="pill" style="background:{c}">{p}</span>' for p, c in pills) + '</div></section>'
            f'<div class="rainbow"></div><h2 id="all">The emulators</h2><div class="grid">{cards}</div>'
            f'<h2 id="netplay">Netplay: in development</h2><p style="margin:-6px 0 16px">The netplay server and library work. They aren\'t built into the emulators yet.</p><div class="rules">{R(net)}</div><h2 id="rules">How it\'s built</h2><div class="rules">{R(rules)}</div>' + beyond + made)
    return page("fROM0: every console, built from zero", DOMAIN, "home", "", "", body, "")

def emu(e):
    slug, name, con, year, c, st, img, tag, stats, about = e
    t = T[slug]
    style = (f'--bg:{t["bg"]};--panel:{t["panel"]};--fg:{t["fg"]};--mu:{t["mu"]};--a1:{t["a"][0]};--a2:{t["a"][1]};'
             f'--a3:{t["a"][2]};--a4:{t["a"][3]};--font:{t["font"]};--r:{t["r"]}').replace('"', "'")
    big = (f'<div class="big" style="background-image:url(../img/{img})"></div>' if img
           else f'<div class="big none" style="background:var(--a1);color:#fff">{name}</div>')
    sb = "".join(f'<div class="sbox"><b>{a}</b><span>{b}</span></div>' for a, b in stats)
    gal = ""
    if slug == "gs2":
        gal = '<h2>Screenshots</h2><div class="gal">' + "".join(f'<div style="background-image:url(../img/{i})"></div>' for i in ("ps2b.png", "ps2.png", "ps2c.png")) + "</div>"
    dl = {"done": f'<a class="btn" href="{GH}/{slug}">Download</a>', "beta": f'<a class="btn" href="{GH}/{REPO.get(slug, slug)}/releases">Get the beta</a>'}.get(st, '<span class="btn off">Not ready yet</span>')
    tb, tf, tp = TERM[slug]
    term = (f'<div class="term" style="background:{tb};color:{tf}"><div class="tb">{slug} &mdash; terminal</div><pre>'
            f'<span class="cm"># pick a game from your games folder</span>\n<span class="pr" style="color:{tp}">&gt;</span> {slug}\n\n'
            f'<span class="cm"># or play one directly</span>\n<span class="pr" style="color:{tp}">&gt;</span> {slug} play "your game"</pre></div>')
    body = (f'<section class="hero-e"><div><span class="tag {st}" style="position:static">{LABEL[st]}</span>'
            f'<h1 class="t">{name}</h1><div class="con">{con} &middot; {year}</div><div class="deco"><span></span><span></span><span></span><span></span></div>'
            f'<p>{tag} {about}</p><div class="btns">{dl}<a class="btn ghost" href="{GH}/{slug}">Source code</a><a class="btn ghost" href="../index.html">All emulators</a></div></div>{big}</section>'
            + (f'<h2>The numbers</h2><div class="sgrid">{sb}</div>' if sb else '')
            + (f'<p style="opacity:.75">Scores from the last full local test run, kept in <a style="color:inherit" href="{GH}/{REPO[slug]}/blob/main/status.json">status.json</a> '
               f'(updated {UPDATED[slug]}), with every suite\'s exact counts, commit and command.</p>' if UPDATED.get(slug) else '') + gal +
            f'<h2>Play it</h2>{term}')
    return page(f"{name}: {con} emulator | fROM0", f"{slug}.{DOMAIN}", "emu", style, t["extra"], body, "../")

open(os.path.join(ROOT, "style.css"), "w", encoding="utf-8").write(CSS)
open(os.path.join(ROOT, "index.html"), "w", encoding="utf-8").write(home())
for e in EMUS:
    os.makedirs(os.path.join(ROOT, e[0]), exist_ok=True)
    open(os.path.join(ROOT, e[0], "index.html"), "w", encoding="utf-8").write(emu(e))
print("built", 1 + len(EMUS), "pages")
