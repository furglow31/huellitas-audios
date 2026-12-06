import math, subprocess, sys
from PIL import Image, ImageDraw
from base import *
DUR=39.6
segs=[(0,2.98),(3.39,4.15),(4.67,8.94),(9.36,13.46),(13.99,19.30),(19.81,22.93),(23.39,24.09),(24.55,27.24),(27.67,30.38),(30.93,32.08),(32.46,34.49),(34.92,38.04)]
TXT=["¡Bañas a tu perro… y se sacude justo encima de ti!","¿Por qué lo hace?","Unos científicos de Georgia Tech grabaron perros mojados en cámara súper lenta.","Y descubrieron que en pocos segundos se quitan como el setenta por ciento del agua.","El truco está en su piel suelta: se mueve más que su cuerpo y lanza el agua como una centrífuga.","Y mientras más pequeño el animal, más rápido se sacude.","¿Por qué lo hacen?","Porque secarse al aire gastaría muchísima energía.","Así que no es contra ti… ¡es pura física!","¿Tu perro te moja siempre?","Cuéntanos en los comentarios…","y mañana: ¿por qué los perros se alinean al norte para hacer popó?"]
BEATS=[(0,3.2,0,BLUE),(3.2,4.4,1,PURP),(4.4,9.2,2,NAVY),(9.2,13.8,3,(60,120,70)),(13.8,19.6,4,OR),(19.6,23.2,5,PURP),(23.2,27.5,6,RED),(27.5,30.7,7,BLUE),(30.7,34.7,8,PURP),(34.7,99,9,OR)]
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
        dog(im,W/2,cy+260,1.5,rot=math.sin(t*30)*12); drops(d,W/2,cy+260,t,18)
        scaled_text(im,W/2,300,'¡SPLASH!',170,WHITE,s=p,rot=-6)
    elif k==1:
        dog(im,W/2,cy+220,1.4); drops(d,W/2,cy+220,t*0.3,8)
        for q,(x,y) in enumerate([(200,560),(880,600)]): scaled_text(im,x,y+math.sin(t*6+q)*20,'?',150,YEL,s=pop((lt-0.15*q)/0.3))
        scaled_text(im,W/2,290,'¿Por qué lo hace?',120,WHITE,s=p)
    elif k==2:
        cx,cyy=W/2,cy+200
        d.rounded_rectangle([cx-260,cyy-150,cx+160,cyy+150],radius=40,fill=(40,40,50)); d.polygon([(cx+160,cyy-90),(cx+300,cyy-160),(cx+300,cyy+160),(cx+160,cyy+90)],fill=(40,40,50))
        d.ellipse([cx-160,cyy-100,cx+40,cyy+100],fill=(90,90,110)); d.ellipse([cx-120,cyy-60,cx,cyy+60],fill=(30,30,40))
        if (t*2)%1<0.5: d.ellipse([cx-230,cyy-120,cx-190,cyy-80],fill=RED)
        scaled_text(im,W/2,290,'Georgia Tech',120,WHITE,s=p)
        if lt>1.4: scaled_text(im,W/2,1420,'CÁMARA SÚPER LENTA',95,YEL,s=pop((lt-1.4)/0.3),rot=-3)
    elif k==3:
        cx,base_=W/2,1350
        h=560; lvl=1-0.7*ease((lt-0.6)/2.5)
        d.rounded_rectangle([cx-170,base_-h,cx+170,base_],radius=30,outline=WHITE,width=10)
        d.rectangle([cx-160,base_-h*lvl+10,cx+160,base_-10],fill=(110,190,250))
        scaled_text(im,W/2,290,'En pocos SEGUNDOS…',105,WHITE,s=p)
        if lt>1.5: scaled_text(im,W/2,cy-10,'-70%',200,YEL,s=pop((lt-1.5)/0.3),rot=-6,stroke=14)
        scaled_text(im,W/2,1460,'del agua',90,WHITE,s=pop((lt-1.8)/0.3))
    elif k==4:
        ang=math.sin(t*24)*25
        dog(im,W/2,cy+260,1.5,rot=ang); drops(d,W/2,cy+260,t,16)
        for q in range(3):
            r=380+q*30; d.arc([W/2-r,cy+260-r*0.7,W/2+r,cy+260+r*0.7],200+q*10,330+q*10,fill=WHITE,width=8)
        scaled_text(im,W/2,290,'Su PIEL SUELTA',120,WHITE,s=p)
        if lt>2.0: scaled_text(im,W/2,1460,'¡Como una centrífuga!',95,YEL,s=pop((lt-2.0)/0.3),rot=-3)
    elif k==5:
        mouse(d,250,cy+300+math.sin(t*50)*10,1.3)
        cat(im,W/2+10,cy+260,0.9+0.0*t); 
        dog(im,W-230,cy+250,1.0,rot=math.sin(t*12)*10)
        scaled_text(im,250,cy+470,'¡Rapidísimo!',60,YEL,s=pop((lt-0.5)/0.3))
        scaled_text(im,W-230,cy+470,'más lento',60,WHITE,s=pop((lt-0.8)/0.3))
        scaled_text(im,W/2,290,'Más PEQUEÑO',125,WHITE,s=p)
        scaled_text(im,W/2,420,'= más RÁPIDO',115,YEL,s=pop((lt-0.3)/0.3))
    elif k==6:
        bx,by=W/2,cy+260; lvl=1-0.85*ease(lt/2.5)
        d.rounded_rectangle([bx-220,by-120,bx+200,by+120],radius=30,outline=WHITE,width=14); d.rectangle([bx+200,by-50,bx+240,by+50],fill=WHITE)
        col=(90,200,90) if lvl>0.5 else (RED if lvl<0.3 else YEL)
        d.rectangle([bx-200,by-100,bx-200+380*lvl,by+100],fill=col)
        scaled_text(im,W/2,290,'Secarse al aire',110,WHITE,s=p)
        scaled_text(im,W/2,1460,'¡Gasta mucha ENERGÍA!',95,YEL,s=pop((lt-1.0)/0.3),rot=-3)
    elif k==7:
        dog(im,W/2,cy+300,1.3,rot=math.sin(t*20)*8); drops(d,W/2,cy+300,t,10)
        scaled_text(im,W/2,290,'No es contra ti…',105,WHITE,s=p)
        if lt>1.0: scaled_text(im,W/2,520,'¡Es pura FÍSICA!',130,YEL,s=pop((lt-1.0)/0.3),rot=-5)
    elif k==8:
        b_=math.sin(t*8)*20
        d.rounded_rectangle([W/2-330,cy-40+b_,W/2+330,cy+380+b_],radius=80,fill=WHITE)
        d.polygon([(W/2-150,cy+370+b_),(W/2-260,cy+520+b_),(W/2-20,cy+370+b_)],fill=WHITE)
        dog(im,W/2,cy+170+b_,0.9,rot=math.sin(t*30)*10); drops(d,W/2,cy+170+b_,t,8,180)
        scaled_text(im,W/2,300,'¿Te moja siempre?',115,YEL,s=p,rot=-3)
        scaled_text(im,W/2,1470,'¡Comenta!',130,WHITE,s=pop((lt-1.0)/0.3))
    else:
        if lt<0.8: scaled_text(im,W/2,cy+150,'MAÑANA',190,YEL,s=pop(lt/0.3),rot=-5,stroke=14)
        else:
            ll=lt-0.8; cx,cyy=W/2,cy+260
            d.ellipse([cx-300,cyy-300,cx+300,cyy+300],fill=WHITE,outline=NAVY,width=14)
            d.polygon([(cx,cyy-190),(cx-40,cyy),(cx+40,cyy)],fill=RED); d.polygon([(cx,cyy+190),(cx-40,cyy),(cx+40,cyy)],fill=NAVY)
            d.text((cx,cyy-245),'N',font=F(70),fill=RED,anchor='mm')
            dog(im,cx+330,cyy+260,0.8,rot=-90*ease(ll/0.8)+90)
            scaled_text(im,W/2,300,'¿Los perros se alinean',95,WHITE,s=pop(ll/0.3))
            scaled_text(im,W/2,420,'al NORTE?',125,YEL,s=pop((ll-0.25)/0.3))
            scaled_text(im,W/2,1500,'@HuellitasCuriosasTV',80,WHITE,s=pop((ll-0.8)/0.3))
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
