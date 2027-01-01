"""Ad 3 (the scratch): a man buys a car, finds a scratch, and the shop answers it."""
import scenes2 as S2,scenes as S0
from scenes2 import *
from scenes2 import _ltext
from person import Person
SC=[(-.55+i*.032,.0) for i in range(34)]
def flank(pts,side=-1):
  """Project (y,z) points on the left side of the body."""
  bpy.context.view_layer.update();o=bpy.data.objects['Object_4'];M=o.matrix_world;I=M.inverted();dg=bpy.context.evaluated_depsgraph_get();R=[]
  for y,z in pts:
    a=I@V((side*3,y,z));d=(I.to_3x3()@V((-side,0,0))).normalized();h,p,n,_=o.ray_cast(a,d)
    if h: w=M@p;R.append((w.x+side*.006,w.y,w.z))
  return R
class Scratch:
  def __init__(s,y0=-.75,y1=.35,z0=.98,z1=.80):
    rn=random.Random(3);n=46;P=[(y0+(y1-y0)*i/n,z0+(z1-z0)*i/n+.018*math.sin(i*.35)+rn.uniform(-.006,.006)) for i in range(n+1)];s.P=flank(P)
    s.w=tube('scw',s.P,.008,mat('prim',(.8,.78,.75),.7));s.g=glow('scg',RED,0);s.r=tube('scr',[(x-.004,y,z) for x,y,z in s.P],.0045,s.g);c=s.P[len(s.P)//2];s.c=V(c)
    s.l=area('scl',(c[0]-.5,c[1],c[2]+.1),c,.9,.3,0,(1,.03,.02));s.l.visible_glossy=False
    for o in(s.w,s.r): o.data.bevel_factor_mapping_end='SPLINE'
  def set(s,k,e=5):
    for o in(s.w,s.r): o.data.bevel_factor_end=max(.001,k);o.hide_render=k<=0
    setE(s.g,e if k>0 else 0);s.l.data.energy=5*e*(k>0)
class Confetti:
  def __init__(s,c,n=150,seed=1):
    rn=random.Random(seed);M=[mat('cf%d'%i,q,.25,.9 if i==0 else 0,1) for i,q in enumerate(((.95,.62,.2),(.85,.86,.9),(.6,.01,.01)))];s.c=c;s.p=[]
    for i in range(n):
      o=mesh('cf',[(-.03,-.016,0),(.03,-.016,0),(.03,.016,0),(-.03,.016,0)],[(0,1,2,3)],M[i%3]);a=rn.uniform(0,6.28);r=rn.uniform(.3,2.0);s.p.append((o,V((math.cos(a)*r,math.sin(a)*r*.7,rn.uniform(1.6,3.9))),rn.uniform(-7,7),rn.uniform(-7,7),rn.uniform(0,.12)))
  def at(s,t):
    for o,v,a,b,d in s.p:
      q=t-d;o.hide_render=q<=0
      if q>0: e=(1-math.exp(-2.2*q))/2.2;o.location=V(s.c)+V((v.x*e*1.5,v.y*e*1.5,v.z*e*1.25-.55*q*q));o.rotation_euler=(a*q,b*q,a)
def manlight(p,e=120): 
  k=area('mk',(p[0]-1.6,p[1]-2.6,2.7),(p[0],p[1],1.35),1.3,1.3,e,(1,.95,.9));k.visible_glossy=False
  r=area('mr',(p[0]-1.0,p[1]+2.0,2.8),(p[0],p[1],1.4),.8,1.6,e*.9,(.8,.9,1));r.visible_glossy=False
def smile(p,k): p.face(SR_34=k,SR_35=k,AU_12_LipCornerPuller=k,AU_06_CheekRaiser=.8*k,JawOpen=.33*k,MouthUpperUp=.5*k,BrowInnerUp=.25*k)
def shock(p,k): p.face(EyeWide=k,SR_11=.6*k,SR_18=.6*k,BrowInnerUp=k,JawOpen=.5*k,AU_15=.5*k)
def anger(p,k): p.face(AU_04=.9*k,NoseSneer=.6*k,MouthUpperUp=.35*k,JawOpen=.15*k,AU_15=.95*k,AU_07=.4*k)
def blend(p,*L):
  """Sum expressions: [(fn,weight)]. Each function zeroes nothing, so collect and apply once."""
  A={}
  class Q:
    def face(s,**k):
      for a,b in k.items(): A[a]=A.get(a,0)+b
  for f,k in L: f(Q(),k)
  p.face(**{k:min(1,v) for k,v in A.items()})
def noplate(): frontplate().hide_render=True
def bow(loc,sc=1):
  m=clay('bow',(.55,.004,.006));R=bpy.data.objects.new('bow',None);bpy.context.scene.collection.objects.link(R)
  def rib(P,w=.10):
    v=[];[v.extend([(x,y-w,z),(x,y+w,z)]) for x,y,z in P];o=mesh('rb',v,[(2*i,2*i+1,2*i+3,2*i+2) for i in range(len(P)-1)],m);o.modifiers.new('s','SOLIDIFY').thickness=.012;o.parent=R
    for p in o.data.polygons:p.use_smooth=True
    return o
  for an in(0,60,120,180,240,300):
    o=rib([(.34*math.sin(a*math.pi/16)*(.55+.45*math.cos(a*math.pi/16-1.57)),0,.05+.30*a/16*math.sin(a*math.pi/16)) for a in range(17)],.07);o.rotation_euler=(0,0,math.radians(an))
  for an in(0,180,90,270): o=rib([(.2+.1*i,0,.04+.05*math.sin(i*1.1)) for i in range(6)],.05);o.rotation_euler=(0,0,math.radians(an+20))
  R.location=loc;R.scale=(sc,)*3;return R
class BUY: # the happy buyer
  def build(s):
    s.r,s.L,s.led=carset();noplate();s.p=Person((-1.25,-3.35,0),.10,['m_cheer_04','m_cheer_01']);manlight((-1.25,-3.35),130);s.c=Confetti((-.2,-3.2,.6));s.b=bow((.1,-1.75,1.12),1.25)
  def frame(s,u,t):
    s.p.pose('m_cheer_04',.35+t*1.15);s.p.look(4,-5);smile(s.p,1);s.c.at(t-1.40)
    k=sm(u);cam(mix((-1.2,-8.5,1.2),(-1.45,-6.7,1.45),k),mix((-.45,-3,1.32),(-.85,-3,1.42),k),40)
class FACE: # the smile goes
  def build(s): carset();noplate();s.s=Scratch(-1.35,-.45,1.03,.93);s.p=Person((-1.80,-.95,0),.25,['m_idle_neutral_01']);manlight((-1.80,-.95),100)
  def frame(s,u,t):
    k=sm((t-.22)/.35);s.p.pose('m_idle_neutral_01',2+t);s.p.look(mix(4,34,k),mix(0,20,k));blend(s.p,(smile,1-k),(shock,k));s.s.set(1,5*k+.4);h=s.p.bone('Head')
    cam((-2.10+.05*u,-3.35+.35*u,1.62),(-1.50,-.95,1.42),44)
class SCR(E_): # the paint opens
  def build(s): E_.build(s);[setattr(o,'hide_render',True) for o in s.k.children]
  def frame(s,u,t): E_.frame(s,u,t+.70);s.k.location=(0,0,-20)
class CRO: # crouching by the scratch
  def build(s): carset(.9);noplate();s.s=Scratch(-.95,.15,.98,.80);s.p=Person((-1.68,.30,0),math.radians(-28),['m_idle_angry_01']);manlight((-1.7,.3),110)
  def frame(s,u,t):
    s.p.pose('m_idle_angry_01',11.5+t*.15);q=sm((t-.45)/.4);s.p.look(8+6*math.sin(t*6)*q,18);blend(s.p,(shock,.7*(1-q)),(anger,q));s.s.set(1,3+2.2*math.sin(t*9)**2);cam(mix((-2.55,-2.75,1.45),(-2.35,-2.1,1.45),sm(u)),mix((-1.35,.2,1.22),(-1.34,.2,1.25),u),42)
class ORB: # round and round the car
  def build(s): carset();noplate();s.s=Scratch();s.p=Person((0,0,0),0,['m_walk_neutral']);area('ov',(-1,-4,3.8),(0,-2.5,0),4,4,160).visible_glossy=False;s.t=glow('trail',RED,2.5);s.q=tube('trail',[s.at(a) for a in range(-30,151)],.018,s.t);s.q.data.bevel_factor_mapping_end='SPLINE';s.q.data.bevel_factor_mapping_start='SPLINE'
  def at(s,d,z=.02): a=math.radians(d);c,n=math.cos(a),math.sin(a);e=.62;return (-1.72*math.copysign(abs(c)**e,c),-3.35*math.copysign(abs(n)**e,n),z)
  def frame(s,u,t):
    d=12+t*72;a,b=V(s.at(d-1.5)),V(s.at(d+1.5));v=b-a;s.p.root.location=s.at(d,0);s.p.root.rotation_euler=(0,0,math.atan2(v.x,-v.y));L=sum((V(s.at(12+(d-12)*(i+1)/30))-V(s.at(12+(d-12)*i/30))).length for i in range(30))
    s.p.pose('m_walk_neutral',(L/1.59*1.1)%1.05,xy=0);s.p.look(28,8);blend(s.p,(anger,.7));s.q.data.bevel_factor_start=0;s.q.data.bevel_factor_end=max(.001,(d+26)/180);s.s.set(1,4)
    a=math.radians(mix(-128,-82,sm(u)));cam((7.2*math.cos(a),8.6*math.sin(a),3.55),(0,-1.2,.72),40)
class ASK: # who did it?
  def build(s):
    carset(.8);noplate();s.p=Person((-.55,-3.75,0),0,['m_gestic_talk_angry_02']);manlight((-.55,-3.75),130);s.g=mat('q',(.75,.004,.004),.15,0,1,emit=(1,0,0),es=.5);s.q=[text('؟',z,.09,s.g,'a900',.012) for z in(1.7,1.15,1.15)];s.l=area('ql',(0,-4.6,2.6),(0,-3.6,1.5),1.6,.8,0,(1,.05,.04));s.l.visible_glossy=False
  def frame(s,u,t):
    s.p.pose('m_gestic_talk_angry_02',12.5+t*1.1);s.p.look(-3,-3);blend(s.p,(anger,.9),(shock,.25));
    for i,(o,(x,z,a,d)) in enumerate(zip(s.q,((-.3,2.62,.1,.12),(-1.15,2.3,.35,.30),(.48,2.35,-.3,.42)))): k=pop((t-d)/.3);o.hide_render=k<=0;o.scale=(max(.001,k),)*3;o.location=(x,-3.2,z+.03*math.sin(t*4+i));o.rotation_euler=(math.radians(90),0,a)
    s.l.data.energy=90*sm((t-.1)/.2);cam(mix((-1.1,-8.2,1.35),(-.65,-7.6,1.45),sm(u)),(-.35,-3.6,1.62),42)
def chips(n,seed,c): 
  rn=random.Random(seed);m=mat('chp',c,.5);return [(box('c',(0,0,0),(rn.uniform(.03,.10),rn.uniform(.03,.08),.02),m),V((rn.uniform(-2.2,2.2),rn.uniform(-2,2.2),rn.uniform(1.2,4.2))),rn.uniform(3,12)) for _ in range(n)]
def fly(C,p,t):
  for o,v,r in C:
    o.hide_render=t<=0
    if t>0: x,y=p[0]+v.x*t,p[1]+v.y*t;o.location=(x,y,max(hz(x,y)+.02,p[2]+v.z*t-5*t*t));o.rotation_euler=(r*t,r*.7*t,0)
class STN: # gravel from a truck
  def build(s):
    macro(led=5);bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=4,radius=.42);s.o=bpy.context.object;rn=random.Random(8);K=[(V((rn.gauss(0,1),rn.gauss(0,1),rn.gauss(0,1))).normalized(),rn.uniform(.72,.95)) for _ in range(22)]
    for v in s.o.data.vertices:
      d=v.co.normalized();r=min([1]+[k/max(.01,d.dot(n)) for n,k in K if d.dot(n)>.3]);v.co=d*.42*r*(1+.02*math.sin(d.x*23+d.y*31))
    s.o.data.materials.append(mat('rock',(.30,.27,.24),.8));s.C=chips(40,5,(.7,.68,.66));s.g=glow('hit',RED,0);rn=random.Random(2);s.w=[strip([(.1+math.cos(a)*r*.08,.1+math.sin(a)*r*.08) for r in range(1,6)],.035,mat('pr',(.75,.73,.7),.7),.02,.6,i) for i,a in enumerate([j*.9+rn.uniform(-.3,.3) for j in range(7)])]
    s.l=area('hl',(.1,-.2,1.3),(.1,.1,0),1.4,1.4,0,(1,.06,.03));s.l.visible_glossy=False;area('rk',(-4,-6,5),(0,0,1),2,2,300)
  def frame(s,u,t):
    c=.34;h=hz(.1,.1);q=t-c
    if q<0: k=t/c;s.o.location=mix((3.6,5.6,4.2),(.1,.1,h+.36),k)
    else: s.o.location=(.1-2.6*q,.1-3.4*q,h+.36+4.4*q-5*q*q)
    s.o.rotation_euler=(t*13,t*9,t*5);fly(s.C,(.1,.1,h+.1),q)
    for w in s.w:w.hide_render=q<0
    s.l.data.energy=300*math.exp(-max(0,q)*5)*(q>=0);sh=.09*math.exp(-max(0,q)*7)*(q>0);cam((-3.3+.3*u+sh*math.sin(t*90),-4.6+.3*u,2.9+sh*math.cos(t*80)),(.15,.45,.55),38,(.1,.1,0),5.6)
