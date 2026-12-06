import math, subprocess, sys
from PIL import Image, ImageDraw
from base import *
DUR=41.0
segs=[(0,2.10),(2.40,2.94),(3.28,5.27),(5.76,8.85),(9.34,12.05),(12.35,13.57),(14.08,16.48),(16.82,21.33),(21.72,25.48),(25.96,28.47),(28.86,31.66),(32.29,33.93),(34.28,36.20),(36.68,39.41)]
TXT=["¿Tu perro ve el mundo en blanco y negro?","¡Pues no!","Es un mito muy famoso… pero falso.","Los perros sí ven colores, solo que menos que nosotros.","Nosotros tenemos tres tipos de células para ver colores.","Los perros, solo dos.","Por eso ven muy bien el azul y el amarillo…","pero el rojo y el verde se les ven parecidos, como café o grisáceo.","Así que esa pelota roja en el pasto verde… ¡le cuesta encontrarla!","Mejor regálale juguetes azules o amarillos.","Y a cambio, ven mucho mejor que tú con poca luz.","¿De qué color son los juguetes de tu perro?","Cuéntanos en los comentarios…","y mañana: ¿tu perro se siente culpable cuando lo regañas?"]
BEATS=[(0,2.3,0,NAVY),(2.3,5.5,1,RED),(5.5,9.1,2,(60,120,70)),(9.1,13.9,3,PURP),(13.9,21.5,4,NAVY),(21.5,25.7,5,BLUE),(25.7,28.7,6,OR),(28.7,32.0,7,(20,25,50)),(32.0,36.4,8,PURP),(36.4,99,9,OR)]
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
def dv(c):
    m=(c[0]+c[1])/2; return (int(m),int(m*0.93),c[2])
def sweat(d,x,y,s=1.0):
    d.polygon([(x,y-30*s),(x-16*s,y+5*s),(x+16*s,y+5*s)],fill=(150,210,255)); d.ellipse([x-16*s,y-10*s,x+16*s,y+22*s],fill=(150,210,255))
