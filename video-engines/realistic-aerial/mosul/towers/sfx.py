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
EV=[('A2',.02),('B1',0),('B2',.02),('C',.05),('C',.5),('D',.72),('D',1.22),('D',1.78),('E1',.75),('E1',1.05),('E1',1.4),('E1',2.0),('E1',2.35),('E2',0),('F',.05),('F',1.2),('G1',.02),('G2',.03),('G2',1.05),('H1',.02),('H1',.7),('H2',.02),('H2',1.2),('I1',.02),('I1',1.05),('I1',2.3),('I2',.3),('I2',.95),('J',.3),('J',1.55),('J',2.4),('K1',.05),('K1',1.05),('K2',.02),('L',.02),('L',.6),('L',1.5),('M',.02),('N1',.25),('N1',1.75),('N2',.1),('O1',.02),('O2',.8),('O2',1.95),('O2',2.4),('R1',-.2),('R1',.45),('R2',0)]
for k,o in EV:paper(G(k,o),.45)
for x in[G('C',-.3),G('D',-.5),G('E1',-.4),G('F',-.4),G('G2',-.4),G('H2',-.4),G('I1',-.4),G('J',-.4),G('N1',-.3),G('O1',-.3),G('R1',-.8)]:whoosh(x,1.2)
boom(0,.6);boom(G('B2',.02),.5);boom(G('E2'),.4);boom(G('F'),.6);boom(G('H1',.7),.45);boom(G('N1',1.75),.8);boom(G('R1',-.2),.55)
for i in range(11):tap(max(0,-.85+(5+i)*.17+.3),.22)          # طوابق تتركب
for i in range(30):tap(G('F',1.25)+i*.055,.10*rg.uniform(.5,1))  # أبراج تطلع
for i in range(24):tap(G('G1',.45)+i*.04,.09*rg.uniform(.5,1))
def down(t,g=.5):                                             # الكهرباء تطفي
    q=tt(1.0);f=210*np.exp(-q*2.4)+38;x=np.sin(2*np.pi*np.cumsum(f)/sr)+.35*np.sin(4*np.pi*np.cumsum(f)/sr);put(F,x*np.exp(-q*2.2)*np.minimum(q/.01,1),t,g);q=tt(.05);put(F,bp(rg.normal(size=len(q)),800,5000)*np.exp(-q*80),t,g*.8)
down(G('K1',.72),.42)
def clang(t,g=.4):                                            # باب السجن
    q=tt(1.3);x=sum(np.sin(2*np.pi*f*q)*np.exp(-q*d)*a for f,d,a in((311,4,.5),(523,5,.45),(787,6,.4),(1241,8,.3),(1873,11,.2),(2711,15,.12)));put(F,x*np.minimum(q/.002,1),t,g)
clang(G('N1',1.95),.38)
q=tt(1.6);x=bp(rg.normal(size=len(q)),350,1500)*(1+.6*np.sin(2*np.pi*(7*q+3*q*q)))*np.sin(np.pi*q/1.6)**.7;put(F,x/np.abs(x).max(),G('L',.05),.16)  # ماي
w=wave.open('sfx.wav','wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(sr);w.writeframes((np.tanh(F*.8)*32000).astype('<i2').tobytes())