class BRN: # a branch drags over the panel
  def build(s):
    macro(led=5);rn=random.Random(6);bk=mat('bark',(.10,.055,.03),.85);lf=mat('leaf',(.05,.16,.03),.5);s.R=bpy.data.objects.new('br',None);bpy.context.scene.collection.objects.link(s.R);s.T=[]
    def tw(a,d,n,r,lv):
      P=[V(a)];d=V(d)
      for i in range(n): d=(d+V((rn.uniform(-.25,.25),rn.uniform(-.25,.25),rn.uniform(-.16,.10)))).normalized();P.append(P[-1]+d*.36)
      o=tube('tw',[tuple(p) for p in P],r,bk);o.parent=s.R
      for i,pt in enumerate(o.data.splines[0].points): pt.radius=1-.75*i/n
      if lv:
        for i in range(2,n,2): tw(P[i],d*.5+V((rn.uniform(-1,1),rn.uniform(-.6,.2),rn.uniform(-.5,.2))),5,r*.55,lv-1)
      else:
        for p in P[1:]:
          a=rn.uniform(0,6.3);e=V((math.cos(a),math.sin(a),rn.uniform(-.3,.3)))*.34;w=V((-math.sin(a),math.cos(a),0))*.11;o=mesh('lf',[tuple(p),tuple(p+e*.5+w),tuple(p+e),tuple(p+e*.5-w)],[(0,1,2,3)],lf);o.parent=s.R
    tw((3.4,2.2,2.3),(-1,-.35,-.28),11,.12,2);s.m=mat('pr',(.78,.76,.73),.7);s.S=[]
    for j,(x0,y0,w) in enumerate(((1.5,.7,.022),(1.7,.1,.032),(1.4,-.5,.02),(1.6,-1.0,.014))):
      P=[(x0-.085*i,y0-.05*i+.03*math.sin(i*.4+j)) for i in range(44)];o=strip(P,w,s.m,.018,.6,j);s.S.append((o,[tuple(v.co) for v in o.data.vertices]))
  def frame(s,u,t):
    k=sm(t/.92);s.R.location=(mix(2.4,-2.6,k),mix(1.1,-1.2,k),.12+.06*math.sin(t*30));s.R.rotation_euler=(.03*math.sin(t*26),.05*math.sin(t*19),.1*math.sin(t*5))
    for o,F in s.S:
      for i,v in enumerate(o.data.vertices): v.co=F[i] if F[i][0]>mix(2.2,-2.4,k) else (*F[0][:2],-3)
      o.data.update()
    cam((-3.0+.3*u,-5.1+.3*u,3.0),(0,.1,.5),38)
