import sys,os,json,math,random;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)));from lib import *
import numpy as np
D=os.path.dirname(os.path.abspath(__file__))
def cl(x,a=0,b=1): return max(a,min(b,x))
def sm(x): x=cl(x);return x*x*(3-2*x)
def eo(x): x=cl(x);return 1-(1-x)**3
def ei(x): x=cl(x);return x**3
def mix(a,b,k):
  return tuple(p+(q-p)*k for p,q in zip(a,b)) if hasattr(a,'__len__') else a+(b-a)*k
RED=(1,.004,.004);ICE=(.55,.85,1)
def glow(n,c,e): m=mat(n,(0,0,0),1,emit=c,es=e);m.cycles.emission_sampling='NONE';return m
def setE(m,e): bsdf(m).inputs['Emission Strength'].default_value=e
def text(s,size,ex,m,font='a900',bev=.02,align='CENTER'):
  c=bpy.data.curves.new('t','FONT');c.body=s;c.font=bpy.data.fonts.load(f'{D}/{font}.ttf');c.size=size;c.extrude=ex;c.bevel_depth=bev;c.bevel_resolution=3;c.align_x=align;c.align_y='CENTER'
  c.materials.append(m);o=bpy.data.objects.new('t',c);bpy.context.scene.collection.objects.link(o);return o
def wolf(size,ex,m):
  c=bpy.data.curves.new('wolf','CURVE');c.dimensions='2D';c.fill_mode='BOTH';c.extrude=ex;c.bevel_depth=ex*.25
  for P in json.load(open(D+'/wolf.json')):
    s=c.splines.new('POLY');s.points.add(len(P)-1);s.use_cyclic_u=True
    for p,q in zip(s.points,P): p.co=(q[0]*size,q[1]*size,0,1)
  c.materials.append(m);o=bpy.data.objects.new('wolf',c);bpy.context.scene.collection.objects.link(o);return o
def filmmat(n='film',tint=(.75,.9,1),a=.10,edge=.0):
  m=bpy.data.materials.new(n);m.use_nodes=True;t=m.node_tree;t.nodes.clear()
  o=t.nodes.new('ShaderNodeOutputMaterial');tr=t.nodes.new('ShaderNodeBsdfTransparent');tr.inputs[0].default_value=(*[1-(1-x)*.5 for x in tint],1)
  gl=t.nodes.new('ShaderNodeBsdfGlossy');gl.inputs['Roughness'].default_value=.03;fr=t.nodes.new('ShaderNodeFresnel');fr.inputs[0].default_value=1.55
  ad=t.nodes.new('ShaderNodeMath');ad.operation='ADD';ad.inputs[1].default_value=a*.5;t.links.new(fr.outputs[0],ad.inputs[0])
  mx=t.nodes.new('ShaderNodeMixShader');t.links.new(ad.outputs[0],mx.inputs[0]);t.links.new(tr.outputs[0],mx.inputs[1]);t.links.new(gl.outputs[0],mx.inputs[2])
  em=t.nodes.new('ShaderNodeEmission');em.inputs[0].default_value=(*tint,1);em.inputs[1].default_value=edge
  ax=t.nodes.new('ShaderNodeAddShader');t.links.new(mx.outputs[0],ax.inputs[0]);t.links.new(em.outputs[0],ax.inputs[1]);t.links.new(ax.outputs[0],o.inputs[0])
  m.cycles.emission_sampling='NONE';return m
def wipe(pm,col=(.5,.85,1)):
  """Paint gets dull before the film front and mirror-like after it. Returns the control value node (front in metres along Y)."""
  t=pm.node_tree;b=bsdf(pm);N=t.nodes.new;L=t.links.new
  tc=N('ShaderNodeTexCoord');sp=N('ShaderNodeSeparateXYZ');L(tc.outputs['Object'],sp.inputs[0])
  v=N('ShaderNodeValue');d=N('ShaderNodeMath');d.operation='SUBTRACT';L(sp.outputs[1],d.inputs[0]);L(v.outputs[0],d.inputs[1])  # >0 = bare
  r=N('ShaderNodeMapRange');r.inputs['From Min'].default_value=-.02;r.inputs['From Max'].default_value=.02;r.inputs['To Min'].default_value=.0;r.inputs['To Max'].default_value=.3
  L(d.outputs[0],r.inputs[0]);L(r.outputs[0],b.inputs['Coat Roughness'])
  a=N('ShaderNodeMath');a.operation='ABSOLUTE';L(d.outputs[0],a.inputs[0])
  e=N('ShaderNodeMapRange');e.inputs['From Min'].default_value=0;e.inputs['From Max'].default_value=.045;e.inputs['To Min'].default_value=14;e.inputs['To Max'].default_value=0
  L(a.outputs[0],e.inputs[0]);b.inputs['Emission Color'].default_value=(*col,1);L(e.outputs[0],b.inputs['Emission Strength']);pm.cycles.emission_sampling='NONE'
  return v.outputs[0]
# ---------- car sets
def carset(rigk=1,lights=True,**k):
  r=car(D+'/glb/gls.glb');studio(**k);L=rig(rigk)
  led=bpy.data.materials['led'];pl=text('SMART',.105,.004,mat('pl',(.9,.9,.9),.3,0,1),'l900',.001)
  if lights:   # parking lights: on, but dim
    m=glow('park',(1,.86,.62),3.4);bpy.data.objects['Object_16'].data.materials[0]=m
    for x in(-.72,.72): area('pk',(x,-2.5,.80),(x*1.15,-4.6,.0),.26,.08,0,(1,.86,.66),38)
    for n in('red1','red2'): setE(bpy.data.materials[n],1.5)
  return r,L,led
def frontplate():
  o=[x for x in bpy.data.objects if x.type=='FONT'][0];o.location=(0,-2.665,.47);o.rotation_euler=(math.radians(86),0,0);return o
