import numpy as np,wave,subprocess
from scipy.signal import butter,sosfilt,sosfiltfilt,fftconvolve
sr=48000;T=50.2;N=int(T*sr);rg=np.random.default_rng(7)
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
# happy open: warm swell, cheer shimmer, confetti pops
put(S,0,boom(1.2,58,6),.35);x=t_(1.6);put(S,.05,sum(np.sin(2*np.pi*f*x)*np.exp(-x*3) for f in(587,740,880,1175))*.05,.7)
put(S,1.44,boom(.5,90,14),.4);put(S,1.44,bp(ns(.25),1500,9000)*np.exp(-t_(.25)*18),.35)
for i in range(16): click(1.5+i*.05,.06,2600+310*(i%5))
# the smile drops, the scratch tears
x=t_(.7);put(S,2.5,np.sin(2*np.pi*(420*x-190*x*x))*np.exp(-x*4)*np.minimum(1,x*20),.14)
x=t_(.55);put(S,3.34,(bp(ns(.55),2200,9500)+.3*np.sin(2*np.pi*(3100*x+300*np.sin(40*x))))*np.minimum(1,x*60)*np.exp(-x*5),.42);put(S,3.37,boom(1.5,40,4),.75)
for i in range(4): put(S,5.55+.42*i,lp(ns(.08),1500)*np.exp(-t_(.08)*50),.22,.2*(-1)**i)
for t,f in((7.42,440),(7.6,494),(7.72,554)): x=t_(.18);put(S,t,np.sin(2*np.pi*(f*x+900*x*x))*np.exp(-x*18),.26)
# stone, branch, door
put(S,8.94,bp(ns(.25),900,9000)*np.exp(-t_(.25)*22),.6);put(S,8.94,boom(.6,95,12),.6)
x=t_(.9);put(S,9.48,bp(ns(.9),1800,7500)*(.45+.55*np.abs(np.sin(2*np.pi*9*x)))*np.sin(np.pi*x/.9),.20)
put(S,10.7,sweep(.9,300,1500,.6,.9),.16);put(S,11.62,boom(.9,62,8),.95);put(S,11.62,lp(ns(.16),2600)*np.exp(-t_(.16)*30),.6);x=t_(.6);put(S,11.62,sum(np.sin(2*np.pi*f*x)*np.exp(-x*9) for f in(310,523,811))*.08,.7)
for i in range(4): put(S,12.6+.47*i,lp(ns(.08),1400)*np.exp(-t_(.08)*50),.22,.15*(-1)**i)
x=t_(1.3);put(S,14.44,(np.sin(2*np.pi*88*x)+np.sin(2*np.pi*94*x))*np.minimum(1,x*12)*np.exp(-x*2),.22);put(S,14.44,sweep(.4,900,4200,.5,.8),.22)
for t in(16.29,28.8,35.25,43.37): portal(t)
for i,t in enumerate((4.11,5.5,8.6,10.4,12.5,17.1,22.85,24.4,31.2,33.5,38.72,41.5)): whip(t,.3*(-1)**i)
# the shop: film, heal, water, dust
put(S,17.3,sweep(1.2,800,3800,.6,.7),.20);put(S,18.95,boom(1.5,48,5),.6)
x=t_(1.3);put(S,21.3,sum(np.sin(2*np.pi*f*x*(1+.02*x))*np.minimum(1,x*6)*np.exp(-x*2.2) for f in(1047,1568,2093,3136))*.045,.9)
put(S,23.0,sweep(1.3,800,4800,.6,.8),.20)
for i in range(9): x=t_(.12);put(S,24.55+.11*i,np.sin(2*np.pi*((620+70*(i*5%7))*x+1500*x*x))*np.exp(-x*30),.13,.3*(-1)**i)
put(S,25.55,sweep(1.0,2200,6500,.6,.35),.24);put(S,26.65,sweep(1.9,900,5200,.5,.6),.12)
# windscreen hit, panels, gifts
put(S,30.40,boom(.8,80,9),.55);x=t_(.8);put(S,30.40,sum(np.sin(2*np.pi*f*x)*np.exp(-x*6) for f in(1568,2350,3136))*.07,.7)
for t in(31.35,32.25): put(S,t,boom(.5,85,12),.35);put(S,t+.4,sweep(.45,1500,5000,.5,.6),.16);click(t+.85,.22,3000)
for i in range(3): put(S,33.96+.2*i,boom(.5,78+12*i,11),.5);click(33.96+.2*i,.15,1500)
put(S,34.5,bp(ns(.25),1500,9000)*np.exp(-t_(.25)*18),.25)
put(S,36.85,boom(2,42,4),.7);x=t_(1.4);put(S,36.85,sum(np.sin(2*np.pi*f*x)*np.exp(-x*4) for f in(523,784,1568,2350))*.07,.7)
put(S,38.32,boom(.7,70,10),.95);put(S,38.32,lp(ns(.12),2200)*np.exp(-t_(.12)*40),.55)
# joy lost, joy kept
x=t_(.4);put(S,40.62,(bp(ns(.4),2200,9500)+.3*np.sin(2*np.pi*3100*x))*np.exp(-x*7),.38);put(S,40.62,boom(1.1,42,5),.6)
put(S,41.55,sweep(.8,500,4500,.5,.8),.25);x=t_(1.6);put(S,42.3,sum(np.sin(2*np.pi*f*x)*np.exp(-x*3) for f in(587,880,1175,1760))*.07,.7)
put(S,42.34,bp(ns(.25),1500,9000)*np.exp(-t_(.25)*18),.28)
put(S,45.12,boom(.5,80,12),.35);click(45.12,.2,2200);put(S,47.6,boom(2.3,38,3),.75)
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
  if t>16:
    for q,n in enumerate((3,2,1,2,3,2,1,3)): x=t_(.7);put(M,t+q*bt/2,np.sin(2*np.pi*mf(c[n]+12)*x)*np.exp(-x*6),.035,(-.4,.4)[q%2])
  t+=bar;k+=1
