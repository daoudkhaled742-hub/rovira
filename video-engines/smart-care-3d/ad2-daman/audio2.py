import numpy as np,wave,subprocess
from scipy.signal import butter,sosfilt,sosfiltfilt,fftconvolve
sr=48000;T=53.5;N=int(T*sr);rg=np.random.default_rng(7)
def bp(x,a,b,o=2): return sosfilt(butter(o,[a,b],'band',fs=sr,output='sos'),x)
def lp(x,f,o=2): return sosfilt(butter(o,f,'low',fs=sr,output='sos'),x)
def hp(x,f,o=2): return sosfilt(butter(o,f,'high',fs=sr,output='sos'),x)
S=np.zeros((N,2));M=np.zeros((N,2))
def put(B,t,x,g=1,pan=0):
  i=int(t*sr);j=0
  if i<0: j=-i;i=0
  x=x[j:j+max(0,N-i)];B[i:i+len(x),0]+=x*g*(1-max(0,pan));B[i:i+len(x),1]+=x*g*(1+min(0,pan))
t_=lambda d:np.arange(int(d*sr))/sr
ns=lambda d:rg.standard_normal(int(d*sr))
def sweep(d,f0,f1,q=.5,pk=.6):
  # moving band noise: overlap-add of filtered grains
  n=int(d*sr);o=np.zeros(n+4096);g=2048;w=np.hanning(g)
  for i in range(0,n,g//2):
    u=i/n;f=f0*(f1/f0)**u;e=(u/pk)**2 if u<pk else ((1-u)/(1-pk))**1.5
    o[i:i+g]+=bp(ns(g/sr+.01)[:g],max(40,f*(1-q*.6)),min(20000,f*(1+q)),1)*w*e
  return o[:n]
def boom(d=1.6,f=48,k=6): t=t_(d);return np.sin(2*np.pi*(f*t+f*1.6*(1-np.exp(-t*18))/18))*np.exp(-t*k/2)+.25*lp(ns(d),900)*np.exp(-t*30)
def portal(t): # logo transition: rise, glassy shimmer, hit
  put(S,t-.42,sweep(.75,250,5200,.5,.62),.55);put(S,t-.02,boom(1.2,52,7),.42)
  x=t_(.9);put(S,t-.10,sum(np.sin(2*np.pi*f*x)*np.exp(-x*(5+i)) for i,f in enumerate((1318,1976,2637,3951)))*.05,.7)
def whip(t,p=0): put(S,t-.17,sweep(.36,700,3200,.7,.5),.42,p)
def click(t,g=.3,f=2400): x=t_(.05);put(S,t,np.sin(2*np.pi*f*x)*np.exp(-x*160)+.5*ns(.05)*np.exp(-x*260),g)
# ghost receipt flickers on, then falls apart
for a in(.03,.10,.17,.30): click(a,.20,3100)
x=t_(1.3);put(S,.1,lp((np.sign(np.sin(2*np.pi*100*x))*.3+np.sin(2*np.pi*200*x))*np.exp(-x*1.6),1800),.12);put(S,.05,boom(1.6,44,4),.5)
for i in range(14): click(1.95+i*.045+.02*(i%3),.10,1700+230*(i%5))
# the word lands and breaks
put(S,2.95,boom(.9,55,8),.6);x=t_(.5);put(S,3.79,(bp(ns(.5),1800,8500)+.5*np.sin(2*np.pi*(2600*x-1900*x*x)))*np.exp(-x*7),.34);put(S,3.80,boom(1.6,38,4),.7)
for t,f in((5.36,620),(6.16,500)): x=t_(.16);put(S,t,np.sin(2*np.pi*(f*x+1400*x*x))*np.exp(-x*22),.30)
put(S,7.3,sweep(1.8,500,3800,.6,.85),.20)
x=t_(1.0);put(S,10.25,(np.sin(2*np.pi*92*x)+np.sin(2*np.pi*98*x))*np.exp(-x*3),.20)
put(S,13.00,bp(ns(.3),900,9000)*np.exp(-t_(.3)*16),.42);put(S,13.0,boom(.7,70,10),.55)
for i in range(16): click(13.25+i*.03,.05,3600+300*(i%4))
put(S,14.34,boom(1.1,48,6),.8);put(S,14.34,lp(ns(.12),2200)*np.exp(-t_(.12)*40),.45)
for t in(15.66,22.1,31.95,47.4): portal(t)
for i,t in enumerate((7.1,9.35,16.5,20.35,23.7,29.5,33.75,39.3,44.7)): whip(t,.3*(-1)**i)
put(S,17.5,sweep(.9,400,2400,.5,.7),.18)
put(S,19.07,boom(.7,70,10),.95);put(S,19.07,lp(ns(.12),2200)*np.exp(-t_(.12)*40),.55)
x=t_(.65);put(S,19.65,bp(ns(.65),3000,8000)*(.5+.5*np.sin(2*np.pi*11*x))**2,.05)
for i in range(4): x=t_(.12);put(S,20.6+.27*i,np.sin(2*np.pi*(1500+180*i)*x)*np.exp(-x*32),.20)
put(S,22.45,boom(2,42,4),.7);x=t_(1.4);put(S,22.45,sum(np.sin(2*np.pi*f*x)*np.exp(-x*4) for f in(523,784,1568,2350))*.07,.7)
put(S,23.9,sweep(1.0,2500,7000,.5,.55),.10);put(S,25.1,sweep(1.8,800,4800,.6,.8),.24)
put(S,27.85,boom(2,42,4),.65);x=t_(1.4);put(S,27.85,sum(np.sin(2*np.pi*f*x)*np.exp(-x*4) for f in(587,880,1760,2640))*.07,.7)
for i,t in enumerate((28.83,29.6,30.75)): x=t_(.5);put(S,t,np.sin(2*np.pi*(1175,1319,1568)[i]*x)*np.exp(-x*9),.13)
put(S,32.5,boom(1.5,50,5),.5)
x=t_(2.6);put(S,33.9,lp(ns(2.6),700)*(x/2.6)**2*np.minimum(1,(2.6-x)*5),.30);put(S,36.2,boom(1.8,44,4),.65)
x=t_(1.3);put(S,37.85,sum(np.sin(2*np.pi*f*x*(1+.02*x))*np.minimum(1,x*6)*np.exp(-x*2.2) for f in(1047,1568,2093,3136))*.045,.9)
x=t_(1.35);f=420+160*np.sin(2*np.pi*2.3*x)+90*np.sign(np.sin(2*np.pi*3.1*x));put(S,39.35,lp(np.sign(np.sin(2*np.pi*np.cumsum(f)/sr)),2600)*np.minimum(1,x*20)*np.minimum(1,(1.35-x)*14),.035)
x=t_(1.6);put(S,41.37,sum(np.sin(2*np.pi*f*x)*np.exp(-x*k) for f,k in((880,5),(1244,6),(2093,8),(3322,10),(5274,14)))*.13,.75);put(S,41.37,boom(1.3,58,6),.6)
for i in range(7): click(42.95+i*.05,.16,1500+60*i)
x=t_(.35);put(S,43.58,lp(np.sign(np.sin(2*np.pi*140*x)),1500)*np.exp(-x*9),.22);put(S,43.58,boom(.9,56,8),.5)
for a in(44.9,45.03): click(a,.3,2800)
for a in(46.47,46.55,46.62): click(a,.22,3100)
put(S,46.5,boom(1.0,46,6),.5);put(S,48.66,boom(.5,80,12),.35);click(48.66,.2,2200);put(S,51.05,boom(2.3,38,3),.75)
# music: dark minimal pulse in D minor, 92 bpm
bt=60/92;bar=4*bt;ch=[(38,50,53,57),(34,46,50,53),(41,48,53,57),(36,48,52,55)];mf=lambda m:440*2**((m-69)/12)
k=0;t=0
while t<T:
  c=ch[k%4];x=t_(bar+1.2);e=np.minimum(1,x/.9)*np.minimum(1,np.maximum(0,(bar+1.2-x))/1.2)
  for j,m in enumerate(c[1:]):
    f=mf(m);s=sum(np.sin(2*np.pi*f*h*(1+dt)*x+h)/h**1.7 for h in(1,2,3,4) for dt in(-.002,.0023));put(M,t,s*e,.030,(-.5,0,.5)[j])
  for q in range(8):
    x=t_(.42);f=mf(c[0]);s=lp(np.sign(np.sin(2*np.pi*f*x))*.6+np.sin(2*np.pi*f*x),420)*np.exp(-x*7);put(M,t+q*bt/2,s,.16 if q%2==0 else .10)
  if t>4 :
    for q in(0,2.5): put(M,t+q*bt,boom(.5,50,11),.30)
    for q in range(8): x=t_(.05);put(M,t+q*bt/2+bt/4*0,hp(ns(.05),8000)*np.exp(-x*90),.028,.3)
  if t>15:
    for q,n in enumerate((3,2,1,2,3,2,1,3)): x=t_(.7);put(M,t+q*bt/2,np.sin(2*np.pi*mf(c[n]+12)*x)*np.exp(-x*6),.035,(-.4,.4)[q%2])
  t+=bar;k+=1
ir=(rg.standard_normal((int(1.6*sr),2))*np.exp(-np.arange(int(1.6*sr))/sr*4.2)[:,None]);ir/=np.sqrt((ir**2).sum(0))
rv=lambda B,w:B+w*np.stack([fftconvolve(B[:,i],ir[:,i])[:N] for i in(0,1)],1)
S=rv(S,.16);M=rv(M,.3);fd=np.minimum(1,(T-np.arange(N)/sr)/1.1)[:,None];M*=fd*np.minimum(1,np.arange(N)/sr/.6)[:,None]
def save(n,x):
  w=wave.open(n,'w');w.setparams((2,2,sr,0,'NONE',''));w.writeframes((np.clip(x,-1,1)*32767).astype('<i2').tobytes());w.close()
save('sfx2.wav',S*.8/max(.8,abs(S).max()));save('mus2.wav',M*.7/abs(M).max())
subprocess.run('''ffmpeg -y -v error -i v2/voice_f.wav -i mus2.wav -i sfx2.wav -filter_complex "[0]pan=stereo|c0=c0|c1=c0,apad=whole_dur=53.5,asplit=3[v][k1][k2];[1]loudnorm=I=-29:TP=-6:LRA=7,aresample=48000[m];[m][k1]sidechaincompress=threshold=.03:ratio=2.5:attack=15:release=350[m2];[2]volume=-7dB[s];[s][k2]sidechaincompress=threshold=.06:ratio=1.8:attack=8:release=180[s2];[v][m2][s2]amix=3:normalize=0,volume=-2.3dB,alimiter=limit=.84:level=disabled,atrim=0:53.5" -ar 48000 mix2.wav''',shell=True,check=True)
