import os
import bpy,math,mathutils
V=mathutils.Vector
def mat(n,col=(0,0,0),rough=.3,metal=0,coat=0,coatr=.02,emit=None,es=0,trans=0,ior=1.5,alpha=1):
  m=bpy.data.materials.new(n);m.use_nodes=True
  b=next(x for x in m.node_tree.nodes if x.type=='BSDF_PRINCIPLED');i=b.inputs
  i['Base Color'].default_value=(*col,1);i['Roughness'].default_value=rough;i['Metallic'].default_value=metal
  i['Coat Weight'].default_value=coat;i['Coat Roughness'].default_value=coatr;i['Transmission Weight'].default_value=trans;i['IOR'].default_value=ior;i['Alpha'].default_value=alpha
  if emit: i['Emission Color'].default_value=(*emit,1);i['Emission Strength'].default_value=es
  return m
def bsdf(m): return next(x for x in m.node_tree.nodes if x.type=='BSDF_PRINCIPLED')
PAINTS={'black':((.0022,.0023,.003),.12),'white':((.72,.72,.70),.0),'nardo':((.17,.18,.19),.0),'blue':((.006,.035,.20),.55),'red':((.22,.003,.006),.45)}
def paint(n='paint',col=None):
  c,me=PAINTS[os.environ.get('CAR','black')]
  m=mat(n,col or c,.3,me,1,.022);t=m.node_tree;b=bsdf(m)
  # very fine metallic flakes
  tc=t.nodes.new('ShaderNodeTexCoord');vo=t.nodes.new('ShaderNodeTexVoronoi');vo.inputs['Scale'].default_value=900
  t.links.new(tc.outputs['Object'],vo.inputs['Vector'])
  mr=t.nodes.new('ShaderNodeMapRange');mr.inputs['To Min'].default_value=.22;mr.inputs['To Max'].default_value=.42
  s=t.nodes.new('ShaderNodeSeparateColor');t.links.new(vo.outputs['Color'],s.inputs[0]);t.links.new(s.outputs[0],mr.inputs['Value']);t.links.new(mr.outputs[0],b.inputs['Roughness'])
  return m
def mesh(n,v,f,m=None,coll=None):
  me=bpy.data.meshes.new(n);me.from_pydata(v,[],f);me.update();o=bpy.data.objects.new(n,me)
  bpy.context.scene.collection.objects.link(o)
  if m: me.materials.append(m)
  return o
def box(n,c,s,m,bev=0):
  x,y,z=[a/2 for a in s];v=[(i*x,j*y,k*z) for i in(-1,1) for j in(-1,1) for k in(-1,1)]
  o=mesh(n,v,[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)],m);o.location=c
  if bev: b=o.modifiers.new('b','BEVEL');b.width=bev;b.segments=4
  return o
def tube(n,pts,r,m,cyc=False):
  c=bpy.data.curves.new(n,'CURVE');c.dimensions='3D';c.bevel_depth=r;c.bevel_resolution=2
  s=c.splines.new('POLY');s.points.add(len(pts)-1);s.use_cyclic_u=cyc
  for p,q in zip(s.points,pts): p.co=(*q,1)
  o=bpy.data.objects.new(n,c);c.materials.append(m);bpy.context.scene.collection.objects.link(o);return o
def area(n,loc,tgt,sx,sy,pw,col=(1,1,1),spread=180):
  l=bpy.data.lights.new(n,'AREA');l.shape='RECTANGLE';l.size=sx;l.size_y=sy;l.energy=pw;l.color=col;l.spread=math.radians(spread)
  o=bpy.data.objects.new(n,l);bpy.context.scene.collection.objects.link(o);o.location=loc
  o.rotation_euler=(V(tgt)-V(loc)).to_track_quat('-Z','Y').to_euler();return o
