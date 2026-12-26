import numpy as np,wave
sr=44100;D=43.5;n=int(sr*D);rg=np.random.default_rng(3)
T=dict(b=4,c=9.2,d=16.4,e=22,f=27.4,g=32,h=39)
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
bt=60/92;CH=[[50,57,62,66],[47,54,62,66],[43,55,59,62],[45,57,61,64]];AR=[0,2,1,3,2,3,1,2]
t=0;b=0
while t<D-1:
    c=CH[(b//4)%4];big=t>T['b']
    if b%4==0: put(M,pad([m+12 for m in c],4.6*bt),t,.13);put(M,pad([c[0]-12,c[0]],4.3*bt),t,.16)
    for h in(0,.5):
        k=AR[(b*2+int(h*2))%8]
        if t<T['h']+.4:put(M,pluck(c[k]+(24 if (b//8)%2 and h else 12)),t+h*bt+rg.normal(0,.004),.15,.35*(-1)**k)
    if big and t<T['h']-.3:
        q=tt(.3);
        if b%2==0:put(M,np.sin(2*np.pi*(48*q+5*(1-np.exp(-q*30))))*np.exp(-q*13),t,.32)
        put(M,bp(rg.normal(size=int(.06*sr)),5000,11000)*np.exp(-tt(.06)*70),t+.5*bt,.10,.3)
    t+=bt;b+=1
put(M,pluck(62,3),T['h']+.6,.3);put(M,pluck(69,3),T['h']+1.0,.22);put(M,pluck(74,3),T['h']+1.4,.2)
def paper(t,g=.5,d=.3):
    q=tt(d);x=bp(rg.normal(size=len(q)),900,6500)*np.sin(np.pi*q/d)**1.5*(1+.6*np.abs(lp(rg.normal(size=len(q)),60))*8);put(F,x/np.abs(x).max(),t,g*.3,rg.uniform(-.4,.4))
    q=tt(.09);put(F,(np.sin(2*np.pi*170*q)*np.exp(-q*60)+.3*bp(rg.normal(size=len(q)),1500,6000)*np.exp(-q*90)),t+.2,g*.5)
def tap(t,g=.5):
    q=tt(.16);put(F,np.sin(2*np.pi*(420*q-600*q*q))*np.exp(-q*38)+.5*bp(rg.normal(size=len(q)),1500,7000)*np.exp(-q*120),t,g)
def whoosh(t,d=1.2,g=.25):
    q=tt(d);x=bp(rg.normal(size=len(q)),250,1500)*np.sin(np.pi*q/d)**2;put(F,x/np.abs(x).max(),t,g)
def boom(t,g=.6):
    q=tt(1.6);put(F,np.sin(2*np.pi*(42*q+8*(1-np.exp(-q*18))))*np.exp(-q*3),t,g)
b,c,d,e,f,g,h=(T[k] for k in'bcdefgh')
for x in[.02,1.5,b+.1,b+.4,b+2.2,c+.1,c+1.1,c+2,c+4.2,d+.1,d+.6,d+2.6,e+.1,e+1,e+2,f+.1,f+.9,g+.1,g+1,g+1.8,g+3.3,g+4,g+4.7,h+.5,h+1.3,h+1.9]:paper(x,.55)
for x in[c+.35,c+2.85,c+3.55,c+5.25]:tap(x,.55)
for x in[1.8,c-.6,c+2.7,d-.5,e-.6,f-.6,g-1,h-.3]:whoosh(x)
boom(0,.5);boom(g+.95,.6);boom(h+.5,.6)
for i in range(24):tap(b+1+2.4*(i/24)**.8,.09)
for i in range(60):tap(d+.3+i*.052+rg.uniform(0,.03),.05*rg.uniform(.4,1))
for i in range(12):
    for o in(0,.11):tap(f-.2+i*.38+o,.13)
whoosh(f-.3,4.6,.12)
mix=M*.62+F*.75;fo=np.minimum(1,(D-np.arange(n)/sr)/1.2)[:,None];
def sv(x,p):
    x=np.tanh(x*fo*.9);w=wave.open(p,'wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(sr);w.writeframes((x*32000).astype('<i2').tobytes())
sv(mix,'mix.wav')