class A: # hook: question mark neon + car
  def build(s):
    s.r,s.L,s.led=carset();frontplate().hide_render=True
    s.g=mat('q',(.75,.004,.004),.15,0,1,emit=(1,0,0),es=0);s.q=text('؟',2.5,.13,s.g,'a900',.012);s.q.rotation_euler=(math.radians(90),0,0)
    s.p=area('ql',(0,-3.9,1.4),(0,0,.6),1.0,1.4,0,(1,.05,.04));s.p.visible_glossy=False
    s.e=[x.data.energy for x in s.L]
  def frame(s,u,t):
    # lights strike one after another, then the question mark ignites on "سؤال"
    k=sm(t/.55)*(1 if t>.3 or int(t*30)%4<2 else .25)
    setE(s.led,9*k)
    for l,e in zip(s.L,s.e): l.data.energy=e*(.12+.88*k)
    f=sm((t-.14)/.18)*(1 if t>.5 or int(t*30)%3 else .35);setE(s.g,.55*f);s.p.data.energy=210*f
    fl=sm((t-3.0)/1.1);s.q.location=(-.15,-3.3,2.15+.03*math.sin(t*2));s.q.rotation_euler=(math.radians(90),0,-.5+.62*sm(t/4.4)+fl*.5)
    cam(mix((-2.5,-9.0,.6),(-1.4,-7.9,1.0),sm(u)),mix((-.05,-2.5,1.5),(-.05,-2.3,1.45),u),40)
class B: # push onto the hood
  def build(s): carset();frontplate().hide_render=True
  def frame(s,u,t):
    k=sm(u);cam(mix((-3.3,-6.4,.55),(-1.05,-4.0,1.9),k),mix((.1,-1.2,.85),(.15,-1.55,.98),k),mix(36,44,k))
class C: # film sweeps the body
  def build(s): carset();frontplate().hide_render=True;s.v=wipe(bpy.data.materials['paint'])
  def frame(s,u,t):
    s.v.default_value=mix(-2.9,2.9,sm(u*1.08));cam(mix((-3.7,-5.9,2.0),(-4.3,-5.1,1.75),u),(.25,-.55,.85),31)
class G: # neon wolf behind the car
  def build(s):
    s.r,s.L,s.led=carset(es=4);frontplate();s.g=glow('wolfneon',(1,1,1),0);w=wolf(2.9,.03,s.g);w.rotation_euler=(math.radians(90),0,0);w.location=(.05,2.6,2.95)
    for n in [o for o in bpy.data.objects if o.name.startswith('rl')]: n.hide_render=True
    s.h=glow('halo',RED,0);h=wolf(2.9,.01,s.h);h.rotation_euler=(math.radians(90),0,0);h.location=(.05,2.8,2.95);h.scale=(1.05,1.05,1)
  def frame(s,u,t,k=None):
    k=sm(t/.3)*(1 if t>.35 or int(t*30)%3 else .3);setE(s.g,7*k);setE(s.h,4*k)
    cam(mix((-1.6,-8.2,.75),(-.9,-7.6,.85),u),(0,0,1.75),40)
class I: # film pieces fly to their panels
  def build(s):
    carset();frontplate();o=bpy.data.objects['Object_4'];bpy.context.view_layer.objects.active=o
    for x in bpy.data.objects: x.select_set(False)
    o.select_set(True);bpy.ops.object.duplicate();d=bpy.context.object
    for m in list(d.modifiers): d.modifiers.remove(m)
    bpy.ops.object.mode_set(mode='EDIT');bpy.ops.mesh.select_all(action='SELECT');bpy.ops.mesh.separate(type='LOOSE');bpy.ops.object.mode_set(mode='OBJECT')
    P=[x for x in bpy.data.objects if x.name.startswith('Object_4') and x!=o];s.P=[]
    fm=filmmat('piece',ICE,.12,.06)
    for x in P:
      if len(x.data.polygons)<1800: bpy.data.objects.remove(x);continue
      x.data.materials.clear();x.data.materials.append(fm);me=x.data
      N=[v.normal.copy() for v in me.vertices]
      for v,n in zip(me.vertices,N): v.co+=n*.006
      cc=sum((v.co for v in me.vertices),V())/len(me.vertices)
      w=x.modifiers.new('w','WIREFRAME') if 0 else None
      s.P.append((x,cc))
    s.P.sort(key=lambda p:p[1].y);s.fm=fm
  def frame(s,u,t):
    for i,(x,c) in enumerate(s.P):
      k=1-eo((t-.08*i-.1)/1.05)
      d=V((math.copysign(1.5,c.x) if abs(c.x)>.3 else 0,-.9 if c.y<-1.6 and c.z<.95 else 0,1.25 if abs(c.x)<.3 and c.z>.95 else .15))
      x.location=d*k;x.rotation_euler=(.25*k*d.y,.28*k*(1 if c.x>0 else -1),0)
      
    fl=max(0,1-abs(t-1.35)/.22);[n for n in s.fm.node_tree.nodes if n.type=='EMISSION'][0].inputs[1].default_value=.07*(1-sm((t-1.3)/.5))+.8*fl
    cam(mix((-4.9,-6.3,2.3),(-4.1,-6.6,1.7),sm(u)),(0,-.3,.9),33)
class J: # closed doors glide
  def build(s): carset()
  def frame(s,u,t): cam(mix((-3.4,1.5,1.25),(-3.1,-.9,1.15),sm(u)),mix((-.9,.75,1.0),(-.9,-.5,.95),sm(u)),40)
