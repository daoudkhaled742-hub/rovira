import cv2,numpy as np,pycolmap,sys,os
from PIL import Image,ImageDraw,ImageFont
from multiprocessing import Pool
cv2.setNumThreads(1)
W,H=1080,1920;F0=556.;K1=.008;Z=1.02;FO=F0*1.5*Z
KO=np.array([[FO,0,W/2],[0,FO,H/2],[0,0,1.]]);PXM=420
def tex(lines,al='c'):
    # lines: (نص، ارتفاع بالمتر، خط، شفافية)
    ims=[]
    for t,h,fn,a in lines:
        if t=='-':
            im=np.zeros((int(.09*PXM),int(h*PXM)),np.float32);c=im.shape[0]//2;im[c-3:c+3,:]=a;ims.append(im);continue
        f=ImageFont.truetype(fn+'.ttf',int(h*PXM));ar=any('\u0600'<=c<='\u06ff' for c in t)
        b=f.getbbox(t,direction='rtl' if ar else 'ltr');im=Image.new('L',(b[2]-b[0]+20,b[3]-b[1]+int(.06*PXM)),0)
        ImageDraw.Draw(im).text((10-b[0],int(.03*PXM)-b[1]),t,255,font=f,direction='rtl' if ar else 'ltr');ims.append(np.float32(im)/255*a)
    w=max(i.shape[1] for i in ims);o=[]
    for i in ims:
        p=w-i.shape[1];l=p//2 if al=='c' else p if al=='r' else 0;o.append(np.pad(i,((0,0),(l,p-l))))
    return np.pad(np.vstack(o),40)
S={ # مقطع: صور 60، مرجع، خط الأرضية، منطقة الأرضية، مركز النص، النص
'view':dict(fr=[*range(1658,1766)],ref=1700,at=(300,795),lines=[('بارك',1,'a900',1),('اسم المكان',1,'a900',1)],kind='park',t0=3,sc=.27,stretch=4.6),
'ent':dict(fr=[*range(200,248,2),*range(248,368)][:126],ref=299,edge=((170,1130),(650,855)),fl=(150,950,700,1280),at=(400,375),lines=[('اسم المشروع',.36,'a900',1),('الموقع',.125,'a700',.9)],t0=40),
'bed':dict(src='box',fr=[*range(2733,2805)],ref=2769,edge=((20,915),(430,757)),ceil=((0,235),(440,400)),vert=((440,400),(445,752)),fl=(100,900,700,1280),at=(215,530),lines=[('المساحة',.22,'a700',.9),('000',.72,'l900',1),('متر مربع',.22,'a700',.9)],t0=8),
'big':dict(src='box',fr=[*range(3665,3737)],ref=3699,edge=((30,918),(570,755)),ceil=((0,285),(570,408)),vert=((575,410),(595,745)),fl=(100,900,700,1280),at=(300,545),lines=[('السطر الأول',.5,'a900',1),('السطر الثاني',.5,'a900',1)],t0=8),
'price':dict(src='box',fr=[*range(3888,3978)],ref=3919,edge=((20,657),(490,697)),fl=(20,760,520,1280),at=(275,460),lines=[('السعر',.2,'a700',.9),('$00,000',.62,'l900',1)],t0=8),
'cta':dict(fr=[*range(4812,4704,-1)],ref=4739,edge=((270,805),(690,1050)),fl=(100,950,550,1280),at=(480,600),lines=[('روڤيرا',.36,'a900',1),('العقارية',.26,'a900',1)],t0=36),
'kit':dict(fr=[*range(652,796,2)],ref=0),
}
def rays(p):
    p=np.atleast_2d(np.float64(p));d=(p-[360,640])/F0;u=d.copy()
    for _ in range(5):u=d/(1+K1*(u**2).sum(1))[:,None]
    return np.c_[u,np.ones(len(u))]
def im(i):return cv2.imread(f'f/{i:05d}.jpg')
def view_poses(s):
    g=lambda i:cv2.cvtColor(im(i),6);sf=cv2.SIFT_create(4000,contrastThreshold=.015);m=np.zeros((1280,720),np.uint8);m[560:1180]=255
    kr,dr=sf.detectAndCompute(g(s['ref']),m);P={};rng=np.random.default_rng(1)
    for i in s['fr']:
        k,d=sf.detectAndCompute(g(i),m);M=[a for a,b in cv2.BFMatcher().knnMatch(dr,d,k=2) if a.distance<.75*b.distance]
        A=rays([kr[a.queryIdx].pt for a in M]);B=rays([k[a.trainIdx].pt for a in M]);A/=np.linalg.norm(A,axis=1)[:,None];B/=np.linalg.norm(B,axis=1)[:,None]
        def kab(a,b):
            u,_,v=np.linalg.svd(b.T@a);return u@np.diag([1,1,np.linalg.det(u@v)])@v
        best=0
        for _ in range(300):
            j=rng.choice(len(A),3,False);R=kab(A[j],B[j]);q=np.linalg.norm(A@R.T-B,axis=1)<.0035
            if q.sum()>best:best=q.sum();Q=q
        for _ in range(4):R=kab(A[Q],B[Q]);Q=np.linalg.norm(A@R.T-B,axis=1)<.0025
        P[i]=(R,np.zeros(3));
        if i%40==0:print(' view',i,len(M),Q.sum())
    return P
