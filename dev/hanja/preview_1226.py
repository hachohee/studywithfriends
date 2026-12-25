#!/usr/bin/env python3
"""2026-12-26 한자 勝·負·法 겹쳐보기 겹쳐보기."""
import sys
from PIL import Image, ImageDraw, ImageFont

FONT = '/usr/share/fonts/pickle-hwp/NotoSansCJKkr-Regular.ttf'

CHARS = {"勝": [[15, 30, 18, 32, 19, 35, 5, 95], [21, 33, 30, 29, 34, 88, 23, 87], [22, 50, 23, 49, 28, 49], [20, 65, 21, 64, 25, 64, 28, 64], [44, 30, 48, 34, 49, 36], [74, 23, 75, 26, 67, 35], [46, 46, 69, 41, 75, 40], [39, 59, 86, 53], [56, 16, 58, 18, 60, 21, 39, 77], [65, 56, 67, 57, 82, 70, 96, 73], [43, 80, 67, 76, 69, 93, 56, 96], [56, 66, 59, 69, 44, 96, 38, 96]], "負": [[43, 16, 44, 17, 46, 21, 25, 41], [44, 28, 60, 27, 62, 28, 49, 43], [31, 44, 34, 46, 35, 49, 33, 83], [37, 46, 63, 42, 65, 43, 68, 83], [37, 58, 39, 57, 55, 54, 57, 55], [37, 69, 39, 68, 54, 66, 57, 67], [36, 80, 37, 79, 62, 77, 63, 79], [44, 89, 41, 89, 32, 96, 19, 96], [57, 88, 69, 96, 73, 96]], "法": [[24, 28, 33, 34, 35, 38], [15, 46, 24, 54], [19, 94, 18, 89, 18, 85, 32, 59], [43, 45, 46, 46, 71, 40, 77, 40], [54, 21, 58, 25, 58, 58, 56, 60], [34, 66, 39, 66, 84, 59, 89, 60], [60, 67, 56, 69, 46, 90, 71, 84], [68, 75, 80, 93, 81, 96]]}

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