def reset(w=1080,h=1920,spp=32,pct=100):
  bpy.ops.wm.read_factory_settings(use_empty=True);s=bpy.context.scene
  s.render.engine='CYCLES';c=s.cycles;c.samples=spp;c.use_adaptive_sampling=True;c.adaptive_threshold=.04;c.use_denoising=True;c.denoiser='OPENIMAGEDENOISE'
  c.max_bounces=7;c.diffuse_bounces=2;c.glossy_bounces=4;c.transmission_bounces=5;c.transparent_max_bounces=8;c.sample_clamp_indirect=4;c.caustics_reflective=False;c.caustics_refractive=False
  s.render.resolution_x=w;s.render.resolution_y=h;s.render.resolution_percentage=pct;s.render.use_persistent_data=True
  s.view_settings.view_transform='AgX';s.view_settings.look='AgX - Medium High Contrast';s.render.fps=30
  w_=bpy.data.worlds.new('w');s.world=w_;w_.use_nodes=True;w_.node_tree.nodes['Background'].inputs[0].default_value=(.004,.004,.005,1)
  return s
def car(path='glb/gls.glb'):
  """GLS at real size, wheels on z=0, nose towards -Y, centred; root empty 'CAR'."""
  bpy.ops.import_scene.gltf(filepath=path)
  for n in('Object_22','Object_23','Object_24'): bpy.data.objects.remove(bpy.data.objects[n])
  ms=[o for o in bpy.data.objects if o.type=='MESH'];bpy.context.view_layer.update()
  c=[o.matrix_world@V(v) for o in ms for v in o.bound_box];lo=V([min(p[i] for p in c) for i in range(3)]);hi=V([max(p[i] for p in c) for i in range(3)])
  k=5.2/(hi.y-lo.y);ct=V(((lo.x+hi.x)/2,(lo.y+hi.y)/2,lo.z));M=mathutils.Matrix.Scale(k,4)@mathutils.Matrix.Translation(-ct)
  root=bpy.data.objects.new('CAR',None);bpy.context.scene.collection.objects.link(root)
  for o in ms:
    w=M@o.matrix_world;o.parent=None;o.data.transform(w);o.matrix_world=mathutils.Matrix.Identity(4);o.parent=root
    for p in o.data.polygons: p.use_smooth=True
  import bmesh
  for n in('Object_4','Object_6','Object_10','Object_18'):
    o=bpy.data.objects[n];me=o.data;bm=bmesh.new();bm.from_mesh(me);bmesh.ops.remove_doubles(bm,verts=bm.verts,dist=.0006);bm.to_mesh(me);bm.free()
    if 'custom_normal' in me.attributes: me.attributes.remove(me.attributes['custom_normal'])
    me.set_sharp_from_angle(angle=math.radians(28))
    w=o.modifiers.new('wn','WEIGHTED_NORMAL');w.keep_sharp=True;w.weight=70
  for o in list(bpy.data.objects):
    if o.type=='EMPTY' and o!=root: bpy.data.objects.remove(o)
  chrome=mat('chrome',(.82,.83,.85),.06,1);dark=mat('dchrome',(.05,.05,.055),.12,1,1)
  R={'Object_4':paint(),'Object_6':chrome,'Object_17':chrome,'Object_16':chrome,'Object_14':mat('rimface',(.62,.63,.65),.14,1,1),
   'Object_9':mat('blk',(.012,.012,.013),.28,.1,.6,.05),'Object_10':mat('piano',(.004,.004,.005),.08,0,1),'Object_8':dark,
   'Object_19':mat('tyre',(.012,.012,.012),.62),'Object_7':mat('under',(.01,.01,.01),.7),'Object_5':mat('int',(.02,.018,.017),.5),
   'Object_18':mat('tint',(.006,.007,.008),.02,0,1,0,alpha=.86),'Object_15':mat('lens',(.9,.92,.95),.0,0,0,trans=1,ior=1.25),
   'Object_11':mat('red1',(.35,.0,.0),.12,0,1,emit=(1,.01,.0),es=.5),'Object_12':mat('red2',(.3,0,0),.12,0,1,emit=(1,.01,0),es=.5),
   'Object_13':mat('wire',(.03,.03,.03),.2,.5,1),'Object_20':mat('plate',(.01,.01,.01),.3,0,1)}
  for n,m in R.items(): bpy.data.objects[n].data.materials[0]=m
  return root
