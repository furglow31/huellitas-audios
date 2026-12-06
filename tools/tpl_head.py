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