ir=(rg.standard_normal((int(1.6*sr),2))*np.exp(-np.arange(int(1.6*sr))/sr*4.2)[:,None]);ir/=np.sqrt((ir**2).sum(0))
rv=lambda B,w:B+w*np.stack([fftconvolve(B[:,i],ir[:,i])[:N] for i in(0,1)],1)
S=rv(S,.16);M=rv(M,.3);fd=np.minimum(1,(T-np.arange(N)/sr)/1.1)[:,None];M*=fd*np.minimum(1,np.arange(N)/sr/.6)[:,None]
def save(n,x):
  w=wave.open(n,'w');w.setparams((2,2,sr,0,'NONE',''));w.writeframes((np.clip(x,-1,1)*32767).astype('<i2').tobytes());w.close()
save('sfx3.wav',S*.8/max(.8,abs(S).max()));save('mus3.wav',M*.7/abs(M).max())
subprocess.run('''ffmpeg -y -v error -i v3/voice_f.wav -i mus3.wav -i sfx3.wav -filter_complex "[0]pan=stereo|c0=c0|c1=c0,apad=whole_dur=50.2,asplit=3[v][k1][k2];[1]loudnorm=I=-29:TP=-6:LRA=7,aresample=48000[m];[m][k1]sidechaincompress=threshold=.03:ratio=2.5:attack=15:release=350[m2];[2]volume=-7dB[s];[s][k2]sidechaincompress=threshold=.06:ratio=1.8:attack=8:release=180[s2];[v][m2][s2]amix=3:normalize=0,volume=-2.3dB,alimiter=limit=.84:level=disabled,atrim=0:50.2" -ar 48000 mix3.wav''',shell=True,check=True)
