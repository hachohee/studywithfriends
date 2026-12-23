#!/usr/bin/env python3
"""한자 획 좌표 미리보기(자형 겹쳐 보기) — NotoSansCJKkr 자형의 잉크 상자를 100x100 칸에 꼭 맞춰 깔고
   내 획 좌표를 색으로 겹쳐 그린다. 실행: python3 tools/preview_strokes_overlay.py <출력파일.png>
"""
import sys
from PIL import Image, ImageDraw, ImageFont

FONT = '/usr/share/fonts/pickle-hwp/NotoSansCJKkr-Regular.ttf'

CHARS = {'病': [[49, 19, 57, 24, 60, 28], [36, 39, 38, 40, 78, 33], [29, 37, 31, 39, 17, 95, 13, 96], [16, 45, 21, 50, 23, 53], [7, 74, 12, 75, 25, 67, 26, 66], [45, 53, 50, 54, 74, 50], [36, 68, 39, 70, 40, 74, 38, 93], [41, 69, 77, 66, 80, 90, 69, 89], [55, 56, 57, 57, 49, 83, 46, 84], [58, 75, 59, 74, 66, 78, 68, 82]], '院': [[21, 32, 34, 30, 34, 55, 24, 57], [15, 31, 17, 33, 19, 36, 17, 96], [53, 20, 61, 26, 63, 29], [41, 36, 42, 39, 39, 51], [45, 41, 75, 34, 79, 35, 74, 45], [47, 53, 52, 53, 67, 50], [38, 66, 42, 67, 73, 61, 76, 62], [48, 71, 50, 74, 30, 96], [60, 65, 64, 92, 85, 95, 91, 77]], '痛': [[50, 17, 58, 21, 60, 24], [38, 34, 40, 36, 78, 30], [31, 32, 34, 35, 14, 96, 10, 96], [15, 44, 21, 50, 23, 52], [8, 71, 13, 72, 26, 65, 27, 64], [44, 44, 65, 40, 69, 43, 60, 52], [53, 52, 58, 54, 61, 57], [40, 61, 42, 64, 39, 96], [45, 62, 72, 58, 78, 61, 66, 95], [49, 74, 66, 71, 68, 72], [48, 83, 65, 80, 69, 81], [55, 63, 58, 65, 58, 96]]}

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
