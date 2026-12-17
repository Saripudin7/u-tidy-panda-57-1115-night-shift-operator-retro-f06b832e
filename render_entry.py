# SPDX-License-Identifier: MIT
"""Render entry.png: retro-futuristic night-shift operator mission patch."""
import math, random
from PIL import Image, ImageDraw, ImageFont

S = 2
W = 1024 * S
BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
NAVY = (13, 27, 56); NAVY2 = (20, 42, 82); CREAM = (246, 234, 205)
ORANGE = (238, 108, 45); RED = (204, 58, 46); GOLD = (242, 178, 62); TEAL = (64, 190, 178)

def sc(v): return int(v * S)
def box(x0, y0, x1, y1): return [sc(x0), sc(y0), sc(x1), sc(y1)]

img = Image.new("RGB", (W, W), (8, 14, 32))
d = ImageDraw.Draw(img, "RGBA")
random.seed(3)
for _ in range(160):  # faint starfield backdrop
    x, y, r = random.uniform(0, 1024), random.uniform(0, 1024), random.uniform(1, 3.2)
    d.ellipse(box(x-r, y-r, x+r, y+r), fill=(200, 215, 255, random.randint(40, 130)))

# patch body: cream rim, navy field
d.ellipse(box(52, 52, 972, 972), fill=CREAM)
d.ellipse(box(52, 52, 972, 972), outline=(120, 96, 60), width=sc(6))
d.ellipse(box(112, 112, 912, 912), fill=NAVY)
# stitched dashed ring on the rim
for i in range(72):
    a0 = i / 72 * 2 * math.pi; a1 = a0 + 0.045
    r = 444
    d.line([sc(512+r*math.cos(a0)), sc(512+r*math.sin(a0)),
            sc(512+r*math.cos(a1)), sc(512+r*math.sin(a1))], fill=RED, width=sc(9))

# retro striped sun, clipped to inner circle
sun = Image.new("RGBA", (W, W), (0, 0, 0, 0))
sd = ImageDraw.Draw(sun)
stripes = [(GOLD, 228), (GOLD, 300), (ORANGE, 372), (RED, 444), ((150, 40, 70), 516), (NAVY2, 588)]
for col, y0 in stripes:
    sd.rectangle(box(112, y0, 912, y0+72), fill=col + (255,))
mask = Image.new("L", (W, W), 0)
md = ImageDraw.Draw(mask)
md.ellipse(box(250, 190, 774, 714), fill=255)          # sun disc
inner = Image.new("L", (W, W), 0)
ImageDraw.Draw(inner).ellipse(box(112, 112, 912, 912), fill=255)
from PIL import ImageChops
sun.putalpha(ImageChops.multiply(mask, inner))
img.paste(sun, (0, 0), sun)
d = ImageDraw.Draw(img, "RGBA")
# horizon ground lines (retro grid) lower field
for i, y in enumerate(range(700, 905, 34)):
    half = math.sqrt(max(0, 400**2 - (y-512)**2)) - 8
    d.line([sc(512-half), sc(y), sc(512+half), sc(y)], fill=(TEAL[0], TEAL[1], TEAL[2], 150), width=sc(4))

# crescent moon top-right + stars inside patch
d.ellipse(box(700, 222, 798, 320), fill=CREAM)
d.ellipse(box(734, 208, 826, 314), fill=NAVY)
for (x, y, s) in [(250, 230, 17), (330, 175, 12), (700, 330, 12), (245, 360, 11), (770, 470, 13)]:
    d.polygon([(sc(x), sc(y-s)), (sc(x+s*0.28), sc(y-s*0.28)), (sc(x+s), sc(y)),
               (sc(x+s*0.28), sc(y+s*0.28)), (sc(x), sc(y+s)), (sc(x-s*0.28), sc(y+s*0.28)),
               (sc(x-s), sc(y)), (sc(x-s*0.28), sc(y-s*0.28))], fill=CREAM)

