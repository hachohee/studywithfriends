#!/usr/bin/env python3
"""2026-12-31 한자 身·首·面 겹쳐보기."""
import sys
from PIL import Image, ImageDraw, ImageFont

FONT = '/usr/share/fonts/pickle-hwp/NotoSansCJKkr-Regular.ttf'

CHARS = {"身": [[46, 16, 47, 17, 40, 32, 38, 33], [32, 32, 35, 35, 36, 65, 34, 67], [38, 33, 59, 31, 63, 34, 47, 95], [39, 47, 42, 45, 51, 44, 55, 44], [39, 57, 40, 56, 51, 54, 55, 54], [16, 70, 21, 73, 59, 65, 60, 64], [77, 42, 78, 46, 79, 49, 15, 96]], "首": [[36, 23, 43, 29, 44, 31], [62, 18, 64, 20, 65, 22, 50, 39], [13, 45, 18, 46, 90, 40], [45, 44, 47, 47, 42, 56, 39, 57], [33, 57, 35, 59, 36, 61, 35, 96], [37, 58, 62, 55, 67, 91, 59, 93], [39, 71, 54, 68, 56, 69], [39, 82, 40, 81, 55, 79, 57, 80], [38, 94, 39, 93, 60, 91]], "面": [[29, 30, 73, 26], [44, 33, 46, 35, 40, 47, 37, 49], [15, 52, 18, 55, 20, 58, 25, 94], [20, 53, 75, 46, 78, 87, 76, 95], [36, 54, 38, 55, 40, 86, 42, 87], [55, 50, 58, 52, 58, 84, 56, 85], [43, 65, 44, 63, 50, 62, 52, 63], [43, 77, 44, 76, 46, 75, 52, 75], [27, 92, 29, 90, 71, 87]]}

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
