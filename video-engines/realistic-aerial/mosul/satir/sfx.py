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
EV=[('A1',1.45),('A2',.02),('B1',.4),('B1',1.15),('B2',.02),('C1',.02),('C2',.02),('C3',.02),('C3',1.0),('D',.4),('D',.75),('D',1.4),('D',2.0),('E',.02),('E',.4),('F',.02),('F',.55),('G',.05),('G',1.0),('G',3.35),('H1',.02),('H2',.02),('I',.05),('I',1.05),('I',1.35),('J',.02),('J',.95),('K1',.05),('K1',.85),('K2',.05),('K2',.6),('K2',1.4),('K2',2.45),('L1',.02),('L2',.02),('L2',.35),('R1',-.2),('R1',.45),('R2',0)]
for k,o in EV:paper(G(k,o),.42)
for x in[G('B2',-.3),G('C2',-.35),G('D',-.3),G('E',-.2),G('F',-.5),G('G',.2),G('H1',-.4),G('I',-.4),G('J',-.1),G('K2',-.1),G('K2',2.0),G('L1',-.4),G('R1',-.8)]:whoosh(x,1.2)
boom(0,.6);boom(G('E',.4),.5);boom(G('R1',-.2),.5)
def knock(t,g=.6):                                            # مطرقة القاضي
    q=tt(.5);x=np.sin(2*np.pi*185*q)*np.exp(-q*22)+.7*np.sin(2*np.pi*410*q)*np.exp(-q*34)+.35*np.sin(2*np.pi*930*q)*np.exp(-q*55)+.5*bp(rg.normal(size=len(q)),900,5000)*np.exp(-q*110);put(F,x*np.minimum(q/.001,1),t,g);boom(t,g*.5)
knock(G('F',.62),.62);knock(G('F',1.42),.62)
knock(G('C3',1.17),.3);knock(G('C3',1.75),.12)                 # البلوكة تنصد
for i in range(12):tap(G('C1',.1)+i/12,.13)                    # عداد الأشهر
for i in range(26):tap(G('D',.3)+i*.036,.09*rg.uniform(.5,1))   # دبابيس
for i in range(22):tap(G('G',2.0)+i*.05,.09*rg.uniform(.5,1))   # بيوت شفافة
for i in range(10):tap(G('J',1.25)+i*.11,.2)                   # الأيام العشرة
for i in range(3):tap(G('K1',1.2)+i*.24,.24)
for i in range(30):tap(G('K2',1.75)+i*.062,.11*rg.uniform(.5,1)) # البناء
for i in range(15):tap(G('L2',.6)+i/17,.07)                    # كتابة التعليق
q=tt(.8);put(F,np.sin(2*np.pi*(420*q-190*q*q))*np.exp(-q*2)*np.sin(np.pi*q/.8),G('I',1.15),.12)  # السعر ينزل
w=wave.open('sfx.wav','wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(sr);w.writeframes((np.tanh(F*.8)*32000).astype('<i2').tobytes())
