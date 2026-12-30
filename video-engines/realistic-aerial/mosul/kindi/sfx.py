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
EV=[('A1',.02),('A2',.02),('A2',.85),('B1',.05),('B1',.6),('B2',.05),('C',.05),('C',1.2),('C',1.45),('C',2.0),('C',2.5),('D1',.1),('D1',.75),('D2',.05),('D2',.3),('E2',.02),('E3',.02),('F',.05),('F',1.3),('G',1.0),('G',1.95),('G',2.75),('H',.05),('H',.95),('I',.4),('I',1.25),('I',2.3),('J1',.1),('J3',.02),('K',.3),('L1',.02),('L2',.05),('L2',.75),('L3',.05),('M',.05),('M',.65),('N',.02),('N',.75),('R1',-.2),('R1',.45),('R2',0)]
for k,o in EV:paper(G(k,o),.4)
for x in[G('B1',.1),G('C',-.3),G('D1',-.2),G('E1',-.1),G('F',1.1),G('G',.2),G('I',-.3),G('J1',.1),G('L1',-.2),G('M',-.1),G('N',.2),G('R1',-.8)]:whoosh(x,1.2)
boom(0,.6);boom(G('D2',1.1),.55);boom(G('E3',.1),.4);boom(G('R1',-.2),.5)
for i in range(26):tap(G('C',1.35)+i*.055,.12*rg.uniform(.5,1))  # المحلات ترتفع
for i in range(14):tap(G('D1',.7)+i*.045,.1)                     # عداد السعر
for i in range(22):tap(G('D2',.2)+i*.043,.08+.006*i)
for i in range(24):tap(G('H',.5)+i*.05,.09*rg.uniform(.5,1))     # دبابيس الناس
for i in range(6):tap(G('M',.95)+i*.16,.2)
def traffic(a,b,g):                                              # شارع حي
    q=tt(b-a);x=bp(rg.normal(size=len(q)),90,650);x*=1+.5*np.sin(2*np.pi*.4*q);x*=np.clip(np.minimum(q,b-a-q)/.6,0,1);put(F,x/np.abs(x).max(),a,g)
traffic(.05,G('C')-.05,.16);traffic(G('E3',-.3),G('F',1.2),.16);traffic(G('I',-.3),G('L2'),.2)
w=wave.open('sfx.wav','wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(sr);w.writeframes((np.tanh(F*.8)*32000).astype('<i2').tobytes())
