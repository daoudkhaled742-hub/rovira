import scenes as S0
from scenes import *
import bmesh,uharfbuzz as hb,pathops
from fontTools.ttLib import TTFont
from fontTools.pens.transformPen import TransformPen
_ltext=text
def text(s_,size,ex,m,font='a900',bev=.02,align='CENTER'):
  """Arabic needs joining and right-to-left order, which the plain text object lacks: shape it, merge the glyphs, build a curve."""
  if not any('\u0600'<=c<='\u06ff' for c in s_) or s_=='؟': return _ltext(s_,size,ex,m,font,bev,align)
  p=f'{D}/{font}.ttf';F=TTFont(p);gs=F.getGlyphSet();up=F['head'].unitsPerEm;f=hb.Font(hb.Face(hb.Blob.from_file_path(p)));b=hb.Buffer();b.add_str(s_);b.guess_segment_properties();hb.shape(f,b)
  path=pathops.Path();pen=path.getPen(glyphSet=gs);x=0;nm=F.getGlyphOrder()
  for i,q in zip(b.glyph_infos,b.glyph_positions): gs[nm[i.codepoint]].draw(TransformPen(pen,(1,0,0,1,x+q.x_offset,q.y_offset)));x+=q.x_advance
  path.simplify(fix_winding=True);C=[];cur=[]
  def bz(P,n=7):
    o=[]
    for i in range(1,n+1):
      t=i/n;Q=list(P)
      while len(Q)>1: Q=[(a[0]+(c[0]-a[0])*t,a[1]+(c[1]-a[1])*t) for a,c in zip(Q,Q[1:])]
      o.append(Q[0])
    return o
  for v,pt in path:  # raw verbs: segments() merges quads and can drop the start point
    v=v.name
    if v=='MOVE':
      if len(cur)>2: C.append(cur)
      cur=[pt[0]]
    elif v=='LINE': cur.append(pt[0])
    elif v in('QUAD','CUBIC'): cur+=bz([cur[-1],*pt])
  if len(cur)>2: C.append(cur)
  xs=[a for c in C for a,_ in c];ys=[a for c in C for _,a in c];cx,cy=(min(xs)+max(xs))/2,(min(ys)+max(ys))/2;k=-size/(max(xs)-min(xs)) if size<0 else size/up  # negative size = fit to this width
  c=bpy.data.curves.new('at','CURVE');c.dimensions='2D';c.fill_mode='BOTH';c.extrude=ex;c.bevel_depth=bev;c.bevel_resolution=3
  for P in C:
    Q=[]
    for a in P:
      if not Q or abs(a[0]-Q[-1][0])+abs(a[1]-Q[-1][1])>1: Q.append(a)
    if abs(Q[0][0]-Q[-1][0])+abs(Q[0][1]-Q[-1][1])<=1: Q.pop()
    sp=c.splines.new('POLY');sp.points.add(len(Q)-1);sp.use_cyclic_u=True
    for z,a in zip(sp.points,Q): z.co=((a[0]-cx)*k,(a[1]-cy)*k,0,1)
  c.materials.append(m);o=bpy.data.objects.new('at',c);bpy.context.scene.collection.objects.link(o);return o
def paperob(img,w=2.1,h=2.97,em=0):
  im=bpy.data.images.load(D+'/'+img);m=mat('paper',(1,1,1),.5);t=m.node_tree;n=t.nodes.new('ShaderNodeTexImage');n.image=im;t.links.new(n.outputs[0],bsdf(m).inputs['Base Color'])
  if em: t.links.new(n.outputs[0],bsdf(m).inputs['Emission Color']);bsdf(m).inputs['Emission Strength'].default_value=em
  o=mesh('pp',[(-w,-h,0),(w,-h,0),(w,h,0),(-w,h,0)],[(0,1,2,3)],m);uv=o.data.uv_layers.new()
  for l,c in zip(uv.data,[(0,0),(1,0),(1,1),(0,1)]):l.uv=c
  o.modifiers.new('s','SOLIDIFY').thickness=.03;return o
