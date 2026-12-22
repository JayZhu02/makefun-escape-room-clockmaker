#!/usr/bin/env python3
"""Render 1280x800 screenshots of the game's states (room / keypad / dials / win).
No headless browser on this machine, so the same scene layout as game/index.html
is drawn with PIL; ?shot=room|pad|dial|win reproduces each state in a browser."""
from PIL import Image, ImageDraw, ImageFont
import math, os
W,H=1280,800
OUT=os.path.join(os.path.dirname(__file__),'screenshots'); os.makedirs(OUT,exist_ok=True)
def F(sz,bold=False):
    for p in (f"/usr/share/fonts/truetype/dejavu/DejaVuSerif{'-Bold' if bold else ''}.ttf",
              "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"):
        if os.path.exists(p): return ImageFont.truetype(p,sz)
    return ImageFont.load_default()
def lerp(a,b,t): return tuple(int(a[i]+(b[i]-a[i])*t) for i in range(3))
def room():
    im=Image.new('RGB',(W,H),(11,14,20)); d=ImageDraw.Draw(im,'RGBA')
    # header
    d.text((24,14),"THE CLOCKMAKER'S VAULT",font=F(30,True),fill=(230,200,122))
    d.text((24,52),"One room. Three locks. The clocks stopped at the moment he vanished.",font=F(15),fill=(154,163,178))
    for i,(lab,val) in enumerate([("TIME","04:37"),("LOCKS","1/3"),("HINTS","0")]):
        x=880+i*132; d.rounded_rectangle([x,16,x+118,52],18,fill=(20,26,38),outline=(58,67,86),width=2)
        d.text((x+59,34),f"{lab} {val}",font=F(16,True),fill=(232,224,204),anchor='mm')
    # stage
    sx,sy,sw,sh=24,84,1232,560
    for y in range(sh):
        t=y/sh; d.line([(sx,sy+y),(sx+sw,sy+y)],fill=lerp((75,58,38),(46,33,20),t) if y<sh*0.75 else lerp((90,64,35),(51,34,15),(y-sh*.75)/(sh*.25)))
    for i in range(1,6): d.line([(sx,sy+i*84),(sx+sw,sy+i*84)],fill=(58,43,24),width=2)
    d.ellipse([sx+120,sy+10,sx+1110,sy+500],fill=(255,233,176,26))
    # window + moon
    d.rounded_rectangle([sx+60,sy+55,sx+235,sy+330],80,fill=(22,35,61),outline=(107,78,34),width=9)
    d.ellipse([sx+165,sy+95,sx+218,sy+148],fill=(244,236,210)); d.ellipse([sx+152,sy+88,sx+202,sy+138],fill=(22,35,61))
    for x,y in [(95,100),(125,190),(90,265),(205,240)]: d.ellipse([sx+x,sy+y,sx+x+5,sy+y+5],fill=(223,232,255))
    d.line([(sx+147,sy+55),(sx+147,sy+330)],fill=(107,78,34),width=6); d.line([(sx+60,sy+195),(sx+235,sy+195)],fill=(107,78,34),width=6)
    # clock (clue in plain sight)
    cx,cy,r=sx+616,sy+160,112
    d.ellipse([cx-r,cy-r,cx+r,cy+r],fill=(242,230,196),outline=(201,168,92),width=15)
    for txt,dx,dy in [("XII",0,-82),("III",84,0),("VI",0,84),("IX",-84,0)]:
        d.text((cx+dx,cy+dy),txt,font=F(27,True),fill=(58,44,18),anchor='mm')
    for ang,ln in [(305,62),(68,82)]:
        a=math.radians(ang-90); d.line([(cx,cy),(cx+ln*math.cos(a),cy+ln*math.sin(a))],fill=(58,44,18),width=7)
    d.ellipse([cx-9,cy-9,cx+9,cy+9],fill=(138,109,47))
    d.text((cx,cy+r+24),"every clock stopped at 10:08",font=F(17),fill=(230,200,122),anchor='mm')
    # painting
    px,py=sx+845,sy+62; d.rectangle([px,py,px+290,py+198],fill=(122,90,40)); d.rectangle([px+15,py+15,px+275,py+183],fill=(39,75,92))
    d.ellipse([px+205,py+38,px+252,py+85],fill=(244,217,138))
    d.polygon([(px+15,py+183),(px+95,py+82),(px+155,py+140),(px+205,py+95),(px+275,py+183)],fill=(23,48,61))
    d.text((px+145,py+168),'"Seven peaks, one moon"',font=F(15),fill=(207,227,238),anchor='mm')
    # bookshelf
    bx,by=sx+310,sy+100; d.rectangle([bx,by,bx+165,by+320],fill=(61,42,20),outline=(36,23,8),width=5)
    cols=[(122,59,46),(46,90,110),(110,90,46),(63,110,58),(90,46,110),(138,109,47),(116,69,42)]
    for row in range(3):
        for i in range(7):
            x=bx+10+i*22; d.rectangle([x,by+16+row*106,x+17,by+98+row*106],fill=cols[(i+row*2)%7],outline=(28,18,6))
    # desk, lamp, note, drawer
    d.rectangle([sx+500,sy+405,sx+820,sy+427],fill=(90,64,35))
    d.polygon([(sx+548,sy+405),(sx+575,sy+330),(sx+602,sy+405)],fill=(47,107,79))
    d.ellipse([sx+520,sy+325,sx+630,sy+415],fill=(255,233,176,40))
    d.rectangle([sx+632,sy+376,sx+735,sy+408],fill=(242,230,196))
    for i in range(2): d.line([(sx+644,sy+386+i*10),(sx+718-i*18,sy+386+i*10)],fill=(138,122,82),width=2)
    d.rectangle([sx+678,sy+435,sx+805,sy+487],fill=(74,52,25),outline=(36,23,8),width=3)
    d.ellipse([sx+735,sy+454,sx+749,sy+468],fill=(201,168,92))
    # safe + keypad
    d.rounded_rectangle([sx+78,sy+378,sx+282,sy+548],12,fill=(57,66,79),outline=(20,26,34),width=6)
    d.rounded_rectangle([sx+98,sy+398,sx+262,sy+528],8,fill=(43,51,63),outline=(89,101,122),width=3)
    d.ellipse([sx+146,sy+428,sx+214,sy+496],outline=(201,168,92),width=9)
    d.line([(sx+180,sy+428),(sx+180,sy+496)],fill=(201,168,92),width=7); d.line([(sx+146,sy+462),(sx+214,sy+462)],fill=(201,168,92),width=7)
    d.rounded_rectangle([sx+228,sy+406,sx+256,sy+456],4,fill=(16,22,15))
    for r_ in range(3):
        for c_ in range(2): d.ellipse([sx+235+c_*11,sy+414+r_*13,sx+240+c_*11,sy+419+r_*13],fill=(125,255,154))
    d.text((sx+180,sy+540-14),"KEYPAD SAFE",font=F(15,True),fill=(203,189,147),anchor='mm')
    # dial cabinet
    gx,gy=sx+895,sy+300; d.rectangle([gx,gy,gx+242,gy+248],fill=(74,52,25),outline=(36,23,8),width=6)
    d.line([(gx+121,gy),(gx+121,gy+248)],fill=(36,23,8),width=5)
    for i,v in enumerate([7,1,8]):
        x=gx+42+i*79; d.ellipse([x-27,gy+82,x+27,gy+136],fill=(230,200,122),outline=(92,71,24),width=5)
        d.text((x,gy+109),str(v),font=F(26,True),fill=(64,45,8),anchor='mm')
    d.text((gx+121,gy+222),"DIAL CABINET",font=F(15,True),fill=(203,189,147),anchor='mm')
    # chained door
    dx=sx+1152; d.rectangle([dx,sy+190,dx+80,sy+548],fill=(49,64,79),outline=(20,26,34),width=6)
    for i in range(6):
        d.line([(dx+4+i*13,sy+268+i*11),(dx+16+i*13,sy+280+i*11)],fill=(154,167,186),width=6)
        d.line([(dx+76-i*13,sy+268+i*11),(dx+64-i*13,sy+280+i*11)],fill=(154,167,186),width=6)
    d.rounded_rectangle([dx+22,sy+330,dx+58,sy+372],6,fill=(201,168,92))
    d.arc([dx+27,sy+306,dx+53,sy+340],180,360,fill=(201,168,92),width=7)
    d.ellipse([dx+10,sy+392,dx+30,sy+412],fill=(201,168,92))
    # rug + plant
    d.ellipse([sx+330,sy+512,sx+900,sy+556],fill=(110,47,47)); d.ellipse([sx+385,sy+520,sx+845,sy+548],outline=(201,168,92),width=3)
    d.polygon([(sx+345,sy+548),(sx+412,sy+548),(sx+402,sy+492),(sx+355,sy+492)],fill=(138,74,43))
    for ex,ey in [(318,420),(392,398),(448,425)]:
        d.line([(sx+378,sy+495),(sx+ex,sy+ey)],fill=(63,125,78),width=7)
    d.rectangle([sx,sy,sx+sw,sy+sh],outline=(74,58,34),width=3)
    # message + inventory
    d.rectangle([24,644,1256,700],fill=(17,22,31),outline=(44,52,68),width=2)
    d.text((42,672),"Safe open! A small brass key — select it, then try the desk drawer.",font=F(19),fill=(232,224,204),anchor='lm')
    d.rectangle([24,700,1256,784],fill=(14,18,25),outline=(44,52,68),width=2)
    d.text((42,742),"INVENTORY",font=F(14,True),fill=(154,163,178),anchor='lm')
    items=[("KEY","Small key",True),("","",""),("","",""),("","",""),("","","")]
    for i,(ic,nm,sel) in enumerate(items):
        x=170+i*92; d.rounded_rectangle([x,712,x+80,772],8,fill=(42,33,19) if sel else (21,27,40),
            outline=(230,200,122) if sel else (70,80,106),width=3 if sel else 2)
        if ic:
            d.text((x+40,733),ic,font=F(17,True),fill=(255,233,176),anchor='mm')
            d.text((x+40,756),nm,font=F(13),fill=(255,233,176),anchor='mm')
        else: d.text((x+40,742),"empty",font=F(12),fill=(90,100,120),anchor='mm')
    d.rounded_rectangle([1020,722,1130,762],6,fill=(42,33,19),outline=(138,109,47),width=2)
    d.text((1075,742),"Hint (H)",font=F(16),fill=(230,200,122),anchor='mm')
    return im
