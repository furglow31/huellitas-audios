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
