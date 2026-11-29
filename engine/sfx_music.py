import numpy as np, wave, json, sys, math
sys.argv=['x']
import render3 as R
SR=44100; N=int((R.TOTAL+0.5)*SR); out=np.zeros(N); rng=np.random.default_rng(3)
def add(sig,t,g):
    i=int(t*SR); e=min(N,i+len(sig)); out[i:e]+=g*sig[:e-i]
# music: soft plucked loop + light tabla + pad
def ks(freq,dur,decay=0.996):
    n=int(SR/freq); buf=rng.uniform(-1,1,n); L=int(SR*dur); y=np.zeros(L)
    for k in range(L): y[k]=buf[k%n]; buf[k%n]=decay*0.5*(buf[k%n]+buf[(k+1)%n])
    return y
base=146.83 # D3
f=lambda st: base*2**(st/12)
t=np.arange(N)/SR
for st,a in [(0,0.04),(7,0.028),(12,0.022)]:
    fr=f(st); out+=a*(np.sin(2*np.pi*fr*t)+0.35*np.sin(4*np.pi*fr*t))*(0.85+0.15*np.sin(2*np.pi*0.2*t))
bpm=98; beat=60/bpm; pat=[12,9,7,9,12,14,16,14,12,9,7,4,7,9,7,4]; cache={}
k=0; tt=0.4
while tt<R.TOTAL-1.5:
    s=pat[k%16]
    if k%8!=7:
        if s not in cache: cache[s]=ks(f(s)*2,1.0)
        add(cache[s],tt,0.16)
    L=int(0.25*SR); tl=np.arange(L)/SR
    th=(np.sin(2*np.pi*(120*np.exp(-tl*9)+55)*tl)*np.exp(-tl*13)*0.3) if k%4 in (0,2) else (np.sin(2*np.pi*560*tl)*np.exp(-tl*45)*0.09)
    add(th,tt,1.0); k+=1; tt+=beat/2
fade=np.ones(N); fl=int(SR*1.2); fade[:fl]=np.linspace(0,1,fl); fade[-int(SR*1.8):]=np.linspace(1,0,int(SR*1.8)); out*=fade
out=out/np.abs(out).max()*0.8
music=out.copy(); out[:]=0
# sfx
L=int(0.09*SR); tl=np.arange(L)/SR
popsig=np.sin(2*np.pi*(500+5000*tl)*tl)*np.exp(-tl*45)
W=int(0.28*SR); tw=np.arange(W)/SR
noise=rng.normal(0,1,W); noise=np.convolve(noise,np.ones(30)/30,'same'); whoosh=noise*np.sin(np.pi*tw/0.28)**2
C=R.CUT; ph=R.ph
pops=[C[4]+0.05,C[16]+0.05,ph(4,2),ph(4,3),C[6]+0.05,C[7]+0.05,C[11]+0.05,C[12]+0.05,C[13]+0.05,C[15]+0.05,ph(10,1)-0.2,ph(14,1),ph(24,2)+0.2,
      ph(6,1),ph(7,1),ph(19,3),ph(25,1),ph(25,1)+0.35,C[26]+0.05,C[26]+1.1,C[26]+2.15,C[28]+0.1,R.st(3)-0.05,ph(5,1)-0.1,max(ph(16,1),C[16]+2.0),max(ph(16,1),C[16]+2.0)+0.4]
pops+= [C[13]+0.3+k*0.45 for k in range(3)]
for p in pops: add(popsig,p,0.22)
for c in C[1:]: add(whoosh,max(0,c-0.12),0.05)
sfx=out.copy()
def wr(name,y):
    w=wave.open(name,'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(y,-1,1)*32767).astype(np.int16).tobytes()); w.close()
wr('music.wav',music); wr('sfx.wav',sfx); print('total',R.TOTAL,'pops',len(pops))