def mess(d,cx,cy,t):
    for q in range(9):
        x=cx-300+q*75+math.sin(q*3.1)*30; y=cy+math.sin(q*1.7)*40+math.sin(t*2+q)*6
        d.ellipse([x-38,y-26,x+38,y+26],fill=(245,245,245)); d.ellipse([x-22,y-34,x+22,y+10],fill=WHITE)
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
        L=Image.new('RGBA',(W,H),(0,0,0,0)); dog(L,W/2,cy+260,1.5); g=L.convert('LA').convert('RGBA'); 
        d.rounded_rectangle([W/2-360,cy-60,W/2+360,cy+560],radius=40,fill=(60,60,60)); im.alpha_composite(g)
        scaled_text(im,W/2,300,'¿Blanco y NEGRO?',125,WHITE,s=p,rot=-4)
    elif k==1:
        dog(im,W/2,cy+300,1.4)
        if lt>0.0: scaled_text(im,W/2,cy+40,'¡FALSO!',210,YEL,s=pop(lt/0.25),rot=-10,stroke=16)
        if lt>0.4: scaled_text(im,W/2,300,'Es un MITO',120,WHITE,s=pop((lt-0.4)/0.3))
    elif k==2:
        cols=[(240,60,60),(250,150,40),(250,210,40),(60,170,80),(60,120,240),(150,80,220)]
        for q,c in enumerate(cols):
            r=420-q*45; d.arc([W/2-r,cy+380-r,W/2+r,cy+380+r],180,360,fill=c if lt<1.6 else dv(c),width=44)
        dog(im,W/2,cy+400,0.9)
        scaled_text(im,W/2,290,'Sí ven COLORES',120,WHITE,s=p)
        if lt>1.6: scaled_text(im,W/2,1460,'…pero menos que tú',95,YEL,s=pop((lt-1.6)/0.3))
    elif k==3:
        scaled_text(im,W/2,290,'Células de color',110,WHITE,s=p)
        y1,y2=cy+60,cy+430
        scaled_text(im,220,y1,'Tú',90,WHITE,s=pop((lt-0.3)/0.3)); scaled_text(im,220,y2,'Perro',80,YEL,s=pop((lt-2.9)/0.3))
        for q,c in enumerate([(240,60,60),(60,170,80),(60,120,240)]):
            s2=pop((lt-0.5-0.3*q)/0.3)
            if s2>0.05: d.ellipse([430+q*190-70*s2,y1-70*s2,430+q*190+70*s2,y1+70*s2],fill=c)
        for q,c in enumerate([(250,210,40),(60,120,240)]):
            s2=pop((lt-3.1-0.3*q)/0.3)
            if s2>0.05: d.ellipse([430+q*190-70*s2,y2-70*s2,430+q*190+70*s2,y2+70*s2],fill=c)
        if lt>1.6: scaled_text(im,W-120,y1,'3',130,WHITE,s=pop((lt-1.6)/0.3))
        if lt>3.9: scaled_text(im,W-120,y2,'2',130,YEL,s=pop((lt-3.9)/0.3))
    elif k==4:
        cols=[(240,60,60),(250,150,40),(250,210,40),(60,170,80),(60,190,200),(60,120,240),(150,80,220)]
        w=(W-160)/len(cols)
        scaled_text(im,W/2,cy-90,'Tú ves:',80,WHITE,s=p)
        for q,c in enumerate(cols): d.rectangle([80+q*w,cy-30,80+(q+1)*w,cy+130],fill=c)
        if lt>1.0:
            scaled_text(im,W/2,cy+250,'Tu perro ve:',80,YEL,s=pop((lt-1.0)/0.3))
            for q,c in enumerate(cols): d.rectangle([80+q*w,cy+310,80+(q+1)*w,cy+470],fill=dv(c))
        scaled_text(im,W/2,290,'AZUL y AMARILLO ✓'.replace(' ✓',''),110,YEL,s=p)
        if lt>3.0: scaled_text(im,W/2,1460,'Rojo y verde = café',95,WHITE,s=pop((lt-3.0)/0.3),rot=-3)
    elif k==5:
        d.rectangle([0,cy+80,W/2-6,cy+620],fill=(60,170,80)); d.rectangle([W/2+6,cy+80,W,cy+620],fill=dv((60,170,80)))
        ball(d,W/4,cy+350,80,(240,60,60)); ball(d,3*W/4,cy+350,80,dv((240,60,60)))
        scaled_text(im,W/4,cy+20,'Tú',80,WHITE,s=p); scaled_text(im,3*W/4,cy+20,'Tu perro',80,YEL,s=p)
        scaled_text(im,W/2,290,'Pelota roja + pasto',100,WHITE,s=p)
        if lt>1.6: scaled_text(im,W/2,1460,'¡Le cuesta encontrarla!',95,YEL,s=pop((lt-1.6)/0.3),rot=-3)
    elif k==6:
        ball(d,W/2-220,cy+300+math.sin(t*5)*20,110,(60,120,240)); bone(d,W/2+200,cy+300+math.sin(t*5+1)*20,1.4,(250,210,40))
        scaled_text(im,W/2,290,'Mejor juguetes',105,WHITE,s=p)
        scaled_text(im,W/2,420,'AZULES o AMARILLOS',100,YEL,s=pop((lt-0.4)/0.3))
    elif k==7:
        d.ellipse([W-300,560,W-140,720],fill=(240,240,220)); d.ellipse([W-265,540,W-130,685],fill=bg)
        for q in range(12): x=(q*173)%W; y=(q*311)%700+250; d.ellipse([x-5,y-5,x+5,y+5],fill=WHITE)
        dog(im,W/2,cy+300,1.4,col=(120,90,60))
        g=0.5+0.5*math.sin(t*4)
        for dx in (-50,50): d.ellipse([W/2+dx-24,cy+170-24,W/2+dx+24,cy+170+24],fill=(255,255,int(120+100*g)))
        scaled_text(im,W/2,290,'¡Ven mejor',115,WHITE,s=p); scaled_text(im,W/2,420,'con POCA LUZ!',115,YEL,s=pop((lt-0.3)/0.3))
    elif k==8:
        b_=math.sin(t*8)*20
        d.rounded_rectangle([W/2-330,cy-40+b_,W/2+330,cy+380+b_],radius=80,fill=WHITE)
        d.polygon([(W/2-150,cy+370+b_),(W/2-260,cy+520+b_),(W/2-20,cy+370+b_)],fill=WHITE)
        ball(d,W/2-120,cy+170+b_,70,(60,120,240)); ball(d,W/2+120,cy+170+b_,70,(250,210,40))
        scaled_text(im,W/2,300,'¿Y sus juguetes?',120,YEL,s=p,rot=-3)
        scaled_text(im,W/2,1470,'¡Comenta!',130,WHITE,s=pop((lt-0.8)/0.3))
    else:
        if lt<0.6: scaled_text(im,W/2,cy+150,'MAÑANA',190,YEL,s=pop(lt/0.25),rot=-5,stroke=14)
        else:
            ll=lt-0.6
            mess(d,W/2,cy+500,t); dog(im,W/2,cy+260,1.3,rot=-8); sweat(d,W/2+170,cy+80,1.4)
            scaled_text(im,W/2,300,'¿Se siente',115,WHITE,s=pop(ll/0.3))
            scaled_text(im,W/2,430,'CULPABLE?',135,YEL,s=pop((ll-0.25)/0.3))
            scaled_text(im,W/2,1460,'@HuellitasCuriosasTV',75,WHITE,s=pop((ll-0.6)/0.3))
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