def pop(k): k=cl(k);return 0 if k<=0 else 1+2.2*(k-1)**3+1.2*(k-1)**2
def clay(n,c): return mat(n,c,.16,0,1,.05)
class GH: # empty outline of a receipt; falls apart on "you don't have one"
  def build(s):
    s.r,s.L,s.led=carset();frontplate().hide_render=True;s.g=mat('gh',(.75,.004,.004),.2,0,1,emit=(1,0,0),es=.6);w,h=.72,1.0;P=[]
    def dash(a,b,n):
      for i in range(n):
        p=[tuple(a[j]+(b[j]-a[j])*(i+q)/n for j in(0,1)) for q in(.12,.88)];P.append(p)
    for a,b,n in(((-w,-h),(w,-h),6),((w,-h),(w,h),8),((w,h),(-w,h),6),((-w,h),(-w,-h),8),((-.30,.62),(.30,.62),2),((-.5,.2),(.5,.2),4),((-.5,-.1),(.5,-.1),4),((-.5,-.4),(.5,-.4),4)): dash(a,b,n)
    rn=random.Random(4);s.d=[]
    for a,b in P:
      c=((a[0]+b[0])/2,(a[1]+b[1])/2);o=tube('d',[(a[0]-c[0],0,a[1]-c[1]),(b[0]-c[0],0,b[1]-c[1])],.030,s.g);s.d.append((o,c,rn.uniform(-1,1),rn.uniform(-1,1),rn.uniform(0,.22)))
    s.p=area('gp',(-.1,-3.6,1.9),(0,-3.4,0),1.2,1.2,0,(1,.02,.01))
  def frame(s,u,t):
    f=sm(t/.3)*(1 if t>.45 or int(t*30)%4<2 else .2);setE(s.g,.6*f);s.p.data.energy=170*f*(1-.7*sm((t-1.9)/.4))
    for o,c,a,b,dl in s.d:
      q=max(0,t-1.88-dl);z=2.15+c[1]-4.6*q*q;o.location=(-.1+c[0]+a*q*1.2,-3.4-abs(b)*q*.9,max(.04,z));o.rotation_euler=((a*5*q,b*6*q,a*3*q) if z>.04 else (1.4*a,b,a))
    cam(mix((-2.3,-8.9,.65),(-1.5,-8.0,1.0),sm(u)),(-.05,-2.4,1.5),40)
class CRK: # the word breaks in two
  def build(s):
    macro(led=5);s.m=mat('gold',(.95,.66,.28),.12,1,1,emit=(1,.55,.12),es=.18);o=text('ضمان',-3.25,.26,s.m,'a900',.035);o.rotation_euler=(math.radians(90),0,0)
    bpy.context.view_layer.update();me=bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get()));me.transform(o.matrix_world);bpy.data.objects.remove(o);s.h=[]
    for sg in(1,-1):
      q=me.copy();bm=bmesh.new();bm.from_mesh(q);bmesh.ops.remove_doubles(bm,verts=bm.verts,dist=.0005);r=bmesh.ops.bisect_plane(bm,geom=bm.verts[:]+bm.edges[:]+bm.faces[:],plane_co=(.1,0,0),plane_no=(sg,0,.42*sg),clear_outer=True)
      ed=[e for e in r['geom_cut'] if isinstance(e,bmesh.types.BMEdge)]
      if ed: bmesh.ops.holes_fill(bm,edges=ed,sides=0)
      bm.to_mesh(q);bm.free();b=bpy.data.objects.new('h',q);bpy.context.scene.collection.objects.link(b);s.h.append((b,-sg))
    z=[v.co.z for v in me.vertices];s.z=-min(z)
    s.g=glow('ck',RED,0);s.ln=tube('ck',[(.1+.42*-zz+.05*(-1)**i,-.33,zz) for i,zz in enumerate([-1.1+i*.22 for i in range(11)])],.022,s.g);s.l=area('cl',(0,-2.0,1.4),(0,0,.8),1.5,1.5,0,(1,.02,.01))
  def frame(s,u,t):
    k=eo(t/.4);z0=hz(0,1)+s.z+.02+mix(2.6,0,k);q=max(0,t-1.10);a=min(1.0,2.6*q*q+.14*(q>0))
    for b,sg in s.h: b.location=(sg*(.09*(q>0)+.9*min(q,.9)),1.0-.2*min(q,1),z0-.25*a);b.rotation_euler=(-.25*a,sg*.62*a,sg*.10*a)
    f=max(0,1-abs(t-1.1)/.16);s.ln.location=(0,1.0,z0);setE(s.g,6*f);s.ln.hide_render=f<=0;s.l.data.energy=420*max(f,.25*(q>0))
    sh=.06*math.exp(-q*7)*(q>0);cam((-1.3+.5*u,-7.6+.5*u+sh*math.sin(t*80),3.1-.2*u+sh*math.cos(t*90)),(0,1,.75),42)
