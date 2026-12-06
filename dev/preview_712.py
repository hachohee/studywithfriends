#!/usr/bin/env python3
"""2026-12-07 한자 牛·羊·犬 획 좌표 미리보기 (NotoSansCJKkr 자형 겹쳐 보기)."""
import sys
from PIL import Image, ImageDraw, ImageFont

FONT = '/usr/share/fonts/pickle-hwp/NotoSansCJKkr-Regular.otf'

CHARS = {
    '牛': [
        [25, 10, 13, 43],
        [13, 27, 85, 27],
        [9, 55, 91, 55],
        [48, 9, 48, 90],
    ],
    '羊': [
        [23, 9, 31, 21],
        [69, 9, 53, 21],
        [12, 26, 85, 26],
        [16, 45, 84, 45],
        [8, 66, 92, 66],
        [50, 21, 50, 90],
    ],
    '犬': [
        [9, 37, 91, 37],
        [48, 10, 46, 48, 25, 75, 11, 89],
        [55, 43, 74, 67, 89, 87],
        [61, 11, 70, 26],
    ],
}

COLORS = ['#e63946', '#1d3557', '#2a9d8f', '#e9c46a', '#9b5de5', '#f4a261', '#000000', '#00b4d8', '#ff006e']
W = 340
BOX = W - 60
img = Image.new('RGB', (W * len(CHARS), W + 30), 'white')
dr = ImageDraw.Draw(img)
font = ImageFont.truetype(FONT, 300)

for k, (ch, strokes) in enumerate(CHARS.items()):
    ox = k * W + 30
    oy = 20
    tmp = Image.new('L', (420, 420), 255)
    td = ImageDraw.Draw(tmp)
    td.text((30, 30), ch, fill=0, font=font)
    ink = tmp.point(lambda v: 255 if v < 200 else 0).getbbox()
    if ink:
        glyph = tmp.crop(ink).resize((BOX, BOX), Image.LANCZOS)
        faint = Image.new('RGB', (BOX, BOX), 'white')
        faint.paste((214, 214, 214), (0, 0, BOX, BOX), glyph.point(lambda v: 255 - v))
        img.paste(faint, (ox, oy))
    dr.rectangle([ox + 4 * BOX / 100, oy + 4 * BOX / 100, ox + 96 * BOX / 100, oy + 96 * BOX / 100], outline='#bbb')
    for i, poly in enumerate(strokes):
        pts = [(ox + poly[j] * BOX / 100, oy + poly[j + 1] * BOX / 100) for j in range(0, len(poly), 2)]
        dr.line(pts, fill=COLORS[i % len(COLORS)], width=6, joint='curve')
        dr.text((pts[0][0] + 4, pts[0][1] - 14), str(i + 1), fill=COLORS[i % len(COLORS)])

out = sys.argv[1] if len(sys.argv) > 1 else '/tmp/strokes_712.png'
img.save(out)
print('saved', out)
