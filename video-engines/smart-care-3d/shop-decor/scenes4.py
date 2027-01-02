"""Ad 3 again, inside the shop's real room and with its own receipt."""
import sys,shop
import scenes as S0,scenes3 as S3
from scenes3 import *
def use(img):
  for m in bpy.data.materials:
    if m.name.startswith('paper'):
      for n in m.node_tree.nodes:
        if n.type=='TEX_IMAGE': n.image=bpy.data.images.load(D+'/'+img)
def find(n): return next(x[1] for x in S0.SHOTS if x[0]==n)
class HOLD4(find('HOLD')):
  def build(s): super().build();use('wasl_st.png')
_P=find('P')
class P4(_P):
  def build(s):
    super().build();use('wasl_plain.png');s.i.scale=(.53,)*3;s.R.scale=(.53,)*3;s.sg.hide_render=True
  def frame(s,u,t):
    _P.frame(s,u,t);c=.62;z=mix(4.2,.02,ei(t/c)) if t<c else .02+3.6*sm((t-c-.14)/.55);o=3.2*sm((t-c-.14)/.6);s.i.location=(-1.39,-1.145,.02)
    s.R.location=(-1.39-o,-1.145-.4*sm((t-c-.14)/.6),z);s.sg.hide_render=True;sh=.06*math.exp(-max(0,t-c)*7)*(t>c)
    cam((-1.9+.3*u,-5.6+.3*u+sh*math.sin(t*80),6.3-.3*u+sh*math.cos(t*90)),(.12,.35,.2),36.5)
for i,x in enumerate(S0.SHOTS):
  if x[0] in('HOLD','P'): S0.SHOTS[i]=(x[0],{'HOLD':HOLD4,'P':P4}[x[0]])+tuple(x[2:])
PRE={'BUY','FACE','CRO','ORB','ASK','DOR','EYE','G','U'}   # no shop name before "Smart Care"; the neon wolf needs a clean column
def go(n,*a,**k): shop.SIGN=n not in PRE;shop.COL=n not in('G','U');S0.run(n,*a,**k)
if __name__=='__main__':
  if sys.argv[1]=='prev':
    for n in sys.argv[3:]: go(n,[float(x) for x in sys.argv[2].split(',')],360,640,8,'pv',2)
  else:
    n=sys.argv[1];out=sys.argv[3];rg=[i for i in range(int(sys.argv[4]),int(sys.argv[5])+1) if not os.path.exists(f'{D}/{out}/{n}/{i:04d}.png')];go(n,only=rg,th=int(sys.argv[2]),out=out)
