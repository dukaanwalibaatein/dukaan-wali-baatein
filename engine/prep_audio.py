import subprocess, numpy as np, json, wave
SR=44100
raw=subprocess.run(["ffmpeg","-loglevel","error","-i","anvi_raw.mp3","-ac","1","-ar",str(SR),"-f","f32le","-"],capture_output=True).stdout
a=np.frombuffer(raw,np.float32).copy()
hop=SR//100; n=len(a)//hop
rms=np.array([np.sqrt(np.mean(a[i*hop:(i+1)*hop]**2)) for i in range(n)])
th=rms.max()*0.02
sil=[]; st=-1
for k in range(n):
    if rms[k]<th:
        if st<0: st=k
    else:
        if st>=0 and k-st>=18: sil.append((st,k))
        st=-1
if st>=0: sil.append((st,n))
# build: keep speech, cap gaps
out=[]; prev=0; segs=[]  # (orig_start, orig_end, new_start)
lead=int(0.25*SR); out.append(np.zeros(lead,np.float32)); cur=lead
first_speech=sil[0][1] if sil and sil[0][0]==0 else 0
for (s,e) in sil:
    s_, e_ = s*hop, e*hop
    if s_<=prev: prev=max(prev,e_); continue
    seg=a[prev:s_]; segs.append((prev/SR, s_/SR, cur/SR)); out.append(seg); cur+=len(seg)
    gap=(e-s)/100
    keep=0.5 if gap>=0.8 else min(gap,0.28)
    if e_>=len(a)-hop: keep=0
    g=int(keep*SR); out.append(np.zeros(g,np.float32)); cur+=g; prev=e_
if prev<len(a):
    seg=a[prev:]; segs.append((prev/SR,len(a)/SR,cur/SR)); out.append(seg); cur+=len(seg)
y=np.concatenate(out)
w=wave.open("tight.wav","wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(y,-1,1)*32767).astype(np.int16).tobytes()); w.close()
TEMPO=1.10
subprocess.run(["ffmpeg","-y","-loglevel","error","-i","tight.wav","-af",f"atempo={TEMPO}","narration.wav"],check=True)
json.dump({"segs":segs,"tempo":TEMPO,"len_tight":len(y)/SR},open("segmap.json","w"))
d=float(subprocess.run(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0","narration.wav"],capture_output=True,text=True).stdout)
print("orig",len(a)/SR,"tight",round(len(y)/SR,2),"final",round(d,2),"segments",len(segs))
