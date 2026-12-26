import re,json,wave,numpy as np,sys
s=open('master2.py').read();exec(s[:s.index("src=open('voiceW.py')")])
sr=48000
S=dict(A=(.17,3.04),B=(3.77,7.67),C1=(8.27,9.42),C2=(9.95,11.15),E=(11.73,15.53),F=(16.19,18.31),G=(20.79,22.31),H1=(23.41,26.77),H2=(27.23,29.14),H3=(33.98,36.35),J=(46.0,47.83),K=(48.33,49.85))
ED=dict(R1=(61.43,62.72),R2=(63.32,64.39),R3=(64.97,66.53))
gap=dict(A=.36,B=.14,C1=.36,C2=.3,E=.2,F=.36,G=.36,H1=.22,H2=.26,H3=.42,J=.2,K=.6,R1=.1,R2=.1,R3=0)
PI,PO=.05,.12;t=.12;T={};pl=[];q=int(.015*sr)
for path,D in(('den/RY_DFN3.wav',S),('den/R0_DFN3.wav',ED)):
    x=rd(path);sg=[(a-PI,b+PO) for a,b in D.values()];z=chain(x,sg);z*=.09/np.sqrt(np.mean(z[np.abs(z)>.01]**2));o=0
    for k,(a,b) in zip(D,sg):
        n=int(b*sr)-int(a*sr);w=z[o:o+n].copy();o+=n;w[:q]*=np.linspace(0,1,q);w[-3*q:]*=np.linspace(1,0,3*q);T[k]=round(t+PI,3);pl.append((t,w));t+=D[k][1]-D[k][0]+PI+PO+gap[k]-.08
end=round(t+1.4,2);y=np.zeros(int(end*sr)+1)
for s0,w in pl:i=int(s0*sr);y[i:i+len(w)]+=w
wr('wZ.wav',y/np.abs(y).max()*.8)
h=sr//60;e=np.sqrt([(y[i*h:(i+1)*h]**2).mean() for i in range(len(y)//h)]);e=(e/np.percentile(e,95)).clip(0,1)**.7
body=T['R1']-.75;json.dump(dict(body=body,daoud=dict(end=end,body=body,T=T,env=[round(float(v),3) for v in e])),open('../z/tl.json','w'));print(T,end)
