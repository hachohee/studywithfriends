#!/usr/bin/env python3
"""2026-12-06 한자 四·八·九 획 좌표 미리보기 (자형 겹쳐 보기)."""
import sys
from PIL import Image, ImageDraw, ImageFont

FONT = '/usr/share/fonts/pickle-hwp/NotoSansCJKkr-Regular.otf'

CHARS = {
    '四': [
        [14, 14, 14, 88],
        [14, 14, 86, 14, 86, 88],
        [48, 30, 36, 62, 28, 80],
        [60, 28, 60, 60, 52, 74, 44, 78],
        [14, 88, 86, 88],
    ],
    '八': [
        [50, 16, 42, 48, 30, 76, 22, 88],
        [54, 16, 60, 48, 72, 76, 82, 88],
    ],
    '九': [
        [52, 12, 44, 44, 28, 76, 14, 90],
        [18, 30, 80, 30, 80, 64, 74, 76, 58, 84, 44, 84, 38, 76],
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
    for i, poly in enumerate(strokes):
        pts = [(ox + poly[j] * BOX / 100, oy + poly[j + 1] * BOX / 100) for j in range(0, len(poly), 2)]
        dr.line(pts, fill=COLORS[i % len(COLORS)], width=6, joint='curve')
        dr.text((pts[0][0] + 4, pts[0][1] - 14), str(i + 1), fill=COLORS[i % len(COLORS)])

out = sys.argv[1] if len(sys.argv) > 1 else '/tmp/strokes_489.png'
img.save(out)
print('saved', out)
