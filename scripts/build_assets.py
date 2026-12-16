#!/usr/bin/env python3
"""Generate the pixel-art (8/16-bit fantasy adventure) SVG assets for the profile README.

Run:  python3 scripts/build_assets.py
Everything is drawn from code: sprites are character grids, text uses a built-in
5x7 bitmap font, so the SVGs need no external fonts or images (GitHub blocks them).
"""
import os
import random

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "assets")

# ---------------------------------------------------------------- palette
C = {
    "K": "#0d0b1e",  # outline / ink
    "N": "#1d1747",  # night navy
    "n": "#2b2466",  # navy light
    "U": "#3b2a6b",  # purple
    "u": "#5a3d9a",  # purple light
    "B": "#3a5fd9",  # blue
    "b": "#24398f",  # dark blue
    "C": "#6fe6ff",  # cyan
    "W": "#fff4e0",  # warm white
    "A": "#c9d1e8",  # armor
    "a": "#7d86a8",  # armor shade
    "Y": "#ffcc4d",  # gold
    "y": "#c98a1e",  # gold shade
    "O": "#ff8a3d",  # orange
    "R": "#e63e4a",  # red
    "r": "#a3243a",  # dark red
    "G": "#3fbf5f",  # green
    "g": "#1f6e46",  # dark green
    "H": "#0f3d33",  # deep green
    "S": "#f6c49a",  # skin
    "T": "#6b3e26",  # brown
    "t": "#3f2416",  # dark brown
    "P": "#6b3fc8",  # robe purple
    "p": "#4a2a8f",  # robe shade
    "M": "#8b8fa8",  # stone
    "m": "#5b5e78",  # stone dark
}

# ---------------------------------------------------------------- 5x7 font
FONT_SRC = {
    "A": ".###.|#...#|#...#|#####|#...#|#...#|#...#",
    "B": "####.|#...#|#...#|####.|#...#|#...#|####.",
    "C": ".###.|#...#|#....|#....|#....|#...#|.###.",
    "D": "####.|#...#|#...#|#...#|#...#|#...#|####.",
    "E": "#####|#....|#....|####.|#....|#....|#####",
    "F": "#####|#....|#....|####.|#....|#....|#....",
    "G": ".###.|#...#|#....|#.###|#...#|#...#|.####",
    "H": "#...#|#...#|#...#|#####|#...#|#...#|#...#",
    "I": ".###.|..#..|..#..|..#..|..#..|..#..|.###.",
    "J": "..###|...#.|...#.|...#.|#..#.|#..#.|.##..",
    "K": "#...#|#..#.|#.#..|##...|#.#..|#..#.|#...#",
    "L": "#....|#....|#....|#....|#....|#....|#####",
    "M": "#...#|##.##|#.#.#|#.#.#|#...#|#...#|#...#",
    "N": "#...#|#...#|##..#|#.#.#|#..##|#...#|#...#",
    "O": ".###.|#...#|#...#|#...#|#...#|#...#|.###.",
    "P": "####.|#...#|#...#|####.|#....|#....|#....",
    "Q": ".###.|#...#|#...#|#...#|#.#.#|#..#.|.##.#",
    "R": "####.|#...#|#...#|####.|#.#..|#..#.|#...#",
    "S": ".####|#....|#....|.###.|....#|....#|####.",
    "T": "#####|..#..|..#..|..#..|..#..|..#..|..#..",
    "U": "#...#|#...#|#...#|#...#|#...#|#...#|.###.",
    "V": "#...#|#...#|#...#|#...#|#...#|.#.#.|..#..",
    "W": "#...#|#...#|#...#|#.#.#|#.#.#|#.#.#|.#.#.",
    "X": "#...#|#...#|.#.#.|..#..|.#.#.|#...#|#...#",
    "Y": "#...#|#...#|.#.#.|..#..|..#..|..#..|..#..",
    "Z": "#####|....#|...#.|..#..|.#...|#....|#####",
    "0": ".###.|#...#|#..##|#.#.#|##..#|#...#|.###.",
    "1": "..#..|.##..|..#..|..#..|..#..|..#..|.###.",
    "2": ".###.|#...#|....#|...#.|..#..|.#...|#####",
    "3": "####.|....#|....#|.###.|....#|....#|####.",
    "4": "...#.|..##.|.#.#.|#..#.|#####|...#.|...#.",
    "5": "#####|#....|####.|....#|....#|#...#|.###.",
    "6": ".###.|#....|#....|####.|#...#|#...#|.###.",
    "7": "#####|....#|...#.|..#..|.#...|.#...|.#...",
    "8": ".###.|#...#|#...#|.###.|#...#|#...#|.###.",
    "9": ".###.|#...#|#...#|.####|....#|....#|.###.",
    ".": ".|.|.|.|.|.|#",
    "!": "#|#|#|#|#|.|#",
    ":": ".|.|#|.|.|#|.",
    "-": "...|...|...|###|...|...|...",
    "*": ".|.|.|#|.|.|.",
    ">": "#...|.#..|..#.|...#|..#.|.#..|#...",
    "&": ".##..|#..#.|#.#..|.#...|#.#.#|#..#.|.##.#",
    "/": "....#|...#.|...#.|..#..|.#...|.#...|#....",
    "+": ".....|..#..|..#..|#####|..#..|..#..|.....",
    "%": "##..#|##..#|...#.|..#..|.#...|#..##|#..##",
    "?": ".###.|#...#|....#|...#.|..#..|.....|..#..",
    "<": "...#|..#.|.#..|#...|.#..|..#.|...#",
    "=": ".....|.....|#####|.....|#####|.....|.....",
    "@": "..#.#|.#####|######|.#####|..###.|...#..|......",  # heart (6 wide)
    " ": "...|...|...|...|...|...|...",
}
FONT = {k: v.split("|") for k, v in FONT_SRC.items()}


