import json, sys
from PIL import Image, ImageDraw, ImageFont
FONT='/usr/share/fonts/pickle-hwp/NotoSansCJKkr-Regular.otf'
S=json.load(open('/workspace/work/kids-study-app/dev/hanja/strokes_new.json'))
COLORS=['#e63946','#1d3557','#2a9d8f','#e9c46a','#9b5de5','#f4a261','#0077b6','#00b4d8','#ff006e','#6a4c93','#2b9348','#bc6c25']
W=340; BOX=W-60
img=Image.new('RGB',(W*len(S), W+20),'white')
dr=ImageDraw.Draw(img)
font=ImageFont.truetype(FONT,300)
for k,(ch,strokes) in enumerate(S.items()):
    ox=k*W+30; oy=10
    tmp=Image.new('L',(420,420),255); td=ImageDraw.Draw(tmp)
    td.text((30,30),ch,fill=0,font=font)
    ink=tmp.point(lambda v:255 if v<200 else 0).getbbox()
    if ink:
        g=tmp.crop(ink).resize((BOX,BOX),Image.LANCZOS)
        faint=Image.new('RGB',(BOX,BOX),'white')
        faint.paste((216,216,216),(0,0,BOX,BOX),g.point(lambda v:255-v))
        img.paste(faint,(ox,oy))
    for i,poly in enumerate(strokes):
        pts=[(ox+poly[j]*BOX/100, oy+poly[j+1]*BOX/100) for j in range(0,len(poly),2)]
        dr.line(pts,fill=COLORS[i%len(COLORS)],width=5,joint='curve')
        dr.text((pts[0][0]+3,pts[0][1]-13),str(i+1),fill=COLORS[i%len(COLORS)])
out=sys.argv[1] if len(sys.argv)>1 else '/workspace/work/kids-study-app/dev/hanja/preview.png'
img.save(out); print('saved',out)
