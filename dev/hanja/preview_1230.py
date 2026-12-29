#!/usr/bin/env python3
"""2026-12-30 한자 星·夜·晴 겹쳐보기."""
import sys
from PIL import Image, ImageDraw, ImageFont

FONT = '/usr/share/fonts/pickle-hwp/NotoSansCJKkr-Regular.ttf'

CHARS = {"星": [[29, 27, 33, 32, 38, 51], [31, 26, 36, 28, 70, 29, 63, 48], [38, 40, 39, 39, 54, 36, 57, 37], [40, 49, 41, 48, 59, 46, 60, 45], [31, 55, 32, 56, 33, 59, 18, 76], [33, 66, 71, 61], [33, 80, 38, 81, 66, 78], [47, 51, 48, 52, 50, 90, 48, 92], [11, 96, 91, 96]], "夜": [[45, 17, 53, 22, 56, 26], [20, 39, 25, 40, 79, 33], [33, 42, 35, 45, 36, 47, 9, 77], [29, 61, 29, 63, 29, 96, 30, 96], [55, 41, 58, 44, 46, 63, 45, 63], [57, 53, 67, 50, 71, 50, 39, 89], [52, 60, 54, 60, 59, 63, 61, 65], [41, 64, 43, 64, 75, 92, 94, 93]], "晴": [[11, 32, 14, 35, 14, 85], [17, 34, 27, 32, 31, 79, 30, 86], [17, 58, 18, 56, 23, 55, 26, 56], [17, 81, 18, 80, 27, 79], [45, 32, 51, 33, 76, 28], [48, 43, 52, 44, 72, 41], [56, 17, 60, 21, 59, 49, 58, 51], [36, 56, 40, 56, 84, 49, 91, 51], [46, 62, 49, 65, 46, 96], [51, 62, 54, 63, 71, 63, 61, 96], [52, 75, 53, 74, 62, 72, 64, 73], [51, 85, 52, 84, 62, 83, 65, 83]]}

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
