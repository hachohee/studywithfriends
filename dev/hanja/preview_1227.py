#!/usr/bin/env python3
"""2026-12-27 한자 冊·紙·筆 겹쳐보기."""
import sys
from PIL import Image, ImageDraw, ImageFont

FONT = '/usr/share/fonts/pickle-hwp/NotoSansCJKkr-Regular.ttf'

CHARS = {"冊": [[25, 29, 28, 31, 29, 34, 14, 96], [31, 30, 67, 25, 74, 91, 62, 92], [8, 58, 11, 59, 86, 52, 95, 55], [39, 32, 42, 35, 40, 89], [54, 30, 56, 32, 57, 33, 56, 91]], "紙": [[26, 23, 30, 28, 18, 54, 30, 52], [36, 39, 38, 44, 26, 70, 37, 66], [36, 61, 41, 66, 42, 68], [12, 82, 19, 92, 20, 96], [23, 79, 28, 83, 30, 87], [33, 74, 38, 78, 40, 81], [67, 26, 69, 28, 52, 46, 51, 46], [45, 46, 50, 51, 50, 84, 62, 74], [54, 60, 56, 60, 81, 53], [59, 43, 64, 46, 87, 94, 92, 77]], "筆": [[34, 16, 36, 19, 36, 20, 21, 39], [37, 26, 51, 24], [35, 32, 40, 34, 41, 36], [61, 15, 63, 18, 58, 28, 55, 31], [64, 24, 83, 20], [62, 29, 67, 31, 69, 33], [32, 48, 65, 43, 69, 46, 63, 59], [12, 60, 17, 61, 88, 51, 94, 53], [31, 66, 66, 62, 68, 63], [30, 77, 65, 72, 67, 73], [21, 87, 26, 88, 81, 84], [46, 35, 48, 36, 51, 39, 50, 96]]}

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