def text_width(s, scale):
    return sum((len(FONT[ch][0]) + 1) * scale for ch in s) - scale


def text_rects(s, x, y, scale, color, color2=None, split=4):
    """Pixel text. color2 (optional) colors the rows from `split` down (two-tone 8-bit look)."""
    out = []
    cx = x
    for ch in s:
        g = FONT[ch]
        for r, row in enumerate(g):
            c = color2 if (color2 and r >= split) else color
            out += runs(row, "#", cx, y + r * scale, scale, c)
        cx += (len(g[0]) + 1) * scale
    return "".join(out)


def runs(row, on, x, y, s, color):
    out, i = [], 0
    while i < len(row):
        if row[i] == on:
            j = i
            while j < len(row) and row[j] == on:
                j += 1
            out.append(f'<rect x="{x + i * s}" y="{y}" width="{(j - i) * s}" height="{s}" fill="{color}"/>')
            i = j
        else:
            i += 1
    return out


def pixel_text(s, x, y, scale, color, shadow="#0d0b1e", color2=None, anchor="start", sh=None):
    if anchor == "middle":
        x = x - text_width(s, scale) // 2
    sh = scale if sh is None else sh
    return (text_rects(s, x + sh, y + sh, scale, shadow) if shadow else "") + text_rects(s, x, y, scale, color, color2)


def sprite(rows, x, y, s, extra=None):
    """Render a character-grid sprite; '.' is transparent."""
    pal = dict(C)
    if extra:
        pal.update(extra)
    out = []
    for r, row in enumerate(rows):
        i = 0
        while i < len(row):
            ch = row[i]
            if ch == ".":
                i += 1
                continue
            j = i
            while j < len(row) and row[j] == ch:
                j += 1
            out.append(f'<rect x="{x + i * s}" y="{y + r * s}" width="{(j - i) * s}" height="{s}" fill="{pal[ch]}"/>')
            i = j
    return "".join(out)


def svg(w, h, body, style=""):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" '
            f'shape-rendering="crispEdges">\n<style>{style}</style>\n{body}\n</svg>\n')


def write(name, content):
    with open(os.path.join(OUT, name), "w") as f:
        f.write(content)
    print(f"{name:18s} {len(content):7d} bytes")


# ---------------------------------------------------------------- sprites
KNIGHT_A = [
    ".....RR........",
    "....RRR........",
    "...KKKKK.......",
    "..KAAAAAK....W.",
    "..KAKKKAK...WC.",
    "..KASSSAK..WC..",
    "..KAAAAAK.WC...",
    ".BKKAYAKKYY....",
    "BBKAAYAAKYK....",
    "BBKAAYAAKK.....",
    "BBKaaaaaK......",
    ".BKAKKKAK......",
    "..KAK.KAK......",
    "..KTK.KTK......",
    ".KTTK.KTTK.....",
]
KNIGHT_B = KNIGHT_A[:11] + [
    ".BKAKKKAK......",
    ".KAK...KAK.....",
    ".KTK...KTK.....",
    "KTTK...KTTK....",
]

DRAGON_BODY = [
    "KKK......................",
    "KRRK.............KK......",
    "KRWRRRRRRRKKKKKKKRRK.....",
    "KRRRRYYYYRRRRRRRRRRRK....",
    ".KKRRYYYYYRRRRRRRRRRRKK..",
    "...KKRRRRRRRRRKKKKKRRRRK.",
    ".....KRK..KRK......KKRRK.",
    ".....KK...KK.........KRK.",
    "......................KK.",
]
WING_UP = [
    "......K.....",
    ".....KrK....",
    "....KrRrK...",
    "...KrRRRrK..",
    "..KrRRRRRrK.",
    "..KKKKKKKKK.",
]
WING_DOWN = [
    "..KKKKKKKKK.",
    "...KrRRRrK..",
    "....KrRrK...",
    ".....KrK....",
    "......K.....",
]