class DOR: # somebody opens a door against it
  def build(s):
    r,_,_=carset(1.0);noplate();R2=bpy.data.objects.new('CAR2',None);bpy.context.scene.collection.objects.link(R2);w=mat('white',(.62,.62,.60),.28,0,1,.03)
    for o in list(r.children):
      c=o.copy();bpy.context.scene.collection.objects.link(c);c.parent=R2
      if o.name=='Object_4': c.material_slots[0].link='OBJECT';c.material_slots[0].material=w
    R2.location=(-3.35,.15,0);s.h=bpy.data.objects.new('hinge',None);bpy.context.scene.collection.objects.link(s.h);s.h.location=(-2.36,-.95,0)
    dk=mat('ddk',(.012,.012,.013),.3,0,1);gl=mat('dgl',(.01,.012,.014),.03,0,1);ch=bpy.data.materials['chrome']
    def slab(P,x0,x1,m,bv=.02):
      n=len(P);v=[(x,y,z) for x in(x0,x1) for y,z in P];o=mesh('ds',v,[tuple(range(n)),tuple(range(2*n-1,n-1,-1))]+[(i,i+n,(i+1)%n+n,(i+1)%n) for i in range(n)],m);o.parent=s.h;b=o.modifiers.new('b','BEVEL');b.width=bv;b.segments=3;return o
    slab([(0,.42),(1.10,.40),(1.18,.75),(1.16,1.12),(0,1.10)],-.07,.045,w,.035);slab([(.02,1.10),(1.15,1.12),(1.02,1.62),(.45,1.58)],-.03,.02,gl,.008);tube('fr',[(.02,.02,1.12),(.02,.45,1.60),(.02,1.03,1.64),(.02,1.17,1.12)],.022,dk).parent=s.h
    slab([(0,.45),(1.08,.43),(1.14,.75),(1.12,1.08),(0,1.06)],-.10,-.06,dk,.02);slab([(.86,.93),(1.08,.935),(1.08,.965),(.86,.96)],.05,.075,ch,.01);slab([(.02,.60),(1.13,.60),(1.13,.63),(.02,.63)],.04,.055,ch,.006)
    s.g=glow('im',RED,0);s.P=flank([(.14+.0*i,.60+.025*i) for i in range(22)]);s.w=tube('dent',s.P,.011,mat('prim',(.8,.78,.75),.7));s.r=tube('dr',[(x-.006,y,z) for x,y,z in s.P],.005,s.g);s.l=area('il',(-1.5,-.3,1.0),(-1,.1,.9),.5,.5,0,(1,.05,.03));s.l.visible_glossy=False
    area('mid',(-1.65,-5.0,2.9),(-1.6,0,.9),1.5,1.5,170).visible_glossy=False
  def frame(s,u,t):
    c=1.22;q=t-c;A=math.radians(76);a=A*ei(cl((t-.25)/(c-.25))) if q<0 else A-.13*abs(math.sin(q*11))*math.exp(-q*5);s.h.rotation_euler=(0,0,-a)
    for o in(s.w,s.r): o.hide_render=q<0
    f=math.exp(-max(0,q)*3)*(q>=0);setE(s.g,3+10*f if q>=0 else 0);s.l.data.energy=90*f+8*(q>=0);sh=.05*math.exp(-max(0,q)*7)*(q>0)
    cam((-1.75+.15*u+sh*math.sin(t*90),-4.3+.55*u,1.62+sh*math.cos(t*80)),mix((-1.55,0,.98),(-1.3,.1,.92),sm(u)),36)
