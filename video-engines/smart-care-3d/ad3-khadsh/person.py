"""The buyer: Microsoft Rocketbox avatar (MIT) with its own motion clips and face shapes."""
from lib import *
import os
RB=os.path.dirname(os.path.abspath(__file__))+'/rbx/Assets/';AV=RB+'Avatars/Professions/Business_Male_06/'
def _clip(name):
  """Import a motion clip and keep its skeleton, hidden, as the source to copy from."""
  import glob
  p=glob.glob(f'{RB}Animations/*/{name}.max.fbx')[0];o0=set(bpy.data.objects);bpy.ops.import_scene.fbx(filepath=p)
  new=[o for o in bpy.data.objects if o not in o0];arm=next(o for o in new if o.type=='ARMATURE')
  for o in new:
    o.hide_render=True
    if o!=arm: bpy.data.objects.remove(o)
  return arm
FACEB=set()  # filled from the avatar: face bones stay with the face shapes
class Person:
  def __init__(s,loc=(0,0,0),yaw=0,clips=()):
    o0=set(bpy.data.objects);bpy.ops.import_scene.fbx(filepath=AV+'Export/Business_Male_06_facial.fbx');new=[o for o in bpy.data.objects if o not in o0]
    s.arm=next(o for o in new if o.type=='ARMATURE');s.me=next(o for o in new if o.type=='MESH');s.k=s.me.data.shape_keys.key_blocks
    s.root=bpy.data.objects.new('who',None);bpy.context.scene.collection.objects.link(s.root);s.arm.parent=s.root;s.root.location=loc;s.root.rotation_euler=(0,0,yaw)
    for i,part in enumerate(('body','head')):
      m=mat('p_'+part,(1,1,1),.62 if part=='body' else .5);t=m.node_tree;b=bsdf(m);N=t.nodes.new
      def im(k,nc=False):
        n=N('ShaderNodeTexImage');n.image=bpy.data.images.load(f'{AV}Textures/m025_{part}_{k}.tga',check_existing=True)
        if nc: n.image.colorspace_settings.name='Non-Color'
        return n
      t.links.new(im('color').outputs[0],b.inputs['Base Color']);nm=N('ShaderNodeNormalMap');nm.inputs[0].default_value=1;t.links.new(im('normal',1).outputs[0],nm.inputs[1]);t.links.new(nm.outputs[0],b.inputs['Normal'])
      if part=='head': b.inputs['Subsurface Weight'].default_value=.12;b.inputs['Subsurface Scale'].default_value=.02;b.inputs['Subsurface Radius'].default_value=(1,.35,.2)
      for j,x in enumerate(s.me.data.materials):
        if x.name.endswith(part): s.me.data.materials[j]=m
    for p in s.me.data.polygons:p.use_smooth=True
    FACEB.update(b.name for b in s.arm.data.bones if b.parent and (b.parent.name=='Bip01 Head' or b.parent.name.startswith('Bip01 M')))
    s.c={n:_clip(n) for n in clips}
  def pose(s,clip,sec,w=1,clip2=None,sec2=0,xy=1,ground=True):
    """Copy bone directions (not offsets from rest: the two skeletons rest differently). w<1 blends towards clip2."""
    def read(c,t):
      a=s.c[c];f=1+t*30;bpy.context.scene.frame_set(int(f),subframe=f-int(f));R={}
      for b in a.pose.bones:
        q=b.matrix.to_quaternion();R[b.name]=(b.parent.matrix.to_quaternion().inverted()@q) if b.parent else q
      return R,(a.location.copy(),a.rotation_euler.to_quaternion())
    R,d=read(clip,sec)
    if clip2 and w<1:
      R2,d2=read(clip2,sec2);R={k:R2[k].slerp(v,w) if k in R2 else v for k,v in R.items()};d=(d2[0].lerp(d[0],w),d2[1].slerp(d[1],w))
    for pb in s.arm.pose.bones:
      if pb.name not in R or pb.name in FACEB: continue
      b=pb.bone;rr=b.matrix_local.to_quaternion();rr=(b.parent.matrix_local.to_quaternion().inverted()@rr) if b.parent else rr
      pb.rotation_mode='QUATERNION';pb.rotation_quaternion=rr.inverted()@R[pb.name]
    s.arm.rotation_mode='QUATERNION';s.arm.rotation_quaternion=d[1];s.arm.location=(d[0].x*xy,d[0].y*xy,d[0].z);s.at=d[0];bpy.context.view_layer.update()
    if ground:   # lowest toe stays on the floor
      z=min((s.arm.matrix_world@s.arm.pose.bones['Bip01 '+n].tail).z if 0 else (s.arm.matrix_world@s.arm.pose.bones['Bip01 '+n].head).z for n in('L Toe0','R Toe0'));s.arm.location.z-=z-s.root.location.z-.025;bpy.context.view_layer.update()
  def look(s,yaw=0,pitch=0):
    """Extra head turn in degrees, after pose(): yaw>0 to his left, pitch>0 down."""
    for n,k in(('Neck',.4),('Head',.6)):
      pb=s.arm.pose.bones['Bip01 '+n];M=pb.matrix.copy();up=V((0,0,1));side=V((1,0,0));A=s.arm.matrix_world.to_quaternion().inverted();Z=s.root.matrix_world.to_quaternion()
      q=mathutils.Quaternion(A@(Z@up),math.radians(yaw*k))@mathutils.Quaternion(A@(Z@side),math.radians(pitch*k))
      T=M.translation.copy();N=q.to_matrix().to_4x4()@M;N.translation=T;pb.matrix=N;bpy.context.view_layer.update()
  def face(s,**k):
    for n,v in k.items():
      for q in s.k:
        if (q.name.startswith(n) if n[:3] in('AU_','SR_','HB_') else q.name.startswith('AK_') and q.name.split('_',2)[-1].startswith(n)): q.slider_max=2;q.value=v
  def bone(s,n): bpy.context.view_layer.update();return s.arm.matrix_world@s.arm.pose.bones['Bip01 '+n].head
