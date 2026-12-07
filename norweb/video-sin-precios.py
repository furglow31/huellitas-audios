from PIL import Image, ImageDraw, ImageFont
import math, subprocess, sys
W,H,FPS=1080,1920,30; DUR=81.5
TEAL=(15,76,92); DTEAL=(9,48,58); COR=(255,107,87); OFF=(247,245,240); INK=(20,23,26); YEL=(255,205,80)
FD='/home/claude/norweb/fonts/'
_c={}
def F(sz,w=700,face='SpaceGrotesk.ttf'):
    k=(sz,w,face)
    if k not in _c:
        f=ImageFont.truetype(FD+face,sz)
        try: f.set_variation_by_axes([w])
        except Exception: pass
        _c[k]=f
    return _c[k]
def ease(x): x=max(0,min(1,x)); return 1-(1-x)**3
def pop(x):
    x=max(0,min(1,x)); c=1.7; return 1+(c+1)*(x-1)**3+c*(x-1)**2
IMG0={k:Image.open('/home/claude/norweb/'+v).convert('RGB') for k,v in dict(hero='hero-1920x1080.png',ba='before-after-1080x1350.png',pr='process-1080x1350.png',of='offer-1080x1350.png',de='demos-1080x1350.png',lo='logo-512.png').items()}
IMG=dict(IMG0); IMG['hero']=IMG0['hero'].crop((1060,200,1860,940)); IMG['ba']=IMG0['ba'].crop((0,0,1080,1215))
_de=IMG0['de'].copy(); _bg=_de.getpixel((12,182)); ImageDraw.Draw(_de).rectangle([0,158,1080,210],fill=_bg); IMG['de']=_de
segs=[(0.0, 1.79), (2.28, 4.62), (5.06, 8.23), (8.87, 12.34), (12.69, 14.05), (14.63, 16.87), (17.3, 20.73), (21.13, 23.06), (23.65, 26.35), (26.73, 33.87), (34.21, 35.97), (36.27, 37.19), (37.56, 39.9), (40.48, 42.45), (42.89, 50.16), (50.69, 52.0), (52.37, 52.72), (53.17, 59.47), (60.15, 63.39), (63.78, 65.61), (66.04, 71.02), (71.64, 73.65), (74.03, 77.57), (78.13, 80.7)]
TXT=['Your business has no website?', "Then, for Google, you don't exist.", "And if Google can't find you… your customers can't either.", 'Every day, people search Google for exactly what you sell,', 'and they find your competitors.', "Having only Facebook isn't enough.", "And a website nobody registers with Google doesn't work either:", "it's like having a shop with no sign.", 'We build you a complete, professional page:', 'your services or your menu, your photos, your hours, your location on a map… and a direct contact button —', 'call, WhatsApp, Telegram,', 'whichever you prefer —', 'so customers can reach you in one tap.', 'And we put it on Google for real:', 'we register it, we request its indexing, and we set up your business profile, so when people search for you… they find you.', 'And keeping it up to date?', 'Easy:', 'we update it for you, and you can also make simple changes yourself, whenever you want, with your own access.', "Every business is different, so we don't charge a flat rate.", 'First we build you a free demo —', 'then we send you a custom quote, with the full cost before we start. No obligation.', 'Message us for your free demo and quote —', 'and this December, restaurants get their digital menu free.', 'Find us at norwebstudio.com.']
words=[]
for (a,b),t in zip(segs,TXT):
    ws=t.split(); tot=sum(len(w)+1 for w in ws); x=a
    for w in ws: d=(b-a)*(len(w)+1)/tot; words.append((x,x+d,w)); x+=d
chunks=[]
for (a,b) in segs:
    ws=[w for w in words if w[0]>=a-1e-6 and w[1]<=b+1e-6]
    for k in range(0,len(ws),3): chunks.append(ws[k:k+3])
BEATS=[(0, 8.6, 'txt', "Not on Google? You don't exist", COR), (8.6, 20.9, 'ba', 'They find your competitors', COR), (20.9, 40.2, 'de', 'A complete, professional website', YEL), (40.2, 50.4, 'hero', 'On Google — for real', YEL), (50.4, 59.8, 'lo', 'We keep it updated for you', YEL), (59.8, 71.3, 'de', 'Free demo first · Custom quote', YEL), (71.3, 99, 'cta', '', COR)]
def wrap(d,t,f,maxw):
    ws=t.split(); L=[]; c=''
    for w in ws:
        tt=(c+' '+w).strip()
        if d.textlength(tt,font=f)<=maxw: c=tt
        else: L.append(c); c=w
    L.append(c); return L
def title(im,t,col,s,y=300):
    if s<0.02: return
    f=F(84); d0=ImageDraw.Draw(im); L=wrap(d0,t,f,960)
    lh=92; tw=1040; th=lh*len(L)+40
    lay=Image.new('RGBA',(tw,th),(0,0,0,0)); d=ImageDraw.Draw(lay)
    for j,l in enumerate(L): d.text((tw/2,20+lh*j+lh/2),l,font=f,fill=col,anchor='mm')
    lay=lay.resize((max(1,int(tw*s)),max(1,int(th*s))),Image.BICUBIC)
    im.alpha_composite(lay,(int(W/2-lay.width/2),int(y-lay.height/2)))
