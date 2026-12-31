# تتبع بغرفة معروفة الشكل: أرضية + حائط + سقف، والكاميرا تنحسب من نقاط لازقة عليهم
import cv2,numpy as np,sys,comp,time
from scipy.optimize import least_squares
B={'price':dict(fr=(3886,4000),edge=((0,655),(515,697)),ceil=((0,330),(560,330)),vert=((562,330),(516,697)),xl=-.45,up=(.07,-.97,-.24)),
'bed':dict(fr=(2732,2808),edge=((0,923),(430,757)),ceil=((0,235),(440,400)),vert=((440,400),(445,752)),xl=-9),
'big':dict(fr=(3664,3742),edge=((30,918),(570,755)),ceil=((0,285),(570,408)),vert=((575,410),(595,745)),xl=-9)}
n=sys.argv[1];b=B[n];ref=comp.S[n]['ref'];ry=comp.rays;t0=time.time()
nl=lambda k:np.cross(*ry(b[k]))
X=np.cross(nl('edge'),nl('ceil'));X/=np.linalg.norm(X);X*=np.sign(X[0]);up=np.cross(X,nl('vert'));up/=np.linalg.norm(up);up*=-np.sign(up[1])
if 'up' in b:
    u=np.array(b['up']);print('lines up',up.round(3));up=u-(u@X)*X;up/=np.linalg.norm(up)
hf=-1.5;e=[v*(hf/(v@up)) for v in ry(b['edge'])]
if 'up' in b:X=e[1]-e[0];X/=np.linalg.norm(X)
W=np.cross(X,up);W*=np.sign(W@e[1]);dw=(e[0]@W+e[1]@W)/2
c=[v*(dw/(v@W)) for v in ry(b['ceil'])];hc=np.mean([q@up for q in c]);print(n,'X',X.round(3),'up',up.round(3),'wall dist',round(dw,2),'ceil h',[round(q@up+1.5,2) for q in c],'corner x',round(e[1]@X,2))
xl,xr=e[0]@X+b['xl'],e[1]@X
def cast(p,R,t):
    d=ry(p)@R;C=-R.T@t;o=np.full((len(d),3),np.nan)
    for N,h in((up,hf),(W,dw),(up,hc)):
        den=d@N;s=(h-C@N)/np.where(abs(den)<1e-6,1e-6,den);q=C+d*s[:,None]
        ok=(s>0)&(q@up>hf-.01)&(q@up<hc+.01)&(q@W<dw+.01)&(q@X>xl+.05)&(q@X<xr-.05);o[ok&np.isnan(o[:,0])]=q[ok&np.isnan(o[:,0])]
    return o
def proj(q,R,t):
    c=q@R.T+t;u=c[:,:2]/np.maximum(c[:,2:],.05);return u*(1+comp.K1*(u**2).sum(1))[:,None]*556+[360,640]
g=lambda i:cv2.createCLAHE(2.5,(12,8)).apply(cv2.cvtColor(comp.im(i),6))
lk=dict(winSize=(27,27),maxLevel=4,criteria=(3,40,.005));P={};st=[]
def run(FR):
    R,t=np.eye(3),np.zeros(3);pts=np.zeros((0,2),np.float32);Q=np.zeros((0,3));G=None
    for i in FR:
        G1=g(i)
        if G is not None:
            q,s,_=cv2.calcOpticalFlowPyrLK(G,G1,pts[:,None],None,**lk);r,s2,_=cv2.calcOpticalFlowPyrLK(G1,G,q,None,**lk);q=q[:,0]
            ok=(s[:,0]&s2[:,0]).astype(bool)&(np.linalg.norm(r[:,0]-pts,axis=1)<.5)&(q>8).all(1)&(q[:,0]<712)&(q[:,1]<1272);pts,Q=q[ok],Q[ok]
            def f(x):return (proj(Q,cv2.Rodrigues(x[:3])[0]@R,cv2.Rodrigues(x[:3])[0]@t+x[3:])-pts).ravel()
            x=np.zeros(6)
            for sc in(2.,.6):x=least_squares(f,x,loss='cauchy',f_scale=sc,max_nfev=25).x
            er=np.linalg.norm(f(x).reshape(-1,2),axis=1);dR=cv2.Rodrigues(x[:3])[0];R,t=dR@R,dR@t+x[3:];k=er<3.5;st.append((i,len(pts),k.sum(),np.median(er)));pts,Q=pts[k],Q[k]
        P[i]=(R,t);M=np.full(G1.shape,255,np.uint8)
        for p in pts:cv2.circle(M,(int(p[0]),int(p[1])),12,0,-1)
        for y in range(0,1280,128):
            for x_ in range(0,720,120):
                have=((pts[:,0]//120==x_//120)&(pts[:,1]//128==y//128)).sum()
                if have<9:
                    c=cv2.goodFeaturesToTrack(G1[y:y+128,x_:x_+120],9-int(have),.04,12,mask=M[y:y+128,x_:x_+120])
                    if c is not None:
                        c=c[:,0]+[x_,y];o=cast(c,R,t);k=~np.isnan(o[:,0]);pts=np.r_[pts,c[k].astype(np.float32)];Q=np.r_[Q,o[k]]
        G=G1
a,z=b['fr'];run(range(ref,z+1));run(range(ref,a-1,-1));st.sort()
print(n,'worst med err',round(max(s[3] for s in st),2),'min inl',min(s[2] for s in st),st[::len(st)//5],round(time.time()-t0),'s')
K=sorted(P);RV=np.array([np.r_[cv2.Rodrigues(P[k][0])[0][:,0],-P[k][0].T@P[k][1]] for k in K])
from scipy.ndimage import gaussian_filter1d as gf
print('jitter rot px/pos mm',(abs(RV-gf(RV,1.2,axis=0)).max(0)*[556]*1).round(2) if 0 else (abs(RV-gf(RV,1.2,axis=0)).max(0)*np.r_[[556]*3,[1000]*3]).round(2))
np.savez(f'box_{n}.npz',k=K,R=np.array([P[k][0] for k in K]),t=np.array([P[k][1] for k in K]),X=X,up=up,W=W,dw=dw,e=np.array([X*xl+W*dw+up*hf,e[1],X*xr+W*dw+up*hc,X*xl+W*dw+up*hc]))
