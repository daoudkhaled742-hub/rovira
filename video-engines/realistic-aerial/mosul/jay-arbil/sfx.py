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
EV=[('A2',.02),('A3',.02),('A3',1.35),('B1',.05),('B3',.02),('C1',.05),('C2',.05),('D1',.05),('D1',1.15),('D2',.05),('D2',1.0),('E1',.05),('E2',1.0),('F1',.02),('F1',1.5),('F2',.02),('F2',1.0),('F3',.02),('F3',.65),('G1',.05),('G2',1.15),('H1',.02),('H1',1.05),('H2',.1),('H2',1.0),('I1',.02),('I2',.02),('R1',-.2),('R1',.45),('R2',0)]
for k,o in EV:paper(G(k,o),.4)
paper(1.35,.4);paper(2.42,.4)
for x in[G(k,-.45) for k in('A2','B1','C1','D1','D2','E1','F1','F3','G1','H1','H2','I1')]+[G('R1',-.8)]:whoosh(x,1.0)
boom(0,.6);boom(G('A2'),.6);boom(G('B3',.1),.6);boom(G('E1'),.5);boom(G('G2',1.2),.65);boom(G('H2',1.55),.6);boom(G('R1',-.2),.5)
def ding(t,g=.15,m=81):put(F,pluck(m,1.0)+.6*pluck(m+7,1.0),t,g)
def road(a,b,g):
    q=tt(b-a);x=lp(rg.normal(size=len(q)),420)*(1+.25*np.sin(q*3))*np.minimum(1,np.minimum(q/.4,(q[-1]-q)/.5));put(F,x/np.abs(x).max(),a,g)
def horn(t,g=.07,f=420):
    q=tt(.26);x=sum(np.sin(2*np.pi*f*h*k*q)/k for h in(1,1.25) for k in(1,2,3,5))*np.minimum(1,np.minimum(q/.02,(q[-1]-q)/.05));put(F,lp(x,2200)/3,t,g,rg.uniform(-.6,.6))
def bell(t,d,g=.05):
    for i in range(int(d/.055)):put(F,pluck(93+(i%2)*4,.2),t+i*.055,g)
road(0,G('A2'),.22);road(G('D1',-.1),G('D2'),.13)
horn(G('D1',.35));horn(G('D1',.52),.06);horn(G('D1',1.9),.05,360)
for i in range(6):tap(G('D1',.7)+i*.13,.3)
bell(G('D1',1.5),.8)
for i in range(3):tap(G('A3',1.5)+i*.22+.12,.6);ding(G('A3',1.6)+i*.22,.07,[76,79,83][i])
for x in[G('D2',1.0),G('F3',.65),G('H2',1.0),G('A2',.1)]:ding(x)
for i in range(4):paper(G('E2',.05)+i*.44,.35)
for i in range(4):tap(G('E1',.95)+i*.46,.35)
tap(G('F1',.4),.5);tap(G('F1',.95),.5)
for i in range(9):tap(G('G2',.1)+i*.08,.14)
for x in(.3,.9,1.4,1.9):tap(G('H1',x),.4)
tap(G('H2',.5),.4);tap(G('H2',1.05),.4)
for k,o in(('I1',.4),('I1',.9),('I2',.15),('I2',.55)):tap(G(k,o),.4)
w=wave.open('sfx.wav','wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(sr);w.writeframes((np.tanh(F*.8)*32000).astype('<i2').tobytes())