class L_: # light sweep along the flank, macro
  def build(s): carset(.8);s.a=area('sw',(-3.4,0,1.5),(-.9,0,.9),.28,1.9,150)
  def frame(s,u,t):
    y=mix(2.4,-2.6,sm(u));s.a.location=(-3.0,y,1.9);cam(mix((-2.15,-2.7,1.28),(-2.0,-2.0,1.2),u),mix((-.86,.0,.98),(-.86,.5,.98),u),44,(-.9,-.55,1),4)
class O: # giant 12
  def build(s):
    carset();frontplate();s.m=mat('gold',(.95,.66,.28),.12,1,1,emit=(1,.55,.12),es=.25);s.n=text('12',2.35,.16,s.m,'l900',.03)
    l=area('gk',(2.5,-8,3.2),(0,-4,1.3),2,2,260,(1,.9,.75))
  def frame(s,u,t):
    k=eo((t-.30)/.45);s.n.location=(0,-3.85,mix(3.6,1.05,k));s.n.rotation_euler=(math.radians(90),0,mix(-1.5,.28,eo((t-.3)/1.1))-.12*u);s.n.hide_render=t<.3
    cam(mix((-1.7,-9.4,.95),(-1.0,-8.9,1.05),u),(0,-2,1.45),40)
class R: # rear three quarter glide
  def build(s): carset()
  def frame(s,u,t): k=sm(u);cam(mix((4.2,5.6,1.0),(4.9,2.2,1.35),k),mix((0,1.1,.9),(0,.55,.95),k),33)
class T: # the face: headlights strike
  def build(s):
    s.r,s.L,s.led=carset(.45,lights=False,es=4);frontplate().hide_render=True;s.b=[]
    s.h=glow('drl',(.85,.94,1),0)
    for x in(-.72,.72):
      a=area('hl',(x,-2.48,.86),(x*1.1,-9,.2),.3,.12,0,(.85,.93,1),60);s.b.append(a)
    bpy.data.objects['Object_16'].data.materials[0]=s.h
  def frame(s,u,t):
    k=(1 if t>.42 else (1 if int(t*30)%4<2 else .1))*(t>.22);k=max(k,.10);setE(s.h,26*k)
    for a in s.b: a.data.energy=120*k
    cam(mix((-.25,-5.6,.72),(0,-4.7,.78),sm(u)),(0,-2,.86),46)
class U: # finale
  def build(s):
    G.build(s)
  def frame(s,u,t):
    setE(s.g,7);setE(s.h,4);k=sm(u);cam(mix((-4.0,-6.9,.7),(-1.1,-8.8,.8),k),mix((-.1,.0,1.45),(0,0,1.75),k),mix(34,38,k))
# ---------- macro sets
def macro(dark=True,led=7):
  """Curved glossy panel, 1 unit = 10 cm, hex light ceiling reflected in it."""
  n=90;v=[];f=[]
  for i in range(n+1):
    for j in range(n+1):
      x=-5+10*i/n;y=-6+14*j/n;v.append((x,y,hz(x,y)))
  for i in range(n):
    for j in range(n): a=i*(n+1)+j;f.append((a,a+n+1,a+n+2,a+1))
  pm=paint('mp');
  for nd in pm.node_tree.nodes:
    if nd.type=='TEX_VORONOI': nd.inputs['Scale'].default_value=420
  p=mesh('panel',v,f,pm)
  for q in p.data.polygons:q.use_smooth=True
  lm=glow('led',(.93,.97,1),led);R=2.6
  for q in range(-5,6):
    for r in range(-4,9):
      cx=R*1.5*q;cy=R*math.sqrt(3)*(r+(q%2)/2);tube('hx',[(cx+R*math.cos(a*math.pi/3),cy+R*math.sin(a*math.pi/3),9) for a in range(7)],.07,lm)
  rd=glow('redbar',RED,3.2)
  for x in(-11,11): tube('rb',[(x,-8,1.2),(x,26,1.2)],.14,rd)
  tube('rb',[(-9,24,0),(-5,24,11)],.16,rd);tube('rb',[(9,24,0),(5,24,11)],.16,rd)
  k=area('k',(-7,-1,7),(0,1,0),1.2,8,420);b=area('b',(5,13,5),(0,1,0),8,.7,420,(.9,.95,1));c=area('c',(0,-7,7),(0,1,0),4,2,90);c.visible_glossy=False
  return pm
def hz(x,y): return -.035*x*x-.012*(y-1)**2
def knife():
  """Snap-off cutter: blade tip at origin, handle going up +Z."""
  st=mat('steel',(.72,.73,.75),.13,1);ed=mat('edge',(.95,.95,.97),.05,1);hd=mat('hand',(.35,.008,.006),.28,0,1);gr=mat('grip',(.012,.012,.012),.5);mt=mat('sl',(.5,.5,.52),.2,1)
  R=bpy.data.objects.new('KN',None);bpy.context.scene.collection.objects.link(R);O=[]
  w,h=.62,3.0;th=.022
  prof=[(0,0),(w,.52),(w,h),(0,h)]
  v=[(x,s*th,z) for s in(-1,1) for x,z in prof];O.append(mesh('bl',v,[(0,1,2,3),(7,6,5,4),(0,4,5,1),(1,5,6,2),(2,6,7,3),(3,7,4,0)],st))
  v=[(0,0,-.0),(w+.0,0,.52)];e=mesh('be',[(-.005,0,-.01),(w,0,.50),(w,-th*1.1,.66),(0,-th*1.1,.14),(w,th*1.1,.66),(0,th*1.1,.14)],[(0,1,2,3),(1,0,5,4)],ed);O.append(e)
  for i in range(1,5): z=.5*i;O.append(tube('sc',[(0,-th*1.15,z),(w,-th*1.15,z+.52)],.006,gr))
  O.append(box('h1',(w/2,0,h+2.4),(.98,.34,5.0),hd,.14));O.append(box('h2',(w/2,-.17,h+2.5),(.36,.08,4.2),mt,.03));O.append(box('h3',(w/2,-.23,h+1.1),(.44,.16,.7),gr,.05))
  O.append(box('h4',(w/2,0,h+.05),(.86,.26,.5),mt,.05))
  for o in O:o.parent=R
  return R
