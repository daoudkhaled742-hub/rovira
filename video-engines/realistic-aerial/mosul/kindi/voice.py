# يقص الكلام: آخر إعادة صحيحة من كل جملة بدون غلطات وسكتات. استعمال: python3 voice.py <تسجيل 48k mono> <مسار master.py>
import re,json,wave,sys,numpy as np
s=open(sys.argv[2]).read();exec(s[:s.index("src=open('voiceW.py')")])
S=dict(A1=(2.66,3.98),A2=(4.17,6.40),B1=(7.15,9.28),B2=(9.83,10.98),C=(12.18,15.32),D1=(16.16,18.18),D2=(19.39,20.91),E1=(28.68,29.11),E2=(30.16,31.04),E3=(31.51,32.37),
 F=(32.91,35.52),G=(35.99,39.60),H=(40.27,42.70),I=(43.17,46.49),J1=(48.69,49.64),J2=(50.15,50.87),J3=(51.29,52.27),K=(52.80,54.46),L1=(54.89,55.52),L2=(56.10,57.86),L3=(58.13,59.48),M=(60.04,62.52),N=(63.29,65.28))
gap=dict(A1=.18,A2=.38,B1=.16,B2=.36,C=.4,D1=.3,D2=.45,E1=.12,E2=.2,E3=.4,F=.34,G=.34,H=.3,I=.42,J1=.24,J2=.1,J3=.28,K=.42,L1=.18,L2=.16,L3=.42,M=.3,N=0)
PI,PO=.05,.1;t=.12;T={};q=int(.012*sr);x=rd(sys.argv[1]);sg=[(a-PI,b+PO) for a,b in S.values()];z=chain(x,sg);z*=.09/np.sqrt(np.mean(z[np.abs(z)>.01]**2));o=0;pl=[]
for k,(a,b) in zip(S,sg):
    n=int(b*sr)-int(a*sr);w=z[o:o+n].copy();o+=n;w[:q]*=np.linspace(0,1,q);w[-3*q:]*=np.linspace(1,0,3*q);T[k]=round(t+PI,3);pl.append((t,w));t+=S[k][1]-S[k][0]+PI+PO+gap[k]-.08
T['R1']=round(t+.5,3);T['R2']=round(T['R1']+1.68,3);T['R3']=round(T['R2']+1.34,3);end=round(T['R3']+2.6,2);y=np.zeros(int(end*sr)+1)
for s0,w in pl:i=int(s0*sr);y[i:i+len(w)]+=w
wr('wZ.wav',y/np.abs(y).max()*.8)
h=sr//60;e=np.sqrt([(y[i*h:(i+1)*h]**2).mean() for i in range(len(y)//h)]);e=(e/np.percentile(e[e>.005],92)).clip(0,1)**.7
body=T['R1']-.75;json.dump(dict(body=body,daoud=dict(end=end,body=body,T=T,env=[round(float(v),3) for v in e])),open('tl.json','w'));print(T,end)
