#!/bin/bash
set -e
EP=$1; R=/home/claude/huellitas-audios/videos; D=$R/ep-$EP; W=/tmp/ep/$EP; mkdir -p $W; cd $W
python3 - "$EP" <<'PY'
import json,sys,textwrap,random
ep=sys.argv[1]; al=json.load(open(f'/tmp/ep/{ep}.json')); dur=al[-1][1]+0.4
def wrap(s):
    L=textwrap.wrap(s,24)
    if len(L)<=2: return "\\N".join(L)
    h=len(s)//2; i=s.rfind(' ',0,h+4) if s.rfind(' ',0,h+4)>0 else h
    return s[:i].strip()+"\\N"+s[i:].strip()
ev=[]
for k,(a,b,l) in enumerate(al):
    parts=[l]
    if len(l)>46:
        words=l.split(); acc=[];parts=[]
        tot=len(l); cur=''
        for w in words:
            if len(cur)+len(w)+1>len(l)/2+6 and cur and len(parts)==0: parts.append(cur.strip()); cur=''
            cur+=' '+w
        parts.append(cur.strip())
    tl=sum(len(p) for p in parts); t=a
    for p in parts:
        d=(b-a)*len(p)/tl; ev.append((t,t+d,p)); t+=d
def ts(s): return f"0:{int(s//60):02d}:{s%60:05.2f}"
hdr=open('/tmp/tb/subs.ass').read().split('[Events]')[0]
out=[]
for i,(a,b,p) in enumerate(ev):
    nx=ev[i+1][0] if i+1<len(ev) else 99
    e=min(max(b+0.25,a+0.6),nx-0.02)
    out.append(f"Dialogue: 0,{ts(a)},{ts(e)},Sub,,0,0,0,,{{\\pos(540,975)\\fscx80\\fscy80\\t(0,120,\\fscx100\\fscy100)}}{wrap(p)}")
open('subs.ass','w').write(hdr+"[Events]\nFormat: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text\n"+"\n".join(out)+"\n")
# toby plan: groups of ~2 lines
R='/home/claude/huellitas-audios/videos'
import glob
clips=[glob.glob(R+'/ep-norte/*toby-'+n+'*')[0] for n in ['sorprendido','saluda','senala','risa']]+[glob.glob(R+'/toby-fijo/*rojo-'+n+'*')[0] for n in ['guina','senala','saluda']]
order=[0,1,2,4,3,5,0,6,2,3,4,1,5,0,3,2,6,4,1,3]
bounds=[0.0]+[al[k][0] for k in range(2,len(al),2)]+[dur]
rnd=random.Random(ep); plan=[]
for i in range(len(bounds)-1):
    d=bounds[i+1]-bounds[i]; f=clips[order[i%len(order)]]; o=round(rnd.uniform(0,max(0,9.8-d)),2)
    plan.append(f"{f}|{o}|{d:.3f}|{i%3==2 and 1 or 0}")
open('plan.txt','w').write("\n".join(plan)+"\n"); open('dur.txt','w').write(f"{dur:.2f}")
PY
DUR=$(cat dur.txt)
python3 /tmp/ep/ep.py $EP | ffmpeg -nostdin -v error -y -f rawvideo -pix_fmt bgra -s 1080x960 -r 30 -i - -c:v libx264 -preset veryfast -crf 18 -pix_fmt yuv420p top.mp4
rm -f b*.mp4 bl.txt; i=0
while IFS='|' read f o d fl; do i=$((i+1)); vf="scale=1080:1920,crop=1080:960:0:560,fps=30"; [ "$fl" = 1 ] && vf="hflip,$vf"
 if awk "BEGIN{exit !($o+$d>10)}"; then vf="loop=-1:300:0,$vf"; fi
 ffmpeg -nostdin -v error -y -ss $o -i "$f" -t $d -vf "$vf" -an -c:v libx264 -preset veryfast -crf 18 -pix_fmt yuv420p b$i.mp4; echo "file 'b$i.mp4'" >> bl.txt; done < plan.txt
ffmpeg -nostdin -v error -y -f concat -safe 0 -i bl.txt -c copy bottom.mp4
OUT="$2"
ffmpeg -nostdin -v error -y -i top.mp4 -i bottom.mp4 -i $D/narracion-ep-$EP.mp3 -stream_loop -1 -i /home/claude/huellitas-audios/tools/music.wav -filter_complex "
[1:v]tpad=stop_mode=clone:stop_duration=2[bt];
[0:v][bt]vstack=2,drawbox=x=0:y=954:w=1080:h=12:color=0xFFD23F:t=fill,subtitles=subs.ass:fontsdir=/root/.fonts[v];
[3:a]volume=0.10,atrim=0:$DUR[m];[2:a]apad=pad_dur=0.5[n];[n][m]amix=inputs=2:duration=first:normalize=0,afade=t=out:st=$(python3 -c "print($DUR-0.5)"):d=0.5[a]" -map "[v]" -map "[a]" -t $DUR -c:v libx264 -preset veryfast -crf 19 -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart "$OUT"
ffprobe -v error -show_entries format=duration -of csv=p=0 "$OUT"
