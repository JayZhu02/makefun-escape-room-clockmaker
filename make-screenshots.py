#!/usr/bin/env python3
"""Render 1280x800 screenshots from the game's real SVG scene (cairosvg) composited
with the page chrome (header / message / inventory / panels) drawn in PIL.
States mirror ?shot=room|pad|dial|win in the browser. Dials sit at 0-0-0:
the cover must not spoil the cabinet code."""
import io, math, os, re
import cairosvg
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, 'screenshots'); os.makedirs(OUT, exist_ok=True)
W, H = 1280, 800
SX, SY, SW, SH = 137, 78, 1006, 566          # stage: full 16:9 scene, nothing cropped
GOLD, CREAM, MUTED = (230, 200, 122), (232, 224, 204), (154, 163, 178)

def F(sz, bold=False, mono=False):
    name = 'DejaVuSansMono' if mono else 'DejaVuSerif'
    p = f"/usr/share/fonts/truetype/dejavu/{name}{'-Bold' if bold else ''}.ttf"
    return ImageFont.truetype(p, sz)

def scene_png():
    html = open(os.path.join(HERE, 'game/index.html')).read()
    svg = re.search(r'<svg .*?</svg>', html, re.S).group(0)
    cols = ["#7a3b2e", "#2e5a6e", "#6e5a2e", "#3f6e3a", "#5a2e6e", "#8a6d2f", "#74452a"]
    books = ''.join(
        f'<rect x="{342+i*22}" y="{140+r*110}" width="{16+((i*7+r*3)%5)}" height="86" '
        f'fill="{cols[(i+r*2)%7]}" stroke="#1c1206"/>'
        for r in range(3) for i in range(7))
    dials = ''.join(
        f'<circle cx="{985+i*70}" cy="470" r="27" fill="#e6c87a" stroke="#5c4718" stroke-width="5"/>'
        f'<text x="{985+i*70}" y="479" text-anchor="middle" font-family="monospace" '
        f'font-size="24" fill="#402d08">0</text>' for i in range(3))
    svg = svg.replace('<g id="books"></g>', f'<g id="books">{books}</g>')
    svg = svg.replace('<g id="cabDials"></g>', f'<g id="cabDials">{dials}</g>')
    png = cairosvg.svg2png(bytestring=svg.encode(), output_width=SW, output_height=SH)
    return Image.open(io.BytesIO(png)).convert('RGB')

SCENE = scene_png()

def base(locks, msg, items):
    im = Image.new('RGB', (W, H), (11, 14, 20)); d = ImageDraw.Draw(im, 'RGBA')
    d.text((24, 12), "THE CLOCKMAKER'S VAULT", font=F(29, True), fill=GOLD)
    d.text((24, 48), "One room. Three locks. The clocks stopped at the moment he vanished.",
           font=F(15), fill=MUTED)
    for i, (lab, val) in enumerate([("TIME", "04:37"), ("LOCKS", f"{locks}/3"), ("HINTS", "0")]):
        x = 884 + i * 128
        d.rounded_rectangle([x, 14, x+116, 50], 18, fill=(20, 26, 38), outline=(58, 67, 86), width=2)
        d.text((x+58, 32), f"{lab} {val}", font=F(15, True), fill=CREAM, anchor='mm')
    im.paste(SCENE, (SX, SY)); d = ImageDraw.Draw(im, 'RGBA')
    d.rectangle([SX, SY, SX+SW, SY+SH], outline=(138, 109, 47), width=3)
    d.rectangle([24, 652, 1256, 706], fill=(17, 22, 31), outline=(44, 52, 68), width=2)
    d.text((42, 679), msg, font=F(19), fill=CREAM, anchor='lm')
    d.rectangle([24, 706, 1256, 788], fill=(14, 18, 25), outline=(44, 52, 68), width=2)
    d.text((42, 747), "INVENTORY", font=F(14, True), fill=MUTED, anchor='lm')
    for i in range(5):
        x = 172 + i * 94
        sel = i < len(items)
        d.rounded_rectangle([x, 716, x+82, 778], 8,
                            fill=(42, 33, 19) if sel else (21, 27, 40),
                            outline=GOLD if sel else (70, 80, 106), width=3 if sel else 2)
        if sel:
            icon, name = items[i]
            d.text((x+41, 738), icon, font=F(15, True), fill=(255, 233, 176), anchor='mm')
            d.text((x+41, 761), name, font=F(11 if len(name)>10 else 13), fill=(255, 233, 176), anchor='mm')
        else:
            d.text((x+41, 747), "empty", font=F(12), fill=(90, 100, 120), anchor='mm')
    d.rounded_rectangle([1024, 727, 1136, 767], 6, fill=(42, 33, 19), outline=(138, 109, 47), width=2)
    d.text((1080, 747), "Hint (H)", font=F(16), fill=GOLD, anchor='mm')
    d.rounded_rectangle([1150, 727, 1242, 767], 6, fill=(42, 33, 19), outline=(138, 109, 47), width=2)
    d.text((1196, 747), "Sound", font=F(16), fill=GOLD, anchor='mm')
    return im

