import numpy as np,wave,json,sys
TL=json.load(open('tl.json'))['daoud'];T=TL['T'];inv=lambda q:q
sr=44100;D=TL['end'];n=int(sr*D);rg=np.random.default_rng(3)
M=np.zeros((n,2));F=np.zeros((n,2))
def put(B,x,t,g=1,p=0):
    i=int(t*sr); 
    if i<0:x=x[-i:];i=0
    x=x[:max(0,n-i)];B[i:i+len(x),0]+=x*g*(1-max(p,0));B[i:i+len(x),1]+=x*g*(1+min(p,0))
def tt(d):return np.arange(int(d*sr))/sr
hz=lambda m:440*2**((m-69)/12)
def pluck(m,d=1.6):
    t=tt(d);f=hz(m);return (np.sin(2*np.pi*f*t)*np.exp(-t*3.6)+.28*np.sin(2*np.pi*f*3.93*t)*np.exp(-t*14)+.12*np.sin(2*np.pi*f*2*t)*np.exp(-t*6))*np.minimum(t/.004,1)
def pad(ms,d):
    t=tt(d);x=sum(np.sin(2*np.pi*hz(m)*(1+c)*t+k)*(.5 if c else 1) for k,m in enumerate(ms) for c in(0,.0022,-.002));return x/len(ms)*np.sin(np.pi*np.clip(t/d,0,1))**.6
def lp(x,k):
    X=np.fft.rfft(x);f=np.fft.rfftfreq(len(x),1/sr);return np.fft.irfft(X/(1+(f/k)**4)**.5,len(x))
def bp(x,a,b):
    X=np.fft.rfft(x);f=np.fft.rfftfreq(len(x),1/sr);return np.fft.irfft(X/(1+(f/b)**4)/(1+(a/np.maximum(f,1))**4),len(x))
def paper(t,g=.5,d=.3):
    t=inv(t)
    q=tt(d);x=bp(rg.normal(size=len(q)),900,6500)*np.sin(np.pi*q/d)**1.5*(1+.6*np.abs(lp(rg.normal(size=len(q)),60))*8);put(F,x/np.abs(x).max(),t,g*.3,rg.uniform(-.4,.4))
    q=tt(.09);put(F,(np.sin(2*np.pi*170*q)*np.exp(-q*60)+.3*bp(rg.normal(size=len(q)),1500,6000)*np.exp(-q*90)),t+.2,g*.5)
def tap(t,g=.5):
    t=inv(t)
    q=tt(.16);put(F,np.sin(2*np.pi*(420*q-600*q*q))*np.exp(-q*38)+.5*bp(rg.normal(size=len(q)),1500,7000)*np.exp(-q*120),t,g)
def whoosh(t,d=1.2,g=.25):
    t=inv(t)
    q=tt(d);x=bp(rg.normal(size=len(q)),250,1500)*np.sin(np.pi*q/d)**2;put(F,x/np.abs(x).max(),t,g)
def boom(t,g=.6):
    t=inv(t)
    q=tt(1.6);put(F,np.sin(2*np.pi*(42*q+8*(1-np.exp(-q*18))))*np.exp(-q*3),t,g)

G=lambda k,o=0:T[k]+o
TS=T['D1']+1.93
EV=[('A1',.5),('A2',.02),('A3',.02),('A4',.02),('A4',.35),('B1',.02),('B1',.7),('B2',0),('B3',.4),('B4',.02),('B4',1.0),('C1',.02),('C2',.1),('C3',.02),('C4',.02),('C4',1.75),('D1',.05),('D1',.95),('D1',1.95),('D2',.02),('E1',.05),('E3',.02),('E3',.35),('E4',.02),('E4',.7),('E6',.02),('E7',.02),('F1',.02),('F1',.45),('F2',.02),('F2',.95),('F3',.02),('F4',.62),('G1',.02),('G2',.02),('H1',.02),('H1',.75),('R1',-.2),('R1',.45),('R2',0)]
for k,o in EV:paper(G(k,o),.4)
for x in[G('A2',-.4),G('A4',-.4),G('B1',-.4),G('B2',-.4),G('B3',-.4),G('C1',-.45),G('C3',-.4),G('C4',-.4),G('D1',-.4),TS-.35,G('D2',-.4),G('E1',-.4),G('E2',.3),G('E4',-.4),G('E6',-.4),G('E7',-.4),G('F1',-.4),G('F2',-.4),G('F3',-.4),G('G1',-.4),G('G2',-.4),G('H1',-.4),G('R1',-.8)]:whoosh(x,1.0)
boom(0,.6);boom(G('A2',0),.45);boom(G('B4',1.0),.5);boom(G('C1',0),.5);boom(G('C2',.1),.55);boom(G('E1',0),.4);boom(G('F1',.45),.5);boom(G('G2',0),.5);boom(G('R1',-.2),.5)
def ding(t,g=.15,m=81):
    put(F,pluck(m,1.0)+.6*pluck(m+7,1.0),t,g)
for x in[G('B1',.2),G('B4',.8),G('C3',.2),G('C4',.15),G('E2',.6),G('E3',.4),G('F4',.7)]:ding(x)
for i in range(4):ding(G('D1',.2+i*.17),.1,[72,76,79,84][i]);ding(G('D1',1.05+i*.17),.1,[74,77,81,86][i])
for i in range(6):ding(G('E6',.2+i*.13),.09,[72,74,76,79,81,84][i])
for i in range(9):tap(TS+.2+i*.07,.2)
for i in range(16):tap(G('A4',.2)+i*.09,.12*rg.uniform(.5,1))
for i in range(28):tap(G('F4',-.2)+i*.06,.1)
for i,o in enumerate([.12,.62,1.2]):tap(G('F2',o),.7);boom(G('F2',o),.35)
for i in range(4):tap(G('H1',.1+i*.2),.4)
w=wave.open('sfx.wav','wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(sr);w.writeframes((np.tanh(F*.8)*32000).astype('<i2').tobytes())