def orient(k,loc,travel,tilt=.45,roll=0,spin=0):
  X=V(travel).normalized();U=(V((0,0,1))*math.cos(tilt)+X*math.sin(tilt));Xp=(X*math.cos(tilt)-V((0,0,1))*math.sin(tilt)).normalized();Y=U.cross(Xp)
  M=mathutils.Matrix((Xp,Y,U)).transposed()@mathutils.Euler((roll,spin,0)).to_matrix();k.matrix_world=mathutils.Matrix.Translation(V(loc))@M.to_4x4()
def strip(pts,w,m,z=.012,jag=0,seed=1):
  rn=random.Random(seed);v=[];f=[]
  for i,(x,y) in enumerate(pts):
    a=pts[max(0,i-1)];b=pts[min(len(pts)-1,i+1)];dx,dy=b[0]-a[0],b[1]-a[1];l=math.hypot(dx,dy) or 1;nx,ny=-dy/l,dx/l
    k=math.sin(math.pi*min(1,(i+.5)/len(pts)))**.4;W=w*k
    for s in(-1,1): q=W*(1+jag*rn.uniform(-.7,1));X=x+s*nx*q;Y=y+s*ny*q;v.append((X,Y,hz(X,Y)+z))
  for i in range(len(pts)-1): a=2*i;f.append((a,a+1,a+3,a+2))
  return mesh('strip',v,f,m)
def sheet(y0,y1,x0,x1,fn,m,nx=30,ny=110):
  """Film sheet; fn(x,y)->(X,Y,Z)."""
  v=[fn(x0+(x1-x0)*i/nx,y0+(y1-y0)*j/ny) for i in range(nx+1) for j in range(ny+1)];f=[(i*(ny+1)+j,(i+1)*(ny+1)+j,(i+1)*(ny+1)+j+1,i*(ny+1)+j+1) for i in range(nx) for j in range(ny)]
  o=mesh('sheet',v,f,m);o['g']=(nx,ny)
  for p in o.data.polygons:p.use_smooth=True
  return o
def resheet(o,y0,y1,x0,x1,fn):
  nx,ny=o['g'];c=np.array([fn(x0+(x1-x0)*i/nx,y0+(y1-y0)*j/ny) for i in range(nx+1) for j in range(ny+1)],'f');o.data.vertices.foreach_set('co',c.ravel());o.data.update()
def path(y): return .25+.55*math.sin(y*.55+.3)
class D_: # the knife trims film on top of the paint
  def build(s):
    macro();s.fm=filmmat('film',(.8,.93,1),.16,.018)
    # right-hand film lies on the panel, trimmed along path()
    s.a=sheet(0,1,0,1,lambda a,b:(0,0,0),s.fm,24,90);s.b=sheet(0,1,0,1,lambda a,b:(0,0,0),s.fm,24,90)
    s.k=knife();s.cut=glow('cut',RED,5);s.N=90
    P=[(path(-4+9*i/s.N),-4+9*i/s.N) for i in range(s.N+1)];s.ln=strip(P,.022,s.cut,.05);s.full=[tuple(v.co) for v in s.ln.data.vertices];s.sp=area('sp',(0,0,1),(0,0,0),.3,.3,0,(1,.1,.05));s.sp.visible_glossy=False
  def frame(s,u,t):
    y=mix(-3.4,3.6,sm(.04+u*.92)) # knife position
    def L(a,b):
      Y=-6+13*b;e=path(Y)-.01;X=-4.6+(e+4.6)*a;return X,Y,hz(X,Y)+.035
    def Rr(a,b): # waste strip lifts after the cut
      Y=-6+13*b;e=path(Y)+.01;X=e+(4.6-e)*a;q=cl((y-Y-.1)/3.2);lift=q*q*1.5*(1-a*.25);return X+q*.35,Y,hz(X,Y)+.035+lift
    resheet(s.a,0,1,0,1,L);resheet(s.b,0,1,0,1,Rr)
    for i,v in enumerate(s.ln.data.vertices):
      o=s.full[i];v.co=o if o[1]<y else (path(y),y,hz(path(y),y)+.03)
    s.ln.data.update();x=path(y)
    sl=.55*math.cos(y*.55+.3);j=.012*math.sin(t*37);orient(s.k,(x,y,hz(x,y)+.01),(sl,1,0),.38+j,-.22)
    s.sp.location=(x-.1,y-.1,.5);s.sp.data.energy=14
    k=sm(u);cam((x-mix(5.6,4.5,k),y-mix(5.0,3.4,k),mix(3.2,2.0,k)),(x+.1,y+.55,1.15),mix(40,42,k),(x,y,.2),5.6)
