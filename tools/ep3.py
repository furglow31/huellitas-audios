import math, subprocess, sys
from PIL import Image, ImageDraw
from base import *
DUR=50.2
segs=[(0,2.77),(3.26,4.03),(4.52,7.58),(8.08,9.82),(10.20,12.34),(12.89,14.88),(15.29,18.90),(19.42,22.62),(23.28,27.23),(27.62,29.94),(30.47,32.32),(32.75,35.47),(35.99,36.45),(36.87,40.68),(41.26,42.60),(43.14,45.21),(45.69,48.5)]
TXT=["¡Le hablas a tu perro… y te inclina la cabeza así!","¿Por qué lo hace?","Unos científicos de Hungría lo descubrieron casi por accidente.","Estaban estudiando perros “genio”:","perros que se aprenden el nombre de sus juguetes.","Cuando el dueño decía: “¡trae la pelota!”,","esos perros inclinaban la cabeza… ¡casi la mitad de las veces!","Los perros comunes, casi nunca: apenas 2 de cada 100.","Los científicos creen que inclinar la cabeza es su forma de concentrarse:","¡están recordando qué significa esa palabra!","Y cada perro tiene su lado favorito:","unos siempre a la derecha, otros siempre a la izquierda.","Otra idea:","los perros de orejas caídas acomodan la cabeza para escuchar mejor.","¿Para qué lado la inclina el tuyo?","Cuéntanos en los comentarios…","y mañana: ¿por qué los gatos se meten en cajas aunque no quepan?"]
words=[]
for (a,b),t in zip(segs,TXT):
    ws=t.split(); tot=sum(len(w)+1 for w in ws); x=a
    for w in ws: d=(b-a)*(len(w)+1)/tot; words.append((x,x+d,w)); x+=d
chunks=[]
for (a,b) in segs:
    ws=[w for w in words if w[0]>=a-1e-6 and w[1]<=b+1e-6]
    for k in range(0,len(ws),3): chunks.append(ws[k:k+3])
HUN_G=(67,111,77)
BEATS=[(0,3.1,0,OR),(3.1,7.9,1,PURP),(7.9,12.6,2,NAVY),(12.6,15.1,3,BLUE),(15.1,23.0,4,NAVY),(23.0,30.2,5,(60,120,70)),(30.2,35.8,6,RED),(35.8,41.0,7,OR),(41.0,45.4,8,PURP),(45.4,99,9,OR)]
def ball(d,x,y,r,c=YEL):
    d.ellipse([x-r,y-r,x+r,y+r],fill=c); d.arc([x-r,y-r*0.6,x+r,y+r*1.4],200,340,fill=WHITE,width=max(3,int(r/7))); d.arc([x-r,y-r*1.4,x+r,y+r*0.6],20,160,fill=WHITE,width=max(3,int(r/7)))
def bone(d,x,y,s,c=CR):
    d.rounded_rectangle([x-70*s,y-16*s,x+70*s,y+16*s],radius=int(14*s),fill=c)
    for dx in (-70,70):
        for dy in (-18,18): d.ellipse([x+dx*s-22*s,y+dy*s-22*s,x+dx*s+22*s,y+dy*s+22*s],fill=c)