def overlay(im):
    d = ImageDraw.Draw(im, 'RGBA')
    d.rectangle([SX, SY, SX+SW, SY+SH], fill=(5, 6, 10, 185))
    return d

def card(d, x0, y0, x1, y1, title, sub):
    d.rounded_rectangle([x0, y0, x1, y1], 14, fill=(28, 35, 50), outline=(138, 109, 47), width=3)
    d.text(((x0+x1)//2, y0+44), title, font=F(30, True), fill=GOLD, anchor='mm')
    for i, ln in enumerate(sub):
        d.text(((x0+x1)//2, y0+86+i*25), ln, font=F(16), fill=(184, 192, 207), anchor='mm')

def star(d, cx, cy, r):
    pts = []
    for i in range(10):
        ang = -math.pi/2 + i*math.pi/5
        rad = r if i % 2 == 0 else r*0.45
        pts.append((cx+rad*math.cos(ang), cy+rad*math.sin(ang)))
    d.polygon(pts, fill=GOLD, outline=(138, 109, 47))

# 1 — cover: clean room, safe just opened, dials untouched at 0-0-0
base(1, "Safe open! A small brass key — select it, then try the desk drawer.",
     [("KEY", "Small key")]).save(f'{OUT}/1-room.png', optimize=True)

# 2 — keypad
im = base(0, "The keypad waits. What hour did he vanish?", [])
d = overlay(im); card(d, 440, 140, 840, 590, "KEYPAD SAFE",
                      ["Four digits. The clockmaker trusted", "the hour he vanished."])
d.rounded_rectangle([520, 248, 760, 312], 6, fill=(10, 15, 10), outline=(51, 68, 51), width=2)
d.text((640, 280), "1 0 · ·", font=F(38, True, mono=True), fill=(125, 255, 154), anchor='mm')
for i, k in enumerate(["1", "2", "3", "4", "5", "6", "7", "8", "9", "C", "0", "Enter"]):
    x, y = 522 + (i % 3)*88, 332 + (i//3)*56
    d.rounded_rectangle([x, y, x+76, y+46], 6, fill=(42, 33, 19), outline=(138, 109, 47), width=2)
    d.text((x+38, y+23), k, font=F(19, True), fill=GOLD, anchor='mm')
im.save(f'{OUT}/2-keypad-safe.png', optimize=True)

# 3 — dial cabinet at rest, no code shown
im = base(1, "Three brass dials. The painting and the note know the order.",
          [("KEY", "Small key"), ("PAGE", "Torn page")])
d = overlay(im); card(d, 400, 160, 880, 560, "DIAL CABINET",
                      ['Three brass dials. "Seven peaks, one moon"',
                       "— and the note knows the rest."])
for i in range(3):
    x, y = 500 + i*140, 392
    d.ellipse([x-58, y-58, x+58, y+58], fill=(230, 200, 122), outline=(92, 71, 24), width=6)
    d.line([(x, y), (x, y-44)], fill=(64, 45, 8), width=7)
    d.ellipse([x-8, y-8, x+8, y+8], fill=(64, 45, 8))
    d.text((x, y+90), "0", font=F(30, True, mono=True), fill=(255, 233, 176), anchor='mm')
d.rounded_rectangle([545, 500, 735, 542], 6, fill=(42, 33, 19), outline=(138, 109, 47), width=2)
d.text((640, 521), "Try the cabinet", font=F(17), fill=GOLD, anchor='mm')
im.save(f'{OUT}/3-dial-cabinet.png', optimize=True)

# 4 — escaped: three drawn stars, 0 hints, consistent with the HUD
im = base(3, "The door swings open. Fresh air, birdsong, freedom.",
          [("PAGE", "Torn page"), ("CUT", "Bolt cutters")])
d = overlay(im); card(d, 390, 180, 890, 545, "YOU ESCAPED!", [])
for i in range(3):
    star(d, 640 + (i-1)*72, 292, 30)
for i, ln in enumerate(["Chains cut, dawn breaking over the rooftops.",
                        "You escaped in 04:37 with 0 hints.", "",
                        "Elias Vane would approve of the timing."]):
    d.text((640, 356+i*30), ln, font=F(19), fill=CREAM, anchor='mm')
d.rounded_rectangle([555, 482, 725, 524], 6, fill=(42, 33, 19), outline=(138, 109, 47), width=2)
d.text((640, 503), "Play again", font=F(17), fill=GOLD, anchor='mm')
im.save(f'{OUT}/4-escaped.png', optimize=True)

for f in sorted(os.listdir(OUT)):
    p = os.path.join(OUT, f)
    print(f, Image.open(p).size, os.path.getsize(p)//1024, 'KiB')
