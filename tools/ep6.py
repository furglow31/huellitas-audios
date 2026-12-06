import math, subprocess, sys
from PIL import Image, ImageDraw
from base import *
DUR=37.0
segs=[(0,3.71),(4.14,4.43),(4.78,6.72),(7.10,9.36),(9.89,14.64),(15.05,17.39),(18.05,22.51),(22.94,23.26),(23.63,28.06),(28.61,29.67),(30.15,32.13),(32.51,35.42)]
TXT=["¡Tu perro hace popó… y luego patea el pasto como si fuera futbolista!","¿Por qué?","No está tapando nada. ¡Al contrario!","Los perros tienen glándulas de olor en las patitas.","Cuando patean, dejan su olor en el pasto… y las marcas en la tierra se ven de lejos.","Es como dejar una firma: “¡Yo estuve aquí!”","Sus parientes salvajes, como los lobos, también lo hacen para marcar su territorio.","Eso sí:","si patea muy fuerte, llévalo a un pasto donde no arranque las plantas del vecino.","¿Tu perro es futbolista?","Cuéntanos en los comentarios…","y mañana: ¿por qué tu perro se sacude justo encima de ti?"]
BEATS=[(0,4.0,0,(60,120,70)),(4.0,6.9,1,PURP),(6.9,9.6,2,NAVY),(9.6,17.7,3,OR),(17.7,22.7,4,BLUE),(22.7,28.3,5,RED),(28.3,32.3,6,PURP),(32.3,99,7,OR)]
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
        d.rectangle([0,cy+420,W,H],fill=(90,170,90))
        dog(im,W/2-140,cy+260,1.3,rot=-6+math.sin(t*14)*5); grass_kick(d,W/2+20,cy+420,t,12,(110,75,40))
        ball(d,W-170,cy+380+math.sin(t*6)*-20,70,WHITE)
        scaled_text(im,W/2,300,'¡FUTBOLISTA!',150,YEL,s=p,rot=-5)
    elif k==1:
        dog(im,W/2,cy+200,1.4)
        for q,(x,y) in enumerate([(200,560),(880,600),(160,1060),(920,1080)]): scaled_text(im,x,y+math.sin(t*6+q)*20,'?',150,YEL,s=pop((lt-0.15*q)/0.3))
        scaled_text(im,W/2,290,'¿Por qué?',130,WHITE,s=p)
        if lt>0.7: scaled_text(im,W/2,1450,'No está TAPANDO nada',90,YEL,s=pop((lt-0.7)/0.3),rot=-3)
    elif k==2:
        px,py=W/2,cy+260; s_=1.4
        d.ellipse([px-150*s_,py-60*s_,px+150*s_,py+170*s_],fill=(205,140,70)); d.ellipse([px-90*s_,py+20*s_,px+90*s_,py+140*s_],fill=(90,60,40))
        for q,(dx,dy) in enumerate([(-110,-40),(-40,-80),(40,-80),(110,-40)]):
            x,y=px+dx*s_,py+dy*s_; d.ellipse([x-38*s_,y-45*s_,x+38*s_,y+45*s_],fill=(90,60,40))
            g=0.5+0.5*math.sin(t*6+q); r=55*s_+g*25; d.ellipse([x-r,y-r,x+r,y+r],outline=YEL,width=6)
        scaled_text(im,W/2,290,'Glándulas de OLOR',96,WHITE,s=p)
        scaled_text(im,W/2,420,'en las patitas',86,YEL,s=pop((lt-0.4)/0.3))
    elif k==3:
        d.rectangle([0,cy+420,W,H],fill=(90,170,90))
        for q in range(4): d.line([W/2+40+q*60,cy+430,W/2+120+q*60,cy+500],fill=(110,75,40),width=16)
        dog(im,W/2-160,cy+260,1.2,rot=-6+math.sin(t*14)*5)
        for q in range(3):
            ph=(t*1+q/3)%1; r=80+ph*240
            d.arc([W/2+150-r,cy+380-r,W/2+150+r,cy+380+r],200,340,fill=tuple(int(255*(1-ph)+c*ph) for c in bg),width=10)
        scaled_text(im,W/2,290,'Deja su OLOR',120,WHITE,s=p)
        if lt>2.2: scaled_text(im,W/2,420,'y marcas que se ven',85,YEL,s=pop((lt-2.2)/0.3))
        if lt>5.4:
            s2=pop((lt-5.4)/0.3); d.rounded_rectangle([W/2-310*s2,1330-90*s2,W/2+310*s2,1330+90*s2],radius=int(30*s2),fill=WHITE)
            scaled_text(im,W/2,1330,'¡YO ESTUVE AQUÍ!',90,NAVY,s=s2,stroke=0)
    elif k==4:
        d.ellipse([W-330,330,W-130,530],fill=(240,240,220))
        dog(im,W/2,cy+260,1.5,col=(140,140,150))
        scaled_text(im,W/2,290,'Los LOBOS también',110,WHITE,s=p)
        if lt>2.0: scaled_text(im,W/2,1460,'Marcan su TERRITORIO',95,YEL,s=pop((lt-2.0)/0.3),rot=-3)
    elif k==5:
        d.rectangle([0,cy+420,W,H],fill=(90,170,90))
        d.rectangle([W/2+40,cy+300,W,cy+320],fill=(240,240,240))
        for q in range(4): d.rectangle([W/2+80+q*120,cy+250,W/2+100+q*120,cy+420],fill=(240,240,240))
        for q in range(4): flower(d,W/2+110+q*120,cy+340,1.0,[(255,110,160),YEL,(255,150,60),(180,120,255)][q])
        dog(im,W/2-200,cy+260,1.2,rot=-4)
        scaled_text(im,W/2,290,'Eso sí…',120,WHITE,s=p)
        if lt>0.8: scaled_text(im,W/2,1460,'¡Cuida el pasto del VECINO!',85,YEL,s=pop((lt-0.8)/0.3),rot=-3)
    elif k==6:
        b_=math.sin(t*8)*20
        d.rounded_rectangle([W/2-330,cy-40+b_,W/2+330,cy+380+b_],radius=80,fill=WHITE)
        d.polygon([(W/2-150,cy+370+b_),(W/2-260,cy+520+b_),(W/2-20,cy+370+b_)],fill=WHITE)
        dog(im,W/2-60,cy+170+b_,0.85); ball(d,W/2+200,cy+250+b_,45,YEL)
        scaled_text(im,W/2,300,'¿Es futbolista?',125,YEL,s=p,rot=-3)
        scaled_text(im,W/2,1470,'¡Comenta!',130,WHITE,s=pop((lt-1.0)/0.3))
    else:
        if lt<0.8: scaled_text(im,W/2,cy+150,'MAÑANA',190,YEL,s=pop(lt/0.3),rot=-5,stroke=14)
        else:
            ll=lt-0.8
            dog(im,W/2,cy+240,1.4,rot=math.sin(t*30)*12); drops(d,W/2,cy+240,t)
            scaled_text(im,W/2,300,'¿Por qué se SACUDE',105,WHITE,s=pop(ll/0.3))
            scaled_text(im,W/2,430,'encima de ti?',115,YEL,s=pop((ll-0.25)/0.3))
            scaled_text(im,W/2,1430,'@HuellitasCuriosasTV',80,WHITE,s=pop((ll-0.8)/0.3))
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
