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
EV=[('A2',.02),('A2',.75),('A3',.02),('A4',.02),('B1',.05),('B1',.95),('B2',.45),('C1',.05),('C1',1.0),('C2',.12),('C2',.62),('C2',1.05),('D1',.05),('D1',1.0),('D2',.05),('E1',.3),('E1',1.05),('E2',.05),('E2',.5),('F1',.02),('F2',.02),('F3',.02),('F3',.35),('G1',.05),('G1',.75),('G2',.05),('G2',1.1),('G3',.1),('G3',.25),('H1',.02),('H1',.9),('H2',.02),('H3',0),('I1',.02),('I2',.02),('I3',.02),('J1',.02),('R1',-.2),('R1',.45),('R2',0)]
for k,o in EV:paper(G(k,o),.4)
for x in[G(k,-.45) for k in('A3','B1','B2','C1','C2','D1','D2','E1','E2','F1','F2','F3','G1','G2','G3','H1','I1')]+[G('R1',-.8)]:whoosh(x,1.0)
boom(0,.8);boom(.9,.45);boom(G('A3'),.6);boom(G('B2',.4),.5);boom(G('F1'),.75);boom(G('F2',.65),.55);boom(G('G2',.9),.6);boom(G('G2',1.47),.6);boom(G('G3',.97),.6);boom(G('H3'),.6);boom(G('R1',-.2),.5)
q=tt(2.2);x=lp(rg.normal(size=len(q)),260)*np.exp(-q*1.5);put(F,x/np.abs(x).max(),0,.5)
whoosh(G('A2',.05),2.2,.4)
def ding(t,g=.15,m=81):
    put(F,pluck(m,1.0)+.6*pluck(m+7,1.0),t,g)
for x in[G('A2',1.6),G('D1',1.05),G('E1',1.05),G('H1',.9)]:ding(x)
for i in range(34):tap(G('A2',.1)+i*.05,.22*rg.uniform(.5,1))
for i in range(12):ding(G('B2',.35)+i*.09,.05,[72,74,76,79,81,84][i%6])
for i in range(8):tap(G('C1',.85+i*.09),.35)
tap(G('C1',.05),.6);tap(G('C1',.5),.6);tap(G('C1',1.7),.5)
for i in range(6):tap(G('D2',.4+i*.24),.35)
for i in range(15):tap(G('H2',.3+i*.03),.25);
for i in range(8):ding(G('H2',.32+i*.055),.025,96+i%3)
for i in range(3):ding(G('D1',.2+i*.1),.06,[88,91,93][i])
for k,o in(('I2',.1),('I3',.1),('I3',.7),('J1',.1)):tap(G(k,o),.4)
# ماي النهر
def water(a,b,g):
    q=tt(b-a);x=bp(rg.normal(size=len(q)),350,1500)*(1+.6*np.sin(q*2.1)+.3*np.sin(q*5.3))*np.minimum(1,np.minimum(q/.5,(q[-1]-q)/.5));put(F,x/np.abs(x).max(),a,g)
water(G('A2',1.2),G('A3'),.12);water(G('B1',-.1),G('B2'),.12);water(G('E1',-.1),G('F1'),.16);water(G('R1',-.4),D,.12)
w=wave.open('sfx.wav','wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(sr);w.writeframes((np.tanh(F*.8)*32000).astype('<i2').tobytes())