class EYE: # his eye goes straight to it
  def build(s):
    carset();noplate();s.s=Scratch();s.p=Person((0,0,0),0,['m_walk_neutral','m_idle_neutral_01']);manlight((-2.3,.5),120);s.g=glow('ray',RED,4);s.d=[tube('ry',[(0,0,0),(0,0,.055)],.011,s.g) for _ in range(22)];s.A,s.B=V((-3.5,3.9,0)),V((-1.95,.85,0))
  def frame(s,u,t):
    v=s.B-s.A;L=v.length;w=1.95;k=cl(t/w);d=L*(k if k<.8 else .8+.2*math.sin((k-.8)/.2*1.57));s.p.root.location=s.A+v.normalized()*d;s.p.root.rotation_euler=(0,0,math.atan2(v.x,-v.y));e=sm((t-1.6)/.4)
    s.p.pose('m_walk_neutral',(d/1.59*1.1)%1.05,1-e,'m_idle_neutral_01',1+t,xy=0);f=sm((t-1.75)/.3);s.p.look(mix(0,20,f),mix(2,22,f));blend(s.p,(anger,.3+.5*f));bpy.context.view_layer.update()
    a=s.p.bone('MNose')+V((0,0,.07));b=s.s.c;n=eo((t-1.94)/.45);D=(b-a)
    for i,o in enumerate(s.d): x=(i+.6+((t*2)%1)*.0)/22;o.hide_render=x>n or x<.05;o.location=a+D*x;o.rotation_euler=D.to_track_quat('Z','Y').to_euler()
    s.s.set(1,1.2+9*n*(.6+.4*math.sin(t*10)));k=sm(u);cam(mix((-3.3,-4.6,1.6),(-2.75,-2.45,1.5),k),mix((-1.9,1.0,1.1),(-1.5,.3,1.22),k),40)