def bubble(txt,w,h,m,tm,tail,sz):
  c=bpy.data.curves.new('b','CURVE');c.dimensions='2D';c.fill_mode='BOTH';c.extrude=.12;c.bevel_depth=.07;c.bevel_resolution=5;r=.42;P=[]
  for cx,cy,a0 in((w-r,h-r,0),(-w+r,h-r,90),(-w+r,-h+r,180),(w-r,-h+r,270)):
    if a0==270: P+=[(tail-.28,-h),(tail-.10*(1 if tail>0 else -1),-h-.5),(tail+.28,-h)]
    for i in range(9): a=math.radians(a0+90*i/8);P.append((cx+r*math.cos(a),cy+r*math.sin(a)))
  sp=c.splines.new('POLY');sp.points.add(len(P)-1);sp.use_cyclic_u=True
  for p,q in zip(sp.points,P): p.co=(*q,0,1)
  c.materials.append(m);o=bpy.data.objects.new('bub',c);bpy.context.scene.collection.objects.link(o);t=text(txt,sz,.03,tm,'a900',.008);t.parent=o;t.location=(0,-.04,.21);o.rotation_euler=(math.radians(86),0,0);return o
class BUB: # empty promises as chat bubbles
  T0=0
  def build(s):
    macro(led=5);a=clay('bw',(.86,.86,.88));r=clay('br',(.55,.006,.008));dk=clay('dk',(.01,.01,.012));wh=clay('wh',(.95,.95,.95))
    s.b=[(bubble('لا تدير بال',1.62,.62,a,dk,-1.0,-2.55),(-.30,1.3,3.0),1.15,.06),(bubble('مضمونة',1.42,.66,r,wh,.75,-2.2),(.30,.5,1.45),1.95,-.07)]
    area('bk',(-3,-6,5),(0,1,2),3,3,260);rn=random.Random(2);s.sh=[]
    for o,p,_,_ in s.b:
      for i in range(150):
        x,y=rn.uniform(-1.6,1.6),rn.uniform(-.6,.6);s.sh.append((p[0]+x,p[1]-.1,p[2]+y,x*rn.uniform(.8,2.6)+rn.uniform(-.5,.5),rn.uniform(-3.2,.4),rn.uniform(-.2,2.8)+y*2,rn.uniform(.03,.10),rn.uniform(-9,9),rn.uniform(-9,9)))
    s.pm=mesh('sh',[(0,0,0)]*3*len(s.sh),[(3*i,3*i+1,3*i+2) for i in range(len(s.sh))],a)
  def frame(s,u,t,burst=9):
    q=t-burst
    for o,p,a,tl in s.b:
      k=pop((t-a)/.32);z=.05*math.sin(t*2+p[0]*3);sw=1+.10*sm((q+.16)/.16);o.hide_render=k<=0 or q>=0
      for c in o.children:c.hide_render=o.hide_render
      o.location=(p[0],p[1],p[2]+z);o.scale=(max(k,.001)*sw,)*3;o.rotation_euler=(math.radians(86),tl*.6,tl)
    s.pm.hide_render=q<0
    if q>=0:
      for i,(x,y,z,a,b,c,r,w1,w2) in enumerate(s.sh):
        d=(1-math.exp(-q*3))/3*3.2;X,Y=x+a*d*.5,y+b*d*.5;Z=max(hz(X,Y)+.02,z+c*d*.5-2.6*q*q);rt=mathutils.Euler((w1*q,w2*q,w1*q*.5)).to_matrix()
        for j in range(3): v=rt@V((r*math.cos(j*2.1),r*math.sin(j*2.1),0));s.pm.data.vertices[3*i+j].co=(X+v.x,Y+v.y,Z+v.z)
      s.pm.data.update()
    cam(mix((-.9,-8.2,3.0),(-.3,-7.6,2.8),u),(0,1,2.05),40)
class POP(BUB):
  def build(s): BUB.build(s)
  def frame(s,u,t): BUB.frame(s,u,t+4,5.75)
