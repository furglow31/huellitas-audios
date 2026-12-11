import re,subprocess,sys,json
def segs(mp3):
    out=subprocess.run(['ffmpeg','-hide_banner','-i',mp3,'-af','silencedetect=n=-33dB:d=0.13','-f','null','-'],capture_output=True,text=True).stderr
    ss=[float(x) for x in re.findall(r'silence_start: ([\d.]+)',out)]; se=[float(x) for x in re.findall(r'silence_end: ([\d.]+)',out)]
    dur=float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',mp3],capture_output=True,text=True).stdout)
    starts=[0.0]+se; ends=ss+[dur]
    return list(zip(starts,ends)),dur
def lines_of(md):
    t=open(md).read().split('NARRACIÓN')[1].split('\n',1)[1].split('\n\n')[0]
    return [l.strip() for l in t.strip().split('\n') if l.strip()]
def align(mp3,md):
    S,dur=segs(mp3); L=lines_of(md)
    w=[len(l) for l in L]; tot=sum(w)
    # DP: assign contiguous groups of segments to lines, cost = sum (dur_i - expected_i)^2
    sd=[b-a for a,b in S]; spt=sum(sd)
    n,m=len(L),len(S)
    import functools
    INF=1e18
    best=[[INF]*(m+1) for _ in range(n+1)]; prv=[[0]*(m+1) for _ in range(n+1)]
    best[0][0]=0
    for i in range(1,n+1):
        exp=w[i-1]/tot*spt
        for j in range(1,m+1):
            acc=0
            for k in range(j-1,-1,-1):
                acc+=sd[k]
                if best[i-1][k]<INF:
                    import math
                    cps=len(L[i-1])/max(acc,0.01)
                    c=best[i-1][k]+(math.log(max(acc,0.01)/exp))**2*len(L[i-1])+(8 if cps>28 or cps<8 else 0)
                    if c<best[i][j]: best[i][j]=c; prv[i][j]=k
                if acc>exp*3+2: break
    res=[]; j=m
    for i in range(n,0,-1):
        k=prv[i][j]; res.append((S[k][0],S[j-1][1],L[i-1])); j=k
    return res[::-1],dur
if __name__=='__main__':
    r,d=align(sys.argv[1],sys.argv[2])
    for a,b,l in r: print(f"{a:6.2f} {b:6.2f} {len(l)/(b-a):5.1f}cps {l}")
    json.dump(r,open(sys.argv[3],'w'))