def smooth(P,sg):
    from scipy.ndimage import gaussian_filter1d as gf
    k=sorted(P);R0=P[k[len(k)//2]][0];rv=gf(np.array([cv2.Rodrigues(P[i][0]@R0.T)[0][:,0] for i in k]),sg,axis=0);C=gf(np.array([-P[i][0].T@P[i][1] for i in k]),sg*1.5,axis=0);o={}
    for i,a,c in zip(k,rv,C):R=cv2.Rodrigues(a)[0]@R0;o[i]=(R,-R@c)
    return o
def setup(n):
    PP={};s=S[n];fn=f'geo_{n}.npy'
    if s.get('kind')=='park':
        P=smooth(view_poses(s),1.);up=np.array([0,-1,.03]);up/=np.linalg.norm(up)   # الأفق تقريباً بالسطر 620
        h=1;c=rays([s['at']])[0];c=c*(h/-(c@up));X=np.array([1.,0,0]);Y=np.cross(up,X);Y=-Y if Y[2]>0 else Y
        sc=float(s.get('sc',.36));return P,c,X*sc,Y*sc*s.get('stretch',3.2)
    if s.get('src')=='box':
        from scipy.ndimage import gaussian_filter1d as gf
        z=np.load(f'box_{n}.npz');R0=z['R'];t=z['t'];C=-np.einsum('nji,nj->ni',R0,t);rv=np.array([cv2.Rodrigues(r)[0][:,0] for r in R0]);rv=gf(rv,1.1,axis=0);C=gf(C,1.4,axis=0)
        for k,a,q in zip(z['k'],rv,C):R=cv2.Rodrigues(a)[0];P0=(R,-R@q);PP[int(k)]=P0
        v=rays([s['at']])[0];Rr,tr=PP[s['ref']];d=Rr.T@v;q=-Rr.T@tr;c=q+d*((z['dw']-q@z['W'])/(d@z['W']));s['dbg']=list(z['e']);print(n,'dist',np.linalg.norm(c).round(2),'height',round(c@z['up']+1.5,2));return PP,c,z['X'],-z['up']
    D=s.get('src','c');r=pycolmap.Reconstruction(f'{D}/{n}/0');P={};z=2 if D=='c30' else 1
    for q in r.images.values():
        M=q.cam_from_world().matrix();P[int(q.name[:5])*z-z+1]=(M[:,:3],M[:,3])
    P=smooth(P,SG);R,t=pose(P,s['ref']);X=np.array([p.xyz for p in r.points3D.values() if p.track.length()>=4]);C=X@R.T+t;C=C[C[:,2]>0];uv=C[:,:2]/C[:,2:]*F0+[360,640]
    a=s['fl'];G=C[(uv[:,0]>a[0])&(uv[:,1]>a[1])&(uv[:,0]<a[2])&(uv[:,1]<a[3])];rng=np.random.default_rng(0);best=0
    md=np.median(G[:,2])
    for _ in range(3000):
        j=G[rng.choice(len(G),3,False)];nn=np.cross(j[1]-j[0],j[2]-j[0]);l=np.linalg.norm(nn)
        if l<1e-9:continue
        nn/=l
        if abs(nn[1])<.93 or (nn[2]*nn[1]<0):continue
        q=abs((G-j[0])@nn)<.02*md
        if q.sum()>best:best=q.sum();Q=q
    c0=G[Q].mean(0);nn=np.linalg.svd(G[Q]-c0)[2][2]
    if 'up' in s:nn=np.float64(s['up']);nn/=np.linalg.norm(nn)
    if 'ceil' in s:
        f=[np.cross(*rays(s[q])) for q in('edge','ceil','vert')];x=np.cross(f[0],f[1]);x/=np.linalg.norm(x);nl=np.cross(x,f[2]);nl/=np.linalg.norm(nl);nl*=-np.sign(nl[1]);print(n,'ransac up',(nn*-np.sign(nn[1])).round(2),'lines up',nl.round(2));nn=nl
    d=np.median(G[Q]@nn)
    if d>0:nn=-nn;d=-d      # nn لفوق باتجاه الكاميرا
    m=-d/1.5                # متر
    e=[v*(d/(v@nn)) for v in rays(s['edge'])];x=e[1]-e[0];x/=np.linalg.norm(x);w=np.cross(x,nn);v=rays([s['at']])[0];c=v*((e[0]@w)/(v@w))
    s['dbg']=[R.T@(p-t) for p in (e[0],e[1],e[1]+nn*2.75*m,e[0]+nn*2.75*m)]
    print(n,'floor',len(G),best,'up',nn.round(2),'dist m',round(np.linalg.norm(c)/m,2),'height m',round((c@nn-d)/m,2),'edge len m',round(np.linalg.norm(e[1]-e[0])/m,2))
    w2=lambda p:R.T@(p-t);return P,w2(c),R.T@x*m,R.T@-nn*m
def pose(P,i):
    if i in P:return P[i]
    ks=sorted(P);a=max([k for k in ks if k<i],default=ks[0]);b=min([k for k in ks if k>i],default=ks[-1])
    if a==b:return P[a]
    f=(i-a)/(b-a);Ra,ta=P[a];Rb,tb=P[b];rv=cv2.Rodrigues(Rb@Ra.T)[0]*f;R=cv2.Rodrigues(rv)[0]@Ra;ca=-Ra.T@ta;cb=-Rb.T@tb;return R,-R@(ca+(cb-ca)*f)
SG=float(os.environ.get('SG','1.3'));MX=None;DBG=os.environ.get('DBG')
def base(i):
    global MX
    if MX is None:
        x,y=np.meshgrid(np.arange(W),np.arange(H));x=(x+.5-W/2)/FO;y=(y+.5-H/2)/FO;k=(1+K1*(x*x+y*y))*F0;MX=(np.float32(x*k+359.5),np.float32(y*k+639.5))
    o=cv2.remap(im(i),*MX,cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE).astype(np.float32)/255
    return np.clip(o+(o-cv2.GaussianBlur(o,(0,0),1.6))*.45,0,1)
def render(a):
    n,k,out=a;s=S[n];i=s['fr'][k];b=base(i)
    if 'lines' in s:
        P,c,X,Y=GEO[n];T=TX[n];h,w=T.shape;t=(k-s['t0'])/22.
        if t>0:
            t=min(t,1);e=1-(1-t)**3;x=np.arange(w)[None]/w;m=np.clip((e*1.25-(1-x))/.25,0,1);T=T*(m*m*(3-2*m)).astype(np.float32)
            st=(s['fr'][min(k+1,len(s['fr'])-1)]-i) or 1;A=0;Sh=0;sh=s.get('shut',.5)
            L=np.array([[X/PXM],[Y/PXM]])[:,0]
            def H_(j,off):
                f0=int(np.floor(j));R0=pose(P,f0) if j==f0 else pose(P,j);R,tt=R0;O=c-X*w/2/PXM-Y*h/2/PXM+off
                return KO@np.c_[R@L[0],R@L[1],R@O+tt]
            for q in(-.4,0,.4):
                M=H_(i+q*sh*st,0);A=A+cv2.warpPerspective(T,M,(W,H),flags=cv2.INTER_LINEAR)/3
            if s.get('kind')!='park':
                TB=cv2.GaussianBlur(T,(0,0),7);Sh=cv2.warpPerspective(TB,H_(i,Y*.022+X*.008),(W,H),flags=cv2.INTER_LINEAR)
            if s.get('kind')=='park':
                lum=cv2.cvtColor(b,6);A=A[...,None]*.86;ref=cv2.GaussianBlur(lum,(0,0),40)+.03
                tx=np.clip(lum/ref,.45,1.5)[...,None];ink=np.array([.70,.90,.86],np.float32)*(.70+.30*tx)
                sd=cv2.GaussianBlur(A[...,0],(0,0),9)[...,None];b=b*(1-.42*sd*(1-A));b=b*(1-A)+ink*A
            else:
                ink=np.array(s.get('ink',(.27,.33,.38)),np.float32);A=A[...,None]*s.get('al',.76);b=b*(1-.20*Sh[...,None]*(1-A));b=b*(1-A*(1-ink))
    if DBG and 'dbg' in s:
        R,tt=pose(P,i);q=np.array(s['dbg'])@R.T+tt;q=q@KO.T;q=q[:,:2]/q[:,2:];b=b.copy();cv2.polylines(b,[np.int32(q).reshape(-1,1,2)],True,(0,0,1),4)
    cv2.imwrite(out,np.uint8(np.clip(b,0,1)*255+.5),[cv2.IMWRITE_JPEG_QUALITY,95])
def load(names):
    global GEO,TX;GEO={};TX={}
    for n in names:
        if 'lines' in S[n]:GEO[n]=setup(n);TX[n]=tex(S[n]['lines'])
if __name__=='__main__':
    ns=sys.argv[2].split(',');load(ns);J=[]
    if sys.argv[1]=='t':
        os.makedirs('t',exist_ok=True)
        for n in ns:
            L=len(S[n]['fr'])
            for q in(.3,.5,.72,.97):J.append((n,int(L*q),f't/{n}{q}.jpg'))
        Pool(4).map(render,J)
        for n in ns:cv2.imwrite(f't_{n}.jpg',np.hstack([cv2.resize(cv2.imread(f't/{n}{q}.jpg'),(540,960),interpolation=3) for q in(.3,.5,.72,.97)]))
    else:
        os.makedirs('o',exist_ok=True)
        for n in ns:J+=[(n,k,f'o/{n}_{k:04d}.jpg') for k in range(len(S[n]['fr']))]
        Pool(4).map(render,J,chunksize=8)