class WAT: # water beads and dust slide off
  def build(s):
    macro(led=6);rn=random.Random(12);w=mat('wat',(1,1,1),.0,0,0,trans=1,ior=1.33);s.W=[]
    bpy.ops.mesh.primitive_uv_sphere_add(segments=28,ring_count=16,radius=1);b=bpy.context.object.data;bpy.data.objects.remove(bpy.context.object)
    for p in b.polygons:p.use_smooth=True
    b.materials.append(w)
    for i in range(95):
      o=bpy.data.objects.new('dp',b);bpy.context.scene.collection.objects.link(o);r=rn.choice((.07,.10,.14,.2,.27));s.W.append((o,rn.uniform(-2.9,2.9),rn.uniform(-3,6.5),r,rn.uniform(0,.5),rn.uniform(1.6,3.2)))
    dm=mat('sand',(.42,.28,.15),.9);s.D=[]
    for i in range(600): x,y=rn.gauss(.1,1.0),rn.gauss(.2,1.2);o=box('sd',(0,0,0),(rn.uniform(.015,.042),)*3,dm);s.D.append((o,x,y,rn.uniform(0,.18),rn.uniform(-2,2)))
  def frame(s,u,t):
    for o,x,y,r,d,v in s.W:
      q=max(0,t-.45-d);yy=y-v*q*q*1.4-.1*t;X=x+.05*math.sin(yy*3+x);st=1+min(.6,q*.5);o.location=(X,yy,hz(X,yy)+r*.42);o.scale=(r,r*st,r*.62);o.rotation_euler=(.024*(yy-1),.07*X,0)
    for o,x,y,d,r in s.D:
      a=cl((t-1.05)/.22);q=max(0,t-1.55-d);z=mix(4.5,0,a*a);Y=y-5.2*q*q;X=x+r*q*q;o.hide_render=t<1.05;o.location=(X,Y,hz(X,Y)+.04+z+.5*q*q);o.rotation_euler=(r*9*q,r*7*q,r)
    cam(mix((-3.1,-5.3,2.7),(-2.2,-5.2,3.0),sm(u)),(.05,.25,.25),39,(0,-.6,0),5.6)
