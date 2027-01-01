import sys,os,cv2,numpy as np,onnxruntime as ort
from scenes_meta import SH
o=ort.SessionOptions();o.intra_op_num_threads=int(os.environ.get('TH','4'));S=ort.InferenceSession('rife.onnx',o)
def ld(n,i,N): return cv2.imread(f'fr/{n}/{min(i,N-1):04d}.png')
def rife(a,b,f):
  p=lambda x:cv2.copyMakeBorder(x,0,0,8,8,cv2.BORDER_REPLICATE)[:,:,::-1].transpose(2,0,1)[None].astype('f4')/255
  r=S.run(None,{'img0':p(a),'img1':p(b),'timestep':np.array([f],'f4')})[0][0].transpose(1,2,0)[:,:,::-1]
  return (np.clip(r[:,8:728],0,1)*255+.5).astype('u1')
os.makedirs('full',exist_ok=True)
for n,a,b,f in SH:
  if len(sys.argv)>1 and n not in sys.argv[1].split(','): continue
  N=max(2,round((b-a)*f)+1);i0=round(a*30);i1=round(b*30)
  if n=='U': i1=round(55.3*30)
  for g in range(i0,i1):
    q=f'full/{g:04d}.png'
    if os.path.exists(q): continue
    p=min(max(0,(g/30-a)*f),N-1);k=int(p);r=p-k
    im=ld(n,k,N) if r<.02 else ld(n,k+1,N) if r>.98 else rife(ld(n,k,N),ld(n,k+1,N),r)
    cv2.imwrite(q,im)
