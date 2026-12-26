import wave,numpy as np,json
sr=48000
def rd(p):
    w=wave.open(p);return np.frombuffer(w.readframes(-1),'<i2')/32768
n=rd('cleanW.wav');x=rd('clean.wav')
S=dict(A1=(2.05,4.66),B=(5.51,6.64),C=(7.10,9.26),D=(9.74,10.15),E=(10.55,13.29),F=(14.07,15.50),G=(16.07,19.52),I=(26.85,29.79),J1=(30.21,31.0),J2=(31.31,32.25),K1=(32.66,34.75),K2=(35.10,36.33),L1=(36.75,37.70),L2=(38.02,39.40),M=(39.85,42.07))
ED=dict(R1=(61.43,62.72),R2=(63.32,64.39),R3=(64.97,66.53))
gap=dict(A1=.42,B=.14,C=.34,D=.22,E=.36,F=.14,G=.46,I=.16,J1=.1,J2=.42,K1=.24,K2=.4,L1=.12,L2=.4,M=.6,R1=.1,R2=.1,R3=0)
N=4096;f=np.fft.rfftfreq(N,1/sr);ed=np.geomspace(90,14000,22);c=np.sqrt(ed[1:]*ed[:-1])
def ltas(y):
    P=np.mean([np.abs(np.fft.rfft(y[i:i+N]*np.hanning(N)))**2 for i in range(0,len(y)-N,N//2)],0);return np.array([10*np.log10(P[(f>=a)&(f<b)].mean()+1e-12) for a,b in zip(ed,ed[1:])])
rms=lambda y:np.sqrt(np.mean(y[np.abs(y)>.01]**2))
cat=lambda z,d:np.concatenate([z[int(a*sr):int(b*sr)] for a,b in d.values()])
# نبرة تسجيل اليوم تتبع نبرة النهاية المحفوظة (نص المسافة)
nw,old=cat(n,S),cat(x,{0:(5.73,33.0)});g=rms(old)/rms(nw);d=ltas(old)-ltas(nw*g);d=np.convolve(np.pad(d,2,'edge'),np.ones(5)/5,'valid').clip(-6,6);print('eq',d.round(1))
F=np.fft.rfft(n);ff=np.fft.rfftfreq(len(n),1/sr);n=np.fft.irfft(F*10**(np.interp(np.log(ff+1),np.log(c),d)/20),len(n));n*=rms(old)/rms(cat(n,S))
PI,PO=.05,.12;t=.12;T={};pl=[]
for src,D in((n,S),(x,ED)):
    for k,(a,b) in D.items():T[k]=round(t+PI,3);pl.append((t,src,a-PI,b+PO));t+=b-a+PI+PO+gap[k]-.08;body=T.get('R1',t)
end=round(t+1.6,2);y=np.zeros(int(end*sr)+1);q=int(.015*sr)
for s,src,a,b in pl:
    z=src[int(a*sr):int(b*sr)].copy();z[:q]*=np.linspace(0,1,q);z[-3*q:]*=np.linspace(1,0,3*q);i=int(s*sr);y[i:i+len(z)]+=z
w=wave.open('w_mosul.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(sr);w.writeframes((np.clip(y,-1,1)*32767).astype('<i2').tobytes())
h=sr//60;e=np.sqrt([(y[i*h:(i+1)*h]**2).mean() for i in range(len(y)//h)]);e=(e/np.percentile(e,95)).clip(0,1)**.7
json.dump({'daoud':dict(end=end,body=body-.75,T=T,env=[round(float(v),3) for v in e])},open('../m/tl.json','w'));print(T,end,'peak',np.abs(y).max())