WIZARD = [
    "....KK.......",
    "...KPPK......",
    "..KPPPPK.....",
    ".KPPYPPPK....",
    "KKKKKKKKKK...",
    "..KSSSSK.....",
    "..KSKSKK.....",
    "..KWWWWK.....",
    ".KPWWWWPK....",
    "KPPPWWPPPK...",
    "KPpPPPPpPK...",
    "KPpPPPPpPK...",
    ".KPPPPPPK....",
    ".KKKKKKKK....",
]

PINE = [
    "...KK...",
    "..KGgK..",
    "..KGgK..",
    ".KGGggK.",
    ".KGGggK.",
    "KGGGgggK",
    ".KKGgKK.",
    "KGGGgggK",
    "KKKKKKKK",
    "...Tt...",
    "...Tt...",
]

CLOUD = [
    "....KKKK........",
    "...KWWWWK.KKK...",
    ".KKWWWWWWKWWWK..",
    "KWWWWWWWWWWWWWKK",
    "KAWWWWWWWWWWWWWK",
    ".KAAAAAAAAAAAAK.",
    "..KKKKKKKKKKKK..",
]

COIN_A = [".KKK.", "KYYyK", "KYWyK", "KYWyK", "KYYyK", ".KKK."]

SLIME = [
    "...KKKK...",
    "..KGGGGK..",
    ".KGWGGGGK.",
    "KGGKGGKGGK",
    "KGGGGGGGgK",
    ".KKKKKKKK.",
]

CHEST = [
    ".KKKKKKKK.",
    "KTTTTTTTTK",
    "KTtTTTTtTK",
    "KKKKYYKKKK",
    "KTTTYyTTTK",
    "KTtTTTTtTK",
    "KKKKKKKKKK",
]

FIRE_A = [
    "...Y....",
    "..YO..Y.",
    "..YOY.O.",
    ".YORYOO.",
    ".YORRYO.",
    "YORRRROY",
    ".ORRRRO.",
]
FIRE_B = [
    "....Y...",
    ".Y..OY..",
    ".O.YOY..",
    ".OOYROY.",
    ".OYRROY.",
    "YORRRROY",
    ".ORRRRO.",
]

ICONS = {
    "sword": [
        "........KK",
        ".......KWK",
        "......KWCK",
        ".....KWCK.",
        "KK..KWCK..",
        "KYKKWCK...",
        ".KYYCK....",
        "..KYYK....",
        ".KYKKYK...",
        "KTK..KK...",
        "KK........",
    ],
    "shield": [
        "KKKKKKKKKK",
        "KBBBYYBBBK",
        "KBBBYYBBBK",
        "KYYYYYYYYK",
        "KBBBYYBBBK",
        "KBBBYYBBBK",
        ".KBBYYBBK.",
        "..KBYYBK..",
        "...KYYK...",
        "....KK....",
    ],
    "potion": [
        "...KKKK...",
        "...KTTK...",
        "....KK....",
        "...KWAK...",
        "..KWRRRK..",
        ".KRWRRRRK.",
        ".KRRRRRrK.",
        ".KRRRRrrK.",
        "..KRrrrK..",
        "...KKKK...",
    ],
    "scroll": [
        ".KKKKKKKK.",
        "KTWWWWWWTK",
        ".KWMMMMWK.",
        ".KWWWWWWK.",
        ".KWMMMWWK.",
        ".KWWWWWWK.",
        ".KWMMMMWK.",
        "KTWWWWWWTK",
        ".KKKKKKKK.",
    ],
    "gem": [
        "..KKKKKK..",
        ".KCWCCCBK.",
        "KCWCCCCBBK",
        "KKKKKKKKKK",
        ".KCCCCCBK.",
        "..KCCCBK..",
        "...KCBK...",
        "....KK....",
    ],
}

