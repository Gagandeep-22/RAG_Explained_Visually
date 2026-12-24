"""Rebuild the original Ember character with blender -b -t 6 -P ember.py."""
import bpy as b
from mathutils import Vector
from math import pi,sin,cos
from pathlib import Path
b.ops.wm.read_factory_settings(use_empty=True)
s=b.context.scene
s.render.engine='CYCLES'
s.cycles.samples=22
s.cycles.use_denoising=False
s.render.film_transparent=True
s.render.resolution_x=s.render.resolution_y=600
s.render.resolution_percentage=100
s.view_settings.view_transform='AgX'
s.view_settings.look='AgX - Medium High Contrast'
s.world=b.data.worlds.new('Sky')
s.world.color=(.36,.29,.45)
def mat(name,c,r=.37):
 m=b.data.materials.new(name);m.diffuse_color=(*c,1);m.roughness=r
 return m
teal=mat('Jade',(.027,.52,.47));fern=mat('Seafoam',(.055,.78,.59));gold=mat('Honey',(1,.46,.055))
cream=mat('Cream',(1,.82,.46));night=mat('Ink',(.013,.007,.036),.16);white=mat('Star',(1,1,1));pink=mat('Peach',(1,.25,.15));purple=mat('Plum',(.31,.038,.48))
def ball(x,y,z,a,c,d,m,angle=0):
 b.ops.mesh.primitive_uv_sphere_add(segments=36,ring_count=24,location=(x,y,z))
 o=b.context.object;o.scale=(a,c,d);o.rotation_euler.y=angle;o.data.materials.append(m)
 for p in o.data.polygons:p.use_smooth=True
 return o
def curve(points,m,w):
 c=b.data.curves.new('curve','CURVE');c.dimensions='3D';c.bevel_depth=w;c.bevel_resolution=4
 a=c.splines.new('BEZIER');a.bezier_points.add(len(points)-1)
 for p,(x,y,z,r) in zip(a.bezier_points,points):
  p.co=(x,y,z);p.handle_left_type=p.handle_right_type='AUTO';p.radius=r
 o=b.data.objects.new('detail',c);b.context.collection.objects.link(o);o.data.materials.append(m)
curve([(0,.35,.8,1.2),(1,.46,.28,.8),(1.63,.3,.34,.4),(1.91,.2,.94,.02)],teal,.42)
ball(1.88,.23,.92,.14,.09,.27,gold,.32)
ball(0,0,1,.84,.72,.96,teal)
ball(0,-.38,.94,.68,.42,.78,cream)
ball(0,-.04,2.41,1.26,1,1.09,teal)
ball(0,-.93,2.10,.7,.39,.395,fern)
eyes=[]
for k in (-1,1):
 curve([(.69*k,0,3.04,1),(.86*k,0,3.53,.66),(1.07*k,.08,3.93,.04)],gold,.26)
 ball(k*1.06,.02,2.94,.22,.24,.6,fern,k*.97)
 ball(k*.53,-.91,2.49,.30,.128,.373,night)
 ball(k*.53-.068,-1.032,2.62,.088,.04,.103,white)
 ball(k*.53+.09,-1.039,2.42,.042,.02,.045,white)
 ball(k*.82,-.793,2.12,.152,.045,.065,pink)
 ball(k*.264,-1.30,2.20,.064,.028,.042,night)
 ball(k*.64,-.55,1.04,.2,.21,.38,fern,k*.43)
 ball(k*.54,-.43,.32,.385,.4,.29,teal)
 for i in (-1,0,1):ball(k*.54+.14*i,-.804,.28,.068,.08,.069,cream)
 for i in range(3):ball(k*(.95+.08*i),-.56,2.69-.12*i,.058,.066,.057,cream)
 for i in range(3):ball(k*(1.19-.045*i),.29,1.5-.24*i,.19,.14,.71-.07*i,fern,k*(.85+.27*i))
curve([(-.24,-1.291,2,1),(0,-1.302,1.926,1),(.24,-1.291,2,1)],night,.021)
for z,r in [(3.48,.195),(3.21,.117),(3.025,.071)]:ball(0,-.67 if z<3.4 else -.26,z,r,.11,r,gold)
ball(0,0,1.588,.844,.819,.195,purple)
ball(0,-.846,1.54,.129,.045,.14,gold)
def look(o,p):o.rotation_euler=(Vector(p)-o.location).to_track_quat('-Z','Y').to_euler()
for loc,pow,col in [((-4,-5,7),650,(1,.86,.72)),((3,-4,4),265,(.55,.8,1)),((1,3,5),1000,(1,.55,.26))]:
 b.ops.object.light_add(type='AREA',location=loc);o=b.context.object;o.data.energy=pow;o.data.color=col;o.data.shape='DISK';o.data.size=4;look(o,(0,0,2))
b.ops.object.camera_add();cam=b.context.object;s.camera=cam;cam.data.type='ORTHO';cam.data.ortho_scale=4.36
for i in range(9):
 a=(i-4)*.088
 cam.location=(10*sin(a),-10*cos(a),3.52);look(cam,(0,0,1.96))
 s.render.filepath=str(Path(__file__).resolve().parent/'art'/('ember%d.png'%i))
 b.ops.render.render(write_still=True)
