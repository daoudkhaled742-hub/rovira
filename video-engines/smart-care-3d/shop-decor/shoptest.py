import sys;from shop import *
import scenes2 as S2
S2.carset=S0.carset
w,h,spp=int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]);s=reset(w,h,spp);s.render.threads_mode='FIXED';s.render.threads=int(sys.argv[5]);c=sys.argv[1]
if c=='decor':
  S0.carset();S0.frontplate();cam((1.75,-6.5,1.0),(-.05,-.4,1.42),29)
else:
  S0.carset();S0.frontplate();o=S2.paperob('wasl.png',.66,.933,.12);o.location=(-.12,-5.3,1.27);o.rotation_euler=(math.radians(88),0,-.22);area('hk',(-2,-9,3),(.3,-4.5,1.3),2,2,70);cam((-1.2,-9.0,1.15),(.14,-2,1.42),36.5)
s.render.filepath=f'{D}/shop_{c}.png';bpy.ops.render.render(write_still=True)
