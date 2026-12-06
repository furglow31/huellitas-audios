from PIL import Image, ImageDraw, ImageFont
import math, random, subprocess, sys
W,H,FPS=1080,1920,30
DUR=47.11
NAVY=(31,42,68); OR=(242,140,40); CR=(255,246,233); RUST=(194,86,15); GR=(70,160,90); RED=(214,52,40); YEL=(255,210,40); BLUE=(40,120,200); PURP=(120,70,190); WHITE=(255,255,255)
_fc={}
def F(sz,w=800):
    k=(sz,w)
    if k not in _fc:
        f=ImageFont.truetype('Baloo2.ttf',sz)
        try: f.set_variation_by_axes([w])
        except Exception: pass
        _fc[k]=f
    return _fc[k]
def ease(x): x=max(0,min(1,x)); return 1-(1-x)**3
def pop(x):  # overshoot
    x=max(0,min(1,x)); c=1.7; return 1+(c+1)*(x-1)**3+c*(x-1)**2
segs=[(0,3.27),(3.72,6.57),(6.92,8.16),(8.50,10.34),(10.73,15.54),(15.97,18.30),(18.56,20.13),(20.42,21.63),(22.09,23.26),(23.67,26.0),(26.48,28.54),(28.94,31.16),(31.55,33.58),(33.91,34.24),(34.64,38.17),(38.64,39.71),(40.16,41.92),(42.34,43.54),(43.89,44.42),(44.80,47.0)]
TXT=["¡Tu perro hace esto TODAS las noches… y no sabes por qué!","Da vueltas, y vueltas, y vueltas… antes de acostarse.","¿Está loco? ¡No!","Es un truco de hace miles de años.","Sus ancestros salvajes dormían en el monte: entre pasto, ramas… ¡y hasta culebras!","Dar vueltas era su forma de aplastar el pasto","y revisar que no hubiera peligro.","¡Era tender la cama!","Y un científico lo comprobó:","puso a sesenta y dos perros en dos alfombras.","En la lisa, casi ninguno dio vueltas.","En la llena de bultos… ¡casi el triple!","O sea: tu perro se está haciendo un nido.","Eso sí:","si da vueltas y vueltas y no logra acostarse, puede tener dolor.","Llévalo al veterinario.","¿El tuyo da una vuelta o diez?","Escríbelo en los comentarios…","y mañana:","¿por qué tu gato te trae “regalitos”?"]
# word timings
words=[]
for (a,b),t in zip(segs,TXT):
    ws=t.split(); tot=sum(len(w)+1 for w in ws); x=a
    for w in ws:
        d=(b-a)*(len(w)+1)/tot; words.append((x,x+d,w)); x+=d
# caption chunks: groups of <=3 words within a segment
chunks=[]; i=0
for (a,b),t in zip(segs,TXT):
    ws=[w for w in words if w[0]>=a-1e-6 and w[1]<=b+1e-6]
    for k in range(0,len(ws),3): chunks.append(ws[k:k+3])
def textc(d,xy,t,f,fill,stroke=0,sf=NAVY,anchor='mm'):
    d.text(xy,t,font=f,fill=fill,anchor=anchor,stroke_width=stroke,stroke_fill=sf)
def scaled_text(im,cx,cy,t,size,fill,s=1.0,rot=0,stroke=10,sf=NAVY,maxw=980):
    if s<=0.02: return
    f=F(int(size))
    # wrap
    d0=ImageDraw.Draw(im)
    ws=t.split(); lines=[]; cur=''
    for w in ws:
        tt=(cur+' '+w).strip()
        if d0.textlength(tt,font=f)<=maxw: cur=tt
        else: lines.append(cur); cur=w
    lines.append(cur)
    lh=int(size*1.02); tw=int(max(d0.textlength(l,font=f) for l in lines))+stroke*2+20; th=lh*len(lines)+stroke*2+20
    layer=Image.new('RGBA',(tw,th),(0,0,0,0)); d=ImageDraw.Draw(layer)
    for j,l in enumerate(lines): d.text((tw/2,stroke+10+lh*j+lh/2),l,font=f,fill=fill,anchor='mm',stroke_width=stroke,stroke_fill=sf)
    if rot: layer=layer.rotate(rot,expand=True,resample=Image.BICUBIC)
    nw,nh=max(1,int(layer.width*s)),max(1,int(layer.height*s))
    layer=layer.resize((nw,nh),Image.BICUBIC)
    im.alpha_composite(layer,(int(cx-nw/2),int(cy-nh/2)))
