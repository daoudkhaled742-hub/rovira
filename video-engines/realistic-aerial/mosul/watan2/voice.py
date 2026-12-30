# يقص الكلام: آخر إعادة صحيحة من كل جملة بدون غلطات وسكتات. استعمال: python3 voice.py <تسجيل 48k mono> <مسار master.py>
import re,json,wave,sys,numpy as np
s=open(sys.argv[2]).read();exec(s[:s.index("src=open('voiceW.py')")])
S=dict(A1=(1.72,4.08),A2=(4.88,5.90),A3=(6.08,7.63),B1=(8.27,10.71),B2=(11.04,12.56),C1=(15.53,17.41),C3=(17.77,19.10),D1=(19.10,20.19),D2=(20.74,22.63),E1=(23.06,24.02),E2=(24.41,25.81),F1=(26.16,27.10),F2=(27.43,28.11),G1=(28.85,33.33),H1=(33.91,35.02),H2=(35.78,36.36),H3=(36.94,40.04),I1=(40.94,43.22),I2=(43.70,45.07),J1=(45.30,45.83),J2=(46.43,48.10),J3=(48.65,49.83),K1=(50.24,51.28),K2=(51.50,53.48),L1=(54.23,55.28),L2=(55.67,56.97))
gap=dict(A1=.32,A2=.18,A3=.42,B1=-.06,B2=.42,C1=.06,C3=.36,D1=.26,D2=.36,E1=.22,E2=.4,F1=.18,F2=.26,G1=.4,H1=.26,H2=.22,H3=.42,I1=.3,I2=.4,J1=.2,J2=.32,J3=.4,K1=.2,K2=.42,L1=.1,L2=0)
PI,PO=.05,.1;t=.12;T={};q=int(.012*sr);x=rd(sys.argv[1]);sg=[(a-PI,b+PO) for a,b in S.values()];z=chain(x,sg);z*=.09/np.sqrt(np.mean(z[np.abs(z)>.01]**2));o=0;pl=[]
for k,(a,b) in zip(S,sg):
    n=int(b*sr)-int(a*sr);w=z[o:o+n].copy();o+=n;w[:q]*=np.linspace(0,1,q);w[-3*q:]*=np.linspace(1,0,3*q);T[k]=round(t+PI,3);pl.append((t,w));t+=S[k][1]-S[k][0]+PI+PO+gap[k]-.08
T['C2']=round(T['C1']+.8,3);T['R1']=round(t+.5,3);T['R2']=round(T['R1']+1.68,3);T['R3']=round(T['R2']+1.34,3);end=round(T['R3']+2.6,2);y=np.zeros(int(end*sr)+1)
for s0,w in pl:i=int(s0*sr);y[i:i+len(w)]+=w
wr('wZ.wav',y/np.abs(y).max()*.8)
h=sr//60;e=np.sqrt([(y[i*h:(i+1)*h]**2).mean() for i in range(len(y)//h)]);e=(e/np.percentile(e[e>.005],92)).clip(0,1)**.7
body=T['R1']-.75;json.dump(dict(body=body,daoud=dict(end=end,body=body,T=T,env=[round(float(v),3) for v in e])),open('tl.json','w'));print(T,end)
