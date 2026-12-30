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
EV=[('A1',.5),('A1',1.3),('A2',.02),('A3',.85),('A3',1.95),('B1',.05),('B1',1.05),('B2',.02),('B3',.05),('C1',.02),('C1',.85),('C2',.1),('C3',.75),('D1',.02),('D1',.85),('D2',.3),('D2',1.5),('E1',.02),('E2',.1),('E3',.2),('E3',1.42),('F1',.05),('F2',.05),('F3',.03),('G1',.02),('G2',.02),('G3',.05),('G3',1.72),('H1',.02),('H2',.02),('I1',.02),('I1',.95),('R1',-.2),('R1',.45),('R2',0)]
for k,o in EV:paper(G(k,o),.4)
for x in[G('A2',0),G('B1',-.35),G('B2',-.1),G('C1',-.4),G('C2',-.4),G('C3',-.1),G('D1',-.3),G('D2',1.0),G('D3',-.3),G('E2',-.3),G('E3',-.3),G('F1',-.35),G('G3',1.5),G('H1',-.35),G('H2',-.1),G('I1',-.35),G('R1',-.8)]:whoosh(x,1.2)
boom(0,.6);boom(G('A3',1.95),.55);boom(G('B3',.4),.5);boom(G('C2',.6),.4);boom(G('D2',1.95),.4);boom(G('H1',1.05),.6);boom(G('H2',.4),.55);boom(G('R1',-.2),.5)
def ding(t,g=.16,m=81):
    put(F,pluck(m,1.0)+.6*pluck(m+7,1.0),t,g)
for x in[G('C3',1.05),G('E2',.4),G('E3',.5),G('E3',1.75),G('G2',.1),G('G3',.95),G('G3',1.8)]:ding(x)
for i,o in enumerate([.15,.72,1.35]):ding(G('D3',o),.13,[74,77,81][i])
for i in range(4):ding(G('I1',.3+i*.27),.11,[74,77,79,81][i])
for i in range(40):tap(G('B1',.1)+i*.045,.08*rg.uniform(.4,1))
for i in range(12):tap(G('A3',.85)+i*.07,.12)
w=wave.open('sfx.wav','wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(sr);w.writeframes((np.tanh(F*.8)*32000).astype('<i2').tobytes())