def paw(d,cx,cy,s,c):
    k=s/100
    for x,y in [(22,40),(40,24),(60,24),(78,40)]:
        X=cx+(x-50)*k; Y=cy+(y-50)*k; d.ellipse([X-9*k,Y-12*k,X+9*k,Y+12*k],fill=c)
    d.ellipse([cx-28*k,cy-6*k,cx+28*k,cy+36*k],fill=c)
def dog(im,cx,cy,s,rot=0,col=(205,140,70)):
    if s<0.03: return
    L=Image.new('RGBA',(400,400),(0,0,0,0)); d=ImageDraw.Draw(L)
    d.ellipse([60,150,340,330],fill=col)                  # body
    d.ellipse([110,60,290,230],fill=col)                  # head
    d.ellipse([85,70,150,190],fill=(150,90,40)); d.ellipse([250,70,315,190],fill=(150,90,40)) # ears
    d.ellipse([155,120,180,150],fill=NAVY); d.ellipse([220,120,245,150],fill=NAVY)            # eyes
    d.ellipse([162,125,170,135],fill=WHITE); d.ellipse([227,125,235,135],fill=WHITE)
    d.ellipse([185,160,215,182],fill=NAVY)                # nose
    d.arc([170,165,230,205],20,160,fill=NAVY,width=5)
    d.polygon([(330,250),(385,190),(395,205),(345,270)],fill=col)  # tail
    if rot: L=L.rotate(rot,resample=Image.BICUBIC)
    L=L.resize((int(400*s),int(400*s)),Image.BICUBIC)
    im.alpha_composite(L,(int(cx-200*s),int(cy-200*s)))
def cat(im,cx,cy,s):
    if s<0.03: return
    L=Image.new('RGBA',(400,400),(0,0,0,0)); d=ImageDraw.Draw(L); c=(130,130,140)
    d.ellipse([90,170,310,350],fill=c); d.ellipse([110,60,290,230],fill=c)
    d.polygon([(115,120),(130,30),(185,80)],fill=c); d.polygon([(285,120),(270,30),(215,80)],fill=c)
    d.ellipse([155,120,185,155],fill=(120,200,90)); d.ellipse([215,120,245,155],fill=(120,200,90))
    d.ellipse([166,126,174,150],fill=NAVY); d.ellipse([226,126,234,150],fill=NAVY)
    d.polygon([(190,170),(210,170),(200,182)],fill=(240,140,160))
    for y in (175,190): d.line([120,y,175,y+5],fill=NAVY,width=3); d.line([225,y+5,280,y],fill=NAVY,width=3)
    L=L.resize((int(400*s),int(400*s)),Image.BICUBIC); im.alpha_composite(L,(int(cx-200*s),int(cy-200*s)))
BG=[OR,BLUE,PURP,NAVY,(60,120,70),GR,NAVY,OR,BLUE,PURP,NAVY,OR,(60,120,70),RED,RED,BLUE,OR,PURP,NAVY,OR]
random.seed(5)
grass=[(random.randint(0,W),random.randint(60,200),random.randint(-25,25)) for _ in range(90)]
def seg_at(t):
    for i,(a,b) in enumerate(segs):
        nb=segs[i+1][0] if i+1<len(segs) else 99
        if t<nb: return i,max(0,t-a)
    return len(segs)-1,t-segs[-1][0]
