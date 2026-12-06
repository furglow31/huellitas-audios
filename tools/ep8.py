import math, subprocess, sys
from PIL import Image, ImageDraw
from base import *
DUR=40.2
segs=[(0,2.75),(3.14,4.02),(4.56,10.00),(10.38,12.06),(12.49,16.15),(16.53,16.78),(17.28,21.46),(21.97,24.83),(25.27,27.15),(27.55,31.18),(31.71,32.84),(33.34,34.55),(34.91,35.39),(35.80,38.47)]
TXT=["¡Tu perro da vueltas y vueltas antes de hacer popó!","¿Qué está buscando?","Unos científicos observaron a setenta perros durante dos años… ¡más de siete mil veces!","Y descubrieron algo increíble:","los perros prefieren hacer popó mirando hacia el norte o hacia el sur.","¿Por qué?","Porque los perros pueden sentir el campo magnético de la Tierra… ¡como una brújula!","Pero solo pasa cuando el campo magnético está tranquilo.","Si cambia, se les olvida la regla.","Así que esas vueltas tienen sentido: ¡está buscando el norte!","¿Hacia dónde mira el tuyo?","Cuéntanos en los comentarios…","y mañana:","¿por qué tu perro bosteza cuando tú bostezas?"]
BEATS=[(0,3.0,0,OR),(3.0,4.4,1,PURP),(4.4,10.2,2,NAVY),(10.2,16.4,3,(60,120,70)),(16.4,21.8,4,BLUE),(21.8,27.4,5,RED),(27.4,31.5,6,OR),(31.5,34.8,7,PURP),(34.8,99,8,OR)]
words=[]
for (a,b),t in zip(segs,TXT):
    ws=t.split(); tot=sum(len(w)+1 for w in ws); x=a
    for w in ws: d=(b-a)*(len(w)+1)/tot; words.append((x,x+d,w)); x+=d
chunks=[]
for (a,b) in segs:
    ws=[w for w in words if w[0]>=a-1e-6 and w[1]<=b+1e-6]
    for k in range(0,len(ws),3): chunks.append(ws[k:k+3])
def ball(d,x,y,r,c=YEL):
    d.ellipse([x-r,y-r,x+r,y+r],fill=c); d.arc([x-r,y-r*0.6,x+r,y+r*1.4],200,340,fill=WHITE,width=max(3,int(r/7))); d.arc([x-r,y-r*1.4,x+r,y+r*0.6],20,160,fill=WHITE,width=max(3,int(r/7)))
def bone(d,x,y,s,c=CR):
    d.rounded_rectangle([x-70*s,y-16*s,x+70*s,y+16*s],radius=int(14*s),fill=c)
    for dx in (-70,70):
        for dy in (-18,18): d.ellipse([x+dx*s-22*s,y+dy*s-22*s,x+dx*s+22*s,y+dy*s+22*s],fill=c)
def ring(d,x,y,r,c=RED): d.ellipse([x-r,y-r,x+r,y+r],outline=c,width=int(r*0.35))
def tilt(t,amp=22,sp=2.2): return math.sin(t*sp)*amp
def box(d,bx,by,s=1.0,c=(200,150,90),c2=(175,125,70)):
    d.polygon([(bx-260*s,by-60*s),(bx+260*s,by-60*s),(bx+220*s,by+260*s),(bx-220*s,by+260*s)],fill=c)
    d.polygon([(bx-260*s,by-60*s),(bx-330*s,by-150*s),(bx-120*s,by-60*s)],fill=c2); d.polygon([(bx+260*s,by-60*s),(bx+330*s,by-150*s),(bx+120*s,by-60*s)],fill=c2)
def kanizsa(d,cx,cy,half,r,col,bg):
    for sx,sy,a0 in ((-1,-1,90),(1,-1,180),(-1,1,0),(1,1,270)):
        x,y=cx+sx*half,cy+sy*half; d.pieslice([x-r,y-r,x+r,y+r],a0,a0+270,fill=col)
