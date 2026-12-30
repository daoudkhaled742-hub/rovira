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
EV=[('A1',1.35),('A1',2.1),('A2',.02),('A3',0),('B1',.05),('B2',.9),('C1',.02),('C2',.02),('C2',.35),('C3',.02),('C3',.45),('D1',.1),('D1',.85),('E1',.1),('E2',.1),('E2',.75),('E3',.2),('E4',.55),('E5',.02),('E5',.35),('E5',1.02),('E5',1.64),('F1',.1),('F2',.9),('F2',2.3),('G1',.02),('G2',.02),('G2',.45),('G2',.7),('G3',.02),('G3',1.1),('G4',.02),('G4',1.3),('G5',.02),('G6',0),('H1',.02),('H2',.1),('H3',.02),('H3',1.55),('I1',.02),('I2',.05),('I3',.05),('J1',.02),('R1',-.2),('R1',.45),('R2',0)]
for k,o in EV:paper(G(k,o),.4)
for x in[G(k,-.45) for k in('A2','B1','C1','C3','D1','E1','E5','F1','G1','G2','G3','G4','G5','H1','H3','I1')]+[G('R1',-.8)]:whoosh(x,1.0)
boom(0,.6);boom(G('A3'),.6);boom(G('B1',.1),.5);boom(G('D1',.87),.6);boom(G('E2',.5),.4);boom(G('E4',.4),.5);boom(G('F2',2.35),.55);boom(G('G3',1.1),.4);boom(G('H3',1.56),.55);boom(G('R1',-.2),.5)
def ding(t,g=.15,m=81):
    put(F,pluck(m,1.0)+.6*pluck(m+7,1.0),t,g)
for x in[G('B2',.7),G('E2',.75),G('E4',.6),G('H3',1.6)]:ding(x)
for i in range(7):tap(G('A2',.05+i*.16),.5);ding(G('A2',.3+i*.16),.06,[72,74,76,79,81,84,86][i])
for i in range(24):tap(G('B1',.08)+i*.04,.15*rg.uniform(.5,1))
for i in range(30):tap(G('C3',.1)+i*.025,.2)
for i in range(7):tap(G('G3',.25+i*.17),.5)
for i,o in enumerate([.35,.95,1.3]):tap(G('H3',o),.45);ding(G('H3',o),.08,[74,77,81][i])
for i,o in enumerate([.3,.98,1.6]):ding(G('E5',o),.1,[74,77,81][i])
for k,o in(('I2',.15),('I3',.1),('I3',.75),('J1',.1)):tap(G(k,o),.4)
w=wave.open('sfx.wav','wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(sr);w.writeframes((np.tanh(F*.8)*32000).astype('<i2').tobytes())
