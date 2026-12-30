# نهاية روڤيرا من نفس التسجيل، تنزل بـwR.wav وبـtl.json تحت rovira. بعد voice.py وقبل ending.py
import sys,json,re,wave,numpy as np
s=open(sys.argv[2]).read();exec(s[:s.index("src=open('voiceW.py')")])
J=json.load(open('tl.json'));J['daoud']['T']['G3']=J['daoud']['T']['G4'];json.dump(J,open('tl.json','w'));A=json.loads(json.dumps(J['daoud']));T=A['T'];y=rd('wZ.wav').copy();body=y[:int(T['R1']*sr)-2400];lv=lambda a:np.sqrt(np.mean(a[np.abs(a)>.02]**2))
sg=[(a-.05,b+.12) for a,b in((74.12,75.56),(76.02,78.46))];z=chain(rd(sys.argv[1]),sg);z*=lv(body)/lv(z);o=0;t=T['R1']-.05;q=int(.012*sr);pos=[]
for a,b in sg:
    n=int(b*sr)-int(a*sr);w=z[o:o+n].copy();o+=n;w[:q]*=np.linspace(0,1,q);w[-3*q:]*=np.linspace(1,0,3*q);i=int(t*sr);y[i:i+n]+=w;pos.append(round(t+.05,2));t+=b-a+.06
T['R2']=T['R3']=pos[1];print(pos,round(t,2),A['end']);wr('wR.wav',y/max(1,np.abs(y).max()/.95))
h=sr//60;f=lambda y:np.sqrt([(y[i*h:(i+1)*h]**2).mean() for i in range(len(y)//h)])
e0=f(rd('wZ.wav'));e=(f(y)/np.percentile(e0[e0>.005],92)).clip(0,1)**.7;k=int((T['R1']-.1)*60);A['env']=A['env'][:k]+[round(float(v),3) for v in e[k:]];J['rovira']=A;json.dump(J,open('tl.json','w'))