class PAP: # the sheet lands
  def build(s): macro(led=5);s.o=paperob('cert_plain.png');area('pk',(3,-5,6),(0,0,0),3,3,200)
  def frame(s,u,t):
    c=.62;k=cl(t/c);z=mix(4.6,.25,k*k);q=max(0,t-c);s.o.location=(0,.4,z);s.o.rotation_euler=(.06+.5*(1-k),.35*(1-k),.10+.5*(1-k));sh=.09*math.exp(-q*7)*(q>0)
    cam((-1.5+.4*u,-6.9+.5*u+sh*math.sin(t*80),6.6-.3*u+sh*math.cos(t*90)),(.15,.75,.3),38)
class HOLD: # car plus the receipt coming to you
  def build(s):
    carset();frontplate();s.o=paperob('cert_st.png',.72,1.018,.10);s.g=glow('bd',(1,1,1),3);w,h=.74,1.04
    s.b=tube('bd',[(-w,-h,0),(w,-h,0),(w,h,0),(-w,h,0),(-w,-h,0)],.014,s.g);s.b.parent=s.o;area('hk',(-2,-9,3),(.5,-4,1.3),2,2,90)
  def frame(s,u,t):
    k=eo((t-.15)/.9);f=sm((t-1.15)/.7);s.o.location=mix(mix((3.6,-3.4,1.3),(.55,-3.9,1.38),k),(-.42,-4.7,1.28),f);s.o.rotation_euler=(math.radians(88),0,mix(mix(1.6,.30,k),-.12,f));cam(mix((-1.9,-9.6,1.0),(-1.2,-9.0,1.1),sm(u)),(-.05,-2,1.35),40)
ROWS=json.load(open(D+'/rows.json')) if os.path.exists(D+'/rows.json') else []
class DET(P_): # every detail is written
  def build(s):
    P_.build(s);s.k=[];ink=mat('bi2',(.01,.03,.28),.4);rd=mat('tk',(.7,.005,.01),.2,0,1,emit=(1,0,0),es=.25)
    for (l,r,a,b),w in zip(ROWS,('اسمك','سيارتك','ثري إم','اليوم')):
      y=2.97-(a+b)/2/1485*5.94+.0;t=text(w,.20,.004,ink,'a700',.001);t.parent=s.o;t.location=(.25,y,.03)
      c=tube('ck',[(-1.50,y+.02,.06),(-1.42,y-.09,.06),(-1.22,y+.15,.06)],.030,rd);c.parent=s.o;s.k.append((t,c,c.location.copy(),y))
  def frame(s,u,t):
    P_.frame(s,1,3)
    for i,(x,c,_,y) in enumerate(s.k):
      q=(t-.12-.27*i)/.22;k=pop(q);x.hide_render=q<=0;c.hide_render=q-.5<=0;x.scale=(max(.01,k),)*3;c.data.bevel_factor_end=sm((t-.22-.27*i)/.16)
    cam(mix((-1.5,-4.6,4.9),(-.7,-4.2,4.6),sm(u)),mix((.42,1.0,.2),(.34,.75,.2),u),39)
class FREE(O):
  def build(s): O.build(s);bpy.data.objects.remove(s.n);s.n=text('مجاناً',-1.95,.14,s.m,'a900',.03)
  def frame(s,u,t): O.frame(s,u,max(0,t-.42));s.n.location.z+=.12;s.n.location.y=-3.4
class HEAT: # Iraqi summer
  def build(s):
    s.r,s.L,s.led=carset(.5,es=1.6);frontplate()
    for n in [o for o in bpy.data.objects if o.name.startswith('rl')]: n.hide_render=True
    s.sm=glow('sun',(1,.30,.03),0);bpy.ops.mesh.primitive_uv_sphere_add(radius=1.55,segments=64,ring_count=32);s.s=bpy.context.object;s.s.data.materials.append(s.sm)
    for p in s.s.data.polygons:p.use_smooth=True
    s.a=area('sk',(1.6,4.5,4.6),(0,-1,.6),3,3,0,(1,.42,.10));s.f=area('sf',(-4,-6,3),(0,-1,.8),3,3,0,(1,.45,.14))
    s.m=mat('hot',(.95,.95,.95),.15,0,1,emit=(1,.97,.92),es=.55);s.n=text('80°',1.15,.12,s.m,'l900',.02)
  def frame(s,u,t):
    k=sm(t/1.3);s.s.location=(.9,5.6,mix(1.0,3.35,k));setE(s.sm,1.1*k);s.a.data.energy=1500*k;s.f.data.energy=420*k
    q=eo((t-2.2)/.4);s.n.hide_render=t<2.2;s.n.location=(-.12,-3.0,mix(4.2,2.12,q));s.n.rotation_euler=(math.radians(90),0,mix(-1.3,.16,q)-.05*u)
    cam(mix((-2.6,-9.2,.8),(-1.3,-9.2,1.05),sm(u)),mix((0,-1,1.35),(0,-1.5,1.4),u),40)
