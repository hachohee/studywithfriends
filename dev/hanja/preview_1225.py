#!/usr/bin/env python3
"""2026-12-25 한자 世·界·市 겹쳐보기."""
import sys
from PIL import Image, ImageDraw, ImageFont

FONT = '/usr/share/fonts/pickle-hwp/NotoSansCJKkr-Regular.ttf'

CHARS = {'世': [[9, 60, 16, 61, 83, 51, 93, 54], [45, 30, 48, 34, 50, 69, 46, 72], [65, 26, 69, 30, 66, 66, 64, 68], [47, 74, 49, 75, 67, 71, 69, 71], [26, 38, 30, 42, 32, 91, 82, 88]], '界': [[24, 24, 26, 26, 33, 49], [29, 24, 66, 21, 71, 25, 64, 48], [36, 36, 55, 33, 59, 33], [46, 25, 48, 28, 48, 41, 47, 43], [35, 48, 37, 47, 58, 44, 60, 43], [38, 49, 40, 51, 40, 52, 7, 78], [52, 47, 77, 68, 95, 72], [35, 67, 39, 70, 32, 92, 24, 96], [55, 62, 56, 63, 58, 96, 59, 96]], '市': [[42, 18, 52, 23, 54, 27], [12, 39, 19, 41, 89, 34], [27, 52, 30, 54, 29, 81], [33, 53, 69, 49, 70, 75, 58, 73], [46, 39, 50, 42, 50, 96]]}

COLORS = ['#e63946', '#1d3557', '#2a9d8f', '#e9c46a', '#9b5de5', '#f4a261', '#000000', '#00b4d8', '#ff006e']

W = 340
BOX = W - 60
img = Image.new('RGB', (W * max(1, len(CHARS)), W + 30), 'white')
dr = ImageDraw.Draw(img)
font = ImageFont.truetype(FONT, 300)

for k, (ch, strokes) in enumerate(CHARS.items()):
    ox = k * W + 30
    oy = 20
    # 자형: 큰 그림판에 그려 잉크 상자를 잘라 칸에 꼭 맞춘다
    tmp = Image.new('L', (420, 420), 255)
    td = ImageDraw.Draw(tmp)
    td.text((30, 30), ch, fill=0, font=font)
    ink = tmp.point(lambda v: 255 if v < 200 else 0).getbbox()
    if ink:
        glyph = tmp.crop(ink).resize((BOX, BOX), Image.LANCZOS)
        faint = Image.new('RGB', (BOX, BOX), 'white')
        faint.paste((214, 214, 214), (0, 0, BOX, BOX), glyph.point(lambda v: 255 - v))
        img.paste(faint, (ox, oy))
    # 내 획
    for i, poly in enumerate(strokes):
        pts = []
        for j in range(0, len(poly), 2):
            pts.append((ox + poly[j] * BOX / 100, oy + poly[j + 1] * BOX / 100))
        dr.line(pts, fill=COLORS[i % len(COLORS)], width=6, joint='curve')
        mid = pts[-1]
        dr.text((mid[0] + 4, mid[1] - 14), str(i + 1), fill=COLORS[i % len(COLORS)])
    dr.rectangle([ox, oy, ox + BOX, oy + BOX], outline='#cccccc')
    dr.text((ox, oy + BOX + 4), ch, fill='black')

out = sys.argv[1] if len(sys.argv) > 1 else 'strokes.png'
img.save(out)
print('saved', out)
