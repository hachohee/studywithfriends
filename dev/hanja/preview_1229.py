#!/usr/bin/env python3
"""2026-12-29 한자 衣·服·帽 겹쳐보기."""
import sys
from PIL import Image, ImageDraw, ImageFont

FONT = '/usr/share/fonts/pickle-hwp/NotoSansCJKkr-Regular.ttf'

CHARS = {"衣": [[41, 18, 51, 23, 54, 27], [19, 42, 23, 43, 74, 34], [39, 44, 41, 46, 41, 47, 6, 83], [35, 62, 37, 67, 42, 92, 54, 82], [69, 49, 71, 52, 58, 66], [42, 52, 43, 53, 75, 85, 91, 87]], "服": [[18, 28, 21, 31, 21, 33, 6, 94], [24, 29, 34, 28, 37, 86, 25, 85], [24, 49, 26, 47, 30, 47], [22, 64, 23, 63, 28, 62, 30, 63], [54, 28, 70, 25, 68, 45, 58, 42], [47, 26, 50, 30, 49, 96], [53, 58, 69, 56, 71, 56, 52, 89], [53, 64, 96, 91]], "帽": [[12, 44, 15, 46, 14, 69], [18, 45, 37, 43, 38, 64, 30, 62], [23, 21, 27, 25, 28, 27, 26, 96], [46, 28, 49, 30, 54, 51], [52, 28, 77, 26, 80, 27, 76, 49], [56, 39, 67, 38, 71, 38], [57, 49, 68, 47, 71, 48], [50, 59, 52, 61, 53, 63, 52, 96], [55, 60, 73, 58, 78, 90, 77, 96], [55, 72, 56, 71, 70, 69], [55, 82, 70, 79, 71, 79], [54, 94, 56, 93, 72, 91]]}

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