def knead(d,cx,cy,s,t,c=(130,130,140)):
    for q,dx in enumerate((-55,55)):
        up=abs(math.sin(t*6+q*math.pi/2))*30*s
        d.ellipse([cx+dx*s-38*s,cy-up-30*s,cx+dx*s+38*s,cy-up+30*s],fill=c)
        for k in (-20,0,20): d.ellipse([cx+dx*s+k*s-8*s,cy-up-30*s,cx+dx*s+k*s+8*s,cy-up-14*s],fill=(240,180,190))
def mouse(d,x,y,s,c=(150,150,160)):
    d.ellipse([x-60*s,y-35*s,x+60*s,y+35*s],fill=c); d.ellipse([x+30*s,y-55*s,x+70*s,y-15*s],fill=c)
    d.ellipse([x+55*s,y-8*s,x+75*s,y+8*s],fill=(240,140,160)); d.line([x-60*s,y,x-130*s,y-30*s],fill=c,width=int(8*s)+1)
    d.ellipse([x+38*s,y-20*s,x+50*s,y-8*s],fill=NAVY)
def grass_kick(d,x0,y0,t,n=10,col=(60,140,60),dirx=1):
    for q in range(n):
        ph=(t*1.5+q/n)%1; x=x0+dirx*ph*380; y=y0-math.sin(ph*math.pi)*260
        d.polygon([(x,y),(x+14,y),(x+7,y-34)],fill=col)
def drops(d,cx,cy,t,n=14,r=320,c=(150,210,255)):
    for q in range(n):
        a=q*2*math.pi/n+t*0.7; ph=(t*1.8+q*0.37)%1; rr=120+ph*r
        x,y=cx+math.cos(a)*rr,cy+math.sin(a)*rr*0.8; s=14*(1-ph)+6
        d.ellipse([x-s,y-s*1.3,x+s,y+s*1.3],fill=c)
def flower(d,x,y,s,c=(255,110,160)):
    d.line([x,y,x,y+90*s],fill=(60,140,60),width=int(8*s)+1)
    for q in range(5):
        a=q*2*math.pi/5; d.ellipse([x+math.cos(a)*22*s-16*s,y+math.sin(a)*22*s-16*s,x+math.cos(a)*22*s+16*s,y+math.sin(a)*22*s+16*s],fill=c)
    d.ellipse([x-12*s,y-12*s,x+12*s,y+12*s],fill=YEL)
def person(d,x,y,s=1.0,yawn=0.0,shirt=None):
    shirt=shirt or NAVY
    d.rounded_rectangle([x-140*s,y+40*s,x+140*s,y+420*s],radius=int(70*s),fill=shirt)
    d.ellipse([x-95*s,y-180*s,x+95*s,y+20*s],fill=(240,200,170))
    d.ellipse([x-45*s,y-110*s,x-25*s,y-90*s],fill=NAVY); d.ellipse([x+25*s,y-110*s,x+45*s,y-90*s],fill=NAVY)
    m=8+50*yawn; d.ellipse([x-25*s,y-55*s,x+25*s,y-55*s+m*s],fill=(120,40,40))
def compass(d,cx,cy,r,ang=0):
    d.ellipse([cx-r,cy-r,cx+r,cy+r],fill=WHITE,outline=NAVY,width=int(r/20)+2)
    a=math.radians(ang); L=r*0.65
    tip=(cx+math.sin(a)*L,cy-math.cos(a)*L); tail=(cx-math.sin(a)*L,cy+math.cos(a)*L)
    px,py=math.cos(a)*r*0.13,math.sin(a)*r*0.13
    d.polygon([tip,(cx-px,cy-py),(cx+px,cy+py)],fill=RED); d.polygon([tail,(cx-px,cy-py),(cx+px,cy+py)],fill=NAVY)
    d.text((cx,cy-r*0.82),'N',font=F(int(r*0.22)),fill=RED,anchor='mm'); d.text((cx,cy+r*0.82),'S',font=F(int(r*0.22)),fill=NAVY,anchor='mm')