class E_: # hand shakes, the paint is scratched
  def build(s):
    macro(led=5);s.k=knife();rn=random.Random(4)
    s.P=[];x,y=-.2,-1.9
    for i in range(70):
      s.P.append((x,y));y+=.062;x+=.022*math.sin(i*.23)+rn.uniform(-.012,.012)+.012
    s.pr=strip(s.P,.036,mat('primer',(.72,.70,.67),.75),.016,.75);s.g=glow('wound',RED,0);s.gl=strip(s.P,.013,s.g,.03,.5,3);s.F=[[tuple(v.co) for v in o.data.vertices] for o in(s.pr,s.gl)]
    s.li=area('w',(0,0,1.2),(0,0,0),.5,3,0,(1,.03,.02));s.li.visible_glossy=False;m=mat('dust',(.5,.5,.5),.6);s.du=[]
    for i in range(46):
      o=box('d',(0,0,0),(rn.uniform(.02,.06),rn.uniform(.01,.05),.012),m);s.du.append((o,rn.randrange(70),V((rn.uniform(-1,1),rn.uniform(-.6,.8),rn.uniform(.6,2.0))),rn.uniform(2,9)))
  def frame(s,u,t):
    # 0-.78 "ايد رجفت": tremble. then .80 slash
    c=.82;q=eo((t-c)/.30);i=int(q*69);x,y=s.P[i]
    tr=(1-sm((t-c)/.1))*(.25+t);dx=.10*tr*math.sin(t*61);dy=.05*tr*math.sin(t*47+1)
    lift=.5*(1-sm(t/.6))+ (ei((t-1.15)/.5)*2.2 if t>1.15 else 0)
    orient(s.k,(x+dx,y+dy,hz(x,y)+lift+.10*(1-sm((t-c)/.06))),(.2,1,0),.42+.09*tr*math.sin(t*53),-.25+.09*tr*math.sin(t*59))
    for o,F in zip((s.pr,s.gl),s.F):
      for j,v in enumerate(o.data.vertices): v.co=F[j] if j//2<=i and t>c else (*F[0][:2],-3)
      o.data.update()
    a=(t>c)*(1-.55*sm((t-c-.25)/.7));setE(s.g,7*a);s.li.data.energy=60*a
    for o,n,d,r in s.du:
      tt=t-c-.30*n/70
      if tt<0: o.location=(0,0,-5)
      else: px,py=s.P[n];o.location=(px+d.x*tt*1.4,py+d.y*tt*1.4,max(hz(px,py)+.01,d.z*tt*1.6-4.5*tt*tt));o.rotation_euler=(r*tt,r*tt*.7,0)
    sh=.05*math.exp(-max(0,t-c)*7)*(t>c);cam((-4.0+.35*u+sh*math.sin(t*90),-3.9+.35*u,2.3-.2*u+sh*math.cos(t*80)),(.15,-.35,.95),38,(.0,-.2,0),5.6)
class F_: # hidden under film, revealed by the peel
  def build(s):
    E_.build(s);s.k.location=(0,0,-20);s.fm=filmmat('film',(.9,.97,1),.10,.012);s.s=sheet(0,1,0,1,lambda a,b:(0,0,0),s.fm,26,150);s.k.hide_render=True
    for o,*_ in s.du:o.location=(0,0,-9)
    for o,F in zip((s.pr,s.gl),s.F):
      for v,f in zip(o.data.vertices,F):v.co=f
      o.data.update()
    s.em=[n for n in s.fm.node_tree.nodes if n.type=='EMISSION'][0]
  def frame(s,u,t):
    lay=sm(t/1.15);peel=sm((t-2.35)/1.75);Y0,Y1=-4.6,5.0
    # sheet laid from back to front, then peeled from front to back; roll radius .55
    p=mix(Y1,Y0-1.8,lay) if t<1.9 else mix(Y0-1.8,Y1-1.0,peel);r=.55
    def fn(a,b):
      X=-4.2+8.4*a;Y=Y0+(Y1-Y0)*b;p_=p+.22*(X)*.35
      d=p_-Y
      if d<=0: return X,Y,hz(X,Y)+.05
      th=d/r
      if th<math.pi: return X,p_-r*math.sin(th),hz(X,p_)+.05+r*(1-math.cos(th))
      e=d-math.pi*r;return X,p_+e*.94,hz(X,p_)+.05+2*r+e*.34
    resheet(s.s,0,1,0,1,fn)
    hid=sm((t-.2)/.9)*(1-sm((t-2.6)/.5));setE(s.g,3.5*(1-hid)+6*max(0,1-abs(t-3.35)/.5));s.li.data.energy=40*(1-hid)
    for o in(s.pr,s.gl): o.hide_render=.95<t<2.55
    cam(mix((-2.9,-5.6,2.6),(-1.5,-5.3,3.2),sm(u)),mix((.1,-.1,.2),(.1,.35,.25),u),42)
class H2: # blade is repelled by a hex force field
  def build(s):
    macro(led=6);s.k=knife();s.h=[];s.C=(0,.1);R=.34
    for q in range(-9,10):
      for r in range(-9,10):
        cx=R*1.5*q;cy=R*math.sqrt(3)*(r+(q%2)/2)+.1
        if math.hypot(cx,cy)>3.1: continue
        m=glow('hx%d_%d'%(q,r),ICE,0);o=tube('hh',[(cx+.93*R*math.cos(a*math.pi/3),cy+.93*R*math.sin(a*math.pi/3),hz(cx,cy)+.34) for a in range(7)],.014,m);s.h.append((m,o,math.hypot(cx,cy-.1)))
    s.l=area('sl',(0,.1,1.0),(0,.1,0),1.5,1.5,0,ICE);s.l.visible_glossy=False;area('kk',(-5,-6,5),(0,0,2),2,4,420)
  def frame(s,u,t):
    c=.62
    if t<c: z=mix(5.2,.36,ei(t/c));rx=0
    else: z=.36+2.6*eo((t-c)/.9);rx=1.1*eo((t-c)/1.0)
    orient(s.k,(-.1,.1+.3*rx,z*(1 if t<c else .5)+.18*(t>c)),(.75,1,0),.42-rx*.3,-.25+rx*.12)
    for m,o,d in s.h:
      w=(t-c)*4.2-d;k=(math.exp(-max(0,w)*1.3) if w>0 else 0)*(1-d/3.6);setE(m,1.0*(1-d/3.2)*sm(t/.3)*.5+22*k)
    s.l.data.energy=260*math.exp(-max(0,t-c)*3)*(t>c)
    sh=.07*math.exp(-max(0,t-c)*6)*(t>c);cam((-4.6+.3*u+sh*math.sin(t*90),-5.2+.3*u,2.9+sh*math.cos(t*77)),(.0,.2,1.25),36)