class WIN: # shield on the windscreen
  def build(s):
    carset();frontplate();bpy.context.view_layer.update();s.h=[];obs=[bpy.data.objects[n] for n in('Object_18','Object_4')];R=.085
    def hit(x,z): 
      best=None
      for i,o in enumerate(obs):
        I=o.matrix_world.inverted();h,p,n,_=o.ray_cast(I@V((x,-4,z)),(I.to_3x3()@V((0,1,0))).normalized())
        if h:
          w=o.matrix_world@p
          if best is None or w.y<best[0].y-.004: best=(w,i)
      return best
    for q in range(-8,9):
      for r in range(-5,6):
        cx=R*1.5*q;cz=1.42+R*math.sqrt(3)*.62*(r+(q%2)/2);P=[]
        for a in range(7):
          b=hit(cx+.9*R*math.cos(a*math.pi/3),cz+.9*R*.62*math.sin(a*math.pi/3))
          if not b or b[1]!=0 or b[0].y<-1.75 or b[0].y>.2: break
          P.append((b[0].x,b[0].y-.02,b[0].z+.02))
        if len(P)==7: m=glow('wx%d_%d'%(q,r),ICE,0);s.h.append((m,tube('wh',P,.0045,m),math.hypot(cx-.1,(cz-1.42)*1.6)))
    print('windscreen cells',len(s.h));bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=2,radius=.045);s.o=bpy.context.object;s.o.data.materials.append(mat('rock',(.35,.31,.28),.8));b=hit(.1,1.42);s.c=b[0];s.l=area('wl',(.1,s.c.y-.5,s.c.z+.5),s.c,.8,.8,0,ICE);s.l.visible_glossy=False
  def frame(s,u,t):
    c=.55;q=t-c;s.o.location=mix((.9,-5.5,2.1),tuple(s.c+V((0,-.06,.05))),cl(t/c)) if q<0 else s.c+V((-.9*q,-2.6*q,.1+1.9*q-4*q*q))
    for m,o,d in s.h: w=q*2.6-d;setE(m,1.1*sm(t/.3)+(16*math.exp(-w*4) if w>0 and q>0 else 0))
    s.l.data.energy=60*math.exp(-max(0,q)*4)*(q>0);cam(mix((-1.5,-5.2,2.35),(-1.0,-4.7,2.3),sm(u)),(0,-.9,1.36),42)