def heart(d,x,y,s,c=(255,110,140)):
    d.polygon([(x,y+60*s),(x-70*s,y-10*s),(x-35*s,y-55*s),(x,y-25*s),(x+35*s,y-55*s),(x+70*s,y-10*s)],fill=c)
def frame(t):
    for a,b,k,bg in BEATS:
        if a<=t<b: break
    lt=t-a
    im=Image.new('RGBA',(W,H),bg+(255,)); d=ImageDraw.Draw(im)
    off=(t*120)%160
    for q in range(-2,16):
        x=q*160+off; d.polygon([(x,0),(x+60,0),(x+60-700,H),(x-700,H)],fill=tuple(min(255,c+14) for c in bg)+(255,))
    p=pop(lt/0.35); cy=760
    if k==0:
        dog(im,W/2,cy+250,1.4,rot=(t*220)%360)
        for q in range(3): d.arc([W/2-330+q*20,cy+250-330+q*20,W/2+330-q*20,cy+250+330-q*20],(t*220+q*40)%360,(t*220+q*40+70)%360,fill=WHITE,width=10)
        scaled_text(im,W/2,300,'¿Vueltas y vueltas?',115,WHITE,s=p,rot=-4)
    elif k==1:
        dog(im,W/2,cy+220,1.4,rot=math.sin(t*3)*15)
        for q,(x,y) in enumerate([(200,560),(880,600),(160,1060),(920,1080)]): scaled_text(im,x,y+math.sin(t*6+q)*20,'?',150,YEL,s=pop((lt-0.15*q)/0.3))
        scaled_text(im,W/2,290,'¿Qué está buscando?',115,WHITE,s=p)
    elif k==2:
        scaled_text(im,W/2,290,'Los científicos contaron…',95,WHITE,s=p)
        items=[('70','perros',0.5),('2','años',1.8),('+7,000','observaciones',3.6)]
        for q,(n,lab,t0) in enumerate(items):
            s2=pop((lt-t0)/0.3)
            if s2<0.05: continue
            y=620+q*330
            scaled_text(im,W/2,y,n,190 if q<2 else 170,YEL,s=s2,rot=(-4,3,-3)[q],stroke=12)
            scaled_text(im,W/2,y+135,lab,80,WHITE,s=s2)
    elif k==3:
        compass(d,W/2,cy+200,300,0)
        dog(im,W/2+20,cy+200,0.75,rot=90)
        scaled_text(im,W/2,290,'Mirando al NORTE',115,WHITE,s=p)
        scaled_text(im,W/2,420,'o al SUR',110,YEL,s=pop((lt-2.0)/0.3))
    elif k==4:
        cx,cyy=W/2,cy+250
        for q in range(4):
            r=260+q*70; d.ellipse([cx-r*0.55,cyy-r,cx+r*0.55,cyy+r],outline=(255,255,255,255),width=6)
        d.ellipse([cx-200,cyy-200,cx+200,cyy+200],fill=(70,140,220)); d.ellipse([cx-120,cyy-140,cx+20,cyy-20],fill=(90,170,90)); d.ellipse([cx+20,cyy,cx+150,cyy+130],fill=(90,170,90))
        scaled_text(im,W/2,290,'Sienten el campo',105,WHITE,s=p)
        scaled_text(im,W/2,420,'MAGNÉTICO',135,YEL,s=pop((lt-0.4)/0.3),rot=-3)
        if lt>2.3: scaled_text(im,W/2,1500,'¡Como una brújula!',95,WHITE,s=pop((lt-2.3)/0.3))
    elif k==5:
        calm=lt<3.3
        for q in range(5):
            y=cy+60+q*110; pts=[(x,y+(0 if calm else math.sin(x/40+t*10+q)*40)) for x in range(80,W-80,20)]
            d.line(pts,fill=WHITE if calm else YEL,width=10)
        if calm: scaled_text(im,W/2,290,'Solo con el campo',100,WHITE,s=p); scaled_text(im,W/2,420,'TRANQUILO',130,YEL,s=pop((lt-0.4)/0.3))
        else: scaled_text(im,W/2,330,'Si cambia…',120,WHITE,s=pop((lt-3.3)/0.3)); scaled_text(im,W/2,1450,'¡se les olvida la regla!',90,YEL,s=pop((lt-3.7)/0.3),rot=-3)
    elif k==6:
        compass(d,W/2,cy+250,300,0)
        ang=max(0,(1-ease(lt/2.0)))*540+90
        dog(im,W/2+20,cy+250,0.75,rot=ang)
        scaled_text(im,W/2,290,'¡Busca el NORTE!',125,YEL,s=pop((lt-1.0)/0.3),rot=-4)
    elif k==7:
        b_=math.sin(t*8)*20
        d.rounded_rectangle([W/2-330,cy-40+b_,W/2+330,cy+380+b_],radius=80,fill=WHITE)
        d.polygon([(W/2-150,cy+370+b_),(W/2-260,cy+520+b_),(W/2-20,cy+370+b_)],fill=WHITE)
        compass(d,W/2,cy+170+b_,150,math.sin(t*3)*30)
        scaled_text(im,W/2,300,'¿Hacia dónde mira?',115,YEL,s=p,rot=-3)
        scaled_text(im,W/2,1470,'¡Comenta!',130,WHITE,s=pop((lt-0.8)/0.3))
    else:
        if lt<0.8: scaled_text(im,W/2,cy+150,'MAÑANA',190,YEL,s=pop(lt/0.3),rot=-5,stroke=14)
        else:
            ll=lt-0.8; yw=0.5+0.5*math.sin(t*2)
            person(d,W/2-220,cy+200,1.0,yw); dog(im,W/2+220,cy+380,1.0)
            d.ellipse([W/2+180,cy+390,W/2+260,cy+400+60*yw],fill=(120,40,40))
            scaled_text(im,W/2,300,'¿Tu perro BOSTEZA',105,WHITE,s=pop(ll/0.3))
            scaled_text(im,W/2,430,'contigo?',125,YEL,s=pop((ll-0.25)/0.3))
            scaled_text(im,W/2,1560,'@HuellitasCuriosasTV',75,WHITE,s=pop((ll-0.8)/0.3))
    d.rounded_rectangle([W/2-300,40,W/2+300,130],radius=45,fill=NAVY); d.text((W/2,85),'HUELLITAS CURIOSAS',font=F(52),fill=YEL,anchor='mm')
    cur=None
    for ch in chunks:
        if ch[0][0]-0.05<=t<ch[-1][1]+0.15: cur=ch
    if cur:
        f=F(84); sp=d.textlength(' ',font=f); tw=sum(d.textlength(w[2],font=f) for w in cur)+sp*(len(cur)-1)
        if tw>980: f=F(68); sp=d.textlength(' ',font=f); tw=sum(d.textlength(w[2],font=f) for w in cur)+sp*(len(cur)-1)
        x=W/2-tw/2; y=1760; d.rounded_rectangle([x-36,y-70,x+tw+36,y+70],radius=36,fill=NAVY)
        for a,b,w in cur: d.text((x,y),w,font=f,fill=YEL if a<=t<b+0.1 else WHITE,anchor='lm'); x+=d.textlength(w,font=f)+sp
    return im.convert('RGB')
if len(sys.argv)>1:
    fr=[frame(float(x)).resize((216,384)) for x in sys.argv[1:]]
    s=Image.new('RGB',(216*5,384*((len(fr)+4)//5)));[s.paste(f,((i%5)*216,(i//5)*384)) for i,f in enumerate(fr)];s.save('sheet.png');sys.exit()
p=subprocess.Popen(['ffmpeg','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-preset','veryfast','-crf','20','-pix_fmt','yuv420p','video.mp4'],stdin=subprocess.PIPE)
for q in range(int(DUR*FPS)): p.stdin.write(frame(q/FPS).tobytes())
p.stdin.close(); p.wait()
