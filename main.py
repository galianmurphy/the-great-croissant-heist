# Entry: "The Great Croissant Heist" - a tiny hamster dragging
# an enormous croissant across a kitchen counter, wordless.
# The hamster leans into a rope harness, cheeks puffed, feet
# braced; the croissant leaves a crumb trail and a butter shine.
# A teacup, jam jar and morning window set the scale. No text.
# Standard library only, writes /output/entry.png (1024x1024).
# Locally: MAKEFUN_OUTPUT_DIR=out python3 main.py
import math
import os
import struct
import zlib

W = H = 1024
px = bytearray(W * H * 3)


def span(y, x0, x1, c):
    y = int(y)
    x0 = max(0, int(x0))
    x1 = min(W - 1, int(x1))
    if x1 < x0 or not (0 <= y < H):
        return
    i = (y * W + x0) * 3
    px[i:i + (x1 - x0 + 1) * 3] = bytes(c) * (x1 - x0 + 1)


def rect(x0, y0, x1, y1, c):
    for y in range(int(y0), int(y1) + 1):
        span(y, x0, x1, c)


def ellipse(cx, cy, rx, ry, c):
    for y in range(int(cy - ry), int(cy + ry) + 1):
        t = (y - cy) / ry
        if abs(t) <= 1:
            dx = rx * math.sqrt(1 - t * t)
            span(y, cx - dx, cx + dx, c)


def disc(cx, cy, r, c):
    ellipse(cx, cy, r, r, c)


def line(x0, y0, x1, y1, w, c):
    steps = int(max(abs(x1 - x0), abs(y1 - y0))) + 1
    for i in range(steps + 1):
        t = i / steps
        disc(x0 + (x1 - x0) * t, y0 + (y1 - y0) * t, w, c)


def curve(points, w, c):
    for (x0, y0), (x1, y1) in zip(points, points[1:]):
        line(x0, y0, x1, y1, w, c)


# morning kitchen wall, window right with sun
rect(0, 0, W, 640, (252, 238, 214))
rect(640, 60, 960, 470, (250, 246, 232))
rect(658, 78, 942, 452, (176, 220, 242))
disc(860, 160, 52, (255, 216, 92))
ellipse(740, 180, 84, 34, (255, 252, 246))
ellipse(800, 420, 150, 44, (168, 206, 150))
rect(792, 78, 808, 452, (250, 246, 232))
rect(658, 256, 942, 272, (250, 246, 232))
# shelf with jars, left
rect(60, 300, 430, 322, (170, 122, 76))
for (x, col) in [(110, (216, 96, 84)), (210, (240, 180, 92)),
                 (310, (140, 190, 140))]:
    rect(x, 196, x + 72, 300, (246, 240, 228))
    rect(x + 6, 232, x + 66, 294, col)
    rect(x - 4, 182, x + 76, 200, (120, 84, 54))

# counter
rect(0, 640, W, 700, (196, 150, 104))
rect(0, 640, W, 656, (222, 178, 128))
rect(0, 700, W, H, (168, 124, 84))
for x in range(90, W, 180):
    rect(x, 730, x + 10, 990, (146, 106, 68))
ellipse(560, 690, 430, 30, (178, 132, 90))         # soft shadow pool

# plate the croissant escaped from, far right
ellipse(880, 664, 120, 26, (226, 232, 238))
ellipse(880, 658, 96, 20, (246, 248, 250))

# --- the giant croissant, centre-right, crescent of segments ---
# segments along an arc, fat in the middle, tapering to points
segs = [
    (430, 596, 58, 44), (492, 552, 76, 60), (566, 528, 92, 74),
    (648, 528, 96, 78), (728, 552, 84, 66), (796, 596, 64, 50),
    (848, 648, 42, 34),
]
for (cx, cy, rx, ry) in segs:
    ellipse(cx, cy + 10, rx, ry, (178, 110, 52))
for (cx, cy, rx, ry) in segs:
    ellipse(cx, cy, rx, ry, (216, 146, 70))
for (cx, cy, rx, ry) in segs:
    ellipse(cx - rx * 0.22, cy - ry * 0.34, rx * 0.52, ry * 0.4,
            (238, 182, 104))
