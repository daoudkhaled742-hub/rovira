import numpy as np,wave,json,subprocess
from scipy.signal import butter,sosfiltfilt
w=wave.open('voice_raw.wav');sr=w.getframerate();a=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(float)/32768
# energy gate -> keep speech, squeeze pauses
h=sr//100;n=len(a)//h;e=20*np.log10(np.sqrt((a[:n*h].reshape(n,h)**2).mean(1))+1e-9)
sp=e>-40
segs=[];i=0
while i<n:
  if sp[i]:
    j=i
    while j<n and (sp[j] or sp[j:j+12].any()): j+=1
    segs.append([max(0,i-4),min(n,j+6)]);i=j
  else: i+=1
out=[];mp=[];t=0;G=.10
for k,(s,f) in enumerate(segs):
  x=a[s*h:f*h].copy();m=int(.006*sr);x[:m]*=np.linspace(0,1,m);x[-m:]*=np.linspace(1,0,m)
  gap=s/100-(segs[k-1][1]/100 if k else 0)
  g=0 if k==0 else (.34 if gap>.5 else G)
  g=min(g,gap) if k else 0
  out.append(np.zeros(int(g*sr)));t+=int(g*sr)/sr;mp.append((s/100,f/100,t));out.append(x);t+=len(x)/sr
b=np.concatenate(out);wave_=wave.open('v_cut.wav','w');wave_.setparams((1,2,sr,0,'NONE',''));wave_.writeframes((np.clip(b,-1,1)*32767).astype(np.int16).tobytes());wave_.close()
def T(x):
  for s,f,t0 in mp:
    if x<s: return t0
    if x<=f: return t0+x-s
  return t
W=json.load(open('words.json'));N=[[x[0],round(T(x[1]),2),round(T(x[2]),2)] for x in W]
json.dump(N,open('words2.json','w'),ensure_ascii=False)
print(round(t,2),len(segs));print(' '.join(f"{i}:{x[0]}[{x[1]}]" for i,x in enumerate(N)))
print('segstarts',[round(m[2],2) for m in mp])
