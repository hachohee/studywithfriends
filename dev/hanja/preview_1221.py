#!/usr/bin/env python3
"""2026-12-19 한자 세트(電·氣·燈) 획 좌표 미리보기 — 자형 위에 겹쳐 그려 자형·획순을 눈으로 확인한다."""
import sys, json
sys.path.insert(0, '/workspace/work/kids-study-app/dev/hanja')
from conv2 import conv
from PIL import Image, ImageDraw, ImageFont

FONT = '/usr/share/fonts/pickle-hwp/NotoSansCJKkr-Regular.ttf'
CHARS = {ch: conv(ch) for ch in ('河', '海', '泉')}
COLORS = ['#e63946', '#1d3557', '#2a9d8f', '#e9c46a', '#9b5de5', '#f4a261', '#000000', '#00b4d8', '#ff006e']
W = 360
BOX = W - 60
img = Image.new('RGB', (W * len(CHARS), W + 30), 'white')
dr = ImageDraw.Draw(img)
font = ImageFont.truetype(FONT, 300)
for k, (ch, strokes) in enumerate(CHARS.items()):
    ox = k * W + 30
    oy = 20
    tmp = Image.new('L', (420, 420), 255)
    td = ImageDraw.Draw(tmp)
    td.text((30, 30), ch, fill=0, font=font)
    ink = tmp.point(lambda v: 255 if v < 200 else 0).getbbox()
    if ink:
        glyph = tmp.crop(ink).resize((BOX, BOX), Image.LANCZOS)
        faint = Image.new('RGB', (BOX, BOX), 'white')
        faint.paste((214, 214, 214), (0, 0, BOX, BOX), glyph.point(lambda v: 255 - v))
        img.paste(faint, (ox, oy))
    for i, poly in enumerate(strokes):
        pts = [(ox + poly[j] * BOX / 100, oy + poly[j + 1] * BOX / 100) for j in range(0, len(poly), 2)]
        dr.line(pts, fill=COLORS[i % len(COLORS)], width=6, joint='curve')
        mid = pts[-1]
        dr.text((mid[0] + 4, mid[1] - 14), str(i + 1), fill=COLORS[i % len(COLORS)])
    dr.rectangle([ox, oy, ox + BOX, oy + BOX], outline='#cccccc')
    dr.text((ox, oy + BOX + 4), ch, fill='black')
out = sys.argv[1] if len(sys.argv) > 1 else 'preview_1221_a.png'
img.save(out)
print('saved', out)
