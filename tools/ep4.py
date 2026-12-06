import math, subprocess, sys
from PIL import Image, ImageDraw
from base import *
DUR=53.6
segs=[(0,3.67),(4.06,4.33),(4.97,7.47),(7.95,12.13),(12.51,13.97),(14.50,16.38),(16.80,21.68),(22.29,23.91),(24.40,29.24),(29.56,31.49),(32.00,37.63),(37.96,40.13),(40.58,40.81),(41.23,44.46),(45.08,46.73),(47.20,49.01),(49.42,51.74)]
TXT=["¡Tu gato tiene una cama carísima… y prefiere dormir en una caja!","¿Por qué?","Primero: una caja es su escondite perfecto.","Los gatos cazan al acecho: les encanta esconderse para mirar sin ser vistos.","Y esconderse los calma.","En un estudio de la Universidad de Utrecht,","los gatos de refugio que tenían una caja se adaptaron más rápido y con menos estrés.","Pero lo más loco viene ahora.","Unos científicos les pidieron a dueños de gatos que pegaran un cuadrado de cinta en el piso…","¡y los gatos se sentaban adentro!","Luego probaron con un cuadrado de mentira: una ilusión óptica hecha con cuatro figuritas tipo Pac-Man.","¡Y los gatos también se sentaban ahí!","O sea:","para tu gato, cualquier cosa con bordes es un lugar seguro.","¿Tu gato tiene una caja favorita?","Cuéntanos en los comentarios…","y mañana: ¿por qué los gatos amasan con las patitas?"]
BEATS=[(0,3.9,0,OR),(3.9,7.7,1,PURP),(7.7,12.3,2,NAVY),(12.3,22.1,3,(60,120,70)),(22.1,31.8,4,BLUE),(31.8,40.4,5,PURP),(40.4,44.9,6,RED),(44.9,49.3,7,OR),(49.3,99,8,OR)]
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
        d.rounded_rectangle([90,1000,470,1180],radius=60,fill=(150,90,200)); d.rounded_rectangle([120,960,440,1040],radius=40,fill=(190,140,230))
        scaled_text(im,280,1260,'$$$',90,YEL,s=pop((lt-0.4)/0.3))
        cat(im,W/2+230,cy+200,1.1+0.03*math.sin(t*6)); box(d,W/2+230,cy+330,0.75)
        scaled_text(im,W/2,300,'¡Prefiere la CAJA!',120,WHITE,s=p,rot=-4)
    elif k==1:
        bx,by=W/2,cy+300
        cat(im,bx,by-60-60*ease(lt/0.6)+math.sin(t*4)*8,1.2); box(d,bx,by)
        for q,(x,y) in enumerate([(200,560),(880,600)]): scaled_text(im,x,y+math.sin(t*6+q)*20,'?',150,YEL,s=pop((lt-0.15*q)/0.3))
        scaled_text(im,W/2,290,'¿Por qué?',130,WHITE,s=p)
        if lt>1.1: scaled_text(im,W/2,1480,'Su ESCONDITE perfecto',90,YEL,s=pop((lt-1.1)/0.3),rot=-3)
    elif k==2:
        bx,by=W/2-120,cy+320
        cat(im,bx,by+20,1.2); box(d,bx,by)
        mx=W+150-((lt*260)%(W+400)); mouse(d,mx,by+420,0.9)
        scaled_text(im,W/2,290,'Caza al ACECHO',125,WHITE,s=p,rot=3)
        if lt>1.6: scaled_text(im,W/2,440,'mira sin ser visto 👀'.replace(' 👀',''),80,YEL,s=pop((lt-1.6)/0.3))
    elif k==3:
        scaled_text(im,W/2,290,'Universidad de Utrecht',95,WHITE,s=p)
        x1,x2,y=W/2-240,W/2+240,cy+260
        cat(im,x1,y-80,0.9); box(d,x1,y+20,0.6)
        cat(im,x2,y,0.9)
        if lt>3.5:
            s2=pop((lt-3.5)/0.3)
            scaled_text(im,x1,y+330,'Con caja',70,WHITE,s=s2); scaled_text(im,x2,y+330,'Sin caja',70,WHITE,s=s2)
        if lt>5.0:
            s3=pop((lt-5.0)/0.3); scaled_text(im,x1,y-330,'😌'.replace('😌','CALMA'),80,YEL,s=s3); scaled_text(im,x2,y-330,'ESTRÉS',80,(255,120,110),s=s3,rot=math.sin(t*20)*4)
        if lt>6.5: scaled_text(im,W/2,1500,'¡Se adaptó más RÁPIDO!',85,YEL,s=pop((lt-6.5)/0.3),rot=-3)
    elif k==4:
        if lt<2.2:
            scaled_text(im,W/2,cy+100,'Lo más',120,WHITE,s=p); scaled_text(im,W/2,cy+260,'LOCO',260,YEL,s=pop((lt-0.3)/0.3),rot=-6,stroke=14)
        else:
            l2=lt-2.2; sq=300; cx,cyy=W/2,cy+300
            prog=ease(l2/1.6)
            pts=[(cx-sq,cyy-sq),(cx+sq,cyy-sq),(cx+sq,cyy+sq),(cx-sq,cyy+sq),(cx-sq,cyy-sq)]
            tot=prog*4
            for q in range(4):
                f=max(0,min(1,tot-q))
                if f>0:
                    (ax,ay),(bx_,by_)=pts[q],pts[q+1]; d.line([ax,ay,ax+(bx_-ax)*f,ay+(by_-ay)*f],fill=YEL,width=26)
            scaled_text(im,W/2,290,'Un cuadrado de CINTA',105,WHITE,s=pop(l2/0.3))
            if l2>4.2: cat(im,cx,cyy-20,1.3*pop((l2-4.2)/0.3))
    elif k==5:
        cx,cyy=W/2,cy+300
        kanizsa(d,cx,cyy,280,110,YEL,bg)
        scaled_text(im,W/2,290,'¡Un cuadrado de MENTIRA!',100,WHITE,s=p,rot=-2)
        if lt>2.0: scaled_text(im,W/2,440,'Ilusión óptica',90,YEL,s=pop((lt-2.0)/0.3))
        if lt>6.2: cat(im,cx,cyy-20,1.25*pop((lt-6.2)/0.3)); scaled_text(im,W/2,1560-60,'¡Y se sentó!',95,WHITE,s=pop((lt-6.6)/0.3),rot=4)
    elif k==6:
        bx,by=W/2,cy+300
        cat(im,bx,by-140,1.2); box(d,bx,by)
        scaled_text(im,W/2,290,'Bordes =',120,WHITE,s=p)
        scaled_text(im,W/2,430,'LUGAR SEGURO',125,YEL,s=pop((lt-0.4)/0.3),rot=-3)
    elif k==7:
        b_=math.sin(t*8)*20
        d.rounded_rectangle([W/2-330,cy-40+b_,W/2+330,cy+380+b_],radius=80,fill=WHITE)
        d.polygon([(W/2-150,cy+370+b_),(W/2-260,cy+520+b_),(W/2-20,cy+370+b_)],fill=WHITE)
        cat(im,W/2,cy+120+b_,0.75); box(d,W/2,cy+200+b_,0.5)
        scaled_text(im,W/2,300,'¿Su caja favorita?',115,YEL,s=p,rot=-3)
        scaled_text(im,W/2,1470,'¡Comenta!',130,WHITE,s=pop((lt-1.2)/0.3))
    else:
        if lt<0.9: scaled_text(im,W/2,cy+150,'MAÑANA',190,YEL,s=pop(lt/0.3),rot=-5,stroke=14)
        else:
            ll=lt-0.9
            cat(im,W/2,cy+180,1.3); d.rounded_rectangle([W/2-300,cy+330,W/2+300,cy+470],radius=60,fill=(240,220,200)); knead(d,W/2,cy+340,1.4,t)
            scaled_text(im,W/2,300,'¿Por qué los gatos',105,WHITE,s=pop(ll/0.3))
            scaled_text(im,W/2,430,'AMASAN?',130,YEL,s=pop((ll-0.25)/0.3))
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
