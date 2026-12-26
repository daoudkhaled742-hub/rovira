import mido,subprocess as sp,sys,random
random.seed(33);BAR=2.5;O=.81;TPS=960
P={-1:'Dm',0:'Dm',1:'Bb',2:'Gm',3:'A',4:'F',5:'C',6:'Bb',7:'Dm',8:'Gm',9:'Bb',10:'C',11:'A',12:'Dm',13:'Bb',14:'D'}
C=dict(Dm=[38,57,62,65,69],Bb=[34,58,62,65,70],F=[41,57,60,65,69],C=[36,55,60,64,67],Gm=[43,58,62,67,70],Asus=[33,57,62,64,69],A=[33,57,61,64,69],D=[38,57,62,66,69])
ev=[]
prog={0:0,1:42,2:48,7:24,3:45,4:47,5:49,6:43}  # بيانو تشيلو وتريات بيتزيكاتو تيمباني وتريات بطيئة كونتراباص
vol={7:76,0:84,1:88,2:78,3:84,4:100,5:74,6:92,9:86};pan={7:78,0:58,1:74,2:50,3:42,4:64,5:80,6:64,9:64}
def N(ch,p,t,d,v):
    if t<-.02:return
    t=max(0,t);ev.append((t,1,ch,p,int(v)));ev.append((t+d,0,ch,p,0))
b=BAR/4
for n in range(-1,15):
    t=O+n*BAR;c=C[P[n]];q=c[1:]
    calm=n in(0,3,8,13,14);big=n in(4,5,6,7,9,10,12);tense=n in(1,2,11)
    # أساس
    N(6,c[0]+(12 if c[0]<34 else 0),t,BAR*.97,62 if not big else 80);N(1,c[0]+12,t,BAR*.98,50 if calm else 66)
    # وتريات
    if n>=1 and not calm:
        for p in q[:3]:N(5 if n<5 else 2,p,t,BAR*1.02,46 if n<1 else 70 if big else 62)
        if big:N(2,q[3]+12-(12 if q[3]>68 else 0),t,BAR,64)
    if calm:N(5,q[0],t,BAR*1.02,46);N(5,q[1],t,BAR*1.02,42)
    # نبض ثمني
    if 1<=n<=11:
        pat=[0,2,1,2,3,2,1,2]
        for i in range(8):
            if calm and i%2:continue
            N(3,q[pat[i]],t+i*b/2,.22,(74 if i%4==0 else 56)*(.72 if calm else 1))
    # بيانو
    if n<12:
        for i,p in ((0,q[1]+12),(1.5,q[2]+12),(3,q[3]+12)) if n%2 else ((0,q[3]+12),(2,q[2]+12),(3.5,q[1]+12)):N(0,p,t+i*b+random.uniform(0,.012),1.6,60 if not calm else 48)
        N(0,c[0]+12,t,2,56)
    else:
        for i,p in enumerate([q[0],q[1],q[2],q[3],q[1]+12]):N(0,p+(12 if n==13 else 0),t+i*b*.5,3,62-6*(n==14))
    if n in(-1,0,3,4,6,8,10):
        A={0:[62,63,66,67,69],1:[69,67,66,63,62]}[n//2%2]
        for i,p in enumerate(A if n in(0,6,8) else [q[1],q[2],q[3],q[2]+12,q[3]]):N(7,p,t+(1+i*.5)*b+random.uniform(0,.015),.9,54+4*(i==0))
    # إيقاع
    if big and n<12:
        N(4,38,t,.8,82);N(4,38,t+2.5*b,.6,58);N(9,41,t,.5,64);N(9,43,t+1.5*b,.4,44);N(9,41,t+3*b,.4,54)
    elif n in(1,2,3,8,11):N(4,38 if n<6 else 33+12,t,.8,62)
    if n in(3,11):
        for i in range(8):N(4,45,t+2*b+i*b/4,.2,28+i*6)
    if n in(1,4,7,12):N(9,49,t,2,46);N(4,38,t,1.4,96)
ev.sort(key=lambda e:(e[0],e[1]));mf=mido.MidiFile(ticks_per_beat=480);tr=mido.MidiTrack();mf.tracks.append(tr)
for ch,p in prog.items():tr.append(mido.Message('program_change',channel=ch,program=p))
for ch,v in vol.items():tr.append(mido.Message('control_change',channel=ch,control=7,value=v));tr.append(mido.Message('control_change',channel=ch,control=10,value=pan[ch]));tr.append(mido.Message('control_change',channel=ch,control=91,value=82))
l=0
for t,on,ch,p,v in ev:
    k=int(t*TPS);tr.append(mido.Message('note_on' if on else 'note_off',channel=ch,note=p,velocity=v,time=k-l));l=k
mf.save('mZ.mid')
sp.run("fluidsynth -ni -g 0.7 -r 44100 -R 1 -C 0 -o synth.reverb.room-size=0.75 -o synth.reverb.level=0.5 -o synth.reverb.width=0.9 -F mZ.wav /usr/share/sounds/sf2/FluidR3_GM.sf2 mZ.mid >/dev/null 2>&1",shell=True,check=True)