HOOD=[(-2.0,-2.1),(-1.2,-2.55),(0,-2.7),(1.2,-2.55),(2.0,-2.1),(2.35,0),(2.45,2.2),(1.3,2.55),(0,2.65),(-1.3,2.55),(-2.45,2.2),(-2.35,0)]
def smoothloop(P,n=12):
  o=[]
  for i in range(len(P)):
    p0,p1,p2,p3=[np.array(P[(i+k-1)%len(P)],float) for k in range(4)]
    for j in range(n):
      u=j/n;o.append(tuple(.5*((2*p1)+(-p0+p2)*u+(2*p0-5*p1+4*p2-p3)*u*u+(-p0+3*p1-3*p2+p3)*u**3)))
  return o
class H1: # plotter cutting the pattern
  def build(s,x0=0):
    bed=mat('bed',(.012,.013,.015),.22,.2,1,.05);mesh('bed',[(-7,-9,-.02),(7,-9,-.02),(7,22,-.02),(-7,22,-.02)],[(0,1,2,3)],bed)
    gr=glow('grid',(.2,.5,.8),.25)
    for i in range(-7,8): tube('g',[(i,-9,0),(i,20,0)],.006,gr)
    for i in range(-9,20): tube('g',[(-7,i,0),(7,i,0)],.006,gr)
    fm=filmmat('film',(.8,.93,1),.2,.03);mesh('fs',[(-3.6,-9,.03),(3.6,-9,.03),(3.6,20,.03),(-3.6,20,.03)],[(0,1,2,3)],fm)
    s.L=smoothloop(HOOD);s.g=glow('ln',ICE,18);s.c=tube('cut',[(x,y,.05) for x,y in s.L]+[(*s.L[0],.05)],.022,s.g);s.c.data.bevel_factor_mapping_end='SPLINE'
    for dy in(-6.2,6.2): tube('pre',[(x,y+dy,.05) for x,y in s.L],.012,glow('pre',ICE,3),True)
    al=mat('alu',(.6,.61,.63),.18,1);bk=mat('bk',(.015,.015,.016),.25,0,1);s.B=box('beam',(0,0,1.25),(11,.9,.8),bk,.12);s.R=box('rail',(0,-.5,1.05),(11,.12,.16),al,.03)
    s.H=box('head',(0,-.75,.95),(1.15,.75,1.35),al,.12);s.H2=box('head2',(0,-1.14,1.05),(.8,.06,.7),bk,.03);s.N=box('noz',(0,-.75,.2),(.16,.16,.4),mat('nz',(.9,.6,.2),.15,1),.03)
    s.tip=mesh('tip',[(0,0,0)],[]);s.T=tube('beamlight',[(0,0,0),(0,0,.3)],.03,glow('tp',ICE,60));s.l=area('tl',(0,0,.4),(0,0,0),.3,.3,60,ICE)
    for sx in(-1,1): tube('sr',[(sx*5.6,-9,.3),(sx*5.6,22,.3)],.05,glow('sr',RED,3.5))
    for i in range(-3,5): tube('cl',[(-8,i*4,10),(8,i*4,10)],.16,glow('cl%d'%i,(.93,.97,1),7))
    area('k',(-6,-4,8),(0,0,0),3,6,800);area('b',(4,12,6),(0,0,0),6,2,700)
    s.tx=text('SMART CARE',.34,.03,glow('tx',(1,1,1),2.5),'l900',.004);s.tx.rotation_euler=(math.radians(90),0,0);s.tx.location=(-3.0,-.46,1.38)
  def frame(s,u,t):
    k=cl(.03+.97*u);n=len(s.L);f=k*(n-1);i=int(f);a=s.L[i];b=s.L[min(n-1,i+1)];x,y=mix(a,b,f-i);s.c.data.bevel_factor_end=f/n
    s.B.location.y=y+.75;s.R.location.y=y+.25;s.tx.location=(-2.9,y+.28,1.4)
    for o,dy,z in((s.H,0,.95),(s.H2,-.4,1.05),(s.N,0,.2)): o.location=(x,y+dy,z)
    s.T.location=(x,y,.03);s.l.location=(x,y-.1,.5);s.l.data.energy=40
    cam(mix((-3.9,-7.6,4.3),(-2.9,-7.2,4.9),u),(0,-.3,.3),38)
