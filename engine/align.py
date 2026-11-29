import json, re
from sentences import S, D
m=json.load(open('segmap.json')); T=m['tempo']
segs=[(ns/T,(ns+(e-s))/T) for s,e,ns in m['segs'] if (e-s)/T>0.05]
# phrases
phr=[]  # (sentence index, text)
for si,d in enumerate(D):
    parts=[p for p in re.split(r'(?<=[…,।?])', d) if p.strip()]
    for p in parts: phr.append((si,p))
def L(p): return len(re.sub(r'[\s…।,?!\-]','',p))
rate=sum(b-a for a,b in segs)/sum(L(p) for _,p in phr)
NP,NS=len(phr),len(segs)
INF=1e18
from functools import lru_cache
import sys; sys.setrecursionlimit(10000)
best={}
# dp[i][j] = min cost aligning first i phrases to first j segments
dp=[[INF]*(NS+1) for _ in range(NP+1)]; bk=[[None]*(NS+1) for _ in range(NP+1)]
dp[0][0]=0
for i in range(NP+1):
    for j in range(NS+1):
        if dp[i][j]>=INF: continue
        for dp_ in (1,2,3):      # phrases grouped
            for ds in (1,2,3):   # segments grouped
                if dp_>1 and ds>1: continue
                i2,j2=i+dp_,j+ds
                if i2>NP or j2>NS: continue
                if dp_>1 and len({phr[k][0] for k in range(i,i2)})>1 and dp_>2: continue
                chars=sum(L(phr[k][1]) for k in range(i,i2))
                dur=segs[j2-1][1]-segs[j][0]
                exp=chars*rate
                c=(dur-exp)**2/(0.3+exp) + 0.15*(dp_-1+ds-1)
                if dp[i][j]+c<dp[i2][j2]:
                    dp[i2][j2]=dp[i][j]+c; bk[i2][j2]=(i,j)
i,j=NP,NS; groups=[]
while (i,j)!=(0,0):
    pi,pj=bk[i][j]; groups.append((pi,i,pj,j)); i,j=pi,pj
groups.reverse()
# phrase times
ptime=[None]*NP
for pi,i2,sj,j2 in groups:
    a,b=segs[sj][0],segs[j2-1][1]
    chars=[L(phr[k][1]) for k in range(pi,i2)]; tot=sum(chars); t=a
    for k,cc in zip(range(pi,i2),chars):
        d=(b-a)*cc/tot; ptime[k]=(t,t+d); t+=d
out=[]
for si in range(len(D)):
    ks=[k for k in range(NP) if phr[k][0]==si]
    out.append({"i":si,"start":round(ptime[ks[0]][0],3),"end":round(ptime[ks[-1]][1],3),"rom":S[si][0],
                "phr":[(round(ptime[k][0],2),round(ptime[k][1],2)) for k in ks]})
json.dump(out,open('timing.json','w'),ensure_ascii=False)
for o in out: print(o['i'],o['start'],o['end'],len(o['phr']),o['rom'][:50])
print('phrases',NP,'segments',NS,'cost',round(dp[NP][NS],2))