def ring(d,x,y,r,c=RED): d.ellipse([x-r,y-r,x+r,y+r],outline=c,width=int(r*0.35))
def tilt(t,amp=22,sp=2.2): return math.sin(t*sp)*amp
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
        ang=min(lt/0.5,1)*24 if lt<2.2 else 24*(1-min((lt-2.2)/0.3,1))+tilt(lt,8,6)*0
        dog(im,W/2,cy+180,1.6*pop(lt/0.3),rot=ang)
        d.rounded_rectangle([110,560,470,700],radius=50,fill=WHITE); d.polygon([(380,690),(450,690),(470,780)],fill=WHITE)
        d.text((290,630),'¿Paseo?',font=F(72),fill=NAVY,anchor='mm')
        scaled_text(im,W/2,300,'¿Y esa CABECITA?',120,WHITE,s=p,rot=-4)
    elif k==1:
        dog(im,W/2,cy+200,1.4,rot=tilt(t,20,3))
        for q,(x,y) in enumerate([(200,560),(880,600),(160,1060),(920,1080)]): scaled_text(im,x,y+math.sin(t*6+q)*20,'?',150,YEL,s=pop((lt-0.15*q)/0.3),rot=math.sin(t*5+q)*15)
        scaled_text(im,W/2,290,'¿Por qué lo hace?',120,WHITE,s=p)
        if lt>1.3:
            s2=pop((lt-1.3)/0.3); fx,fy,fw,fh=W/2-210,1330,420,250
            if s2>0.05:
                L=Image.new('RGBA',(fw,fh)); dd=ImageDraw.Draw(L)
                for j,c in enumerate([RED,WHITE,HUN_G]): dd.rectangle([0,j*fh/3,fw,(j+1)*fh/3],fill=c)
                L=L.rotate(math.sin(t*4)*4,expand=True,resample=Image.BICUBIC).resize((max(1,int(L.width*s2)),max(1,int(L.height*s2))))
                im.alpha_composite(L,(int(W/2-L.width/2),int(fy)))
            scaled_text(im,W/2,1680-120,'Científicos de HUNGRÍA',80,YEL,s=pop((lt-1.6)/0.3))
    elif k==2:
        dog(im,W/2,cy+180,1.3,rot=tilt(t,6,2))
        # crown
        cx,cyy=W/2,cy+180-250; d.polygon([(cx-110,cyy+40),(cx-110,cyy-50),(cx-55,cyy),(cx,cyy-70),(cx+55,cyy),(cx+110,cyy-50),(cx+110,cyy+40)],fill=YEL)
        scaled_text(im,W/2,290,'Perros “GENIO”',130,YEL,s=p,rot=-3)
        if lt>2.0:
            items=[(230,'Pelota'),(W/2,'Hueso'),(W-230,'Aro')]
            for q,(x,lab) in enumerate(items):
                s3=pop((lt-2.0-0.25*q)/0.3)
                if s3<0.05: continue
                y=1300+math.sin(t*4+q)*12
                if q==0: ball(d,x,y,60*s3)
                elif q==1: bone(d,x,y,1.0*s3)
                else: ring(d,x,y,60*s3)
                d.text((x,y+110),lab,font=F(60),fill=WHITE,anchor='mm',stroke_width=7,stroke_fill=NAVY)
            scaled_text(im,W/2,1530,'¡Se saben sus nombres!',80,WHITE,s=pop((lt-2.4)/0.3))
    elif k==3:
        hx,hy=260,cy+120
        d.ellipse([hx-90,hy-260,hx+90,hy-80],fill=(240,200,170)); d.rounded_rectangle([hx-140,hy-70,hx+140,hy+340],radius=70,fill=NAVY)
        d.rounded_rectangle([380,430,1000,600],radius=60,fill=WHITE); d.polygon([(420,590),(500,590),(360,680)],fill=WHITE)
        scaled_text(im,690,515,'¡Trae la pelota!',80,NAVY,s=p,stroke=0)
        dog(im,W/2+220,cy+330,1.2,rot=24*ease((lt-0.8)/0.4))
        ball(d,W/2+230,1350,55)
    elif k==4:
        base_=1400
        h1=600*0.43/0.5*ease(lt/1.2)*0.9; h2=600*0.02/0.5*0.9*ease((lt-4.4)/0.6) if lt>4.4 else 0
        d.rounded_rectangle([170,base_-h1,450,base_],radius=24,fill=YEL)
        if h2>0: d.rounded_rectangle([630,base_-max(h2,16),910,base_],radius=8,fill=CR)
        d.text((310,base_+75),'Genio',font=F(72),fill=WHITE,anchor='mm',stroke_width=8,stroke_fill=NAVY)
        d.text((770,base_+75),'Comunes',font=F(72),fill=WHITE,anchor='mm',stroke_width=8,stroke_fill=NAVY)
        if h1>80: scaled_text(im,310,base_-h1-80,'43%',120,YEL,s=pop((lt-0.9)/0.3))
        if lt>4.6: scaled_text(im,770,base_-90,'2%',120,WHITE,s=pop((lt-4.6)/0.3),rot=6)
        scaled_text(im,W/2,290,'¿Cuántas veces la inclinan?',95,WHITE,s=p)
        if 1.8<lt<4.4: scaled_text(im,W/2,1640,'¡casi la mitad!',95,YEL,s=pop((lt-1.8)/0.3),rot=-3)
        if lt>5.4: scaled_text(im,W/2,1640,'2 de cada 100',95,WHITE,s=pop((lt-5.4)/0.3))
    elif k==5:
        dog(im,W/2-140,cy+300,1.3,rot=22)
        bx,by=W/2+200,cy-60
        for q,r in enumerate([22,34]): d.ellipse([W/2+20+q*60-r,cy+120-q*70-r,W/2+20+q*60+r,cy+120-q*70+r],fill=WHITE)
        d.ellipse([bx-230,by-170,bx+230,by+170],fill=WHITE)
        ball(d,bx-80,by,62); d.text((bx+90,by),'= ?',font=F(110),fill=NAVY,anchor='mm')
        scaled_text(im,W/2,290,'Se está CONCENTRANDO',105,YEL,s=p,rot=-3)
        if lt>4.6: scaled_text(im,W/2,1480,'¡Recordando la palabra!',85,WHITE,s=pop((lt-4.6)/0.3))
    elif k==6:
        side=1 if (lt%2.2)<1.1 else -1
        dog(im,W/2,cy+220,1.4,rot=24*side)
        ax=W/2-330*side
        d.polygon([(ax+60*side,cy+150),(ax-40*side,cy+220),(ax+60*side,cy+290)],fill=YEL)
        scaled_text(im,W/2,290,'Su lado FAVORITO',120,WHITE,s=p,rot=3)
        if lt>2.3:
            scaled_text(im,W-260,1420,'Derecha',85,YEL if side==-1 else WHITE,s=pop((lt-2.3)/0.3))
            scaled_text(im,260,1420,'Izquierda',85,YEL if side==1 else WHITE,s=pop((lt-3.4)/0.3))
    elif k==7:
        dog(im,W/2,cy+220,1.5,rot=tilt(t,18,2.5),col=(225,180,120))
        for q in range(3):
            ph=(t*1.5+q/3)%1; r=150+ph*250
            d.arc([W/2+120-r,cy+150-r,W/2+120+r,cy+150+r],-40,40,fill=tuple(int(255*(1-ph)+c*ph) for c in OR),width=12)
        scaled_text(im,W/2,290,'Orejas caídas',125,WHITE,s=p)
        if lt>1.4: scaled_text(im,W/2,1460,'¡Acomoda la cabeza para OÍR mejor!',80,YEL,s=pop((lt-1.4)/0.3))
    elif k==8:
        b_=math.sin(t*8)*20
        d.rounded_rectangle([W/2-330,cy-40+b_,W/2+330,cy+380+b_],radius=80,fill=WHITE)
        d.polygon([(W/2-150,cy+370+b_),(W/2-260,cy+520+b_),(W/2-20,cy+370+b_)],fill=WHITE)
        dog(im,W/2,cy+170+b_,0.95,rot=20*(1 if (t%1.6)<0.8 else -1))
        scaled_text(im,W/2,300,'¿Derecha o izquierda?',110,YEL,s=p,rot=-3)
        scaled_text(im,W/2,1470,'¡Comenta!',130,WHITE,s=pop((lt-1.2)/0.3))
    else:
        if lt<0.9: scaled_text(im,W/2,cy+150,'MAÑANA',190,YEL,s=pop(lt/0.3),rot=-5,stroke=14)
        else:
            ll=lt-0.9
            bx,by=W/2,cy+340
            cat(im,bx,by-130-20*ease(ll/0.5)+math.sin(t*5)*6,1.1)
            d.polygon([(bx-260,by-60),(bx+260,by-60),(bx+220,by+260),(bx-220,by+260)],fill=(200,150,90))
            d.polygon([(bx-260,by-60),(bx-330,by-150),(bx-120,by-60)],fill=(175,125,70)); d.polygon([(bx+260,by-60),(bx+330,by-150),(bx+120,by-60)],fill=(175,125,70))
            scaled_text(im,W/2,300,'¿Por qué los gatos',105,WHITE,s=pop(ll/0.3))
            scaled_text(im,W/2,430,'se meten en CAJAS?',105,YEL,s=pop((ll-0.25)/0.3))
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