def overlay(im):
    d=ImageDraw.Draw(im,'RGBA'); d.rectangle([24,84,1256,644],fill=(5,6,10,185)); return d
def card(d,x0,y0,x1,y1,title,sub):
    d.rounded_rectangle([x0,y0,x1,y1],14,fill=(28,35,50),outline=(138,109,47),width=3)
    d.text(((x0+x1)//2,y0+42),title,font=F(30,True),fill=(230,200,122),anchor='mm')
    for i,ln in enumerate(sub): d.text(((x0+x1)//2,y0+82+i*24),ln,font=F(16),fill=(184,192,207),anchor='mm')
base=room(); base.save(f'{OUT}/1-room.png',optimize=True)
im=room(); d=overlay(im); card(d,430,150,850,590,"KEYPAD SAFE",["Four digits. The clockmaker trusted","the hour he vanished."])
d.rounded_rectangle([510,255,770,320],6,fill=(10,15,10),outline=(51,68,51),width=2)
d.text((640,288),"1 0 · ·",font=F(38,True),fill=(125,255,154),anchor='mm')
keys=["1","2","3","4","5","6","7","8","9","C","0","Enter"]
for i,k in enumerate(keys):
    x=512+(i%3)*88; y=340+(i//3)*56
    d.rounded_rectangle([x,y,x+76,y+46],6,fill=(42,33,19),outline=(138,109,47),width=2)
    d.text((x+38,y+23),k,font=F(20,True),fill=(230,200,122),anchor='mm')
im.save(f'{OUT}/2-keypad-safe.png',optimize=True)
im=room(); d=overlay(im); card(d,390,170,890,560,"DIAL CABINET",['Three brass dials. "Seven peaks, one moon"',"— and the note knows the rest."])
for i,v in enumerate([7,1,8]):
    x=500+i*140; y=395
    d.ellipse([x-58,y-58,x+58,y+58],fill=(230,200,122),outline=(92,71,24),width=6)
    a=math.radians(v*36-90); d.line([(x,y),(x+44*math.cos(a),y+44*math.sin(a))],fill=(64,45,8),width=7)
    d.ellipse([x-8,y-8,x+8,y+8],fill=(64,45,8))
    d.text((x,y+92),str(v),font=F(30,True),fill=(255,233,176),anchor='mm')
d.rounded_rectangle([545,505,735,545],6,fill=(42,33,19),outline=(138,109,47),width=2)
d.text((640,525),"Try the cabinet",font=F(17),fill=(230,200,122),anchor='mm')
im.save(f'{OUT}/3-dial-cabinet.png',optimize=True)
im=room(); d=overlay(im); card(d,380,190,900,540,"YOU ESCAPED!",[])
d.text((640,300),"★ ★ ★",font=F(44,True),fill=(230,200,122),anchor='mm')
for i,ln in enumerate(["Chains cut, dawn breaking over the rooftops.","You escaped in 04:37 with 0 hints.","","Elias Vane would approve of the timing."]):
    d.text((640,360+i*30),ln,font=F(19),fill=(232,224,204),anchor='mm')
d.rounded_rectangle([555,488,725,528],6,fill=(42,33,19),outline=(138,109,47),width=2)
d.text((640,508),"Play again",font=F(17),fill=(230,200,122),anchor='mm')
im.save(f'{OUT}/4-escaped.png',optimize=True)
for f in sorted(os.listdir(OUT)):
    p=os.path.join(OUT,f); print(f, Image.open(p).size, os.path.getsize(p)//1024,'KiB')
