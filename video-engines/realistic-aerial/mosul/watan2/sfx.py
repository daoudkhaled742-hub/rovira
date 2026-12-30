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
EV=[('A1',1.6),('A2',.02),('A3',.02),('A3',.75),('B1',.05),('B1',1.0),('B2',.05),('B2',.5),('C1',.05),('C2',.05),('C2',.95),('C3',.2),('D1',.05),('D2',.05),('D2',.95),('E1',.05),('E2',.05),('F1',.05),('G1',.05),('G1',1.5),('H1',.05),('I1',.05),('I1',.35),('I1',1.3),('I2',.05),('I2',.55),('J1',.0),('J2',.05),('J3',.05),('K1',.05),('K1',.5),('K2',.05),('L1',.05),('L1',.55),('R1',-.2),('R1',.45),('R2',0)]
for k,o in EV:paper(G(k,o),.4)
for x in[G('A3',-.35),G('B1',-.2),G('C1',-.2),G('D1',-.3),G('E1',0),G('F1',-.3),G('G1',1.2),G('H1',-.2),G('I1',-.2),G('L1',-.2),G('R1',-.8)]:whoosh(x,1.2)
boom(0,.6);boom(G('A3',.8),.5);boom(G('D2',1.0),.55);boom(G('G1',3.1),.5);boom(G('L1',.6),.55);boom(G('R1',-.2),.5)
def ding(t,g=.16,m=81):                                         # علامة صح
    put(F,pluck(m,1.0)+.6*pluck(m+7,1.0),t,g)
for x in[G('F1',.45),G('F2',.2),G('I2',.15),G('I2',.45),G('J3',.25),G('J3',.85),G('K1',.1)]:ding(x)
tap(G('G1',.62),.45);ding(G('G1',.72),.2,86)
for i in range(6):tap(.1+i*.31,.18)                              # يطلع لو ينرفض
for k,o in[('E2',.35),('E2',.65),('E2',.95)]:tap(G(k,o),.3)
q=tt(2.7);put(F,np.sin(2*np.pi*(210*q+14*q*q))*(.6+.4*np.sin(2*np.pi*9*q))*np.sin(np.pi*q/2.7),G('E1',.25),.07)  # الماسح
for i in range(60):tap(G('G1',1.3)+i*.045,.08*rg.uniform(.4,1))  # المتقدمين
for i,x in enumerate([G('H2'),G('H3',.05),G('H3',.75),G('H3',1.45),G('H3',2.1)]):ding(x+.1,.13,[74,76,77,79,81][i])
for i in range(24):tap(G('L1',.2)+i*.08,.08*rg.uniform(.5,1))
w=wave.open('sfx.wav','wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(sr);w.writeframes((np.tanh(F*.8)*32000).astype('<i2').tobytes())
