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
EV=[('A1',.02),('A1',1.75),('A2',.02),('B1',.05),('B1',2.0),('B2',.02),('B2',.95),('B3',.02),('B3',.62),('C1',.3),('C1',1.24),('C1',2.4),('C2',.02),('C2',.95),('D1',.02),('D1',1.7),('E1',.02),('E2',.02),('F1',.02),('F2',.65),('F2',2.1),('G1',.02),('G1',1.9),('G1',2.35),('G2',.02),('G3',.02),('G4',1.2),('H1',.02),('H2',.02),('R1',-.2),('R1',.45),('R2',0)]
for k,o in EV:paper(G(k,o),.4)
for x in[1.25,G('A2',-.45),G('B2',-.45),G('B3',-.45),G('C1',-.45),G('C1',.85),G('C2',-.45),G('D1',-.45),G('E1',-.45),G('F1',-.45),G('G1',-.45),G('G2',-.45),G('G3',-.45),G('H1',-.45),G('R1',-.8)]:whoosh(x,1.0)
boom(0,.6);boom(G('B1',2.0),.45);boom(G('B2',.95),.6);boom(G('B3',.95),.6);boom(G('C2',.1),.35);boom(G('C2',.4),.35);boom(G('F2',1.95),.55);boom(G('G4',1.22),.6);boom(G('R1',-.2),.5)
def ding(t,g=.15,m=81):
    put(F,pluck(m,1.0)+.6*pluck(m+7,1.0),t,g)
for x in[G('B1',2.05),G('C2',.95),G('G2',.45),G('G4',1.25)]:ding(x)
for i in range(30):tap(G('B2',.2)+(i//6)*.2+(i%6)*.035,.28)
for i in range(6):tap(G('C1',.5+i*.13),.45);ding(G('C1',.5+i*.13),.07,[72,74,76,79,81,84][i])
for i in range(3):boom(G('D1',1.98+i*.2),.35);ding(G('D1',1.98+i*.2),.09,[74,77,81][i])
for i,o in enumerate([.55,1.15,1.4,1.65,1.95]):tap(G('E1',o),.45);ding(G('E1',o),.08,[72,74,76,79,84][i])
for i in range(14):tap(G('B3',.95)+i*.05,.2*rg.uniform(.4,1))
for o in[.4,1.7]:tap(G('B1',o),.5)
for i in range(4):tap(G('H1',.1+i*.3),.4)
w=wave.open('sfx.wav','wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(sr);w.writeframes((np.tanh(F*.8)*32000).astype('<i2').tobytes())
