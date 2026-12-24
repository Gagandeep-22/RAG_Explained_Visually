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
def look(o,p):o.rotation_euler=(Vector(p)-o.location).to_track_quat('-Z','Y').to_euler()
for loc,pow,col in [((-4,-5,7),650,(1,.86,.72)),((3,-4,4),265,(.55,.8,1)),((1,3,5),1000,(1,.55,.26))]:
 b.ops.object.light_add(type='AREA',location=loc);o=b.context.object;o.data.energy=pow;o.data.color=col;o.data.shape='DISK';o.data.size=4;look(o,(0,0,2))
b.ops.object.camera_add();cam=b.context.object;s.camera=cam;cam.data.type='ORTHO';cam.data.ortho_scale=4.36
red=mat('Lacquer',(.77,.035,.087));brass=mat('Brass',(.96,.43,.065),.25);brass.metallic=.52
def cube(x,y,z,a,c,d,m,r=.04):
 b.ops.mesh.primitive_cube_add(size=1,location=(x,y,z))
 o=b.context.object;o.dimensions=(a,c,d);b.ops.object.transform_apply(location=False,rotation=False,scale=True)
 o.data.materials.append(m)
 mod=o.modifiers.new('Round','BEVEL');mod.width=r;mod.segments=5
 return o
def render(name,h,w,campos):
 cam.location=campos;look(cam,(0,0,h));cam.data.ortho_scale=w
 s.render.filepath=str(Path(__file__).resolve().parent/'art'/(name+'.png'))
 b.ops.render.render(write_still=True)
 for o in list(s.objects):
  if o.type in ('MESH','CURVE'): b.data.objects.remove(o,do_unlink=True)
# Passenger airship
ball(0,0,2,2,.84,.84,cream)
for i in range(12):
 a=i*pi/6
 ball(0,.56*cos(a),2+.56*sin(a),1.94,.32,.32,red if i%2 else cream)
for x in (-1.46,-.83,0,.83,1.46):
 r=.9*(1-(x/2.01)**2)**.5
 b.ops.mesh.primitive_torus_add(major_radius=r,minor_radius=.033,location=(x,0,2),rotation=(0,pi/2,0))
 b.context.object.data.materials.append(brass)
 for k in (-1,1):
  curve([(x,r*k,2,1),(.54*x,.35*k,.62,1)],night,.016)
ball(1.91,0,2,.18,.27,.27,brass)
for k in (-1,1):ball(-1.66,0,2+.42*k,.25,.09,.52,teal,-.68*k)
cube(0,0,.55,2,.74,.61,teal,.21)
ball(0,0,.30,1.13,.41,.24,night)
cube(0,0,.89,2.02,.83,.11,brass)
for i in range(-3,4):
 ball(i*.252,-.372,.61,.103,.048,.112,brass)
 ball(i*.252,-.406,.61,.078,.03,.086,cream)
render('ship',1.49,4.7,(3,-10,2.8))
# Ramen
ball(0,0,.66,1.53,1.53,.58,red)
ball(0,0,.19,.89,.89,.21,red)
for z,r,m in [(1.00,1.43,cream),(1.10,1.45,gold),(1.21,1.42,cream)]:
 b.ops.mesh.primitive_torus_add(major_radius=r,minor_radius=.056,location=(0,0,z));b.context.object.data.materials.append(m)
ball(0,0,1.2,1.4,1.4,.11,mat('Soup',(.68,.17,.023)))
for i in range(12):
 curve([(j*.108,(i-6)*.152+.064*sin(i+j),1.32+.054*sin(i+j*.49),1) for j in range(-9,10)],cream,.045)
ball(-.49,-.38,1.4,.58,.45,.13,white);ball(-.47,-.4,1.52,.24,.23,.12,gold)
for j in range(9):ball(.36+.46*cos(j*2.1),.38*sin(j*5),1.45,.115,.081,.05,teal)
for j in [0,.43]:curve([(.42,0,1.15,.59),(1.11+j,.48,3.19,1.24)],brass,.065)
render('bowl',1.51,4.3,(0,-10,6))
# Handbook
cube(0,0,1.9,2.4,.46,3.15,cream)
for k in (-1,1):cube(0,k*.27,1.9,2.56,.1,3.31,teal)
cube(-1.18,0,1.9,.28,.67,3.32,night,.13)
for z in (.54,.8,3,3.26):cube(-1.18,0,z,.30,.71,.094,brass)
for z in (.54,3.26):cube(.09,-.33,z,2,.04,.05,brass)
for x in (-.91,1.09):cube(x,-.33,1.90,.05,.04,2.76,brass)
for text,z,size in [('CLOUDLINE',2.62,.275),('CABIN',1.75,.46),('RULES',1.22,.42)]:
 b.ops.object.text_add(location=(.09,-.35,z),rotation=(pi/2,0,0));o=b.context.object;o.data.body=text;o.data.align_x='CENTER';o.data.size=size;o.data.extrude=.017;o.data.materials.append(cream)
 b.ops.object.convert(target='MESH')
render('book',1.90,4.04,(-4,-10,5))