class K_: # film tucks around the panel edge
  def build(s):
    pm=paint('ep');s.r=.5;s.fm=filmmat('film',(.55,.84,1),.22,.085)
    w=4.5;n=16;P=[(-7,0)]+[(s.r*math.sin(a*math.pi/n),-s.r+s.r*math.cos(a*math.pi/n)) for a in range(n+1)]+[(-7,-2*s.r)]
    v=[(x,y,z) for y in(-w,w+6) for x,z in P];m=len(P);o=mesh('lip',v,[(i,i+1,i+1+m,i+m) for i in range(m-1)]+[tuple(range(m-1,-1,-1))],pm)
    for q in o.data.polygons:q.use_smooth=len(q.vertices)==4
    s.s=sheet(0,1,0,1,lambda a,b:(0,0,0),s.fm,90,4);s.e=tube('ed',[(0,-w,0),(0,w+6,0)],.03,glow('ed',ICE,22))
    s.pf=tube('pf',[(0,-4.56,0)]*60,.022,glow('pf',ICE,9))
    lm=glow('led',(.93,.97,1),7)
    for i in range(-3,5): tube('hx',[(-9,i*3.0+1,8),(9,i*3.0-1,8)],.11,lm)
    for z in(-3.2,): tube('r',[(3.5,-8,z),(3.5,18,z)],.07,glow('rr',RED,5))
    mesh('fl',[(-20,-20,-3.5),(20,-20,-3.5),(20,24,-3.5),(-20,24,-3.5)],[(0,1,2,3)],mat('fl',(.02,.02,.022),.25,0,1,.1))
    area('fr',(1,-9,2.5),(-.5,-4.5,-.3),3,2,160,(.8,.9,1));area('k',(5,-4,5),(0,0,0),3,5,620);area('b',(6,8,2),(0,1,0),5,1.5,520,(.9,.95,1));area('un',(3,-2,-3),(0,0,-.4),3,3,120,(1,.2,.15))
  def frame(s,u,t):
    k=sm((t-.35)/1.15);R=s.r+.05;arc=math.pi*R;tot=6.5+arc+1.5
    def pos(d): # arc length from the flat part, wrapped by k
      if d<6.5: return -6.5+d,.05
      e=d-6.5;an=k*math.pi;L_=arc+1.5
      # curvature grows with k: bends round the lip then lies flat below
      if e<arc:
        a=an*e/arc;rr=arc/max(an,1e-3);return rr*math.sin(a),.05-rr*(1-math.cos(a))
      a=an;rr=arc/max(an,1e-3);f=e-arc;return rr*math.sin(a)+f*math.cos(a),.05-rr*(1-math.cos(a))-f*math.sin(a)
    def fn(a,b): x,z=pos(tot*a);return x,-4.55+15*b,z
    resheet(s.s,0,1,0,1,fn);x,z=pos(tot)
    for i,p in enumerate(s.pf.data.splines[0].points): a,c=pos(3.4+(tot-3.4)*i/59);p.co=(a,-4.56,c,1)
    s.e.location=(x,0,z);setE(bpy.data.materials['ed'],22*(1-.7*sm((t-1.5)/.3)))
    cam(mix((2.9,-10.6,2.3),(3.6,-10.0,.9),sm(u)),mix((.15,-3.8,.0),(-.35,-3.8,-.30),u),50)
class M_: # roll of film + 3M
  def build(s):
    macro(led=6);s.g=glow('m3',RED,4);bsdf(s.g).inputs['Base Color'].default_value=(.5,0,0,1)
    s.t=text('3M',2.3,.22,mat('red3',(.75,.008,.006),.16,0,1,emit=(1,.01,.008),es=1.1),'l900',.04);s.t.rotation_euler=(math.radians(90),0,-.1)
    s.fm=filmmat('film',(.88,.96,1),.12,.015);s.s=sheet(0,1,0,1,lambda a,b:(0,0,0),s.fm,6,120)
    s.r=tube('roll',[(-3.4,0,0),(3.4,0,0)],.8,filmmat('rf',(.75,.9,1),.5,.06));s.co=tube('core',[(-3.5,0,0),(3.5,0,0)],.42,mat('core',(.05,.05,.05),.3,0,1))
    s.r.data.bevel_resolution=12;s.co.data.bevel_resolution=10;s.r.data.use_fill_caps=True
  def frame(s,u,t):
    y=mix(-1.3,5.6,sm(t/1.25));s.r.location=(0,y,hz(0,y)+.88);s.co.location=s.r.location;s.r.rotation_euler=(y/.8,0,0)
    resheet(s.s,0,1,0,1,lambda a,b:(-3.4+6.8*a,-6+(y+6)*b,hz(-3.4+6.8*a,-6+(y+6)*b)+.06))
    k=eo((t-.62)/.4);s.t.location=(.0,.6,mix(-2.2,1.0,k))
    cam(mix((-2.3,-8.6,4.3),(-1.4,-8.0,4.0),u),(0,.5,.75),40)
class N_: # light scratches heal
  def build(s):
    s.pm=macro(led=6);rn=random.Random(9);s.q=[]
    for i in range(16):
      x,y=rn.uniform(-1.9,1.9),rn.uniform(-2.0,2.2);a=rn.uniform(.5,1.5);L=rn.uniform(.8,2.0);P=[(x+math.cos(a)*L*j/24+.05*math.sin(j*.3+i),y+math.sin(a)*L*j/24) for j in range(25)]
      m=glow('s%d'%i,(.85,.92,1),1.1);o=strip(P,.013,m,.012);s.q.append((m,o,y+L/2))
    s.w=glow('wave',ICE,0);s.wv=strip([(-4.4+8.8*i/60,0) for i in range(61)],.05,s.w,.03);s.b=[tuple(v.co) for v in s.wv.data.vertices];s.l=area('wl',(0,0,.8),(0,0,0),7,.3,0,ICE)
  def frame(s,u,t):
    y=mix(-4,4.6,sm((t-.55)/1.05))
    for v,b in zip(s.wv.data.vertices,s.b): X,Y=b[0],b[1]+y+.25*math.cos(b[0]*.5);v.co=(X,Y,hz(X,Y)+.03)
    s.wv.data.update();on=.55<t<1.62;setE(s.w,20*on);s.l.location=(0,y,.9);s.l.data.energy=90*on
    for m,o,yy in s.q: k=sm((y-yy+.2)/.9);setE(m,1.1*(1-k));o.hide_render=k>.97
    cam(mix((-1.7,-5.8,3.0),(-1.2,-5.3,2.8),u),(.05,.2,0),42)
