# يقص الكلام: آخر إعادة صحيحة من كل جملة بدون غلطات وسكتات. استعمال: python3 voice.py <تسجيل 48k mono> <مسار master.py>
import re,json,wave,sys,numpy as np
s=open(sys.argv[2]).read();exec(s[:s.index("src=open('voiceW.py')")])
S=dict(A1=(1.67,4.03),A2=(4.87,5.88),B1=(6.91,8.90),B2=(9.28,10.41),C1=(11.24,12.01),C2=(12.28,13.21),C3=(13.56,15.39),D=(16.18,19.01),E=(19.83,20.99),
 F=(38.58,40.75),G=(41.96,46.46),H1=(47.14,48.57),H2=(48.89,50.09),I=(55.49,57.78),J=(58.47,60.92),K1=(61.99,63.93),K2=(64.37,68.49),L1=(69.33,70.37),L2=(70.83,72.45))
gap=dict(A1=.22,A2=.4,B1=.16,B2=.32,C1=.1,C2=.14,C3=.36,D=.34,E=.36,F=.28,G=.36,H1=.1,H2=.44,I=.3,J=.42,K1=.22,K2=.42,L1=.2,L2=0)
PI,PO=.05,.1;t=.12;T={};q=int(.012*sr);x=rd(sys.argv[1]);sg=[(a-PI,b+PO) for a,b in S.values()];z=chain(x,sg);z*=.09/np.sqrt(np.mean(z[np.abs(z)>.01]**2));o=0;pl=[]
for k,(a,b) in zip(S,sg):
    n=int(b*sr)-int(a*sr);w=z[o:o+n].copy();o+=n;w[:q]*=np.linspace(0,1,q);w[-3*q:]*=np.linspace(1,0,3*q);T[k]=round(t+PI,3);pl.append((t,w));t+=S[k][1]-S[k][0]+PI+PO+gap[k]-.08
T['R1']=round(t+.5,3);T['R2']=round(T['R1']+1.68,3);T['R3']=round(T['R2']+1.34,3);end=round(T['R3']+2.6,2);y=np.zeros(int(end*sr)+1)
for s0,w in pl:i=int(s0*sr);y[i:i+len(w)]+=w
wr('wZ.wav',y/np.abs(y).max()*.8)
h=sr//60;e=np.sqrt([(y[i*h:(i+1)*h]**2).mean() for i in range(len(y)//h)]);e=(e/np.percentile(e[e>.005],92)).clip(0,1)**.7
body=T['R1']-.75;json.dump(dict(body=body,daoud=dict(end=end,body=body,T=T,env=[round(float(v),3) for v in e])),open('tl.json','w'));print(T,end)
