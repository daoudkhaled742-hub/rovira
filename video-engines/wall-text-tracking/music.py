import mido,subprocess as sp,random,numpy as np,wave
random.seed(5);b=.6;BAR=2.4;T=21.6;ev=[]
prog={0:0,1:89,2:48,3:33,4:11,5:42};vol={0:96,1:70,2:58,3:92,4:52,5:60,9:70}
def N(ch,p,t,d,v):t=max(0,t);ev.extend([(t,1,ch,p,int(v)),(t+d,0,ch,p,0)])
C=[('A',[45,57,60,64,71]),('F',[41,57,60,64,69]),('C',[48,55,60,64,67]),('G',[43,55,59,62,69])]
for n in range(9):
    c=C[n%4][1] if n<8 else [45,57,60,64,69];t=n*BAR;last=n==8
    for p in c[1:4]:
        N(1,p,t,BAR*1.05,54)
        if n>=2:N(2,p+12,t,BAR,46)
    N(5,c[0]-(0 if c[0]<44 else 12)+12,t,BAR,44)
    for i in range(8):
        if last and i>3:break
        N(0,[c[1]+12,c[3],c[2]+12,c[3],c[4]+12,c[3],c[2]+12,c[4]][i],t+i*b/2+random.uniform(0,.01),1.1,[70,46,56,44,66,46,54,48][i])
    N(0,c[0],t,2,58)
    if n>=1 and not last:
        for x,d in((0,.9),(1.5,.4),(2.5,.7)):N(3,c[0]-12 if c[0]>=43 else c[0],t+x*b,d*b,78)
        for q in range(4):
            N(9,36,t+q*b,.2,62 if q%2==0 else 44)
            if n>=2 and q%2:N(9,37,t+q*b,.2,44)
        if n>=2:
            for q in range(8):N(9,42,t+q*b/2,.1,24+14*(q%2))
    if n in(2,4,6):N(4,c[4]+12,t+3*b,1.2,48);N(4,c[3]+12,t+3.5*b,1.2,42)
N(0,81,T-1.2,2,50)
ev.sort(key=lambda e:(e[0],e[1]));mf=mido.MidiFile(ticks_per_beat=480);tr=mido.MidiTrack();mf.tracks.append(tr)
for ch,p in prog.items():tr.append(mido.Message('program_change',channel=ch,program=p))
for ch,v in vol.items():tr.append(mido.Message('control_change',channel=ch,control=7,value=v));tr.append(mido.Message('control_change',channel=ch,control=91,value=70))
l=0
for t,on,ch,p,v in ev:
    k=int(t*960);tr.append(mido.Message('note_on' if on else 'note_off',channel=ch,note=p,velocity=v,time=k-l));l=k
mf.save('m.mid');sp.run("fluidsynth -ni -g 0.7 -r 48000 -F m.wav /usr/share/sounds/sf2/FluidR3_GM.sf2 m.mid >/dev/null 2>&1",shell=True,check=True)
sr=48000;x=np.zeros((int(T*sr)+sr,2));r=np.random.default_rng(2)
def wh(t,d,g):
    n=int(d*sr);u=np.linspace(0,1,n);w=r.standard_normal((n,2));w=np.cumsum(w,0)*.02;w-=np.array([np.convolve(w[:,k],np.ones(400)/400,'same') for k in(0,1)]).T;e=np.sin(np.pi*u**1.4)**2;i=max(0,int((t-d*.6)*sr));x[i:i+n]+=w*e[:,None]*g
for f in(108,234,306,378,450,540):wh(f/30,.6,.35)
q=wave.open('s.wav','wb');q.setnchannels(2);q.setsampwidth(2);q.setframerate(sr);q.writeframes(np.int16(np.clip(x,-1,1)*32767).tobytes());q.close();print('sfx pk',abs(x).max())
