# يقص الكلام: آخر إعادة صحيحة من كل جملة بدون غلطات وسكتات. استعمال: python3 voice.py <تسجيل 48k mono> <مسار master.py>
import re,json,wave,sys,numpy as np
s=open(sys.argv[2]).read();exec(s[:s.index("src=open('voiceW.py')")])
S=dict(A1=(2.91,4.78),A2=(5.22,5.92),A3=(6.17,9.55),B1=(10.51,12.78),B2=(13.33,14.24),B3=(14.54,16.21),C1=(17.55,20.08),C2=(20.69,22.37),C3=(23.02,25.40),D1=(26.21,27.85),D2=(28.76,31.81),D3=(32.33,34.44),E1=(38.12,39.11),E2=(39.55,40.80),E3=(41.30,44.02),F1=(47.40,48.63),F2=(49.04,50.09),F3=(50.38,51.75),G1=(52.65,53.67),G2=(53.85,54.49),G3=(54.80,57.31),H1=(66.98,67.92),H2=(68.52,69.36),I1=(69.78,71.67))
gap=dict(A1=.3,A2=.1,A3=.42,B1=.2,B2=.1,B3=.42,C1=.28,C2=.32,C3=.44,D1=.32,D2=.26,D3=.42,E1=.06,E2=.2,E3=.44,F1=.16,F2=.14,F3=.42,G1=.1,G2=.18,G3=.42,H1=.18,H2=.4,I1=0)
PI,PO=.05,.1;t=.12;T={};q=int(.012*sr);x=rd(sys.argv[1]);sg=[(a-PI,b+PO) for a,b in S.values()];z=chain(x,sg);z*=.09/np.sqrt(np.mean(z[np.abs(z)>.01]**2));o=0;pl=[]
for k,(a,b) in zip(S,sg):
    n=int(b*sr)-int(a*sr);w=z[o:o+n].copy();o+=n;w[:q]*=np.linspace(0,1,q);w[-3*q:]*=np.linspace(1,0,3*q);T[k]=round(t+PI,3);pl.append((t,w));t+=S[k][1]-S[k][0]+PI+PO+gap[k]-.08
T['R1']=round(t+.5,3);T['R2']=round(T['R1']+1.68,3);T['R3']=round(T['R2']+1.34,3);end=round(T['R3']+2.6,2);y=np.zeros(int(end*sr)+1)
for s0,w in pl:i=int(s0*sr);y[i:i+len(w)]+=w
wr('wZ.wav',y/np.abs(y).max()*.8)
h=sr//60;e=np.sqrt([(y[i*h:(i+1)*h]**2).mean() for i in range(len(y)//h)]);e=(e/np.percentile(e[e>.005],92)).clip(0,1)**.7
body=T['R1']-.75;json.dump(dict(body=body,daoud=dict(end=end,body=body,T=T,env=[round(float(v),3) for v in e])),open('tl.json','w'));print(T,end)
