import wave,numpy as np,subprocess as sp,json,re,sys
sr=48000
def rd(p):
    w=wave.open(p);return np.frombuffer(w.readframes(-1),'<i2')/32768
def wr(p,y):
    w=wave.open(p,'wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(sr);w.writeframes((np.clip(y,-1,1)*32767).astype('<i2').tobytes())
ed=np.array([80,125,200,315,500,800,1250,2000,3150,5000,8000,12500]);c=np.sqrt(ed[1:]*ed[:-1])
# توازن بودكاست واضح
TG=np.array([-8,-6.5,-6.5,-7.5,-7.5,-10,-12,-13.5,-15.5,-17.5,-20.5])
N=4096;f=np.fft.rfftfreq(N,1/sr)
def lt(x):
    fr=[x[i:i+N] for i in range(0,len(x)-N,N//2)];r=np.array([np.sqrt((q**2).mean()) for q in fr]);k=np.percentile(r,45);P=np.mean([np.abs(np.fft.rfft(q*np.hanning(N)))**2 for q,a in zip(fr,r) if a>k],0);b=np.array([10*np.log10(P[(f>=a)&(f<d)].sum()+1e-12) for a,d in zip(ed,ed[1:])]);return b-10*np.log10(P.sum())
def eq(x,lim,amt=1):
    d=((TG-lt(x))*amt).clip(-8,lim);F=np.fft.rfft(x);ff=np.fft.rfftfreq(len(x),1/sr);g=np.interp(np.log(ff+1),np.log(c),d);g=np.where(ff>12500,g-6*np.log2(np.maximum(ff,1)/12500),g)
    y=np.fft.irfft(F*10**(g/20),len(x));print('eq',d.round(1));return y/np.sqrt(np.mean(y**2))*np.sqrt(np.mean(x**2))
def ff(x,af):
    wr('_a.wav',x*.7);sp.run(['ffmpeg','-v','error','-y','-i','_a.wav','-af',af,'-ar','48000','-ac','1','_b.wav'],check=True);return rd('_b.wav')
def chain(x,segs):
    cat=np.concatenate([x[int(a*sr):int(b*sr)] for a,b in segs]);
    # التوازن يُحسب على الكلام فقط
    x=cat;x=ff(x,'highpass=f=75:p=2');x=eq(x,17);x=ff(x,'acompressor=threshold=-24dB:ratio=2.6:attack=12:release=160:makeup=4dB:knee=6,deesser=i=0.15:m=0.4:f=0.3');x=eq(x,6);x=ff(x,'acompressor=threshold=-14dB:ratio=2:attack=3:release=70:knee=4');return x
src=open('voiceW.py').read();S=eval('dict('+re.search(r"^S=dict\((.*)\)$",src,re.M)[1]+')');ED=eval('dict('+re.search(r"^ED=dict\((.*)\)$",src,re.M)[1]+')');gap=eval('dict('+re.search(r"^gap=dict\((.*)\)$",src,re.M)[1]+')')
PI,PO=.05,.12;t=.12;q=int(.015*sr);J=json.load(open('../m/tl.json'));end=J['daoud']['end'];y=np.zeros(int(end*sr)+1)
for path,D in((sys.argv[1],S),(sys.argv[2],ED)):
    x=rd(path);sg=[(a-PI,b+PO) for a,b in D.values()];z=chain(x,sg);r=np.sqrt(np.mean(z[np.abs(z)>.01]**2));z=z*(.09/r);o=0
    for k,(a,b) in zip(D,sg):
        n=int(b*sr)-int(a*sr);w=z[o:o+n].copy();o+=n;w[:q]*=np.linspace(0,1,q);w[-3*q:]*=np.linspace(1,0,3*q)
        assert abs(J['daoud']['T'][k]-(t+PI))<.002;i=int(t*sr);y[i:i+n]+=w;t+=D[k][1]-D[k][0]+PI+PO+gap[k]-.08
wr('w2.wav',y/np.abs(y).max()*.8)