class INT: # inside: sill plate, then screens
  def build(s):
    macro(led=5);al=mat('brush',(.55,.56,.58),.24,1);dk=clay('fdk',(.012,.012,.014));s.fm=filmmat('film',(.75,.9,1),.16,.05);s.A=bpy.data.objects.new('a',None);s.B=bpy.data.objects.new('b',None)
    for o in(s.A,s.B): bpy.context.scene.collection.objects.link(o)
    def add(o,p): o.parent=p;return o
    add(box('pl',(0,0,0),(3.7,.14,.95),dk,.06),s.A);add(box('pl2',(0,-.08,0),(3.45,.06,.72),al,.05),s.A)
    for i in range(-5,6): add(box('rb',(i*.28,-.13,0),(.10,.06,.5),clay('rub',(.01,.01,.01)),.03),s.A)
    add(box('sc',(0,0,0),(3.9,.16,1.35),dk,.10),s.B);bl=mat('sb',(.002,.004,.01),.05,0,1,emit=(.01,.04,.12),es=.5);add(box('sb',(0,-.09,0),(3.72,.02,1.18),bl,.05),s.B)
    ic=glow('ui',ICE,2.2);rd=glow('ui2',RED,2.5);wt=glow('ui3',(1,1,1),1.6)
    for cx in(-1.25,-.35):
      R=.38;add(tube('ga',[(cx+R*math.cos(math.radians(a)),-.11,R*math.sin(math.radians(a))) for a in range(-40,221,6)],.018,ic),s.B);add(tube('nd',[(cx,-.11,0),(cx+.24*(1 if cx<-1 else -1),-.11,.2)],.016,rd),s.B)
    P=[(.35,-.35),(.6,-.05),(.95,.0),(1.15,.3),(1.65,.36)];add(tube('rt',[(x,-.11,z) for x,z in P],.022,ic),s.B)
    for z in(-.3,-.1,.1,.3): add(tube('st',[(.25,-.108,z),(1.75,-.108,z+.12)],.005,wt),s.B)
    s.f=[];s.e=[]
    for p,w,h in((s.A,3.8,1.05),(s.B,4.0,1.45)):
      f=mesh('fl',[(-w/2,-.2,-h/2),(w/2,-.2,-h/2),(w/2,-.2,h/2),(-w/2,-.2,h/2)],[(0,1,2,3)],s.fm);f.parent=p;g=glow('eg',ICE,0);e=tube('e',[(-w/2,-.21,-h/2),(w/2,-.21,-h/2),(w/2,-.21,h/2),(-w/2,-.21,h/2),(-w/2,-.21,-h/2)],.018,g);e.parent=p;s.f.append((f,w));s.e.append((e,g))
    area('ik',(-3,-6,5),(0,1,1.5),3,3,300).visible_glossy=False
  def frame(s,u,t):
    for i,(o,z,d) in enumerate(((s.A,.95,.05),(s.B,2.75,.95))):
      k=eo((t-d)/.4);o.location=(mix((-7,7)[i],0,k),1.0,z);o.rotation_euler=(math.radians(-8),0,mix((.9,-.9)[i],(.14,-.12)[i],k));q=eo((t-d-.40)/.45);f,w=s.f[i];f.location=(mix(5,0,q),mix(-.9,0,q),0);f.hide_render=q<=0;e,g=s.e[i];l=max(0,1-abs(t-d-.82)/.25);setE(g,1.5*sm((t-d-.75)/.1)+14*l);e.hide_render=t<d+.6
    cam(mix((-.9,-8.3,3.0),(-.3,-7.7,2.9),sm(u)),(0,1,1.95),40)
class GFT: # free gifts
  def build(s):
    macro(led=5);rd=clay('gr',(.50,.006,.008));wh=clay('gw',(.85,.85,.87));gd=mat('gd',(.95,.66,.28),.15,1,1);bl=clay('gb',(.02,.10,.42));s.B=[]
    for (x,y,w,h),a,b,rz in zip(((-.75,1.2,1.45,1.25),(.85,1.0,1.25,1.0),(.05,-.35,1.0,.75)),(rd,bl,wh),(gd,wh,rd),(.25,-.3,.1)):
      R=bpy.data.objects.new('g',None);bpy.context.scene.collection.objects.link(R)
      for o in(box('gx',(0,0,h/2),(w,w,h),a,.04),box('gl',(0,0,h+.06),(w*1.07,w*1.07,.2),a,.04),box('g1',(0,0,h/2+.085),(w*.17,w*1.09,h+.17),b,.02),box('g2',(0,0,h/2+.085),(w*1.09,w*.17,h+.17),b,.02)): o.parent=R
      k=bow((0,0,h+.15),1.5*w);k.parent=R
      for c in k.children: c.data.materials[0]=b
      s.B.append((R,x,y,rz))
    area('gk',(-3,-6,5),(0,1,1),3,3,320);s.c=Confetti((0,.6,1.2),110,4)
    for o,*_ in s.c.p:o.scale=(1.6,1.6,1)
  def frame(s,u,t):
    for i,(R,x,y,rz) in enumerate(s.B):
      q=t-.12-.2*i;k=cl(q/.34);b=abs(math.sin(max(0,q-.34)*9))*math.exp(-max(0,q-.34)*6)*.25;sq=1-.16*math.exp(-max(0,q-.34)*9)*(q>.34);R.location=(x,y,hz(x,y)+mix(5.5,0,k*k)+b);R.scale=(2-sq,2-sq,sq) if k>=1 else (1,1,1);R.rotation_euler=(0,0,rz+(1-k)*.8)
    s.c.at((t-.85)*.9);cam(mix((-1.0,-8.0,4.3),(-.4,-7.5,4.0),sm(u)),(0,.9,1.2),40)
