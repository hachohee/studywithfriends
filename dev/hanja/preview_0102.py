#!/usr/bin/env python3
"""2027-01-02 한자 問·答·思 겹쳐보기."""
import sys
from PIL import Image, ImageDraw, ImageFont

FONT = '/usr/share/fonts/pickle-hwp/NotoSansCJKkr-Regular.ttf'

CHARS = {'問': [[20, 26, 23, 29, 21, 92], [27, 28, 39, 26, 42, 29, 38, 51], [27, 41, 29, 39, 34, 39], [26, 52, 27, 51, 37, 49], [58, 20, 61, 23, 63, 48], [64, 22, 78, 20, 82, 93, 70, 92], [65, 34, 66, 33, 72, 32, 75, 33], [66, 47, 66, 46, 78, 44, 80, 45], [35, 61, 38, 64, 41, 82], [41, 62, 58, 60, 63, 63, 58, 73], [43, 79, 44, 78, 62, 76, 64, 77]], '答': [[29, 21, 31, 22, 32, 25, 16, 49], [32, 32, 50, 30], [32, 39, 37, 42, 38, 44], [59, 18, 61, 20, 62, 22, 48, 40], [62, 29, 63, 28, 82, 27], [61, 36, 66, 40, 68, 43], [51, 47, 47, 48, 10, 82], [50, 51, 51, 54, 96, 75], [36, 69, 41, 70, 57, 67], [29, 81, 32, 83, 37, 96], [36, 84, 57, 79, 63, 82, 58, 92], [39, 96, 62, 95, 64, 96]], '思': [[22, 28, 26, 31, 28, 34, 35, 62], [29, 29, 67, 25, 73, 30, 62, 57], [39, 44, 55, 41, 60, 41], [47, 30, 50, 33, 49, 53, 48, 54], [36, 60, 37, 59, 62, 55], [21, 71, 15, 89], [33, 73, 71, 95, 77, 92, 70, 77], [47, 65, 54, 71, 57, 74], [75, 62, 87, 69, 91, 73]]}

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
