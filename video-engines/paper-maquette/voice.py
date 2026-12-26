import wave,numpy as np,json,subprocess as sp
sr=48000
sp.run("""ffmpeg -v error -y -i den/raw_DFN3.wav -af highpass=f=72:p=2,equalizer=f=130:t=q:w=0.9:g=1.5,equalizer=f=360:t=q:w=1.1:g=-3.5,equalizer=f=620:t=q:w=1.2:g=-2,equalizer=f=2600:t=q:w=1:g=3,equalizer=f=4500:t=q:w=0.9:g=4,treble=f=9500:g=3.5,deesser=i=0.35:m=0.5:f=0.28,acompressor=threshold=-26dB:ratio=3:attack=8:release=140:makeup=6dB:knee=6,acompressor=threshold=-14dB:ratio=2.2:attack=2:release=60:knee=4 -ar 48000 -ac 1 clean.wav""",shell=True,check=True)
w=wave.open('clean.wav');x=np.frombuffer(w.readframes(-1),'<i2')/32768
S=dict(A=(.45,1.78),B=(3.17,4.50),C=(5.73,7.85),D=(8.41,10.68),E=(11.94,15.79),F=(16.64,17.61),G=(18.65,21.48),H=(22.10,23.46),I=(25.60,27.09),J=(27.51,28.64),K=(29.02,29.93),L=(30.38,32.41),M=(33.73,36.63),N=(37.12,38.60),O=(39.34,40.68),P=(41.10,42.27),Q=(42.71,46.46))
ER=dict(R1=(55.63,56.5),R2=(56.98,58.06),R3=(58.84,59.74));ED=dict(R1=(61.43,62.72),R2=(63.32,64.39),R3=(64.97,66.53))
gap=dict(A=.12,B=.38,C=.06,D=.36,E=.24,F=.42,G=.1,H=.36,I=.12,J=.1,K=.34,L=.42,M=.1,N=.32,O=.12,P=.14,Q=.55,R1=.1,R2=.1,R3=0)
PI,PO=.07,.15;T={};t=.2;pl=[]
def place(d):
    global t
    for k,(a,b) in d.items():T[k]=t+PI;pl.append((t,a-PI,b+PO));t+=b-a+PI+PO+gap[k]-.08
place(S);body=t;b0=dict(T);p0=list(pl);out={}
f=int(.02*sr)
for nm,e in(('rovira',ER),('daoud',ED)):
    t=body;T.clear();T.update(b0);pl[:]=p0;place(e);end=t+1.5;y=np.zeros(int(end*sr)+1)
    for s,a,b in pl:
        c=x[int(a*sr):int(b*sr)].copy();c[:f]*=np.linspace(0,1,f);c[-3*f:]*=np.linspace(1,0,3*f);i=int(s*sr);y[i:i+len(c)]+=c
    w=wave.open(f'v_{nm}.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(sr);w.writeframes((np.clip(y,-1,1)*32767).astype('<i2').tobytes())
    W=lambda k,r:T[k]+r-S[k][0]
    # زمن الصوت -> زمن المشاهد (T الجديدة: b4 c9.2 d15.2 e20.8 f26.2 g29.8 h36.8)
    A=[(0,0),(T['B'],1.5),(T['C'],4.1),(W('C',6.75),6.0),(W('D',9.95),7.4),(T['E'],9.3),(W('E',13.6),10.3),(W('E',15.0),11.2),(T['F'],13.1),(T['G'],15.3),(T['H'],17.8),(T['I'],20.9),(T['J'],21.8),(T['K'],22.9),(T['L'],25.5),(W('L',31.3),26.3),(T['M'],29.1),(W('M',34.86),30.0),(T['N'],30.8),(T['P'],32.3),(T['Q'],33.0),(W('Q',44.75),33.7),(body-.45,35.6),(T['R1'],36.5),(T['R2'],37.9),(end,41)]
    h=sr//60;e=np.sqrt([(y[i*h:(i+1)*h]**2).mean() for i in range(len(y)//h)]);e=(e/np.percentile(e,95)).clip(0,1)**.7
    out[nm]=dict(end=round(end,3),A=[[round(p,3),q] for p,q in A],T={k:round(v,3) for k,v in T.items()},env=[round(float(v),3) for v in e]);out['body']=body
    assert all(A[i+1][0]>A[i][0]+.1 for i in range(len(A)-1)),A
json.dump(out,open('../v/tl.json','w'))
for a,b in zip(out['rovira']['A'],out['rovira']['A'][1:]):print(a,'speed',round((b[1]-a[1])/(b[0]-a[0]),2))
print(body,out['rovira']['end'],out['daoud']['end'])