# orbit ring behind operator head
ring = Image.new("RGBA", (W, W), (0, 0, 0, 0))
rd = ImageDraw.Draw(ring)
rd.ellipse(box(212, 408, 812, 596), outline=TEAL + (255,), width=sc(13))
ring = ring.rotate(-16, resample=Image.BICUBIC, center=(sc(512), sc(502)))
img.paste(ring, (0, 0), ring)
d = ImageDraw.Draw(img, "RGBA")

# operator: bold helmet/head silhouette, glowing visor eye-band
d.rounded_rectangle(box(372, 640, 652, 790), radius=sc(60), fill=NAVY2, outline=CREAM, width=sc(9))  # shoulders
d.polygon([(sc(462), sc(660)), (sc(562), sc(660)), (sc(512), sc(740))], fill=ORANGE)  # chest chevron
d.line([sc(512), sc(300), sc(512), sc(248)], fill=CREAM, width=sc(13))  # antenna
d.ellipse(box(490, 222, 534, 266), fill=RED, outline=CREAM, width=sc(6))
d.rounded_rectangle(box(352, 292, 672, 668), radius=sc(130), fill=CREAM, outline=NAVY, width=sc(10))
d.rounded_rectangle(box(388, 372, 636, 520), radius=sc(72), fill=NAVY)  # visor
d.ellipse(box(446, 408, 498, 470), fill=TEAL)   # eyes: alert, on watch
d.ellipse(box(526, 408, 578, 470), fill=TEAL)
d.ellipse(box(462, 420, 484, 444), fill=(255, 255, 255))
d.ellipse(box(542, 420, 564, 444), fill=(255, 255, 255))
# headset ear cups + mic boom (operator gear)
d.rounded_rectangle(box(316, 430, 372, 560), radius=sc(26), fill=ORANGE, outline=NAVY, width=sc(7))
d.rounded_rectangle(box(652, 430, 708, 560), radius=sc(26), fill=ORANGE, outline=NAVY, width=sc(7))
d.arc(box(430, 500, 690, 660), 25, 105, fill=NAVY, width=sc(12))
d.ellipse(box(452, 592, 500, 628), fill=NAVY)
# mouth grille + cheek bolts
for i in range(4):
    x = 462 + i * 34
    d.line([sc(x), sc(560), sc(x), sc(600)], fill=NAVY, width=sc(10))
d.ellipse(box(404, 556, 432, 584), fill=GOLD, outline=NAVY, width=sc(5))
d.ellipse(box(592, 556, 620, 584), fill=GOLD, outline=NAVY, width=sc(5))
# satellite dot on orbit
d.ellipse(box(196, 560, 244, 608), fill=GOLD, outline=NAVY, width=sc(6))
d.line([sc(170), sc(584), sc(196), sc(584)], fill=CREAM, width=sc(8))
d.line([sc(244), sc(584), sc(270), sc(584)], fill=CREAM, width=sc(8))

# lettering: straight, crisp, high contrast
def banner(y0, y1, text, size, bg, fg):
    d.rounded_rectangle(box(212, y0, 812, y1), radius=sc(26), fill=bg, outline=CREAM, width=sc(6))
    f = ImageFont.truetype(BOLD, sc(size))
    d.text((sc(512), sc((y0+y1)/2+2)), text, font=f, fill=fg, anchor="mm")
banner(128, 208, "NIGHT SHIFT", 62, RED, CREAM)
banner(796, 884, "OPERATOR", 66, NAVY, CREAM)
d.rounded_rectangle(box(692, 692, 852, 750), radius=sc(29), fill=NAVY, outline=GOLD, width=sc(5))
f = ImageFont.truetype(BOLD, sc(36))
d.text((sc(772), sc(722)), "03:00", font=f, fill=GOLD, anchor="mm")
d.rounded_rectangle(box(172, 692, 282, 750), radius=sc(29), fill=NAVY, outline=TEAL, width=sc(5))
d.text((sc(227), sc(722)), "AI", font=f, fill=TEAL, anchor="mm")

img = img.resize((1024, 1024), Image.LANCZOS)
img.save("entry.png", optimize=True)
print("entry.png written", img.size)