def frame(t):
    im=Image.new('RGBA',(W,H),TEAL+(255,)); d=ImageDraw.Draw(im)
    for k in range(-3,14):
        x=k*180+(t*60)%180; d.polygon([(x,0),(x+70,0),(x+70-600,H),(x-600,H)],fill=(18,84,101,255))
    for a,b,key,tx,col in BEATS:
        if a<=t<b: break
    lt=t-a
    if key=='cta':
        lo=IMG['lo'].resize((380,380)); s=pop(lt/0.35)
        if s>0.02:
            l2=lo.resize((max(1,int(380*s)),max(1,int(380*s)))); im.paste(l2,(int(W/2-l2.width/2),int(820-l2.height/2)))
        title(im,'Free demo + quote',OFF,pop((lt-0.1)/0.3),y=360)
        s2=pop((lt-0.5)/0.3)
        if s2>0.02:
            bw=int(900*s2); d.rounded_rectangle([W/2-bw/2,1140,W/2+bw/2,1290],radius=75,fill=COR)
            if s2>0.6: d.text((W/2,1215),'norwebstudio.com',font=F(72),fill=INK,anchor='mm')
        if lt>2.6:
            d.rounded_rectangle([W/2-430,1360,W/2+430,1500],radius=30,fill=DTEAL)
            d.text((W/2,1405),'December only:',font=F(46,500,'Inter.ttf'),fill=YEL,anchor='mm')
            d.text((W/2,1462),'Free digital menu for restaurants',font=F(46,600,'Inter.ttf'),fill=OFF,anchor='mm')
    elif key=='txt':
        title(im,'No website?',OFF,pop(lt/0.35),y=640)
        title(im,tx,col,pop((lt-2.2)/0.35),y=1000)
    elif key=='lo':
        s=pop(lt/0.35); lo=IMG['lo']
        if s>0.02:
            l2=lo.resize((max(1,int(520*s)),max(1,int(520*s)))); im.paste(l2,(int(W/2-l2.width/2),int(900-l2.height/2)))
        title(im,tx,col,pop((lt-0.15)/0.3))
        if lt>0.8: d.text((W/2,1300),'NorWeb Studio',font=F(80),fill=OFF,anchor='mm')
    else:
        src=IMG[key]; z=1+0.05*min(1,lt/4)
        maxw,maxh=960,1080
        r=min(maxw/src.width,maxh/src.height)*z
        sl=ease(lt/0.4); off=int((1-sl)*500)
        img=src.resize((int(src.width*r),int(src.height*r)),Image.BICUBIC)
        x=int(W/2-img.width/2)+off; y=int(980-img.height/2)
        sh=Image.new('RGBA',(img.width+40,img.height+40),(0,0,0,0)); ImageDraw.Draw(sh).rounded_rectangle([20,30,img.width+20,img.height+30],radius=30,fill=(0,0,0,90))
        im.alpha_composite(sh,(x-20,y-20))
        m=Image.new('L',img.size,0); ImageDraw.Draw(m).rounded_rectangle([0,0,img.width,img.height],radius=28,fill=255)
        im.paste(img,(x,y),m)
        title(im,tx,col,pop(lt/0.35),y=260)
    d.rounded_rectangle([W/2-230,30,W/2+230,110],radius=40,fill=DTEAL); d.text((W/2,70),'NorWeb Studio',font=F(46),fill=OFF,anchor='mm')
    cur=None
    for ch in chunks:
        if ch[0][0]-0.05<=t<ch[-1][1]+0.15: cur=ch
    if cur:
        f=F(70,600,'Inter.ttf'); sp=d.textlength(' ',font=f)
        tw=sum(d.textlength(w[2],font=f) for w in cur)+sp*(len(cur)-1)
        if tw>990: f=F(56,600,'Inter.ttf'); sp=d.textlength(' ',font=f); tw=sum(d.textlength(w[2],font=f) for w in cur)+sp*(len(cur)-1)
        x=W/2-tw/2; y=1720
        d.rounded_rectangle([x-34,y-62,x+tw+34,y+62],radius=30,fill=DTEAL)
        for a,b,w in cur:
            d.text((x,y),w,font=f,fill=YEL if a<=t<b+0.1 else OFF,anchor='lm'); x+=d.textlength(w,font=f)+sp
    return im.convert('RGB')
if len(sys.argv)>1:
    from PIL import Image as I
    fr=[frame(float(x)).resize((216,384)) for x in sys.argv[1:]]
    s=I.new('RGB',(216*len(fr),384)); [s.paste(f,(i*216,0)) for i,f in enumerate(fr)]; s.save('sheet.png'); sys.exit()
p=subprocess.Popen(['ffmpeg','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-preset','veryfast','-crf','20','-pix_fmt','yuv420p','video2.mp4'],stdin=subprocess.PIPE)
for k in range(int(DUR*FPS)): p.stdin.write(frame(k/FPS).tobytes())
p.stdin.close(); p.wait()
