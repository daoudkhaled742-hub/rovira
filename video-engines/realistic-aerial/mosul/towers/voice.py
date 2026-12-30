# يقص الكلام: ياخذ آخر إعادة صحيحة من كل جملة ويحذف الغلطات والسكتات. استعمال: python3 voice.py <تسجيل 48k mono> <مسار master.py>
import re,json,wave,sys,numpy as np
s=open(sys.argv[2]).read();exec(s[:s.index("src=open('voiceW.py')")])
S=dict(A1=(2.90,4.58),A2=(4.95,5.93),B1=(6.48,7.12),B2=(7.51,8.74),C=(9.65,11.36),D=(11.74,14.15),E1=(14.65,17.68),E2=(17.94,18.75),
 F=(30.89,33.83),G1=(34.46,35.92),G2=(36.10,38.0),H1=(39.02,40.43),H2=(40.86,42.70),I1=(43.44,46.87),I2=(47.40,49.21),
 J=(58.84,61.79),K1=(62.19,63.30),K2=(63.66,64.91),L=(65.49,67.37),M=(67.91,69.52),N1=(74.27,76.55),N2=(77.11,78.11),O1=(78.49,79.0),O2=(79.52,82.40))
gap=dict(A1=.1,A2=.34,B1=.12,B2=.4,C=.16,D=.34,E1=.08,E2=.4,F=.24,G1=.1,G2=.4,H1=.16,H2=.36,I1=.14,I2=.42,J=.34,K1=.1,K2=.26,L=.26,M=.42,N1=.02,N2=.46,O1=.1,O2=0)
PI,PO=.05,.1;t=.12;T={};q=int(.012*sr);x=rd(sys.argv[1]);sg=[(a-PI,b+PO) for a,b in S.values()];z=chain(x,sg);z*=.09/np.sqrt(np.mean(z[np.abs(z)>.01]**2));o=0;pl=[]
for k,(a,b) in zip(S,sg):
    n=int(b*sr)-int(a*sr);w=z[o:o+n].copy();o+=n;w[:q]*=np.linspace(0,1,q);w[-3*q:]*=np.linspace(1,0,3*q);T[k]=round(t+PI,3);pl.append((t,w));t+=S[k][1]-S[k][0]+PI+PO+gap[k]-.08
T['R1']=round(t+.5,3);T['R2']=round(T['R1']+1.48,3);T['R3']=round(T['R2']+1.25,3);end=round(T['R3']+2.9,2);y=np.zeros(int(end*sr)+1)
for s0,w in pl:i=int(s0*sr);y[i:i+len(w)]+=w
wr('wZ.wav',y/np.abs(y).max()*.8)
h=sr//60;e=np.sqrt([(y[i*h:(i+1)*h]**2).mean() for i in range(len(y)//h)]);e=(e/np.percentile(e[e>.005],92)).clip(0,1)**.7
body=T['R1']-.75;json.dump(dict(body=body,daoud=dict(end=end,body=body,T=T,env=[round(float(v),3) for v in e])),open('tl.json','w'));print(T,end)