class PEEL(F_): # peel again, this time the paint underneath is perfect
  def build(s): F_.build(s)
  def frame(s,u,t):
    F_.frame(s,.35+.5*u,2.30+t*.92);setE(s.g,0);s.li.data.energy=0
    for o in(s.pr,s.gl): o.hide_render=True
class CASH: # hold your money
  def build(s):
    macro(led=5);rn=random.Random(5);e=clay('nt',(.10,.30,.26));e2=clay('nt2',(.16,.38,.32));w=clay('bd',(.85,.82,.74));s.n=[]
    for i in range(7):
      for cx in(-.02,):
        o=mesh('n',[(x,y,z) for z in(0,.26) for x,y in((-1.5,-.72),(1.5,-.72),(1.5,.72),(-1.5,.72))],[(3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],e if i%2 else e2);o.modifiers.new('b','BEVEL').width=.03
        b=mesh('bn',[(x,y,z) for z in(-.005,.267) for x,y in((-.3,-.727),(.3,-.727),(.3,.727),(-.3,.727))],[(3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],w);b.parent=o;s.n.append((o,rn.uniform(-.12,.12),rn.uniform(-.06,.06)))
    t=text('دينار',.42,.01,clay('wt',(.9,.95,.9)),'a900',.003);t.parent=s.n[-1][0];t.location=(.92,0,.27);t2=text('25000',.30,.01,bpy.data.materials['wt'],'l900',.003);t2.parent=s.n[-1][0];t2.location=(-.92,0,.27)
    s.g=mat('no',(.8,.004,.004),.15,0,1,emit=(1,0,0),es=.7);R=1.12;s.R=tube('no',[(R*math.cos(a*math.pi/32),0,R*math.sin(a*math.pi/32)) for a in range(65)],.12,s.g);s.S=tube('no',[(-R*.7,0,R*.7),(R*.7,0,-R*.7)],.12,s.g);s.S.parent=s.R;area('ck',(-3,-6,6),(0,0,1),3,3,280)
  def frame(s,u,t):
    z=hz(0,.6)+.03
    for i,(o,r,x) in enumerate(s.n): k=eo((t-.05*i)/.3);o.location=(x,.6,z+.27*i+mix(3.2,0,k));o.rotation_euler=(0,0,r+.18);o.hide_render=k<=0
    k=pop((t-.72)/.3);s.R.scale=(max(.001,k),)*3;s.R.hide_render=k<=0
    for c in s.R.children:c.hide_render=k<=0
    s.R.location=(.1,-1.3,1.55);s.R.rotation_euler=(-.15,0,-.12);cam(mix((-1.6,-7.4,4.1),(-.9,-6.9,3.8),sm(u)),(.05,0,1.15),42)
NEW=[('GH',GH,0,2.7,10),('CRK',CRK,2.7,4.2,15),('BUB',BUB,4.2,7.1,12),('POP',POP,11.25,13.72,18),('PAP',PAP,13.72,15.45,18),('HOLD',HOLD,16.5,18.8,10),('DET',DET,20.35,22.1,15),('PEEL',PEEL,24.95,27.0,15),('FREE',FREE,27.0,28.75,12),('HEAT',HEAT,33.75,37.3,10),('CASH',CASH,42.8,44.7,15)]
S0.SHOTS[:]=NEW+[x for x in S0.SHOTS if x[0] not in {n[0] for n in NEW}]
if __name__=='__main__':
  if sys.argv[1]=='prev':
    for n in sys.argv[3:]: S0.run(n,[float(x) for x in sys.argv[2].split(',')],360,640,10,'pv',2)
  else:
    
    n=sys.argv[1];rg=range(int(sys.argv[4]),int(sys.argv[5])+1) if len(sys.argv)>5 else None;out=sys.argv[3] if len(sys.argv)>3 else 'fr'
    if rg: rg=[i for i in rg if not os.path.exists(f'{D}/{out}/{n}/{i:04d}.png')]
    S0.run(n,only=rg,th=int(sys.argv[2]),out=out)