class HAP: # joy lost to one scratch
  def build(s): carset();noplate();s.s=Scratch(-.95,.1,1.02,.86);s.p=Person((-1.72,-1.75,0),.08,['m_cheer_01','m_idle_neutral_01']);manlight((-1.72,-1.75),110)
  def frame(s,u,t):
    k=sm((t-1.98)/.3);s.p.pose('m_idle_neutral_01',1+t,k,'m_cheer_01',12.1+min(t,2.1)*.9);s.p.look(mix(0,44,k),mix(-4,18,k));blend(s.p,(smile,1-k),(shock,k));q=eo((t-1.9)/.3);s.s.set(q if t>1.9 else 0,4+6*math.exp(-max(0,t-1.9)*4))
    cam(mix((-3.1,-5.6,1.5),(-2.75,-4.6,1.45),sm(u)),mix((-1.45,-1.6,1.35),(-1.35,-1.4,1.25),u),42)
class JOY: # wrapped, and the joy stays
  def build(s):
    carset();frontplate();o=bpy.data.objects['Object_4'];c=o.copy();c.data=o.data.copy();bpy.context.scene.collection.objects.link(c);N=[v.normal.copy() for v in c.data.vertices]
    for v,n in zip(c.data.vertices,N): v.co+=n*.008
    s.fm=filmmat('wrap',ICE,.10,.0);c.data.materials[0]=s.fm;s.em=[n for n in s.fm.node_tree.nodes if n.type=='EMISSION'][0];s.p=Person((1.2,-3.4,0),-.12,['m_cheer_02']);manlight((1.2,-3.4),130);s.c=Confetti((0,-3.2,.6),170,9);s.g=glow('ring',ICE,0);s.r=tube('ring',[(1.75*math.cos(a*math.pi/40),3.1*math.sin(a*math.pi/40),0) for a in range(81)],.018,s.g)
  def frame(s,u,t):
    q=cl(t/.75);s.em.inputs[1].default_value=.35*math.sin(math.pi*q);s.r.location=(0,0,2.2*sm(q)+.02);setE(s.g,16*math.sin(math.pi*q));s.r.hide_render=q>=1 or q<=0
    s.p.pose('m_cheer_02',10.3+t*1.1);s.p.look(0,-4);smile(s.p,1);s.c.at(t-.8);cam(mix((1.6,-9.3,1.05),(.9,-8.1,1.2),sm(u)),mix((.4,-3,1.3),(.45,-3,1.38),u),40)
NEW=[('BUY',BUY,0,2.35,12),('FACE',FACE,0,.95,15),('SCR',SCR,0,.95,24),('CRO',CRO,0,1.4,12),('ORB',ORB,0,1.85,12),('ASK',ASK,0,1.3,12),('STN',STN,0,.85,24),('BRN',BRN,0,1.0,15),('DOR',DOR,0,2.15,15),('EYE',EYE,0,3.65,12),('WAT',WAT,0,2.25,15),('WIN',WIN,0,1.3,15),('INT',INT,0,2.25,12),('GFT',GFT,0,1.75,15),('HAP',HAP,0,2.8,12),('JOY',JOY,0,1.8,12)]
S0.SHOTS[:]=NEW+[x for x in S0.SHOTS if x[0] not in {n[0] for n in NEW}]
if __name__=='__main__':
  if sys.argv[1]=='prev':
    for n in sys.argv[3:]: S0.run(n,[float(x) for x in sys.argv[2].split(',')],360,640,10,'pv',2)
  else:
    n=sys.argv[1];rg=range(int(sys.argv[4]),int(sys.argv[5])+1) if len(sys.argv)>5 else None;out=sys.argv[3]
    if rg: rg=[i for i in rg if not os.path.exists(f'{D}/{out}/{n}/{i:04d}.png')]
    S0.run(n,only=rg,th=int(sys.argv[2]),out=out)
