import sys,os,cv2,numpy as np,onnxruntime as ort
from meta3 import SH
o=ort.SessionOptions();o.intra_op_num_threads=int(os.environ.get('TH','4'));S=ort.InferenceSession('rife.onnx',o)
def ld(n,i,N):
  p=f'{n}/{min(i,N-1):04d}.png';blue=os.path.isdir('frb/'+n)  # shots with the car were redone in blue: never mix in a black frame
  x=cv2.imread(('frb/' if blue else 'fr/')+p);assert x is not None,p;return x
def rife(a,b,f):
  p=lambda x:cv2.copyMakeBorder(x,0,0,8,8,cv2.BORDER_REPLICATE)[:,:,::-1].transpose(2,0,1)[None].astype('f4')/255
  r=S.run(None,{'img0':p(a),'img1':p(b),'timestep':np.array([f],'f4')})[0][0].transpose(1,2,0)[:,:,::-1]
  return (np.clip(r[:,8:728],0,1)*255+.5).astype('u1')
from meta3 import CL
from scenes_meta import SH as S1
FP={n:f for n,a,b,f in S1};LN={n:b-a for n,a,b,f in S1}
import re
src=open('scenes2.py').read();m0=re.search(r"^NEW=(\[.*\])$",open('scenes3.py').read(),re.M).group(1);m=re.search(r"^NEW=(\[.*\])$",src,re.M).group(1)
for n,a,b,f in [q for z in(m,m0) for q in eval(re.sub(r"\('(\w+)',\w+,",r"('\1',",z))]: FP[n]=f;LN[n]=b-a
os.makedirs('full3',exist_ok=True)
sel=sys.argv[1].split(',') if len(sys.argv)>1 else None
for n,a,b,s0,s1 in CL:
  if sel and n not in sel: continue
  f=FP[n];N=max(2,round(LN[n]*f)+1)
  for g in range(round(a*30),round(b*30)):
    q=f'full3/{g:04d}.png'
    if os.path.exists(q): continue
    p=min(max(0,(s0+(s1-s0)*(g/30-a)/(b-a))*f),N-1);k=int(p);r=p-k
    im=ld(n,k,N) if r<.04 else ld(n,k+1,N) if r>.96 else rife(ld(n,k,N),ld(n,k+1,N),r)
    cv2.imwrite(q,im)