def studio(es=9,red=True):
  # polished concrete floor with subtle roughness variation
  fl=mat('floor',(.06,.06,.064),.3,0,.5,.12);t=fl.node_tree;b=bsdf(fl)
  no=t.nodes.new('ShaderNodeTexNoise');no.inputs['Scale'].default_value=1.4;no.inputs['Detail'].default_value=8
  tc=t.nodes.new('ShaderNodeTexCoord');t.links.new(tc.outputs['Object'],no.inputs['Vector'])
  mr=t.nodes.new('ShaderNodeMapRange');mr.inputs['From Min'].default_value=.3;mr.inputs['From Max'].default_value=.7;mr.inputs['To Min'].default_value=.24;mr.inputs['To Max'].default_value=.42
  t.links.new(no.outputs[0],mr.inputs[0]);t.links.new(mr.outputs[0],b.inputs['Roughness'])
  mesh('floor',[(-14,-16,0),(14,-16,0),(14,12,0),(-14,12,0)],[(0,1,2,3)],fl)
  wall=mat('wall',(.018,.018,.02),.55)
  mesh('back',[(-14,8,0),(14,8,0),(14,8,8),(-14,8,8)],[(0,1,2,3)],wall)
  mesh('left',[(-9,-16,0),(-9,8,0),(-9,8,8),(-9,-16,8)],[(0,1,2,3)],wall);mesh('right',[(9,-16,0),(9,8,0),(9,8,8),(9,-16,8)],[(0,3,2,1)],wall)
  mesh('ceil',[(-14,-16,4.6),(14,-16,4.6),(14,8,4.6),(-14,8,4.6)],[(0,1,2,3)],mat('ceil',(.01,.01,.01),.8))
  led=mat('led',(0,0,0),1,emit=(.93,.97,1),es=es);led.cycles.emission_sampling='NONE'
  # hexagon led grid
  R=.95;done=set()
  for q in range(-5,6):
    for r in range(-7,8):
      cx=R*1.5*q;cy=R*math.sqrt(3)*(r+(q%2)/2)
      if abs(cx)>4.6 or abs(cy)>6.6: continue
      P=[(cx+R*math.cos(a*math.pi/3),cy+R*math.sin(a*math.pi/3),4.0) for a in range(6)]
      for a in range(6):
        p,qv=P[a],P[(a+1)%6];k=tuple(sorted([(round(p[0],2),round(p[1],2)),(round(qv[0],2),round(qv[1],2))]))
        if k in done: continue
        done.add(k);tube('hx',[p,qv],.03,led)
  if red:
    rd=mat('redled',(0,0,0),1,emit=(1,.004,.004),es=4.5);rd.cycles.emission_sampling='NONE'
    for x in(-5.2,-3.4,3.4,5.2): tube('rl',[(x,7.9,0.05),(x+(.9 if x<0 else -.9),7.9,4.5)],.035,rd)
    for s in(-1,1): tube('rf',[(s*8.9,-12,.06),(s*8.9,7.9,.06)],.03,rd)
def cam(loc,tgt,lens=50,f=None,fs=2.8):
  s=bpy.context.scene;o=s.camera
  if not o: o=bpy.data.objects.new('cam',bpy.data.cameras.new('cam'));s.collection.objects.link(o);s.camera=o
  o.location=loc;o.rotation_euler=(V(tgt)-V(loc)).to_track_quat('-Z','Y').to_euler();o.data.lens=lens;o.data.sensor_fit='VERTICAL';o.data.sensor_height=36;o.data.clip_start=.01
  if f: o.data.dof.use_dof=True;o.data.dof.focus_distance=(V(f)-V(loc)).length;o.data.dof.aperture_fstop=fs
  else: o.data.dof.use_dof=False
  return o

def rig(k=1):
  """Large soft boxes: shape the black body and cast a readable contact shadow."""
  top=area('top',(0,-.3,3.85),(0,-.3,0),3.4,7,300*k,(.95,.98,1));top.visible_glossy=False
  l=area('L',(-6.5,-1.5,2.3),(0,-.5,.9),7,.55,170*k);r=area('Rr',(6.5,-.5,2.3),(0,-.5,.9),7,.55,170*k)
  f=area('F',(0,-10.5,2.6),(0,-2,.9),5,.5,150*k)
  return top,l,r,f
