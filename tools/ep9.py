import math, subprocess, sys
from PIL import Image, ImageDraw
from base import *
DUR=37.4
segs=[(0,2.50),(2.85,3.65),(3.98,4.26),(4.67,7.51),(8.05,13.60),(14.02,16.64),(17.02,17.37),(17.70,20.32),(20.78,23.17),(23.49,24.98),(25.44,27.37),(27.69,28.54),(29.05,30.70),(31.18,32.38),(32.70,33.19),(33.52,35.74)]
TXT=["¡Bostezas… y tu perro bosteza también!","¿Es casualidad?","No.","El bostezo se contagia… ¡incluso entre especies!","Unos científicos de la Universidad de Tokio pusieron a perros a ver bostezar a su dueño y a un desconocido.","Y los perros bostezaron mucho más con su dueño.","Además,","su corazón seguía tranquilo: no era por estrés.","Los científicos creen que es una forma de empatía:","tu perro se conecta contigo.","Así que la próxima vez que bosteces…","¡fíjate en tu perro!","¿Tu perro te copia los bostezos?","Cuéntanos en los comentarios…","y mañana:","¿los perros ven en blanco y negro?"]
BEATS=[(0,2.7,0,BLUE),(2.7,4.5,1,PURP),(4.5,7.9,2,(60,120,70)),(7.9,13.9,3,NAVY),(13.9,17.0,4,OR),(17.0,20.6,5,RED),(20.6,25.3,6,PURP),(25.3,28.9,7,BLUE),(28.9,32.6,8,PURP),(32.6,99,9,OR)]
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
        yw=0.5+0.5*math.sin(t*3)
        person(d,W/2-230,cy+180,1.0,yw); dog(im,W/2+220,cy+380,1.1)
        d.ellipse([W/2+175,cy+395,W/2+265,cy+405+70*yw],fill=(120,40,40))
        scaled_text(im,W/2,300,'¡BOSTEZO!',160,YEL,s=p,rot=-5)
    elif k==1:
        dog(im,W/2,cy+220,1.4)
        if lt<1.0: scaled_text(im,W/2,300,'¿Casualidad?',130,WHITE,s=p)
        else: scaled_text(im,W/2,300,'¡NO!',220,YEL,s=pop((lt-1.0)/0.25),rot=-6,stroke=14)
    elif k==2:
        person(d,250,cy+180,0.8,0.8); dog(im,W-250,cy+330,0.95)
        d.ellipse([W-290,cy+345,W-210,cy+400],fill=(120,40,40))
        ax=int(380+ (W-760)*ease(lt/1.2)); d.line([380,cy+250,ax,cy+250],fill=YEL,width=18)
        if lt>1.2: d.polygon([(W-380,cy+215),(W-330,cy+250),(W-380,cy+285)],fill=YEL)
        scaled_text(im,W/2,290,'Se CONTAGIA',130,WHITE,s=p)
        if lt>1.2: scaled_text(im,W/2,1460,'¡incluso entre especies!',90,YEL,s=pop((lt-1.2)/0.3),rot=-3)
    elif k==3:
        scaled_text(im,W/2,290,'Universidad de Tokio',100,WHITE,s=p)
        person(d,260,cy+150,0.75,0.6,shirt=(90,170,90)); person(d,W-260,cy+150,0.75,0.6,shirt=(140,140,150))
        dog(im,W/2,cy+480,0.9)
        if lt>2.6:
            s2=pop((lt-2.6)/0.3); scaled_text(im,260,cy+520,'Su dueño',70,YEL,s=s2); scaled_text(im,W-260,cy+520,'Desconocido',70,WHITE,s=s2)
    elif k==4:
        base_=1380; h1=560*ease(lt/1.0); h2=180*ease((lt-0.6)/1.0) if lt>0.6 else 0
        d.rounded_rectangle([170,base_-h1,450,base_],radius=24,fill=YEL)
        if h2>0: d.rounded_rectangle([630,base_-h2,910,base_],radius=24,fill=WHITE)
        d.text((310,base_+70),'Dueño',font=F(72),fill=WHITE,anchor='mm',stroke_width=8,stroke_fill=NAVY)
        d.text((770,base_+70),'Desconocido',font=F(64),fill=WHITE,anchor='mm',stroke_width=8,stroke_fill=NAVY)
        scaled_text(im,W/2,290,'¡Mucho más con',100,WHITE,s=p); scaled_text(im,W/2,420,'su DUEÑO!',125,YEL,s=pop((lt-0.3)/0.3))
    elif k==5:
        beat=1+0.08*abs(math.sin(t*4))
        heart(d,W/2,cy+180,3.2*beat,(255,110,140))
        pts=[]; 
        for i,x in enumerate(range(100,W-100,10)):
            ph=(x/180+t*0.8)%1; y=cy+520-(90 if 0.45<ph<0.5 else (-40 if 0.5<ph<0.55 else 0))
            pts.append((x,y))
        d.line(pts,fill=WHITE,width=8)
        scaled_text(im,W/2,290,'Corazón TRANQUILO',115,WHITE,s=p)
        if lt>1.0: scaled_text(im,W/2,1460,'No era por estrés',95,YEL,s=pop((lt-1.0)/0.3))
    elif k==6:
        person(d,250,cy+180,0.85,0.2); dog(im,W-250,cy+380,1.0)
        for q in range(4):
            ph=(t*0.7+q/4)%1; x=380+ph*(W-760); y=cy+200-math.sin(ph*math.pi)*200
            heart(d,x,y,0.7,(255,110,140))
        scaled_text(im,W/2,290,'EMPATÍA',170,YEL,s=p,rot=-4,stroke=12)
        if lt>2.8: scaled_text(im,W/2,1460,'Se conecta CONTIGO',95,WHITE,s=pop((lt-2.8)/0.3))
    elif k==7:
        dog(im,W/2,cy+260,1.5)
        mx,my=W/2+170+math.sin(t*2)*40,cy+150
        d.ellipse([mx-130,my-130,mx+130,my+130],outline=WHITE,width=22); d.line([mx+90,my+90,mx+230,my+230],fill=WHITE,width=34)
        scaled_text(im,W/2,290,'La próxima vez…',110,WHITE,s=p)
        if lt>2.2: scaled_text(im,W/2,1460,'¡Fíjate en tu perro!',105,YEL,s=pop((lt-2.2)/0.3),rot=-3)
    elif k==8:
        b_=math.sin(t*8)*20
        d.rounded_rectangle([W/2-330,cy-40+b_,W/2+330,cy+380+b_],radius=80,fill=WHITE)
        d.polygon([(W/2-150,cy+370+b_),(W/2-260,cy+520+b_),(W/2-20,cy+370+b_)],fill=WHITE)
        yw=0.5+0.5*math.sin(t*3); dog(im,W/2,cy+170+b_,0.9); d.ellipse([W/2-35,cy+185+b_,W/2+35,cy+195+b_+50*yw],fill=(120,40,40))
        scaled_text(im,W/2,300,'¿Te copia?',140,YEL,s=p,rot=-3)
        scaled_text(im,W/2,1470,'¡Comenta!',130,WHITE,s=pop((lt-0.8)/0.3))
    else:
        if lt<0.6: scaled_text(im,W/2,cy+150,'MAÑANA',190,YEL,s=pop(lt/0.25),rot=-5,stroke=14)
        else:
            ll=lt-0.6
            for q,c in enumerate([(240,60,60),(250,200,40),(60,170,80),(60,120,240)]):
                x=210+q*220; g=int(0.3*c[0]+0.59*c[1]+0.11*c[2])
                d.ellipse([x-90,cy+50,x+90,cy+230],fill=(g,g,g)); d.ellipse([x-90,cy+300,x+90,cy+480],fill=c)
            scaled_text(im,W/2,300,'¿Los perros ven en',100,WHITE,s=pop(ll/0.3))
            scaled_text(im,W/2,430,'blanco y negro?',120,YEL,s=pop((ll-0.25)/0.3))
            scaled_text(im,W/2,1450,'@HuellitasCuriosasTV',75,WHITE,s=pop((ll-0.6)/0.3))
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
