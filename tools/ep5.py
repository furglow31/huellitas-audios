import math, subprocess, sys
from PIL import Image, ImageDraw
from base import *
DUR=43.2
segs=[(0,4.00),(4.38,4.71),(5.26,6.36),(6.71,10.00),(10.44,13.34),(13.87,18.16),(18.66,19.14),(19.53,22.09),(22.63,26.19),(26.50,28.36),(28.75,31.28),(31.72,34.19),(34.71,35.82),(36.21,37.51),(37.85,38.41),(38.84,41.59)]
TXT=["¡Tu gato se sube encima de ti… y empieza a amasar como si hiciera pan!","¿Por qué?","Todo empieza cuando es bebé.","Los gatitos amasan la panza de su mamá para que salga más leche.","Y ese recuerdo los hace sentir felices y tranquilos.","Por eso, un gato adulto amasa cuando está relajado… ¡a veces hasta babea!","Pero hay más:","los gatos tienen glándulas de olor entre los dedos.","Cuando amasan, dejan su olor… ¡y así marcan lo que es suyo!","Su cama, su cobija… ¡y tú!","Ah, y si clava las uñas, no lo regañes.","Ponle una cobija gruesita encima de tus piernas.","¿Tu gato hace pancitos?","Cuéntanos en los comentarios…","y mañana:","¿por qué tu perro patea el pasto después de hacer popó?"]
BEATS=[(0,4.2,0,OR),(4.2,6.5,1,PURP),(6.5,10.2,2,(60,120,70)),(10.2,13.6,3,RED),(13.6,18.4,4,BLUE),(18.4,26.3,5,NAVY),(26.3,28.6,6,OR),(28.6,34.4,7,(60,120,70)),(34.4,37.7,8,PURP),(37.7,99,9,OR)]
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
        hx,hy=W/2,cy+420
        d.rounded_rectangle([hx-330,hy-40,hx+330,hy+200],radius=90,fill=BLUE if bg!=BLUE else NAVY)
        cat(im,hx,hy-200,1.3); knead(d,hx,hy-30,1.6,t)
        bread=pop((lt-1.2)/0.3)
        if bread>0.05:
            bx,by=W-200,560; d.ellipse([bx-110*bread,by-70*bread,bx+110*bread,by+70*bread],fill=(220,160,80)); d.arc([bx-70*bread,by-40*bread,bx+70*bread,by+20*bread],200,340,fill=(170,110,50),width=8)
        scaled_text(im,W/2,300,'¡Hace PANCITOS!',125,WHITE,s=p,rot=-4)
    elif k==1:
        cat(im,W/2,cy+200,1.4)
        for q,(x,y) in enumerate([(200,560),(880,600),(160,1060),(920,1080)]): scaled_text(im,x,y+math.sin(t*6+q)*20,'?',150,YEL,s=pop((lt-0.15*q)/0.3))
        scaled_text(im,W/2,290,'¿Por qué?',130,WHITE,s=p)
        if lt>1.0: scaled_text(im,W/2,1450,'Todo empieza de BEBÉ',90,YEL,s=pop((lt-1.0)/0.3),rot=-3)
    elif k==2:
        cat(im,W/2-160,cy+150,1.3)
        for q in range(3):
            x=W/2+120+q*130-130; y=cy+430+((q%2)*20)
            cat(im,x,y,0.5*pop((lt-0.2-0.2*q)/0.3)); knead(d,x,y+70,0.45,t+q)
        for q in range(4):
            ph=(t*1.2+q/4)%1; d.ellipse([W/2+260-14,cy+120+ph*260-20,W/2+260+14,cy+120+ph*260+20],fill=WHITE)
        scaled_text(im,W/2,290,'Para que salga',100,WHITE,s=p)
        scaled_text(im,W/2,420,'más LECHE',125,YEL,s=pop((lt-0.3)/0.3),rot=-3)
    elif k==3:
        cat(im,W/2,cy+260,1.3)
        for q in range(5):
            ph=(t*0.6+q/5)%1; x=W/2+math.sin(q*2.1+t)*330; y=cy+400-ph*600
            sc=0.8*(1-ph)+0.3
            d.polygon([(x,y+60*sc),(x-70*sc,y-10*sc),(x-35*sc,y-55*sc),(x,y-25*sc),(x+35*sc,y-55*sc),(x+70*sc,y-10*sc)],fill=(255,110,140))
        scaled_text(im,W/2,290,'Felices y',110,WHITE,s=p)
        scaled_text(im,W/2,420,'TRANQUILOS',130,YEL,s=pop((lt-0.3)/0.3))
    elif k==4:
        cat(im,W/2,cy+200,1.5)
        d.rectangle([W/2-75,cy+110,W/2-30,cy+140],fill=(130,130,140)); d.rectangle([W/2+30,cy+110,W/2+75,cy+140],fill=(130,130,140))
        d.arc([W/2-75,cy+100,W/2-30,cy+140],20,160,fill=NAVY,width=6); d.arc([W/2+30,cy+100,W/2+75,cy+140],20,160,fill=NAVY,width=6)
        if lt>2.3:
            dy=((lt-2.3)*60)%120; d.ellipse([W/2+20,cy+220+dy,W/2+50,cy+265+dy],fill=(170,220,255))
            scaled_text(im,W/2,1450,'¡Hasta BABEA!',120,YEL,s=pop((lt-2.3)/0.3),rot=-4)
        scaled_text(im,W/2,290,'Súper RELAJADO',115,WHITE,s=p)
    elif k==5:
        px,py=W/2,cy+260; s_=1.4
        d.ellipse([px-150*s_,py-60*s_,px+150*s_,py+170*s_],fill=(130,130,140)); d.ellipse([px-90*s_,py+20*s_,px+90*s_,py+140*s_],fill=(240,170,185))
        for q,(dx,dy) in enumerate([(-110,-40),(-40,-80),(40,-80),(110,-40)]):
            x,y=px+dx*s_,py+dy*s_; d.ellipse([x-38*s_,y-45*s_,x+38*s_,y+45*s_],fill=(240,170,185))
            if lt>2.0:
                g=0.5+0.5*math.sin(t*6+q); r=55*s_+g*25
                d.ellipse([x-r,y-r,x+r,y+r],outline=YEL,width=6)
        scaled_text(im,W/2,290,'Glándulas de OLOR',96,WHITE,s=p)
        if lt>1.0: scaled_text(im,W/2,420,'entre los dedos',86,YEL,s=pop((lt-1.0)/0.3))
        if lt>4.4: scaled_text(im,W/2,1470,'¡Marca lo que es SUYO!',95,YEL,s=pop((lt-4.4)/0.3),rot=-3)
    elif k==6:
        labs=[('Su cama',260,cy+150),('Su cobija',W-260,cy+150),('¡Y TÚ!',W/2,cy+500)]
        for q,(lab,x,y) in enumerate(labs):
            sq=pop((lt-0.5*q)/0.3)
            if sq<0.05: continue
            if q==0: d.rounded_rectangle([x-150*sq,y-60*sq,x+150*sq,y+60*sq],radius=int(40*sq),fill=(150,90,200))
            elif q==1: d.rounded_rectangle([x-150*sq,y-80*sq,x+150*sq,y+80*sq],radius=int(20*sq),fill=(240,120,140))
            else:
                d.ellipse([x-80*sq,y-200*sq,x+80*sq,y-40*sq],fill=(240,200,170)); d.rounded_rectangle([x-120*sq,y-30*sq,x+120*sq,y+200*sq],radius=int(60*sq),fill=NAVY)
            scaled_text(im,x,y+(150 if q<2 else 290),lab,80 if q<2 else 120,YEL if q==2 else WHITE,s=sq)
        scaled_text(im,W/2,290,'Es MÍO 😼'.replace(' 😼',''),140,WHITE,s=p,rot=-3)
    elif k==7:
        if lt<2.7:
            cat(im,W/2,cy+200,1.4)
            for dx in (-60,0,60): d.polygon([(W/2+dx-12,cy+420),(W/2+dx+12,cy+420),(W/2+dx,cy+470)],fill=WHITE)
            scaled_text(im,W/2,290,'¿Clava las UÑAS?',115,WHITE,s=p)
            if lt>1.0: scaled_text(im,W/2,1460,'No lo regañes',100,YEL,s=pop((lt-1.0)/0.3))
        else:
            l2=lt-2.7
            d.rounded_rectangle([W/2-360,cy+380,W/2+360,cy+560],radius=60,fill=(240,120,140))
            for q in range(6): d.line([W/2-330+q*130,cy+400,W/2-330+q*130,cy+540],fill=(255,160,180),width=14)
            cat(im,W/2,cy+170,1.3); knead(d,W/2,cy+390,1.4,t)
            scaled_text(im,W/2,290,'Cobija GRUESITA',120,YEL,s=pop(l2/0.3),rot=-3)
    elif k==8:
        b_=math.sin(t*8)*20
        d.rounded_rectangle([W/2-330,cy-40+b_,W/2+330,cy+380+b_],radius=80,fill=WHITE)
        d.polygon([(W/2-150,cy+370+b_),(W/2-260,cy+520+b_),(W/2-20,cy+370+b_)],fill=WHITE)
        cat(im,W/2,cy+120+b_,0.8); knead(d,W/2,cy+250+b_,0.8,t)
        scaled_text(im,W/2,300,'¿Hace pancitos?',120,YEL,s=p,rot=-3)
        scaled_text(im,W/2,1470,'¡Comenta!',130,WHITE,s=pop((lt-1.0)/0.3))
    else:
        if lt<0.8: scaled_text(im,W/2,cy+150,'MAÑANA',190,YEL,s=pop(lt/0.3),rot=-5,stroke=14)
        else:
            ll=lt-0.8
            d.rectangle([0,cy+420,W,H],fill=(90,170,90))
            dog(im,W/2-60,cy+260,1.3,rot=-6)
            for q in range(10):
                ph=(t*1.5+q/10)%1; x=W/2+150+ph*380; y=cy+420-math.sin(ph*math.pi)*260
                d.polygon([(x,y),(x+14,y),(x+7,y-34)],fill=(60,140,60))
            scaled_text(im,W/2,300,'¿Por qué tu perro',105,WHITE,s=pop(ll/0.3))
            scaled_text(im,W/2,430,'PATEA el pasto?',115,YEL,s=pop((ll-0.25)/0.3))
            scaled_text(im,W/2,1420,'@HuellitasCuriosasTV',80,WHITE,s=pop((ll-0.8)/0.3))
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
