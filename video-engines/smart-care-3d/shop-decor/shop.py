"""The shop's real room: long white LED strips, glowing ceiling panel, grey/red walls, marble tiles."""
import sys,os
import lib,scenes as S0
from scenes import *
SIGN=True;COL=True
def shop(es=9,red=True,sign=True):
  fl=mat('floor',(.3,.3,.3),.16,0,.3,.06);t=fl.node_tree;b=bsdf(fl);N=t.nodes.new
  tc=N('ShaderNodeTexCoord');br=N('ShaderNodeTexBrick');br.offset=0;i=br.inputs
  i['Color1'].default_value=(.27,.27,.275,1);i['Color2'].default_value=(.31,.305,.30,1);i['Mortar'].default_value=(.03,.03,.03,1)
  i['Scale'].default_value=1;i['Brick Width'].default_value=1.2;i['Row Height'].default_value=1.2;i['Mortar Size'].default_value=.006;i['Mortar Smooth'].default_value=.1
  t.links.new(tc.outputs['Object'],br.inputs['Vector'])
  no=N('ShaderNodeTexNoise');no.inputs['Scale'].default_value=.9;no.inputs['Detail'].default_value=9;no.inputs['Distortion'].default_value=2.2;t.links.new(tc.outputs['Object'],no.inputs['Vector'])
  rp=N('ShaderNodeValToRGB');e=rp.color_ramp.elements;e[0].position=.47;e[0].color=(1,1,1,1);e[1].position=.5;e[1].color=(.88,.88,.89,1);q=rp.color_ramp.elements.new(.53);q.color=(1,1,1,1);t.links.new(no.outputs[0],rp.inputs[0])
  mx=N('ShaderNodeMix');mx.data_type='RGBA';mx.blend_type='MULTIPLY';mx.inputs[0].default_value=1;t.links.new(br.outputs['Color'],mx.inputs[6]);t.links.new(rp.outputs[0],mx.inputs[7]);t.links.new(mx.outputs[2],b.inputs['Base Color'])
  mesh('floor',[(-14,-16,0),(14,-16,0),(14,12,0),(-14,12,0)],[(0,1,2,3)],fl)
  g=mat('wall',(.085,.085,.09),.5);lg=mat('lgrey',(.36,.36,.37),.25,0,.6,.05);rd=mat('redp',(.42,.012,.018),.3,0,.5,.06);dk=mat('ceil',(.022,.022,.025),.6);bk=mat('gloss',(.008,.008,.01),.06,0,1)
  X,Y,Z=5.6,6.2,4.5
  mesh('back',[(-X,Y,0),(X,Y,0),(X,Y,Z+1),(-X,Y,Z+1)],[(0,1,2,3)],g)
  mesh('left',[(-X,-16,0),(-X,Y,0),(-X,Y,Z+1),(-X,-16,Z+1)],[(0,1,2,3)],g);mesh('right',[(X,-16,0),(X,Y,0),(X,Y,Z+1),(X,-16,Z+1)],[(0,3,2,1)],g)
  mesh('ceil',[(-X,-16,Z),(X,-16,Z),(X,Y,Z),(-X,Y,Z)],[(0,1,2,3)],dk)
  led=mat('led',(0,0,0),1,emit=(.95,.98,1),es=es);led.cycles.emission_sampling='NONE'
  pn=mat('sky',(0,0,0),1,emit=(.80,.88,1),es=es*.085);pn.cycles.emission_sampling='NONE'
  def strip(x0,y0,x1,y1,w=.075,z=Z-.06):
    d=V((x1-x0,y1-y0,0));L=d.length;o=box('ls',((x0+x1)/2,(y0+y1)/2,z),(w,L,.05),led);o.rotation_euler=(0,0,math.atan2(d.y,d.x)-math.pi/2)
  # stretch-ceiling light panel, then long strips towards the back column
  mesh('panel',[(-4.9,-9,Z-.03),(-3.0,-9,Z-.03),(-3.0,5.0,Z-.03),(-4.9,5.0,Z-.03)],[(0,1,2,3)],pn)
  for x in(-2.55,-1.85,-1.15,-.45,.25): strip(x,-10,x,5.0)
  for k in range(5): strip(1.15+k*.16,4.6-k*.25,1.3+k*1.05,-10)
  # column with lit edges
  cx,cy=(.72 if COL else 40),5.0;SG=sign and SIGN;box('col',(cx,cy,Z/2),(.62,.5,Z),lg,.01)
  for s in(-1,1): box('ce',(cx+s*.33,cy-.25,Z/2),(.045,.03,Z),led)
  if SG:
    o=text('SMART CARE',.36,.012,mat('sg',(.006,.006,.007),.9),'l900',.002);o.location=(cx,cy-.27,2.35);o.rotation_euler=(math.radians(90),math.radians(90),0);o.name='sign';bpy.context.view_layer.update();me=bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get()));n=bpy.data.objects.new('signm',me);n.matrix_world=o.matrix_world.copy();bpy.context.scene.collection.objects.link(n);bpy.data.objects.remove(o)
  # back wall: red and grey bands with slanted light cuts
  def slab(p,m,y=Y-.05): mesh('sl',[(x,y,z) for x,z in p],[tuple(range(len(p)))],m)
  for s in(-1,1):
    a=lambda P:[(s*x,z) for x,z in (P if s>0 else P[::-1])]
    slab(a([(1.3,.9),(X,.9),(X,1.5),(1.3,1.5)]),rd);slab(a([(1.3,1.6),(X,1.6),(X,2.3),(1.3,2.3)]),lg);slab(a([(1.3,2.4),(X,2.4),(X,2.9),(1.9,2.9)]),rd)
    for k in range(3): tube('bs',[(s*(1.75+k*.27),Y-.1,3.05),(s*(2.25+k*.27),Y-.1,3.75)],.028,led)
    # side walls: red wedge, grey wedge, red wedge
    w=lambda P,m,d:mesh('sw',[(s*(X-d),y,z) for y,z in P],[(0,1,2,3)],m)
    w([(-1.6,2.95),(6.2,2.45),(6.2,2.95),(-1.9,3.65)],rd,.05);w([(-1.2,1.75),(6.2,1.6),(6.2,2.3),(-1.5,2.75)],lg,.09);w([(-1.0,1.0),(6.2,.9),(6.2,1.5),(-1.2,1.6)],rd,.05)
    box('ac',(s*(X-.18),.9,3.45),(.26,1.05,.34),mat('ac',(.75,.75,.74),.3,0,.5),.05)
    # slanted pillars with light lines, glossy black between them
    for y in(-3.1,-5.6,-8.1):
      P=[(y-.75,0),(y+.75,0),(y+.35,Z),(y-1.15,Z)];v=[(s*(X-d),a_,z) for d in(0,.34) for a_,z in P];mesh('pil',v,[(0,1,2,3),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],g if y!=-5.6 else lg)
      for e in(-.5,.1): tube('pl',[(s*(X-.36),y+e,.25),(s*(X-.36),y+e-.36,Z-.2)],.022,led)
    mesh('bkp',[(s*(X-.03),-14,0),(s*(X-.03),-2.2,0),(s*(X-.03),-2.2,Z),(s*(X-.03),-14,Z)],[(0,1,2,3)],bk)
  # floor drain
  box('dr',(0,-4.3,.002),(11,.24,.006),mat('dr',(.20,.20,.19),.4,.8));
  for k in range(-62,63): box('ds',(k*.085,-4.3,.006),(.035,.17,.004),mat('dk',(.005,.005,.005),.8) if k==-62 else bpy.data.materials['dk'])
S0.studio=shop

_m=S0.macro
def macro(dark=True,led=7):
  """Same curved panel, but it reflects the shop's long strips instead of the hexagons."""
  t=S0.tube;S0.tube=lambda n,p,r,m,cyc=False:None if n=='hx' else t(n,p,r,m,cyc)
  try: pm=_m(dark,led)
  finally: S0.tube=t
  lm=bpy.data.materials['led']
  for x in(-9.4,-7.2,-5.0,-2.8,-.6,1.6,3.8,6.0,8.2): tube('hs',[(x,-8,9),(x*.72+.3,34,9)],.10,lm)
  return pm
S0.macro=macro
