# يقص الكلام: آخر إعادة صحيحة من كل جملة. استعمال: python3 voice.py <تسجيل 48k mono> <مسار master.py>
import re,json,wave,sys,numpy as np
s=open(sys.argv[2]).read();exec(s[:s.index("src=open('voiceW.py')")])
S=dict(A1=(4.42,7.68),A2=(8.3,9.08),A3=(9.36,11.84),B1=(12.7,13.22),B2=(13.56,14.9),B3=(15.94,16.84),C1=(17.24,18.02),C2=(18.24,19.42),D1=(24.64,27.38),D2=(28.14,30.48),E1=(31.36,31.88),E2=(32.32,34.06),F1=(36.96,39.66),F2=(40.12,42.32),F3=(42.66,44.16),G1=(45.24,45.98),G2=(46.38,48.42),H1=(53.52,55.92),H2=(56.36,58.48),I1=(59.02,60.02),I2=(60.44,61.7))
gap=dict(A1=.4,A2=.22,A3=.5,B1=.24,B2=.3,B3=.32,C1=.2,C2=.46,D1=.34,D2=.5,E1=.24,E2=.5,F1=.3,F2=.26,F3=.5,G1=.24,G2=.46,H1=.3,H2=.5,I1=.22,I2=0)
PI,PO=.05,.1;t=.12;T={};q=int(.012*sr);x=rd(sys.argv[1]);sg=[(a-PI,b+PO) for a,b in S.values()];z=chain(x,sg);z*=.09/np.sqrt(np.mean(z[np.abs(z)>.01]**2));o=0;pl=[]
for k,(a,b) in zip(S,sg):
    n=int(b*sr)-int(a*sr);w=z[o:o+n].copy();o+=n;w[:q]*=np.linspace(0,1,q);w[-3*q:]*=np.linspace(1,0,3*q);T[k]=round(t+PI,3);pl.append((t,w));t+=S[k][1]-S[k][0]+PI+PO+gap[k]-.08
T['R1']=round(t+.5,3);T['R2']=round(T['R1']+1.68,3);T['R3']=round(T['R2']+1.34,3);end=round(T['R3']+2.6,2);y=np.zeros(int(end*sr)+1)
for s0,w in pl:i=int(s0*sr);y[i:i+len(w)]+=w
wr('wZ.wav',y/np.abs(y).max()*.8)
h=sr//60;e=np.sqrt([(y[i*h:(i+1)*h]**2).mean() for i in range(len(y)//h)]);e=(e/np.percentile(e[e>.005],92)).clip(0,1)**.7
body=T['R1']-.75;json.dump(dict(body=body,daoud=dict(end=end,body=body,T=T,env=[round(float(v),3) for v in e])),open('tl.json','w'));print(T,end)
