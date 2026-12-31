#!/usr/bin/env python3
"""2027-01-01 한자 初·夕·朝 겹쳐보기."""
import sys
from PIL import Image, ImageDraw, ImageFont

FONT = '/usr/share/fonts/pickle-hwp/NotoSansCJKkr-Regular.ttf'

CHARS = {'初': [[31, 19, 40, 25, 42, 28], [11, 47, 18, 48, 39, 43, 7, 81], [30, 63, 30, 66, 31, 69, 31, 96], [45, 55, 46, 58, 42, 62, 41, 62], [36, 63, 43, 67, 45, 71], [51, 47, 82, 44, 76, 86, 62, 84], [60, 50, 63, 52, 40, 92]], '夕': [[48, 21, 51, 26, 25, 60], [44, 45, 69, 41, 34, 94, 20, 96], [36, 55, 37, 55, 46, 62, 48, 66]], '朝': [[20, 35, 42, 32, 49, 32], [33, 18, 35, 20, 32, 43, 31, 45], [16, 48, 19, 50, 23, 70], [22, 48, 43, 45, 47, 48, 43, 67], [24, 58, 25, 58, 32, 56, 37, 56], [25, 67, 26, 66, 38, 64, 39, 63], [7, 81, 13, 82, 43, 76, 49, 76], [30, 67, 32, 69, 32, 93, 33, 96], [57, 33, 60, 35, 45, 96, 39, 96], [64, 36, 79, 32, 81, 93, 68, 91], [64, 53, 64, 52, 71, 50, 74, 51], [62, 68, 63, 67, 71, 66, 74, 67]]}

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
