import re,json,wave,numpy as np,sys
s=open('master2.py').read();exec(s[:s.index("src=open('voiceW.py')")])
sr=48000
S=dict(A=(2.41,6.09),B=(7.43,9.11),C1=(9.45,11.76),C2=(12.11,13.37),D=(14.34,17.57),E1=(18.02,19.87),E2=(20.47,22.01),F=(26.56,27.22),G1=(27.63,29.76),G2=(30.14,30.79),H1=(31.20,33.83),H2=(34.25,34.99),M=(46.50,49.89))
ED=dict(R1=(61.43,62.72),R2=(63.32,64.39),R3=(64.97,66.53))
gap=dict(A=.36,B=.1,C1=.05,C2=.42,D=.42,E1=.1,E2=.42,F=.22,G1=.08,G2=.44,H1=.08,H2=.44,M=.6,R1=.1,R2=.1,R3=0)
PI,PO=.05,.12;t=.12;T={};pl=[];q=int(.015*sr)
for path,D in(('den/RX_DFN3.wav',S),('den/R0_DFN3.wav',ED)):
    x=rd(path);sg=[(a-PI,b+PO) for a,b in D.values()];z=chain(x,sg);z*=.09/np.sqrt(np.mean(z[np.abs(z)>.01]**2));o=0
    for k,(a,b) in zip(D,sg):
        n=int(b*sr)-int(a*sr);w=z[o:o+n].copy();o+=n;w[:q]*=np.linspace(0,1,q);w[-3*q:]*=np.linspace(1,0,3*q);T[k]=round(t+PI,3);pl.append((t,w));t+=D[k][1]-D[k][0]+PI+PO+gap[k]-.08
end=round(t+1.4,2);y=np.zeros(int(end*sr)+1)
for s0,w in pl:i=int(s0*sr);y[i:i+len(w)]+=w
wr('wP.wav',y/np.abs(y).max()*.8)
h=sr//60;e=np.sqrt([(y[i*h:(i+1)*h]**2).mean() for i in range(len(y)//h)]);e=(e/np.percentile(e,95)).clip(0,1)**.7
body=T['R1']-.75;json.dump(dict(body=body,daoud=dict(end=end,body=body,T=T,env=[round(float(v),3) for v in e])),open('../p/tl.json','w'));print(T,end)
