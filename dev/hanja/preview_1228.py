#!/usr/bin/env python3
"""2026-12-28 한자 空·港·船 겹쳐보기."""
import sys
from PIL import Image, ImageDraw, ImageFont

FONT = '/usr/share/fonts/pickle-hwp/NotoSansCJKkr-Regular.ttf'

CHARS = {'空': [[44, 19, 52, 23, 55, 27], [23, 36, 24, 39, 20, 49, 19, 55], [27, 39, 74, 34, 77, 36, 71, 47], [35, 50, 37, 52, 38, 54, 23, 70], [56, 49, 67, 55, 69, 59], [32, 72, 36, 72, 65, 68, 67, 68], [46, 74, 49, 77, 49, 88, 47, 89], [17, 94, 22, 96, 84, 93]], '港': [[21, 27, 29, 32, 31, 35], [14, 46, 20, 50, 23, 53], [16, 91, 15, 89, 15, 84, 29, 61], [38, 37, 75, 32], [43, 25, 47, 30, 49, 48, 47, 49], [63, 19, 65, 21, 62, 46, 59, 48], [31, 54, 36, 54, 78, 47, 85, 49], [50, 56, 46, 57, 24, 83, 23, 84], [58, 52, 60, 53, 80, 71, 95, 73], [47, 71, 61, 66, 64, 69, 59, 77], [46, 82, 63, 79, 66, 80], [44, 68, 49, 96, 73, 96, 76, 83]], '船': [[37, 22, 38, 23, 31, 39, 30, 40], [23, 40, 25, 42, 18, 94, 14, 96], [29, 42, 41, 39, 44, 95, 33, 94], [33, 50, 36, 54, 36, 56], [6, 69, 12, 71, 40, 63, 42, 62], [31, 72, 35, 78, 35, 80], [55, 36, 58, 38, 53, 65, 50, 67], [61, 37, 75, 35, 78, 59, 94, 59], [52, 74, 54, 76, 55, 78, 58, 96], [57, 75, 78, 72, 82, 76, 76, 90], [60, 95, 61, 94, 80, 92, 82, 93]]}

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
