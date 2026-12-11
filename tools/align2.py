import sys, json, math, re, subprocess, numpy as np
sys.path.insert(0,'/tmp/ep'); import align as A
def env(mp3):
    raw=subprocess.run(['ffmpeg','-v','error','-i',mp3,'-ac','1','-ar','16000','-af','highpass=f=300,lowpass=f=3000','-f','s16le','-'],capture_output=True).stdout
    x=np.frombuffer(raw,np.int16).astype(np.float32)/32768
    hop=160; n=len(x)//hop; e=np.sqrt((x[:n*hop].reshape(n,hop)**2).mean(1))
    k=np.ones(5)/5; e=np.convolve(e,k,'same'); return e
def peaks(e,t0,t1):
    a,b=int(t0*100),int(t1*100); s=e[a:b]
    if len(s)<3: return 0
    thr=max(s.max()*0.25, np.median(s)*0.8); cnt=0; last=-99
    for i in range(1,len(s)-1):
        if s[i]>s[i-1] and s[i]>=s[i+1] and s[i]>thr and i-last>=9:
            # require dip
            cnt+=1; last=i
    return cnt
def syl(t):
    t=t.lower(); return max(1,len(re.findall(r'[aeiouáéíóúü]+',t)))
def align(mp3,md):
    S,dur=A.segs(mp3); L=A.lines_of(md); e=env(mp3)
    P=[peaks(e,a,b) for a,b in S]; Y=[syl(l) for l in L]
    ratio=sum(P)/sum(Y); n,m=len(L),len(S)
    INF=1e18; best=[[INF]*(m+1) for _ in range(n+1)]; prv=[[0]*(m+1) for _ in range(n+1)]; best[0][0]=0
    for i in range(1,n+1):
        exp=Y[i-1]*ratio
        for j in range(1,m+1):
            acc=0
            for k in range(j-1,-1,-1):
                acc+=P[k]
                if best[i-1][k]<INF:
                    c=best[i-1][k]+(math.log((acc+.5)/(exp+.5)))**2*Y[i-1]
                    if c<best[i][j]: best[i][j]=c; prv[i][j]=k
                if acc>exp*3+3: break
    res=[]; j=m
    for i in range(n,0,-1):
        k=prv[i][j]; res.append((S[k][0],S[j-1][1],L[i-1])); j=k
    return res[::-1],dur
if __name__=='__main__':
    r,d=align(sys.argv[1],sys.argv[2])
    for a,b,l in r: print(f"{a:6.2f} {b:6.2f} {len(l)/(b-a):5.1f}cps {l[:50]}")
    if len(sys.argv)>3: json.dump(r,open(sys.argv[3],'w'))
