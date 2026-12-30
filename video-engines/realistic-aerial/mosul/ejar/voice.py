# يقص الكلام: آخر إعادة صحيحة من كل جملة. استعمال: python3 voice.py <تسجيل 48k mono> <مسار master.py>
import re,json,wave,sys,numpy as np
s=open(sys.argv[2]).read();exec(s[:s.index("src=open('voiceW.py')")])
S=dict(A1=(4.08,6.66),A2=(7.12,8.04),B1=(8.56,12.0),B2=(12.62,14.72),B3=(21.42,23.42),C1=(24.22,27.58),C2=(28.12,30.22),D1=(43.86,46.86),E1=(47.52,49.96),E2=(50.4,51.22),F1=(52.08,52.58),F2=(52.94,56.34),G1=(60.32,63.58),G2=(63.98,64.92),G3=(65.36,66.0),G4=(66.74,68.94),H1=(69.78,70.66),H2=(71.06,72.52))
gap=dict(A1=.3,A2=.38,B1=.3,B2=.42,B3=.55,C1=.3,C2=.5,D1=.45,E1=.2,E2=.45,F1=.2,F2=.45,G1=.18,G2=.36,G3=.1,G4=.45,H1=.2,H2=0)
PI,PO=.05,.1;t=.12;T={};q=int(.012*sr);x=rd(sys.argv[1]);sg=[(a-PI,b+PO) for a,b in S.values()];z=chain(x,sg);z*=.09/np.sqrt(np.mean(z[np.abs(z)>.01]**2));o=0;pl=[]
for k,(a,b) in zip(S,sg):
    n=int(b*sr)-int(a*sr);w=z[o:o+n].copy();o+=n;w[:q]*=np.linspace(0,1,q);w[-3*q:]*=np.linspace(1,0,3*q);T[k]=round(t+PI,3);pl.append((t,w));t+=S[k][1]-S[k][0]+PI+PO+gap[k]-.08
T['R1']=round(t+.5,3);T['R2']=round(T['R1']+1.68,3);T['R3']=round(T['R2']+1.34,3);end=round(T['R3']+2.6,2);y=np.zeros(int(end*sr)+1)
for s0,w in pl:i=int(s0*sr);y[i:i+len(w)]+=w
wr('wZ.wav',y/np.abs(y).max()*.8)
h=sr//60;e=np.sqrt([(y[i*h:(i+1)*h]**2).mean() for i in range(len(y)//h)]);e=(e/np.percentile(e[e>.005],92)).clip(0,1)**.7
body=T['R1']-.75;json.dump(dict(body=body,daoud=dict(end=end,body=body,T=T,env=[round(float(v),3) for v in e])),open('tl.json','w'));print(T,end)