# baked ridges between segments
for (cx, cy, rx, ry) in segs[1:]:
    curve([(cx - rx * 0.72, cy - ry * 0.7), (cx - rx * 0.86, cy),
           (cx - rx * 0.72, cy + ry * 0.72)], 7, (178, 110, 52))
# butter shine streaks
for (x, y) in [(560, 486), (650, 482), (730, 510)]:
    curve([(x - 30, y + 16), (x, y), (x + 34, y + 10)], 8, (252, 224, 160))
# crumb trail behind it
for (x, y, r) in [(392, 656, 9), (420, 672, 7), (462, 660, 8),
                  (500, 678, 6), (548, 666, 7), (596, 680, 5)]:
    disc(x, y, r, (226, 168, 96))

# rope harness from croissant to hamster
curve([(452, 580), (392, 596), (338, 616)], 6, (150, 112, 72))
curve([(470, 624), (404, 640), (344, 648)], 6, (150, 112, 72))

# --- the hamster, left, leaning into the pull ---
fur = (240, 196, 150)
fur_dark = (214, 164, 112)
cream = (252, 238, 218)
# braced feet
ellipse(196, 684, 44, 18, fur_dark)
ellipse(300, 688, 46, 18, fur_dark)
for x in (168, 192, 216, 274, 298, 322):
    line(x, 694, x - 4, 706, 4, (190, 140, 92))
# body tilted forward
ellipse(252, 596, 104, 96, fur_dark)
ellipse(258, 588, 98, 90, fur)
ellipse(292, 622, 62, 56, cream)                   # belly
ellipse(206, 540, 52, 44, (250, 214, 172))         # back highlight
# ears
disc(196, 500, 34, fur_dark)
disc(196, 500, 20, (248, 186, 178))
disc(292, 486, 32, fur_dark)
disc(292, 486, 18, (248, 186, 178))
# head with puffed cheeks
disc(300, 540, 72, fur)
disc(348, 566, 40, cream)                          # cheek pouch
disc(268, 578, 34, cream)
disc(378, 548, 14, (232, 130, 140))                # nose
disc(382, 544, 4, (255, 210, 214))
# determined eye and brow, looking back at the prize
disc(322, 524, 13, (48, 38, 34))
disc(327, 519, 5, (255, 255, 255))
line(298, 500, 342, 510, 8, (160, 116, 76))
# gritted mouth
curve([(356, 584), (374, 578), (388, 586)], 5, (150, 96, 72))
# tiny arms gripping the rope
curve([(330, 612), (338, 622)], 16, fur)
disc(340, 626, 17, fur)
curve([(322, 646), (340, 650)], 16, fur)
disc(344, 650, 17, fur)
# sweat drops of effort
for (x, y) in [(238, 452), (300, 430), (356, 458)]:
    disc(x, y, 9, (140, 200, 240))
    disc(x - 3, y - 3, 3, (230, 246, 255))

# teacup for scale, front left
ellipse(104, 716, 62, 16, (226, 232, 238))
rect(52, 648, 156, 712, (250, 248, 244))
ellipse(104, 648, 52, 15, (196, 120, 72))
curve([(156, 662), (192, 672), (156, 700)], 9, (250, 248, 244))
curve([(88, 616), (76, 584), (96, 552)], 6, (255, 252, 246))
curve([(122, 616), (112, 584), (130, 552)], 6, (255, 252, 246))

raw = b''.join(b'\x00' + bytes(px[y * W * 3:(y + 1) * W * 3])
               for y in range(H))


def chunk(tag, data):
    c = struct.pack('>I', len(data)) + tag + data
    return c + struct.pack('>I', zlib.crc32(tag + data) & 0xffffffff)


png = (b'\x89PNG\r\n\x1a\n'
       + chunk(b'IHDR', struct.pack('>IIBBBBB', W, H, 8, 2, 0, 0, 0))
       + chunk(b'IDAT', zlib.compress(raw, 9))
       + chunk(b'IEND', b''))
out = os.environ.get('MAKEFUN_OUTPUT_DIR', '/output')
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, 'entry.png'), 'wb') as f:
    f.write(png)
print(f'wrote entry.png {len(png)} bytes')
