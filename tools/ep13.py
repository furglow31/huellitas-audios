import math, subprocess, sys
from PIL import Image, ImageDraw
from base import *
DUR=37.4
segs=[(0,2.03),(2.61,3.98),(4.33,5.05),(5.51,7.38),(7.79,11.86),(12.17,12.88),(13.48,16.06),(16.50,19.85),(20.27,22.81),(23.24,23.52),(24.02,27.57),(27.89,28.70),(29.21,30.60),(31.11,33.04),(33.46,35.74)]
TXT=["Llamas a tu gato… y ni voltea.","¿De verdad no sabe su nombre?","¡Sí lo sabe!","Unos científicos de Japón lo comprobaron.","Les pusieron grabaciones a gatos con palabras que sonaban parecido a su nombre…","y luego su nombre.","Con las otras palabras, los gatos se iban aburriendo.","Pero al escuchar su nombre… ¡movían las orejas y la cabeza!","Incluso lo reconocían cuando lo decía un desconocido.","O sea:","tu gato sí sabe su nombre… solo que decide si te contesta.","¡Es un gato!","¿Tu gato viene cuando lo llamas?","Cuéntanos en los comentarios…","y mañana: ¿por qué los gatos duermen tanto?"]
BEATS=[(0,4.2,0,OR),(4.2,7.6,1,PURP),(7.6,13.3,2,NAVY),(13.3,16.3,3,(60,120,70)),(16.3,20.1,4,OR),(20.1,23.0,5,BLUE),(23.0,29.0,6,RED),(29.0,33.3,7,PURP),(33.3,99,8,NAVY)]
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
def table(d,y,c=(150,100,60)):
    d.rectangle([80,y,W-80,y+30],fill=c); d.rectangle([140,y+30,170,y+300],fill=c); d.rectangle([W-170,y+30,W-140,y+300],fill=c)
def cup(d,x,y,ang=0,c=(240,120,140)):
    L=Image.new('RGBA',(140,160),(0,0,0,0)); dd=ImageDraw.Draw(L); dd.rounded_rectangle([20,20,120,140],radius=18,fill=c); dd.rectangle([20,20,120,40],fill=(255,255,255))
    L=L.rotate(ang,expand=True,resample=Image.BICUBIC); return L,(int(x-L.width/2),int(y-L.height/2))
