import sys,os,cv2,numpy as np,subprocess
from meta3 import SH,T as TT
a0,a1,out=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3];one='--png' in sys.argv
W,H=1080,1920
ms=cv2.imread('wolf_mask.png',0);ms=ms[280:1840,140:1620];cs,_=cv2.findContours(ms,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE)
sil=np.zeros_like(ms);cv2.drawContours(sil,cs,-1,255,-1)
lg=cv2.imread('logo_full.png',-1)[:,:,3]
PORT=[16.29,28.8,35.25,43.37];WH=[(4.11,-1),(5.5,1),(8.6,-1),(10.4,1),(12.5,-1),(17.1,1),(22.85,-1),(24.4,1),(31.2,-1),(33.5,1),(38.72,-1),(41.5,1)];FL=[3.25,7.3,9.42,18.86,20.9,26.6,29.85,36.2,37.7]
GOLD=[(0,312),(375,483),(732,798),(1005,1058),(1086,1131),(1161,1299)]
rg=np.random.default_rng(3);gr=[cv2.GaussianBlur(rg.standard_normal((H,W)).astype('f4'),(0,0),.8)*2.6 for _ in range(6)]
yy,xx=np.mgrid[0:H,0:W].astype('f4');vg=(1-.34*np.clip((((xx-W/2)/(W*.75))**2+((yy-H/2)/(H*.68))**2),0,1)**1.4)[:,:,None]
LAST=round(54.2*30)-1;cache={}
def base(i):
  i=max(0,i)
  if i not in cache:
    if len(cache)>6: cache.clear()
    x=cv2.resize(cv2.imread(f'full4/{i:04d}.png'),(W,H),interpolation=cv2.INTER_LANCZOS4).astype('f4')
    x=np.clip(x+.55*(x-cv2.GaussianBlur(x,(0,0),1.5)),0,255)
    b,g,r=x[:,:,0],x[:,:,1],x[:,:,2];m=np.maximum(b,g);s=np.clip((r-m)/60,0,1);warm=np.clip((g-b-3)/12,0,1) if any(p<=i<q for p,q in GOLD) else np.clip((g-b-14)/26,0,1);s=s*(1-warm)  # keep gold, purify red
    x[:,:,0]=b*(1-.78*s);x[:,:,1]=g*(1-.80*s)
    br=cv2.resize(np.clip(x-165,0,255),(W//4,H//4),interpolation=cv2.INTER_AREA);gl=cv2.GaussianBlur(br,(0,0),7)*.55+cv2.GaussianBlur(br,(0,0),26)*.55
    x=x+cv2.resize(gl,(W,H));cache[i]=x
  return cache[i]
def zoom(x,z,dx=0,dy=0): return cv2.warpAffine(x,np.float32([[z,0,W/2*(1-z)+dx],[0,z,H/2*(1-z)+dy]]),(W,H),borderMode=cv2.BORDER_REFLECT)
def place(m,w,cx,cy,rot=0,ax=.5,ay=.5):
  s=w/m.shape[1];c,n=np.cos(rot)*s,np.sin(rot)*s;px,py=m.shape[1]*ax,m.shape[0]*ay
  M=np.float32([[c,-n,cx-c*px+n*py],[n,c,cy-n*px-c*py]])
  if s<.5: m=cv2.resize(m,None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA);M[:,:2]*=2
  return cv2.warpAffine(m,M,(W,H),flags=cv2.INTER_LINEAR).astype('f4')/255
def portal(t,c):
  u=(t-c+.34)/.62  # 0..1
  ci=round({16.29:16.1,43.37:43.3}.get(c,c)*30);A=base(min(round(t*30),ci-1));B=base(max(round(t*30),ci))
  w=330*np.exp(max(0,u-.28)/.72*3.05) if u>.28 else 330*(1-(1-u/.28)**3);rot=-.16*(1-min(1,u/.5))**2
  cy=H*.5;k=np.clip(u/.28,0,1)
  mS=place(sil,max(8,w),W/2,cy,rot,.5,.52);mL=place(ms,max(8,w),W/2,cy,rot,.5,.52)
  A=zoom(A,1+.22*max(0,u)**2);d=1-.55*min(1,u*2.2);A=A*d if u<1 else A
  B=zoom(B,1.16-.16*min(1,max(0,u)))
  s=mS[:,:,None]*np.clip((u-.16)/.16,0,1);x=A*(1-s)+B*s
  g=cv2.resize(mL,(W//4,H//4),interpolation=cv2.INTER_AREA);g1=cv2.resize(cv2.GaussianBlur(g,(0,0),5),(W,H));g2=cv2.resize(cv2.GaussianBlur(g,(0,0),18),(W,H))
  f=1-np.clip((u-.72)/.28,0,1)
  x=x*(1-mL[:,:,None]*f)+255*mL[:,:,None]*f
  x+=(g1[:,:,None]*np.float32([35,35,235])*1.3+g2[:,:,None]*np.float32([10,10,255])*1.3)*f*k
  return x
def mblur(x,L):
  if L<3: return x
  s=cv2.resize(x,(W//2,H//2),interpolation=cv2.INTER_AREA);return cv2.resize(cv2.blur(s,(max(1,int(L//2)),1),borderType=cv2.BORDER_REFLECT),(W,H))
def frame(i):
  t=i/30;p=next((c for c in PORT if -.34<=t-c<.28),None)
  if p: x=portal(t,p)
  else:
    x=base(i);w=next(((c,d) for c,d in WH if abs(t-c)<.15),None)
    if w:
      q=(t-w[0])/.15;e=(1-abs(q))**2;x=mblur(zoom(x,1.02+.5*e,(-1 if q<0 else 1)*w[1]*330*e),300*e)
    for c in FL:
      if 0<=t-c<.2: x=x+150*(1-(t-c)/.2)**2*np.clip(1-np.abs(yy-H*.45)/(H*.5),0,1)[:,:,None]
  if t>=47.55:   # official logo on the final beat
    k=np.clip((t-47.55)/.28,0,1);k=1-(1-k)**3;x=cv2.resize(cv2.GaussianBlur(cv2.resize(x,(W//4,H//4)),(0,0),1+5*k),(W,H))*(1-.80*k)
    m=place(lg,1180*(1.12-.12*k+.012*(t-47.55)),W/2+18,H*.44,0,.425,.5)*k
    sh=np.clip(1-np.abs(xx+yy*.35-(-500+(t-47.65)*1900))/170,0,1);g=cv2.resize(cv2.GaussianBlur(cv2.resize(m,(W//4,H//4)),(0,0),11),(W,H))
    x=x*(1-m[:,:,None])+m[:,:,None]*(232+23*sh[:,:,None])+g[:,:,None]*np.float32([20,16,215])*.95
  x=x*vg
  q=f'ovc/{i:04d}.png'
  if os.path.exists(q):
    o=cv2.imread(q,-1).astype('f4');al=o[:,:,3:]/255
    sh=cv2.resize(cv2.GaussianBlur(cv2.dilate(cv2.resize(al[:,:,0] if al.ndim==3 else al,(W//8,H//8),interpolation=cv2.INTER_AREA),np.ones((7,7))),(0,0),11),(W,H))
    if t<43.3: x=x*(1-.62*np.clip(sh*1.25,0,1)[:,:,None])   # the real room is bright: darken softly behind the words
    x=np.clip(x,0,255)*(1-al)+o[:,:,:3]*al
  return np.clip(x+gr[i%6][:,:,None],0,255).astype('u1')
if one:
  os.makedirs(out,exist_ok=True)
  for i in map(int,sys.argv[4].split(',')): cv2.imwrite(f'{out}/{i:04d}.png',frame(i))
else:
  p=subprocess.Popen(f'ffmpeg -y -v error -f rawvideo -pix_fmt bgr24 -s {W}x{H} -r 30 -i - -c:v libx264 -preset medium -crf 17 -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 {out}'.split(),stdin=subprocess.PIPE)
  for i in range(a0,a1): p.stdin.write(frame(i).tobytes())
  p.stdin.close();sys.exit(p.wait())
