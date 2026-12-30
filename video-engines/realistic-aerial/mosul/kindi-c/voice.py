# يقص الكلام: آخر إعادة صحيحة من كل جملة. استعمال: python3 voice.py <تسجيل 48k mono> <مسار master.py>
import re,json,wave,sys,numpy as np
s=open(sys.argv[2]).read();exec(s[:s.index("src=open('voiceW.py')")])
S=dict(A1=(.96,3.58),A2=(3.98,5.26),A3=(5.92,6.42),B1=(12.12,13.06),B2=(13.46,15.5),C1=(16.0,16.48),C2=(16.86,19.24),C3=(19.72,20.96),D1=(21.84,24.16),E1=(26.16,26.78),E2=(27.28,29.64),E3=(30.12,31.1),E4=(31.46,33.02),E5=(33.34,35.54),F1=(36.78,37.52),F2=(38.26,41.58),G1=(42.56,44.04),G2=(44.38,45.92),G3=(46.4,48.58),G4=(49.06,51.16),G5=(51.64,52.68),G6=(53.12,53.66),H1=(54.68,55.64),H2=(56.1,57.26),H3=(57.56,59.6),I1=(70.52,71.76),I2=(72.1,72.98),I3=(73.36,74.74),J1=(75.3,76.42))
gap=dict(A1=.2,A2=.34,A3=.5,B1=.2,B2=.42,C1=.28,C2=.22,C3=.48,D1=.48,E1=.22,E2=.3,E3=.2,E4=.2,E5=.48,F1=.22,F2=.5,G1=.24,G2=.28,G3=.4,G4=.32,G5=.16,G6=.5,H1=.24,H2=.2,H3=.5,I1=.2,I2=.24,I3=.38,J1=0)
PI,PO=.05,.1;t=.12;T={};q=int(.012*sr);x=rd(sys.argv[1]);sg=[(a-PI,b+PO) for a,b in S.values()];z=chain(x,sg);z*=.09/np.sqrt(np.mean(z[np.abs(z)>.01]**2));o=0;pl=[]
for k,(a,b) in zip(S,sg):
    n=int(b*sr)-int(a*sr);w=z[o:o+n].copy();o+=n;w[:q]*=np.linspace(0,1,q);w[-3*q:]*=np.linspace(1,0,3*q);T[k]=round(t+PI,3);pl.append((t,w));t+=S[k][1]-S[k][0]+PI+PO+gap[k]-.08
T['R1']=round(t+.5,3);T['R2']=round(T['R1']+1.68,3);T['R3']=round(T['R2']+1.34,3);end=round(T['R3']+2.6,2);y=np.zeros(int(end*sr)+1)
for s0,w in pl:i=int(s0*sr);y[i:i+len(w)]+=w
wr('wZ.wav',y/np.abs(y).max()*.8)
h=sr//60;e=np.sqrt([(y[i*h:(i+1)*h]**2).mean() for i in range(len(y)//h)]);e=(e/np.percentile(e[e>.005],92)).clip(0,1)**.7
body=T['R1']-.75;json.dump(dict(body=body,daoud=dict(end=end,body=body,T=T,env=[round(float(v),3) for v in e])),open('tl.json','w'));print(T,end)