def zzz(d,x,y,t):
    for q in range(3):
        ph=(t*0.7+q/3)%1; d.text((x+ph*80,y-ph*160),'z',font=F(int(50+40*q)),fill=WHITE,anchor='mm')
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
        person(d,230,cy+150,0.85,0.6)
        d.rounded_rectangle([340,cy-150,700,cy-10],radius=50,fill=WHITE); scaled_text(im,520,cy-80,'¡Michi!',80,NAVY,s=p,stroke=0)
        cat(im,W-260,cy+330,1.1)
        if lt>1.6: scaled_text(im,W-260,cy+80,'…',140,WHITE,s=pop((lt-1.6)/0.3))
        if lt>2.6: scaled_text(im,W/2,300,'¿No sabe su nombre?',100,YEL,s=pop((lt-2.6)/0.3))
    elif k==1:
        cat(im,W/2,cy+300,1.3)
        scaled_text(im,W/2,300,'¡SÍ lo sabe!',140,YEL,s=p,rot=-4)
        if lt>1.3: scaled_text(im,W/2,1460,'Científicos de JAPÓN',100,WHITE,s=pop((lt-1.3)/0.3))
    elif k==2:
        sx,sy=230,cy+250
        d.rounded_rectangle([sx-90,sy-140,sx+90,sy+140],radius=30,fill=(40,40,50)); d.ellipse([sx-60,sy-60,sx+60,sy+60],fill=(90,90,110))
        words=['Mishi','Pichi','Chichi']
        for q,wd in enumerate(words):
            if lt>0.4+q*1.1: scaled_text(im,W/2+150,cy+30+q*150,wd,85,WHITE,s=pop((lt-0.4-q*1.1)/0.3))
        if lt>4.4: scaled_text(im,W/2+150,cy+520,'¡MICHI!',120,YEL,s=pop((lt-4.4)/0.3),rot=-5)
        scaled_text(im,W/2,290,'Palabras PARECIDAS…',105,WHITE,s=p)
    elif k==3:
        cat(im,W/2,cy+300,1.3); zzz(d,W/2+200,cy+150,t)
        scaled_text(im,W/2,290,'Otras palabras:',110,WHITE,s=p); scaled_text(im,W/2,420,'ABURRIDO',130,YEL,s=pop((lt-0.4)/0.3))
    elif k==4:
        cat(im,W/2,cy+300,1.4+0.05*math.sin(t*12))
        for sx in (-1,1):
            for q in range(2): r=60+q*40; d.arc([W/2+sx*170-r,cy+60-r,W/2+sx*170+r,cy+60+r],(-60 if sx>0 else 120),(60 if sx>0 else 240),fill=YEL,width=8)
        scaled_text(im,W/2,290,'¡Su NOMBRE!',140,YEL,s=p,rot=-4)
        if lt>1.0: scaled_text(im,W/2,1460,'Mueve orejas y cabeza',90,WHITE,s=pop((lt-1.0)/0.3))
    elif k==5:
        person(d,230,cy+150,0.85,0.6,shirt=(140,140,150)); cat(im,W-260,cy+330,1.1)
        d.rounded_rectangle([340,cy-150,700,cy-10],radius=50,fill=WHITE); scaled_text(im,520,cy-80,'¡Michi!',80,NAVY,s=p,stroke=0)
        scaled_text(im,W/2,300,'¡Hasta con un',105,WHITE,s=p); scaled_text(im,W/2,1460,'DESCONOCIDO!',120,YEL,s=pop((lt-0.6)/0.3),rot=-3)
    elif k==6:
        cat(im,W/2,cy+330,1.3)
        cx,cyy=W/2,cy+120; d.polygon([(cx-110,cyy+40),(cx-110,cyy-50),(cx-55,cyy),(cx,cyy-70),(cx+55,cyy),(cx+110,cyy-50),(cx+110,cyy+40)],fill=YEL)
        scaled_text(im,W/2,290,'Sí lo sabe…',115,WHITE,s=p)
        if lt>1.6: scaled_text(im,W/2,420,'pero DECIDE si contesta',85,YEL,s=pop((lt-1.6)/0.3))
        if lt>4.9: scaled_text(im,W/2,1460,'¡Es un GATO!',130,YEL,s=pop((lt-4.9)/0.3),rot=-4)
    elif k==7:
        b_=math.sin(t*8)*20
        d.rounded_rectangle([W/2-330,cy-40+b_,W/2+330,cy+380+b_],radius=80,fill=WHITE)
        d.polygon([(W/2-150,cy+370+b_),(W/2-260,cy+520+b_),(W/2-20,cy+370+b_)],fill=WHITE)
        cat(im,W/2,cy+170+b_,0.85)
        scaled_text(im,W/2,300,'¿Viene si lo llamas?',110,YEL,s=p,rot=-3)
        scaled_text(im,W/2,1470,'¡Comenta!',130,WHITE,s=pop((lt-0.8)/0.3))
    else:
        if lt<0.5: scaled_text(im,W/2,cy+150,'MAÑANA',190,YEL,s=pop(lt/0.2),rot=-5,stroke=14)
        else:
            ll=lt-0.5
            d.ellipse([W-300,560,W-140,720],fill=(240,240,220)); d.ellipse([W-265,540,W-130,685],fill=bg)
            cat(im,W/2,cy+320,1.3); zzz(d,W/2+200,cy+170,t)
            scaled_text(im,W/2,300,'¿Por qué los gatos',100,WHITE,s=pop(ll/0.25))
            scaled_text(im,W/2,430,'duermen TANTO?',120,YEL,s=pop((ll-0.2)/0.25))
            scaled_text(im,W/2,1480,'@HuellitasCuriosasTV',75,WHITE,s=pop((ll-0.5)/0.3))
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
