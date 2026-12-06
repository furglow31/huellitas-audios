import math, subprocess, sys
from PIL import Image, ImageDraw
from base import *
DUR=42.0
segs=[(0,3.95),(4.41,5.84),(6.40,8.52),(9.01,14.35),(14.72,16.05),(16.46,16.97),(17.45,22.70),(23.16,25.31),(25.66,27.18),(27.66,30.31),(30.79,33.48),(33.95,35.10),(35.61,36.82),(37.13,37.63),(38.04,40.37)]
TXT=["Llegas a casa, ves el desastre… y tu perro pone cara de culpable.","¿De verdad se siente culpable?","Una científica de Nueva York lo puso a prueba.","Les pidió a los dueños que salieran del cuarto y les dijo si su perro se había comido un premio prohibido.","Pero a veces les mentía.","¿Y qué pasó?","La “cara de culpa” aparecía cuando el dueño regañaba… ¡aunque el perro no hubiera hecho nada!","O sea: esa carita no es culpa,","es una respuesta a tu enojo.","Tu perro te está diciendo “tranquilo, ya entendí”.","Así que regañarlo después no le enseña nada.","¿Tu perro pone esa carita?","Cuéntanos en los comentarios…","y mañana:","¿por qué tu gato tira cosas de la mesa?"]
BEATS=[(0,4.2,0,OR),(4.2,6.2,1,PURP),(6.2,8.8,2,NAVY),(8.8,16.3,3,(60,120,70)),(16.3,23.0,4,RED),(23.0,27.5,5,BLUE),(27.5,30.6,6,PURP),(30.6,33.8,7,NAVY),(33.8,37.0,8,PURP),(37.0,99,9,OR)]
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
        mess(d,W/2,cy+520,t); dog(im,W/2,cy+260,1.4,rot=-8); sweat(d,W/2+180,cy+80,1.5)
        scaled_text(im,W/2,300,'Cara de CULPA',130,WHITE,s=p,rot=-4)
    elif k==1:
        dog(im,W/2,cy+260,1.4,rot=-8); sweat(d,W/2+180,cy+80,1.5)
        scaled_text(im,W/2,300,'¿De verdad?',140,YEL,s=p,rot=-3)
    elif k==2:
        person(d,W/2-150,cy+120,1.0,0.0,shirt=WHITE)
        d.rounded_rectangle([W/2+60,cy+150,W/2+300,cy+460],radius=20,fill=(200,150,90)); d.rectangle([W/2+90,cy+200,W/2+270,cy+430],fill=WHITE)
        for q in range(5): d.line([W/2+110,cy+240+q*40,W/2+250,cy+240+q*40],fill=NAVY,width=6)
        scaled_text(im,W/2,290,'Una científica',120,WHITE,s=p); scaled_text(im,W/2,420,'de NUEVA YORK',115,YEL,s=pop((lt-0.3)/0.3))
    elif k==3:
        d.rectangle([W-300,cy-40,W-90,cy+520],fill=(150,100,60)); d.ellipse([W-140,cy+230,W-115,cy+255],fill=YEL)
        ox=W/2-80+min(1,lt/2.0)*(W/2-120)
        if lt<2.6: person(d,ox,cy+100,0.8)
        dog(im,300,cy+380,1.1)
        d.rectangle([520,cy+380,820,cy+400],fill=(150,100,60)); bone(d,670,cy+350,0.9,(220,170,110))
        scaled_text(im,W/2,290,'Premio PROHIBIDO',115,WHITE,s=p)
        if lt>5.6: scaled_text(im,W/2,1460,'¡A veces MENTÍA!',110,YEL,s=pop((lt-5.6)/0.3),rot=-4)
    elif k==4:
        person(d,270,cy+120,0.95,0.6)
        d.line([380,cy+100,470,cy+40+math.sin(t*14)*20],fill=(240,200,170),width=26)
        dog(im,W-280,cy+400,1.1,rot=-8); sweat(d,W-140,cy+240,1.2)
        scaled_text(im,W/2,290,'Cuando el dueño REGAÑA…',95,WHITE,s=p)
        if lt>2.4: scaled_text(im,W/2,1460,'¡aunque no hizo NADA!',100,YEL,s=pop((lt-2.4)/0.3),rot=-3)
    elif k==5:
        scaled_text(im,W/2,cy+60,'CULPA',170,WHITE,s=p)
        if lt>0.6:
            s2=pop((lt-0.6)/0.3); d.line([W/2-260*s2,cy-40,W/2+260*s2,cy+160],fill=RED,width=30)
        scaled_text(im,W/2,300,'No es…',120,WHITE,s=p)
        if lt>2.6: scaled_text(im,W/2,cy+420,'Es respuesta',105,WHITE,s=pop((lt-2.6)/0.3)); scaled_text(im,W/2,cy+560,'a tu ENOJO',125,YEL,s=pop((lt-2.9)/0.3),rot=-3)
    elif k==6:
        dog(im,W/2-150,cy+400,1.2,rot=-6)
        d.rounded_rectangle([W/2-60,cy-60,W/2+420,cy+200],radius=60,fill=WHITE); d.polygon([(W/2,cy+180),(W/2+80,cy+180),(W/2-40,cy+280)],fill=WHITE)
        scaled_text(im,W/2+180,cy+30,'Tranquilo…',72,NAVY,s=p,stroke=0); scaled_text(im,W/2+180,cy+120,'ya entendí',72,NAVY,s=pop((lt-0.6)/0.3),stroke=0)
        scaled_text(im,W/2,290,'Te está diciendo:',105,WHITE,s=p)
    elif k==7:
        cx,cyy=W/2,cy+260
        d.ellipse([cx-230,cyy-230,cx+230,cyy+230],fill=WHITE,outline=NAVY,width=14)
        a=t*3; d.line([cx,cyy,cx+math.sin(a)*170,cyy-math.cos(a)*170],fill=NAVY,width=14); d.line([cx,cyy,cx+math.sin(a/12)*110,cyy-math.cos(a/12)*110],fill=NAVY,width=18)
        if lt>0.8: s2=pop((lt-0.8)/0.3); d.line([cx-260*s2,cyy-260*s2,cx+260*s2,cyy+260*s2],fill=RED,width=30)
        scaled_text(im,W/2,290,'Regañar DESPUÉS',115,WHITE,s=p)
        if lt>1.4: scaled_text(im,W/2,1460,'¡No le enseña nada!',105,YEL,s=pop((lt-1.4)/0.3),rot=-3)
    elif k==8:
        b_=math.sin(t*8)*20
        d.rounded_rectangle([W/2-330,cy-40+b_,W/2+330,cy+380+b_],radius=80,fill=WHITE)
        d.polygon([(W/2-150,cy+370+b_),(W/2-260,cy+520+b_),(W/2-20,cy+370+b_)],fill=WHITE)
        dog(im,W/2,cy+170+b_,0.9,rot=-8); sweat(d,W/2+110,cy+60+b_,0.9)
        scaled_text(im,W/2,300,'¿Pone esa carita?',115,YEL,s=p,rot=-3)
        scaled_text(im,W/2,1470,'¡Comenta!',130,WHITE,s=pop((lt-0.8)/0.3))
    else:
        if lt<0.7: scaled_text(im,W/2,cy+150,'MAÑANA',190,YEL,s=pop(lt/0.25),rot=-5,stroke=14)
        else:
            ll=lt-0.7
            d.rectangle([80,cy+330,W-80,cy+360],fill=(150,100,60)); d.rectangle([140,cy+360,170,cy+620],fill=(150,100,60)); d.rectangle([W-170,cy+360,W-140,cy+620],fill=(150,100,60))
            cat(im,W/2-120,cy+180,1.0)
            cx_=W/2+230+min(1,ll*0.6)*160; cy_=cy+280+max(0,(ll*0.6-1))*500
            d.rounded_rectangle([cx_-50,min(cy_,cy+560)-70,cx_+50,min(cy_,cy+560)+50],radius=18,fill=(240,120,140))
            scaled_text(im,W/2,300,'¿Por qué tu gato',105,WHITE,s=pop(ll/0.3))
            scaled_text(im,W/2,430,'TIRA las cosas?',120,YEL,s=pop((ll-0.25)/0.3))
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
