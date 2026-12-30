# يقص الكلام: آخر إعادة صحيحة من كل جملة. استعمال: python3 voice.py <تسجيل 48k mono> <مسار master.py>
import re,json,wave,sys,numpy as np
s=open(sys.argv[2]).read();exec(s[:s.index("src=open('voiceW.py')")])
S=dict(A1=(1.76,3.08),A2=(3.88,5.6),A3=(6.24,7.22),A4=(7.66,8.8),B1=(9.48,11.32),B2=(11.98,13.98),C1=(14.5,16.72),C2=(17.16,18.82),D1=(19.34,20.98),D2=(21.52,22.22),D3=(22.44,23.14),E1=(26.96,29.16),E2=(30.16,31.82),F1=(32.52,33.18),F2=(33.68,34.92),F3=(36.02,36.94),G1=(37.42,39.18),G2=(39.54,41.86),G3=(42.14,43.48),H1=(44.38,46.46),H2=(47.06,47.8),H3=(48.16,49.18),I1=(49.58,49.96),I2=(50.4,51.02),I3=(51.38,52.14),J1=(52.86,53.92))
gap=dict(A1=.34,A2=.42,A3=.2,A4=.5,B1=.26,B2=.42,C1=.24,C2=.48,D1=.34,D2=.16,D3=.5,E1=.3,E2=.5,F1=.26,F2=.26,F3=.5,G1=.28,G2=.22,G3=.5,H1=.38,H2=.24,H3=.46,I1=.2,I2=.24,I3=.38,J1=0)
PI,PO=.05,.1;t=.12;T={};q=int(.012*sr);x=rd(sys.argv[1]);sg=[(a-PI,b+PO) for a,b in S.values()];z=chain(x,sg);z*=.09/np.sqrt(np.mean(z[np.abs(z)>.01]**2));o=0;pl=[]
for k,(a,b) in zip(S,sg):
    n=int(b*sr)-int(a*sr);w=z[o:o+n].copy();o+=n;w[:q]*=np.linspace(0,1,q);w[-3*q:]*=np.linspace(1,0,3*q);T[k]=round(t+PI,3);pl.append((t,w));t+=S[k][1]-S[k][0]+PI+PO+gap[k]-.08
T['R1']=round(t+.5,3);T['R2']=round(T['R1']+1.68,3);T['R3']=round(T['R2']+1.34,3);end=round(T['R3']+2.6,2);y=np.zeros(int(end*sr)+1)
for s0,w in pl:i=int(s0*sr);y[i:i+len(w)]+=w
wr('wZ.wav',y/np.abs(y).max()*.8)
h=sr//60;e=np.sqrt([(y[i*h:(i+1)*h]**2).mean() for i in range(len(y)//h)]);e=(e/np.percentile(e[e>.005],92)).clip(0,1)**.7
body=T['R1']-.75;json.dump(dict(body=body,daoud=dict(end=end,body=body,T=T,env=[round(float(v),3) for v in e])),open('tl.json','w'));print(T,end)