# ---------------------------------------------------------------- hero
def hero():
    W, H, P = 1200, 480, 6
    cols, rows = W // P, H // P
    rnd = random.Random(7)
    b = []
    # sky: hard colour bands with a dithered seam between each pair
    bands = ["#0d0b1e", "#141133", "#1d1747", "#2b2466", "#3b2a6b", "#5a2d78", "#8a3477", "#c8466a", "#ff8a3d"]
    band_h = 7  # in P units
    for i, col in enumerate(bands):
        b.append(f'<rect x="0" y="{i * band_h * P}" width="{W}" height="{band_h * P + P}" fill="{col}"/>')
    pat = []
    for i in range(1, len(bands)):
        y = i * band_h * P - P
        pat.append(f'<rect x="0" y="{y}" width="{W}" height="{P}" fill="url(#d{i})"/>')
    defs = "".join(
        f'<pattern id="d{i}" width="{2 * P}" height="{P}" patternUnits="userSpaceOnUse">'
        f'<rect x="0" y="0" width="{P}" height="{P}" fill="{bands[i]}"/></pattern>'
        for i in range(1, len(bands)))
    b.append(f"<defs>{defs}</defs>")
    b += pat
    # stars
    for k in range(70):
        x, y = rnd.randrange(cols) * P, rnd.randrange(0, 30) * P
        c = rnd.choice(["#fff4e0", "#6fe6ff", "#ffcc4d"])
        b.append(f'<rect class="tw tw{k % 4}" x="{x}" y="{y}" width="{P if k % 5 else 2 * P}" '
                 f'height="{P if k % 5 else 2 * P}" fill="{c}"/>')
    # moon (pixel disc)
    mx, my, mr = 154, 12, 6
    for yy in range(-mr, mr + 1):
        span = int((mr * mr - yy * yy) ** 0.5 + 0.3)
        b.append(f'<rect x="{(mx - span) * P}" y="{(my + yy) * P}" width="{(2 * span + 1) * P}" height="{P}" fill="#fff4e0"/>')
    for (cx, cy) in [(152, 10), (156, 14), (150, 14)]:
        b.append(f'<rect x="{cx * P}" y="{cy * P}" width="{2 * P}" height="{P}" fill="#c9d1e8"/>')
    # clouds drifting
    for i, (cy, dur, delay, sc) in enumerate([(20, 60, 0, 5), (32, 80, -30, 4), (14, 95, -60, 4)]):
        b.append(f'<g class="cloud" style="animation-duration:{dur}s;animation-delay:{delay}s">'
                 f'{sprite(CLOUD, 0, cy * P, sc)}</g>')
    # back mountains
    def ridge(points, base, color, snow=None):
        out = []
        for x in range(cols):
            h = 0
            for (px, ph, sl) in points:
                h = max(h, ph - abs(x - px) // sl)
            if h > 0:
                out.append(f'<rect x="{x * P}" y="{(base - h) * P}" width="{P}" height="{(rows - base + h) * P}" fill="{color}"/>')
                if snow and h >= snow[0]:
                    out.append(f'<rect x="{x * P}" y="{(base - h) * P}" width="{P}" height="{min(3, h - snow[0] + 1) * P}" fill="{snow[1]}"/>')
        return "".join(out)
    b.append(ridge([(20, 22, 1), (55, 28, 1), (95, 20, 1), (135, 26, 1), (185, 21, 1)], 62, "#3b2a6b", (21, "#c9d1e8")))
    b.append(ridge([(10, 12, 2), (45, 15, 2), (80, 11, 2), (120, 14, 2), (165, 17, 2), (198, 12, 2)], 66, "#1f6e46"))
    # castle on the right
    cx0, base = 152, 58
    def r(x, y, w, h, c):
        b.append(f'<rect x="{x * P}" y="{y * P}" width="{w * P}" height="{h * P}" fill="{c}"/>')
    r(cx0, base - 14, 28, 14, "#5b5e78")
    r(cx0 - 2, base - 22, 8, 22, "#8b8fa8"); r(cx0 + 22, base - 22, 8, 22, "#8b8fa8")
    r(cx0 + 10, base - 26, 8, 26, "#8b8fa8")
    for tx, tw, ty in [(cx0 - 2, 8, base - 22), (cx0 + 22, 8, base - 22), (cx0 + 10, 8, base - 26), (cx0, 28, base - 14)]:
        for k in range(0, tw, 2):
            r(tx + k, ty - 1, 1, 1, "#8b8fa8")
    # roofs
    for tx, ty in [(cx0 - 2, base - 22), (cx0 + 22, base - 22), (cx0 + 10, base - 26)]:
        for k in range(5):
            r(tx + k, ty - 2 - k, 8 - 2 * k, 1, "#a3243a" if k % 2 else "#e63e4a")
    r(cx0 + 11, base - 8, 6, 8, "#0d0b1e")  # gate
    r(cx0 + 12, base - 9, 4, 1, "#0d0b1e")
    for wx, wy in [(cx0 + 1, base - 18), (cx0 + 25, base - 18), (cx0 + 13, base - 22), (cx0 + 3, base - 10), (cx0 + 23, base - 10)]:
        b.append(f'<rect class="win" x="{wx * P}" y="{wy * P}" width="{2 * P}" height="{3 * P}" fill="#ffcc4d"/>')
    # flag
    fx, fy = cx0 + 14, base - 38
    r(fx, fy, 1, 8, "#3f2416")
    b.append(f'<g class="flagA">{sprite(["YYYY", "YRRRY", "YYYY"], (fx + 1) * P, fy * P, P)}</g>')
    b.append(f'<g class="flagB">{sprite(["YYYY.", "YRRRY", ".YYYY"], (fx + 1) * P, fy * P, P)}</g>')
    # pine trees
    for tx, ty in [(4, 55), (14, 57), (60, 56), (110, 57), (124, 55)]:
        b.append(sprite(PINE, tx * P, ty * P, P))
    # ground
    gy = 66
    r(0, gy, cols, rows - gy, "#6b3e26")
    r(0, gy, cols, 2, "#3fbf5f")
    r(0, gy + 2, cols, 1, "#1f6e46")
    for x in range(0, cols, 4):
        r(x + (x // 4) % 2, gy - 1, 1, 1, "#3fbf5f")
    for k in range(60):
        x, y = rnd.randrange(cols), rnd.randrange(gy + 4, rows)
        r(x, y, rnd.choice([1, 2]), 1, rnd.choice(["#3f2416", "#8a5a3a"]))
    # path stones
    for x in range(2, cols, 9):
        r(x, gy + 4, 3, 1, "#8b8fa8")
    # coins hovering
    for i, x in enumerate([60, 88, 116]):
        b.append(f'<g class="coin" style="animation-delay:{-i * 0.3}s">{sprite(COIN_A, x * P, (gy - 9) * P, 4)}</g>')
    # chest & slime
    b.append(sprite(CHEST, 140 * P, (gy - 7) * P, P))
    b.append(f'<g class="slime">{sprite(SLIME, 128 * P, (gy - 6) * P, P)}</g>')
    # dragon flying across
    dragon = (f'<g class="wingU">{sprite(WING_UP, 7 * 4, 0, 4)}</g>'
              f'{sprite(DRAGON_BODY, 0, 6 * 4, 4)}'
              f'<g class="wingD">{sprite(WING_DOWN, 7 * 4, 9 * 4, 4)}</g>')
    b.append(f'<g class="dragon"><g class="bob">{dragon}</g></g>')
    # knight walking
    kn = (f'<g class="fa">{sprite(KNIGHT_A, 0, 0, P)}</g>'
          f'<g class="fb">{sprite(KNIGHT_B, 0, 0, P)}</g>')
    b.append(f'<g class="knight" transform="translate(0 {(gy - 15) * P})">{kn}</g>')
    # title
    b.append(pixel_text("VALENTINO", W // 2, 54, 9, "#ffcc4d", "#0d0b1e", "#ff8a3d", "middle", sh=6))
    b.append(pixel_text("DATA MAGE * AI ADVENTURER", W // 2, 140, 3, "#fff4e0", "#0d0b1e", None, "middle", sh=3))
    b.append(f'<g class="blink">{pixel_text("> PRESS START <", W // 2, 176, 3, "#6fe6ff", "#0d0b1e", None, "middle", sh=3)}</g>')
    # HUD
    b.append(pixel_text("1UP", 24, 20, 3, "#e63e4a"))
    b.append(pixel_text("@@@", 24, 46, 3, "#e63e4a"))
    b.append(pixel_text("LV 99", W - 24 - text_width("LV 99", 3), 20, 3, "#fff4e0"))
    b.append(pixel_text("GOLD 9999", W - 24 - text_width("GOLD 9999", 3), 46, 3, "#ffcc4d"))
    style = """
.tw{animation:tw 2.4s steps(1) infinite}.tw1{animation-delay:-.6s}.tw2{animation-delay:-1.2s}.tw3{animation-delay:-1.8s}
@keyframes tw{0%{opacity:1}50%{opacity:.15}}
.cloud{animation:cl linear infinite}@keyframes cl{from{transform:translateX(-120px)}to{transform:translateX(1240px)}}
.win{animation:wi 1.6s steps(1) infinite}@keyframes wi{0%{fill:#ffcc4d}50%{fill:#ff8a3d}}
.flagA{animation:fa .5s steps(1) infinite}.flagB{animation:fb .5s steps(1) infinite}
@keyframes fa{0%{opacity:1}50%{opacity:0}}@keyframes fb{0%{opacity:0}50%{opacity:1}}
.fa{animation:fa .4s steps(1) infinite}.fb{animation:fb .4s steps(1) infinite}
.knight{animation:walk 16s linear infinite}
@keyframes walk{from{transform:translate(-100px,306px)}to{transform:translate(1220px,306px)}}
.coin{transform-box:fill-box;transform-origin:center;animation:coin .8s steps(4) infinite}
@keyframes coin{0%{transform:scaleX(1)}50%{transform:scaleX(.2)}100%{transform:scaleX(1)}}
.slime{animation:sl .6s steps(1) infinite}@keyframes sl{0%{transform:translateY(0)}50%{transform:translateY(-12px)}}
.dragon{animation:fly 12s linear infinite}
@keyframes fly{from{transform:translate(1260px,200px)}to{transform:translate(-160px,170px)}}
.bob{animation:bob .6s steps(1) infinite}@keyframes bob{0%{transform:translateY(0)}50%{transform:translateY(8px)}}
.wingU{animation:fa .6s steps(1) infinite}.wingD{animation:fb .6s steps(1) infinite}
.blink{animation:fa 1s steps(1) infinite}
"""
    return svg(W, H, "\n".join(b), style)


# ---------------------------------------------------------------- divider
def divider():
    W, H, P = 1200, 40, 4
    b = []
    for x in range(0, W, 16):
        if any(abs(x + 4 - cx) < 40 for cx in (300, 600, 900)):
            continue
        b.append(f'<rect x="{x}" y="18" width="8" height="4" fill="{"#ffcc4d" if (x // 16) % 2 else "#c98a1e"}"/>')
    for i, x in enumerate([300, 600, 900]):
        g = ICONS["gem"] if i != 1 else ICONS["sword"]
        w = len(g[0]) * P
        b.append(f'<rect x="{x - w // 2 - 12}" y="16" width="{w + 24}" height="8" fill="#ffffff" opacity="0"/>')
        b.append(sprite(g, x - w // 2, 20 - len(g) * P // 2, P))
    for i, x in enumerate([150, 450, 750, 1050]):
        b.append(f'<g class="sp" style="animation-delay:{-i * .35}s">'
                 f'{sprite([".W.", "WCW", ".W."], x, 8, P)}</g>')
    style = ".sp{animation:sp 1.4s steps(1) infinite}@keyframes sp{0%{opacity:1}50%{opacity:0}}"
    return svg(W, H, "\n".join(b), style)


# ---------------------------------------------------------------- section headers
def section(label, icon):
    W, H, P = 600, 64, 4
    b = []
    tw = text_width(label, 4)
    boxw = 32 + 48 + 24 + tw + 32
    # JRPG window: navy fill, double border, notched corners
    b.append(f'<rect x="4" y="4" width="{boxw}" height="56" fill="#1d1747"/>')
    b.append(f'<rect x="4" y="4" width="{boxw}" height="4" fill="#fff4e0"/><rect x="4" y="56" width="{boxw}" height="4" fill="#fff4e0"/>')
    b.append(f'<rect x="0" y="8" width="4" height="48" fill="#fff4e0"/><rect x="{boxw + 4}" y="8" width="4" height="48" fill="#fff4e0"/>')
    b.append(f'<rect x="8" y="12" width="{boxw - 8}" height="2" fill="#3a5fd9"/><rect x="8" y="50" width="{boxw - 8}" height="2" fill="#3a5fd9"/>')
    g = ICONS[icon]
    b.append(sprite(g, 24, 32 - len(g) * P // 2, P))
    b.append(f'<g class="cur">{text_rects(">", 76, 18, 4, "#ffcc4d")}</g>')
    b.append(pixel_text(label, 104, 18, 4, "#fff4e0", "#0d0b1e", "#ffcc4d", sh=4))
    style = (".cur{animation:cur .8s steps(1) infinite}"
             "@keyframes cur{0%{transform:translateX(0)}50%{transform:translateX(6px)}}")
    return svg(W, H, "\n".join(b), style)


# ---------------------------------------------------------------- skills (status window)
def skills():
    W, H = 1200, 392
    b = []
    def window(x, y, w, h):
        return (f'<rect x="{x + 4}" y="{y}" width="{w - 8}" height="{h}" fill="#fff4e0"/>'
                f'<rect x="{x}" y="{y + 4}" width="{w}" height="{h - 8}" fill="#fff4e0"/>'
                f'<rect x="{x + 4}" y="{y + 4}" width="{w - 8}" height="{h - 8}" fill="#1d1747"/>'
                f'<rect x="{x + 8}" y="{y + 8}" width="{w - 16}" height="{h - 16}" fill="none" stroke="#3a5fd9" stroke-width="2"/>')
    b.append(f'<rect width="{W}" height="{H}" fill="#0d0b1e"/>')
    # left: character portrait window
    b.append(window(16, 16, 340, 360))
    b.append(f'<rect x="56" y="52" width="260" height="170" fill="#2b2466"/>')
    for x in range(56, 316, 20):
        b.append(f'<rect x="{x + (10 if (x // 20) % 2 else 0)}" y="200" width="10" height="22" fill="#1f6e46"/>')
    b.append(f'<g class="fa">{sprite(KNIGHT_A, 141, 70, 9)}</g><g class="fb">{sprite(KNIGHT_B, 141, 70, 9)}</g>')
    b.append(pixel_text("VALENTINO", 186, 242, 4, "#ffcc4d", anchor="middle", sh=3))
    b.append(pixel_text("CLASS: DATA MAGE", 186, 284, 2, "#fff4e0", anchor="middle", sh=2))
    # HP / MP
    for i, (lab, col, val) in enumerate([("HP", "#e63e4a", 1.0), ("MP", "#3a5fd9", .85)]):
        y = 312 + i * 26
        b.append(pixel_text(lab, 48, y, 2, col, sh=2))
        b.append(f'<rect x="84" y="{y - 2}" width="240" height="18" fill="#0d0b1e"/>')
        b.append(f'<rect class="bar" style="animation-delay:{i * .2}s" x="88" y="{y + 2}" width="{int(232 * val)}" height="10" fill="{col}"/>')
    # right: abilities
    b.append(window(376, 16, 808, 360))
    b.append(pixel_text("ABILITIES", 412, 44, 3, "#ffcc4d", sh=3))
    b.append(pixel_text("EQUIP: CLAUDE STAFF", 1150 - text_width("EQUIP: CLAUDE STAFF", 2), 48, 2, "#6fe6ff", sh=2))
    data = [("PYTHON", 90, "#ffcc4d"), ("JAVASCRIPT", 80, "#ffcc4d"), ("HTML", 85, "#ff8a3d"), ("CSS", 80, "#3a5fd9"),
            ("DATA ANALYTICS", 85, "#3fbf5f"), ("AI / LLMS", 88, "#6fe6ff"), ("JAVA", 25, "#e63e4a"), ("KOTLIN", 20, "#6b3fc8")]
    seg, segw, gap = 20, 18, 4
    for i, (name, pct, col) in enumerate(data):
        y = 86 + i * 35
        b.append(pixel_text(name, 412, y, 2, "#fff4e0", sh=2))
        bx = 640
        full = seg * (segw + gap)
        b.append(f'<rect x="{bx - 4}" y="{y - 4}" width="{full + 4}" height="22" fill="#0d0b1e"/>')
        n = round(seg * pct / 100)
        cells = "".join(f'<rect x="{bx + k * (segw + gap)}" y="{y}" width="{segw}" height="14" fill="{col}"/>'
                        f'<rect x="{bx + k * (segw + gap)}" y="{y}" width="{segw}" height="4" fill="#fff4e0" opacity=".35"/>'
                        for k in range(n))
        b.append(f'<g class="fill" style="animation-delay:{i * .15}s;animation-timing-function:steps({n})">{cells}</g>')
        for k in range(n, seg):
            b.append(f'<rect x="{bx + k * (segw + gap)}" y="{y}" width="{segw}" height="14" fill="#2b2466"/>')
        lab = f"LV.{pct // 10}" if pct >= 50 else "LV.1"
        b.append(pixel_text(lab, bx + full + 14, y, 2, "#ffcc4d" if pct >= 50 else "#8b8fa8", sh=2))
    style = """
.fill{transform-box:fill-box;transform-origin:left;animation:fill 1.6s both}
@keyframes fill{from{transform:scaleX(0)}to{transform:scaleX(1)}}
.bar{transform-box:fill-box;transform-origin:left;animation:fill 1.2s steps(12) both}
.fa{animation:fa .5s steps(1) infinite}.fb{animation:fb .5s steps(1) infinite}
@keyframes fa{0%{opacity:1}50%{opacity:0}}@keyframes fb{0%{opacity:0}50%{opacity:1}}
"""
    return svg(W, H, "\n".join(b), style)


# ---------------------------------------------------------------- ai / spellbook
def ai():
    W, H = 1200, 300
    rnd = random.Random(3)
    b = [f'<rect width="{W}" height="{H}" fill="#141133"/>']
    for k in range(40):
        b.append(f'<rect class="tw tw{k % 3}" x="{rnd.randrange(0, W, 6)}" y="{rnd.randrange(0, 200, 6)}" width="6" height="6" fill="#3b2a6b"/>')
    # floor
    b.append(f'<rect x="0" y="252" width="{W}" height="48" fill="#3b2a6b"/>')
    for x in range(0, W, 48):
        b.append(f'<rect x="{x}" y="252" width="44" height="20" fill="#5a3d9a"/><rect x="{x + 24}" y="276" width="44" height="20" fill="#5a3d9a"/>')
    # wizard + staff
    b.append(f'<g class="bob">{sprite(WIZARD, 70, 126, 9)}'
             f'<rect x="178" y="120" width="9" height="132" fill="#6b3e26"/></g>')
    b.append(f'<g class="orb">{sprite([".KKK.", "KCWCK", "KCCCK", "KCCBK", ".KKK."], 160, 84, 9)}</g>')
    # magic bolts travelling from orb to chart
    for i in range(4):
        b.append(f'<g class="bolt" style="animation-delay:{-i * .45}s">{sprite([".Y.", "YWY", ".Y."], 0, 0, 6)}</g>')
    # title
    b.append(pixel_text("SPELLBOOK", W // 2, 26, 5, "#ffcc4d", color2="#ff8a3d", anchor="middle", sh=4))
    b.append(pixel_text("DATA + AI = MAGIC", W // 2, 76, 3, "#6fe6ff", anchor="middle", sh=3))
    # bar chart (rising in steps)
    vals = [3, 5, 4, 7, 6, 9, 11]
    for i, v in enumerate(vals):
        x = 420 + i * 46
        h = v * 12
        b.append(f'<g class="rise" style="animation-delay:{i * .12}s">'
                 f'<rect x="{x}" y="{246 - h}" width="34" height="{h}" fill="{"#3fbf5f" if i < 6 else "#ffcc4d"}"/>'
                 f'<rect x="{x}" y="{246 - h}" width="34" height="6" fill="#fff4e0" opacity=".4"/></g>')
    b.append('<rect x="408" y="246" width="340" height="6" fill="#fff4e0"/><rect x="408" y="110" width="6" height="142" fill="#fff4e0"/>')
    # neural constellation
    layers = [[(830, 140), (830, 190), (830, 240)], [(930, 120), (930, 170), (930, 220)], [(1030, 150), (1030, 210)], [(1120, 180)]]
    lines = []
    for a, c in zip(layers, layers[1:]):
        for (x1, y1) in a:
            for (x2, y2) in c:
                steps = 12
                for s in range(1, steps):
                    px = x1 + (x2 - x1) * s // steps
                    py = y1 + (y2 - y1) * s // steps
                    lines.append(f'<rect x="{px - px % 4}" y="{py - py % 4}" width="4" height="4" fill="#5a3d9a"/>')
    b.append("".join(lines))
    for li, layer in enumerate(layers):
        for (x, y) in layer:
            b.append(f'<g class="node" style="animation-delay:{li * .3}s">'
                     f'<rect x="{x - 10}" y="{y - 10}" width="20" height="20" fill="#0d0b1e"/>'
                     f'<rect x="{x - 6}" y="{y - 6}" width="12" height="12" fill="#6fe6ff"/></g>')
    style = """
.tw{animation:tw 2s steps(1) infinite}.tw1{animation-delay:-.7s}.tw2{animation-delay:-1.4s}
@keyframes tw{0%{fill:#3b2a6b}50%{fill:#fff4e0}}
.bob{animation:bob 1s steps(1) infinite}@keyframes bob{0%{transform:translateY(0)}50%{transform:translateY(-6px)}}
.orb{animation:orb .5s steps(1) infinite}@keyframes orb{0%{opacity:1}50%{opacity:.55}}
.bolt{animation:bolt 1.8s steps(18) infinite}
@keyframes bolt{from{transform:translate(220px,100px)}to{transform:translate(560px,140px);opacity:.2}}
.rise{transform-box:fill-box;transform-origin:bottom;animation:rise 3.6s steps(6) infinite}
@keyframes rise{0%{transform:scaleY(0)}40%,100%{transform:scaleY(1)}}
.node{animation:node 1.2s steps(1) infinite}@keyframes node{0%{opacity:1}50%{opacity:.35}}
"""
    return svg(W, H, "\n".join(b), style)


# ---------------------------------------------------------------- footer
def footer():
    W, H, P = 1200, 200, 6
    rnd = random.Random(11)
    b = []
    for i, col in enumerate(["#0d0b1e", "#141133", "#1d1747", "#2b2466"]):
        b.append(f'<rect x="0" y="{i * 36}" width="{W}" height="{40}" fill="{col}"/>')
    for k in range(40):
        b.append(f'<rect class="tw tw{k % 3}" x="{rnd.randrange(0, W, P)}" y="{rnd.randrange(0, 120, P)}" width="{P}" height="{P}" fill="#fff4e0"/>')
    b.append(f'<rect x="0" y="150" width="{W}" height="50" fill="#1f6e46"/><rect x="0" y="150" width="{W}" height="6" fill="#3fbf5f"/>')
    for tx in [40, 120, 1010, 1110]:
        b.append(sprite(PINE, tx, 84, P))
    # tent
    tent = [
        ".....K.....",
        "....KRK....",
        "...KRRrK...",
        "..KRRKrrK..",
        ".KRRKKKrrK.",
        "KRRRKKKrrrK",
        "KKKKKKKKKKK",
    ]
    b.append(sprite(tent, 230, 108, P))
    # campfire
    logs = ["KTTK..KTTK", ".KTTKKTTK.", "..KTTTTK..", ".KTTKKTTK."]
    b.append(sprite(logs, 362, 132, P))
    b.append(f'<g class="fa">{sprite(FIRE_A, 368, 90, P)}</g><g class="fb">{sprite(FIRE_B, 368, 90, P)}</g>')
    # resting knight
    b.append(sprite(KNIGHT_A[:11] + [".BKAKKKAK......", ".KKKKKKKK......"], 450, 76, P))
    b.append(pixel_text("TO BE CONTINUED...", 790, 50, 4, "#ffcc4d", color2="#ff8a3d", anchor="middle", sh=4))
    b.append(f'<g class="blink">{pixel_text("@ GAME SAVED @", 790, 100, 3, "#e63e4a", anchor="middle", sh=3)}</g>')
    style = """
.tw{animation:tw 2s steps(1) infinite}.tw1{animation-delay:-.7s}.tw2{animation-delay:-1.4s}
@keyframes tw{0%{opacity:1}50%{opacity:.2}}
.fa{animation:fa .3s steps(1) infinite}.fb{animation:fb .3s steps(1) infinite}
@keyframes fa{0%{opacity:1}50%{opacity:0}}@keyframes fb{0%{opacity:0}50%{opacity:1}}
.blink{animation:fa 1.2s steps(1) infinite}
"""
    return svg(W, H, "\n".join(b), style)


if __name__ == "__main__":
    write("hero.svg", hero())
    write("divider.svg", divider())
    write("skills.svg", skills())
    write("ai.svg", ai())
    write("footer.svg", footer())
    for name, label, icon in [("sec-about.svg", "CHARACTER", "shield"), ("sec-arsenal.svg", "INVENTORY", "sword"),
                              ("sec-stats.svg", "PLAYER STATS", "potion"), ("sec-projects.svg", "QUEST BOARD", "scroll"),
                              ("sec-connect.svg", "GUILD HALL", "gem")]:
        write(name, section(label, icon))
