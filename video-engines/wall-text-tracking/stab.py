# يقيس: مفتاح الكهرباء بالصورة مقابل مكانه لو كان مرسوم على نفس مستوى الكتابة
import comp,cv2,numpy as np,sys
T={'ent':(343,650),'price':(130,577),'bed':(385,667),'big':(224,718),'cta':(276,588)};n=sys.argv[1]
G=comp.setup(n);P,c,X,Y=G;ref=comp.S[n]['ref'];R,t=comp.pose(P,ref);N=np.cross(X,Y);d=R.T@comp.rays([T[n]])[0];q=-R.T@t;w=q+d*((c-q)@N/(d@N))
fr=sorted(comp.S[n]['fr']);g=lambda i:cv2.cvtColor(comp.im(i),6);E=[]
x,y=T[n];tp=g(ref)[y-26:y+27,x-26:x+27]
for sg in(1,-1):
    p0=g(ref);p=np.float32([[[a,b]] for a in(x-9,x,x+9) for b in(y-9,y,y+9)])
    for i in [f for f in fr[::sg] if (f-ref)*sg>0]:
        G1=g(i);p2,s,_=cv2.calcOpticalFlowPyrLK(p0,G1,p,None,winSize=(31,31),maxLevel=4);m=p2[:,0].mean(0)
        if not(20<m[0]<700 and 20<m[1]<1260) or s.sum()<5:break
        R,t=comp.pose(P,i);z=w@R.T+t;u=z[:2]/z[2];u=u*(1+comp.K1*(u@u))*556+[360,640];E.append((i,*(u-m)));p=p2;p0=G1
E=np.array(sorted(E));print(n,'frames',len(E),'max drift px',np.abs(E[:,1:]).max(0).round(1),'frame-to-frame jitter px (p95)',np.percentile(np.abs(np.diff(E[:,1:],2,axis=0)),95).round(2))
