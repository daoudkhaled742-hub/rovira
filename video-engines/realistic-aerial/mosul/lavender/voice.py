# يقص الكلام بدون سكتات وبدون إعادة "وآخر 30 ألف". استعمال: python3 voice.py <تسجيل 48k mono> <مسار master.py>
import re,json,wave,sys,numpy as np
s=open(sys.argv[2]).read();exec(s[:s.index("src=open('voiceW.py')")])
S=dict(A1=(3.46,4.80),A2=(5.41,6.63),A3=(7.01,7.64),A4=(8.28,9.56),B1=(9.96,11.64),B2=(12.14,13.14),B3=(14.0,17.1),B4=(17.84,20.92),C1=(21.36,22.27),C2=(24.49,26.18),C3=(26.49,28.5),C4=(29.05,31.93),D1=(33.03,35.81),D2=(36.32,37.29),E1=(37.72,38.35),E2=(38.75,39.70),E3=(40.18,41.13),E4=(41.69,43.26),E5=(43.75,44.32),E6=(44.81,45.93),E7=(46.08,47.91),F1=(48.42,50.28),F2=(50.93,52.74),F3=(55.95,57.1),F4=(57.5,59.35),G1=(60.44,61.94),G2=(62.37,63.6),H1=(64.66,66.23))
gap=dict(A1=.2,A2=.3,A3=.14,A4=.34,B1=.16,B2=.2,B3=.26,B4=.42,C1=.18,C2=.2,C3=.26,C4=.42,D1=.18,D2=.42,E1=.06,E2=.16,E3=.24,E4=.14,E5=.26,E6=.34,E7=.36,F1=.28,F2=.32,F3=.16,F4=.46,G1=.18,G2=.42,H1=0)
PI,PO=.05,.1;t=.12;T={};q=int(.012*sr);x=rd(sys.argv[1]);sg=[(a-PI,b+PO) for a,b in S.values()];z=chain(x,sg);z*=.09/np.sqrt(np.mean(z[np.abs(z)>.01]**2));o=0;pl=[]
for k,(a,b) in zip(S,sg):
    n=int(b*sr)-int(a*sr);w=z[o:o+n].copy();o+=n;w[:q]*=np.linspace(0,1,q);w[-3*q:]*=np.linspace(1,0,3*q);T[k]=round(t+PI,3);pl.append((t,w));t+=S[k][1]-S[k][0]+PI+PO+gap[k]-.08
T['R1']=round(t+.5,3);T['R2']=round(T['R1']+1.68,3);T['R3']=round(T['R2']+1.34,3);end=round(T['R3']+2.6,2);y=np.zeros(int(end*sr)+1)
for s0,w in pl:i=int(s0*sr);y[i:i+len(w)]+=w
wr('wZ.wav',y/np.abs(y).max()*.8)
h=sr//60;e=np.sqrt([(y[i*h:(i+1)*h]**2).mean() for i in range(len(y)//h)]);e=(e/np.percentile(e[e>.005],92)).clip(0,1)**.7
body=T['R1']-.75;json.dump(dict(body=body,daoud=dict(end=end,body=body,T=T,env=[round(float(v),3) for v in e])),open('tl.json','w'));print(T,end)