class P_: # certificate + stamp
  def build(s):
    macro(led=5);im=bpy.data.images.load(D+'/cert.png');m=mat('paper',(1,1,1),.55);t=m.node_tree;n=t.nodes.new('ShaderNodeTexImage');n.image=im;t.links.new(n.outputs[0],bsdf(m).inputs['Base Color'])
    o=mesh('pp',[(-2.1,-2.97,0),(2.1,-2.97,0),(2.1,2.97,0),(-2.1,2.97,0)],[(0,1,2,3)],m);uv=o.data.uv_layers.new()
    for l,c in zip(uv.data,[(0,0),(1,0),(1,1),(0,1)]):l.uv=c
    o.modifiers.new('s','SOLIDIFY').thickness=.03;o.location=(0,.4,.25);o.rotation_euler=(.06,0,.10);s.o=o
    im2=bpy.data.images.load(D+'/stamp.png');m2=mat('ink',(.55,.0,.0),.5);t=m2.node_tree;n=t.nodes.new('ShaderNodeTexImage');n.image=im2;t.links.new(n.outputs['Alpha'],bsdf(m2).inputs['Alpha'])
    s.i=mesh('ink',[(-.85,-.85,0),(.85,-.85,0),(.85,.85,0),(-.85,.85,0)],[(0,1,2,3)],m2);uv=s.i.data.uv_layers.new()
    for l,c in zip(uv.data,[(0,0),(1,0),(1,1),(0,1)]):l.uv=c
    s.i.parent=o;s.i.location=(-.95,-1.75,.02);s.i.rotation_euler=(0,0,.25)
    wd=mat('wood',(.02,.018,.018),.15,0,1);gd=mat('gd',(.9,.62,.25),.15,1);R=bpy.data.objects.new('ST',None);bpy.context.scene.collection.objects.link(R);s.R=R
    def cyl(r0,z0,z1,m,bv=.05):
      c=tube('cy',[(0,0,z0),(0,0,z1)],r0,m);c.data.bevel_resolution=14;c.data.use_fill_caps=True;c.parent=R
    cyl(.9,0,.22,gd);cyl(.78,.22,.42,wd);cyl(.26,.42,1.5,wd)
    bpy.ops.mesh.primitive_uv_sphere_add(radius=.48,segments=48,ring_count=24);b=bpy.context.object;b.data.materials.append(wd);b.location=(0,0,1.75);b.parent=R
    for p in b.data.polygons:p.use_smooth=True
    R.parent=o;s.sg=tube('sig',[(.35+1.25*i/80,-2.05+.20*math.sin(i*.42)*math.exp(-i/70)+.06*math.sin(i*1.1),.03) for i in range(81)],.014,mat('bi',(.01,.03,.25),.3));s.sg.parent=o;s.sg.data.bevel_factor_mapping_end='SPLINE'
  def frame(s,u,t):
    c=.62;z=mix(4.5,.02,ei(t/c)) if t<c else .02+3.6*sm((t-c-.14)/.55)
    s.R.location=(-.95-4.2*sm((t-c-.14)/.6),-1.75-.5*sm((t-c-.14)/.6),z);s.i.hide_render=t<c
    s.sg.data.bevel_factor_end=sm((t-1.2)/.65);s.sg.hide_render=t<1.2
    sh=.07*math.exp(-max(0,t-c)*7)*(t>c);cam((-1.6+.4*u,-6.7+.4*u+sh*math.sin(t*80),7.0-.3*u+sh*math.cos(t*90)),(.3,.85,.2),38)
class S2(H1):
  def build(s): H1.build(s)
  def frame(s,u,t): H1.frame(s,.06+.4*u,t);cam(mix((-3.1,-6.8,2.6),(-2.6,-6.6,2.4),u),(-.5,-2.2,.5),44)
class S1(D_):
  def frame(s,u,t): D_.frame(s,.34+.26*u,t);x,y=s.k.matrix_world.translation[:2];cam((x-4.4,y-3.4,1.9),(x+.1,y+.5,1.15),40,(x,y,.4),5.6)
# name, class, start, end, render fps
SHOTS=[('A',A,0,4.4,10),('B',B,4.4,8.35,7.5),('C',C,8.35,10.25,15),('D',D_,10.25,14.98,15),('E',E_,14.98,16.88,30),('F',F_,16.88,21.13,15),('G',G,21.13,22.2,10),('H2',H2,22.2,24.24,30),
 ('H1',H1,24.24,25.8,15),('I',I,25.8,28.03,15),('J',J,28.03,29.2,10),('K',K_,29.2,31.1,15),('L',L_,31.1,33.33,10),('M',M_,33.33,35.24,15),('N',N_,35.24,37.27,15),('O',O,37.27,39.19,15),('P',P_,39.19,41.33,30),
 ('Q',A,41.33,42.6,10),('R',R,42.6,45.35,7.5),('S1',S1,45.35,46.41,15),('S2',S2,46.41,47.33,15),('T',T,47.33,48.5,15),('U',U,48.5,54.2,7.5)]
def run(name,only=None,w=720,h=1280,spp=8,out='fr',th=4,start=0,step=1):
  n,c,a,b,f=next(x for x in SHOTS if x[0]==name);s=reset(w,h,spp);s.cycles.adaptive_threshold=.07;s.render.threads_mode='FIXED';s.render.threads=th
  o=c();o.build();N=max(2,round((b-a)*f)+1);os.makedirs(f'{D}/{out}/{name}',exist_ok=True)
  for i in (only if only is not None else range(start,N,step)):
    if isinstance(i,float): i=round(i*(N-1))
    p=f'{D}/{out}/{name}/{i:04d}.png'
    if only is None and os.path.exists(p): continue
    t=min(i/f,b-a)
    if name=='Q': t+=.5
    o.frame(min(1,i/(N-1)),t);s.render.filepath=p;bpy.ops.render.render(write_still=True)
if __name__=='__main__':
  if sys.argv[1]=='prev':
    for n in sys.argv[3:]: run(n,[float(x) for x in sys.argv[2].split(',')],360,640,16,'pv',2)
  else: 
    for n in sys.argv[1].split(','): run(n,th=int(sys.argv[2]),start=int(sys.argv[3]) if len(sys.argv)>3 else 0,step=int(sys.argv[4]) if len(sys.argv)>4 else 1)