def frame(t):
    i,lt=seg_at(t)
    bg=BG[i]
    im=Image.new('RGBA',(W,H),bg+(255,)); d=ImageDraw.Draw(im)
    # moving stripes background for energy
    off=(t*120)%160
    for k in range(-2,16):
        x=k*160+off
        d.polygon([(x,0),(x+60,0),(x+60-700,H),(x-700,H)],fill=tuple(min(255,c+14) for c in bg)+(255,))
    p=pop(lt/0.35)
    cy=760
    if i==0:
        sh=math.sin(t*40)*8
        dog(im,W/2+sh,cy+120,1.5*pop(lt/0.3))
        for k,(x,y) in enumerate([(220,560),(860,600),(180,980),(900,1010)]):
            scaled_text(im,x,y+math.sin(t*6+k)*20,'?',150,YEL,s=pop((lt-0.2*k)/0.3),rot=math.sin(t*5+k)*15)
        scaled_text(im,W/2,330,'¡TODAS las noches!',110,WHITE,s=p,rot=-4)
    elif i==1:
        ang=lt*360*1.3
        for k in range(8):
            a=math.radians(k*45+ang*0.5); paw(d,W/2+330*math.cos(a),cy+120+330*math.sin(a),90,YEL)
        dog(im,W/2,cy+120,1.3,rot=-ang)
        scaled_text(im,W/2,300,'VUELTAS y VUELTAS',110,WHITE,s=p,rot=3)
    elif i==2:
        dog(im,W/2,cy+160,1.3,rot=math.sin(t*20)*10)
        scaled_text(im,W/2,330,'¿Está loco?',130,WHITE,s=p)
        if lt>0.6: scaled_text(im,W/2,cy+120,'¡NO!',330,RED,s=pop((lt-0.6)/0.25),rot=-12,stroke=16,sf=WHITE)
    elif i==3:
        # rewinding clock
        r=260; d.ellipse([W/2-r,cy+120-r,W/2+r,cy+120+r],fill=CR,outline=YEL,width=24)
        a=-lt*6
        d.line([W/2,cy+120,W/2+200*math.sin(a),cy+120-200*math.cos(a)],fill=NAVY,width=20)
        d.line([W/2,cy+120,W/2+130*math.sin(a/12),cy+120-130*math.cos(a/12)],fill=RUST,width=26)
        scaled_text(im,W/2,300,'Un truco de hace',100,WHITE,s=p)
        scaled_text(im,W/2,1260,'MILES DE AÑOS',130,YEL,s=pop((lt-0.3)/0.3),rot=-3)
    elif i==4:
        d.rectangle([0,1050,W,1500],fill=(150,110,60))
        for x,h,sk in grass: d.polygon([(x,1300),(x+16,1300),(x+8+sk+math.sin(t*3+x)*10,1300-h)],fill=(90,190,90))
        # snake
        if lt>2.6:
            sx=W+200-ease((lt-2.6)/1.2)*700
            pts=[(sx+k*12,1400+math.sin(k*0.35+t*10)*28) for k in range(50)]
            d.line(pts,fill=(60,150,60),width=34); d.ellipse([sx-30,1370,sx+30,1430],fill=(60,150,60)); d.ellipse([sx-12,1385,sx,1397],fill=NAVY)
        dog(im,W/2-150,820,1.1,col=(120,120,130))
        scaled_text(im,W/2,300,'Dormían en el monte',105,WHITE,s=p)
        labs=[('pasto',0.4),('ramas',1.6),('¡CULEBRAS!',2.7)]
        for k,(lb,tt) in enumerate(labs):
            if lt>tt: scaled_text(im,[300,780,620][k],[560,560,1540][k],lb,[90,90,120][k],[WHITE,WHITE,RED][k],s=pop((lt-tt)/0.25),rot=[-6,6,-4][k],sf=NAVY if k<2 else WHITE)
    elif i==5:
        flat=ease(lt/2.0)
        d.rectangle([0,1250,W,1600],fill=(150,110,60))
        for x,h,sk in grass:
            hh=h*(1-0.8*flat) if abs(x-W/2)<380 else h
            d.polygon([(x,1350),(x+16,1350),(x+8+sk,1350-hh)],fill=(90,190,90))
        dog(im,W/2,1050,1.1,rot=-lt*400)
        scaled_text(im,W/2,320,'Aplastar el pasto',115,WHITE,s=p)
    elif i==6:
        # radar sweep
        r=380; cx,cyy=W/2,cy+150
        d.ellipse([cx-r,cyy-r,cx+r,cyy+r],fill=(20,60,40),outline=GR,width=10)
        for rr in (120,250): d.ellipse([cx-rr,cyy-rr,cx+rr,cyy+rr],outline=GR,width=4)
        a=lt*5; d.pieslice([cx-r,cyy-r,cx+r,cyy+r],math.degrees(a)-30,math.degrees(a),fill=(80,220,120))
        dog(im,cx,cyy,0.6)
        scaled_text(im,W/2,300,'¿Hay peligro?',120,WHITE,s=p)
    elif i==7:
        s=pop(lt/0.3)
        d.rounded_rectangle([W/2-380*s,cy+20,W/2+380*s,cy+420],radius=40,fill=(230,80,80))
        d.rounded_rectangle([W/2-380*s,cy+20,W/2-200*s,cy+200],radius=30,fill=CR)
        dog(im,W/2+60,cy+80,0.9)
        scaled_text(im,W/2,330,'¡Tender la cama!',125,YEL,s=p,rot=-4)
    elif i==8:
        # flask bubbling
        fx,fy=W/2,cy+160
        d.polygon([(fx-60,fy-260),(fx+60,fy-260),(fx+60,fy-80),(fx+230,fy+220),(fx-230,fy+220),(fx-60,fy-80)],fill=CR,outline=WHITE)
        d.polygon([(fx-140,fy+60),(fx+140,fy+60),(fx+230,fy+220),(fx-230,fy+220)],fill=(80,220,160))
        for k in range(6):
            yy=fy+40-((lt*300+k*70)%320); d.ellipse([fx-40+k*15-20,yy-20,fx-40+k*15+20,yy+20],fill=(80,220,160))
        scaled_text(im,W/2,320,'¡Un científico',115,WHITE,s=p)
        scaled_text(im,W/2,470,'lo comprobó!',115,YEL,s=pop((lt-0.3)/0.3))
    elif i==9:
        n=min(62,int(lt/1.6*62)+1)
        for k in range(n):
            x=110+(k%8)*123; y=560+(k//8)*95; paw(d,x,y,70,YEL if k<31 else CR)
        scaled_text(im,W/2,320,'62 perros',140,WHITE,s=p)
        if lt>1.4: scaled_text(im,W/2,1420,'2 alfombras',110,YEL,s=pop((lt-1.4)/0.3),rot=-3)
    elif i in (10,11):
        base=1450
        # smooth carpet & bumpy carpet
        d.rounded_rectangle([90,base,500,base+80],radius=20,fill=YEL)
        pts=[(580,base+80)]+[(580+k*10,base+20-abs(math.sin(k*0.6))*40) for k in range(42)]+[(1000,base+80)]
        d.polygon(pts,fill=CR)
        h1=170*ease(lt/0.8) if i==10 else 170
        h2=0 if i==10 else 520*ease(lt/1.0)
        d.rounded_rectangle([200,base-20-h1,390,base-20],radius=20,fill=YEL)
        if h2>0: d.rounded_rectangle([700,base-20-h2,890,base-20],radius=20,fill=CR)
        textc(d,(295,base+150),'Lisa',F(70),WHITE,8)
        textc(d,(790,base+150),'Con bultos',F(70),WHITE,8)
        if i==10: scaled_text(im,W/2,330,'Casi ninguno…',115,WHITE,s=p)
        else:
            scaled_text(im,W/2,330,'¡CASI EL TRIPLE!',120,YEL,s=pop((lt-0.8)/0.3),rot=-4)
            if lt>1.0: scaled_text(im,795,base-h2-110,'x3',150,WHITE,s=pop((lt-1.0)/0.25),rot=8)
    elif i==12:
        s=pop(lt/0.3)
        d.ellipse([W/2-420*s,cy+60,W/2+420*s,cy+520],fill=(150,110,60)); d.ellipse([W/2-300*s,cy+130,W/2+300*s,cy+450],fill=(230,200,140))
        dog(im,W/2,cy+260,1.0,rot=math.sin(t*2)*4)
        scaled_text(im,W/2,330,'¡Se hace un NIDO!',120,WHITE,s=p,rot=3)
    elif i in (13,14,15):
        fl=(int(t*6)%2)
        s=pop(lt/0.3) if i==13 else 1
        tri=[(W/2,cy-140),(W/2-330*s,cy+440),(W/2+330*s,cy+440)]
        d.polygon(tri,fill=YEL if fl else WHITE)
        textc(d,(W/2,cy+230),'!',F(int(380*s) if s>0.05 else 10),RED)
        if i==13: scaled_text(im,W/2,330,'¡OJO!',170,WHITE,s=p)
        elif i==14: scaled_text(im,W/2,330,'Puede ser DOLOR',115,WHITE,s=p)
        else:
            d.rectangle([0,cy-200,W,cy+600],fill=RED)
            d.rounded_rectangle([W/2-90,cy-10,W/2+90,cy+410],radius=20,fill=WHITE); d.rounded_rectangle([W/2-210,cy+110,W/2+210,cy+290],radius=20,fill=WHITE)
            scaled_text(im,W/2,330,'¡Al veterinario!',120,WHITE,s=p)
    elif i==16:
        n='1' if int(lt*4)%2==0 else '10'
        scaled_text(im,W/2,cy+160,n,420,YEL,s=pop(((lt*4)%1)/0.3),stroke=18)
        scaled_text(im,W/2,330,'¿El tuyo da…',120,WHITE,s=p)
        scaled_text(im,W/2,1420,'…vueltas?',110,WHITE,s=pop((lt-0.4)/0.3))
    elif i==17:
        b=math.sin(t*8)*20
        d.rounded_rectangle([W/2-330,cy-40+b,W/2+330,cy+380+b],radius=80,fill=WHITE)
        d.polygon([(W/2-150,cy+370+b),(W/2-260,cy+520+b),(W/2-20,cy+370+b)],fill=WHITE)
        for k in range(3): d.ellipse([W/2-190+k*140,cy+120+b,W/2-110+k*140,cy+200+b],fill=NAVY)
        scaled_text(im,W/2,330,'¡Comenta!',150,YEL,s=p,rot=-4)
    else:
        if i==18: scaled_text(im,W/2,cy+150,'MAÑANA',190,YEL,s=p,rot=-5,stroke=14)
        else:
            cat(im,W/2-140,cy+180,1.2)
            gs=pop(lt/0.3); gx,gy=W/2+250,cy+320
            d.rounded_rectangle([gx-130*gs,gy-110*gs,gx+130*gs,gy+110*gs],radius=16,fill=RED); d.rectangle([gx-20*gs,gy-110*gs,gx+20*gs,gy+110*gs],fill=YEL); d.rectangle([gx-130*gs,gy-15*gs,gx+130*gs,gy+15*gs],fill=YEL)
            scaled_text(im,W/2,320,'¿Por qué tu gato',110,WHITE,s=p)
            scaled_text(im,W/2,460,'te trae REGALITOS?',110,YEL,s=pop((lt-0.25)/0.3))
            scaled_text(im,W/2,1270,'@HuellitasCuriosasTV',80,WHITE,s=pop((lt-0.6)/0.3))
    # header
    d.rounded_rectangle([W/2-300,40,W/2+300,130],radius=45,fill=NAVY)
    textc(d,(W/2,85),'HUELLITAS CURIOSAS',F(52),YEL)
    # karaoke caption
    cur=None
    for ch in chunks:
        if ch[0][0]-0.05<=t<ch[-1][1]+0.15: cur=ch
    if cur:
        f=F(84); sp=d.textlength(' ',font=f)
        ws=[w[2] for w in cur]; tw=sum(d.textlength(w,font=f) for w in ws)+sp*(len(ws)-1)
        if tw>980: f=F(68); sp=d.textlength(' ',font=f); tw=sum(d.textlength(w,font=f) for w in ws)+sp*(len(ws)-1)
        x=W/2-tw/2; y=1700
        d.rounded_rectangle([x-36,y-70,x+tw+36,y+70],radius=36,fill=(0,0,0,190) if False else NAVY)
        for (a,b,w) in cur:
            on=a<=t
            d.text((x,y),w,font=f,fill=YEL if (a<=t<b+0.1) else WHITE,anchor='lm')
            x+=d.textlength(w,font=f)+sp
    return im.convert('RGB')
if __name__=='__main__':
    if len(sys.argv)>1:
        for tt in sys.argv[1:]: frame(float(tt)).resize((360,640)).save(f'p{tt}.png')
        sys.exit()
    n=int(DUR*FPS)
    p=subprocess.Popen(['ffmpeg','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-preset','veryfast','-crf','20','-pix_fmt','yuv420p','video.mp4'],stdin=subprocess.PIPE)
    for k in range(n): p.stdin.write(frame(k/FPS).tobytes())
    p.stdin.close(); p.wait()
