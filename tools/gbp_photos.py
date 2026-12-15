import json,glob,os
from PIL import Image,ImageDraw,ImageFont
R='/home/user/website'; SRC=f'{R}/src/static/images/before-after'
OUT=f'{R}/marketing/gbp-photos/'; os.makedirs(OUT,exist_ok=True)
fonts=glob.glob('/usr/share/fonts/**/DejaVuSans-Bold.ttf',recursive=True)
F=ImageFont.truetype(fonts[0],44) if fonts else ImageFont.load_default()
logo=Image.open(f'{R}/src/static/images/acee-mobile-detailing-logo-white.png').convert('RGBA')
logo.thumbnail((220,110))
pairs=json.load(open(f'{R}/tools/before_after.json'))
NAVY=(13,5,81)
def tag(d,x,y,t):
    w=d.textlength(t,font=F); d.rounded_rectangle([x,y,x+w+40,y+70],14,fill=NAVY); d.text((x+20,y+10),t,font=F,fill='white')
n=0
for p in pairs:
    s=p[2]; b=f'{SRC}/{s}-before-car-detailing-northern-colorado.webp'; a=f'{SRC}/{s}-after-car-detailing-northern-colorado.webp'
    if not (os.path.exists(b) and os.path.exists(a)): print('skip',s); continue
    B=Image.open(b).convert('RGB'); A=Image.open(a).convert('RGB')
    c=Image.new('RGB',(1440,960),'white'); c.paste(B.resize((716,960)),(0,0)); c.paste(A.resize((716,960)),(724,0))
    d=ImageDraw.Draw(c); tag(d,24,24,'BEFORE'); tag(d,748,24,'AFTER')
    lx,ly=1440-logo.width-40,960-logo.height-40; d.rounded_rectangle([lx-16,ly-12,lx+logo.width+16,ly+logo.height+12],14,fill=NAVY); c.paste(logo,(lx,ly),logo)
    c.save(f'{OUT}acee-mobile-detailing-windsor-co-{s}-before-after.jpg',quality=88); 
    A.save(f'{OUT}acee-mobile-detailing-windsor-co-{s}-after.jpg',quality=90); n+=1
print(n,'pairs')
