import sys
from PIL import Image, ImageDraw, ImageFont
FONT='/usr/share/fonts/pickle-hwp/NotoSansCJKkr-Regular.otf'
CH = sys.argv[1]; OUT=sys.argv[2]; STROKES=eval(sys.argv[3]) if len(sys.argv)>3 else []
S=560
img=Image.new('RGB',(S,S),'white'); dr=ImageDraw.Draw(img)
font=ImageFont.truetype(FONT,300)
tmp=Image.new('L',(420,420),255); td=ImageDraw.Draw(tmp); td.text((30,30),CH,fill=0,font=font)
ink=tmp.point(lambda v:255 if v<200 else 0).getbbox()
g=tmp.crop(ink).resize((S,S),Image.LANCZOS)
faint=Image.new('RGB',(S,S),'white'); faint.paste((205,205,205),(0,0,S,S),g.point(lambda v:255-v)); img.paste(faint,(0,0))
COLORS=['#e63946','#1d3557','#2a9d8f','#e9b100','#9b5de5','#f4a261','#000000','#00b4d8','#ff006e']
for i,poly in enumerate(STROKES):
    pts=[(poly[j]*S/100, poly[j+1]*S/100) for j in range(0,len(poly),2)]
    dr.line(pts, fill=COLORS[i%9], width=5, joint='curve')
for t in range(0,101,10):
    dr.line([(0,t*S/100),(S,t*S/100)], fill='#e8f0ff' if t%50 else '#bcd4ff', width=1)
    dr.line([(t*S/100,0),(t*S/100,S)], fill='#e8f0ff' if t%50 else '#bcd4ff', width=1)
    dr.text((2,t*S/100+1), str(t), fill='#8888ff')
    dr.text((t*S/100+2,2), str(t), fill='#8888ff')
img.save(OUT); print('saved',OUT)
