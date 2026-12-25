"""Render one repeatable beat of Ember's wings and a breathing cycle in Blender."""
from pathlib import Path
from mathutils import Matrix,Vector
exec(Path(__file__).with_name('ember.py').read_text().split('for i in range(9):')[0])
b.context.view_layer.update()
rig=[(o,o.matrix_world.copy(),o.location.copy()) for o in s.objects if o.type in ('MESH','CURVE')]
s.cycles.samples=24
s.cycles.max_bounces=4
s.render.resolution_x=s.render.resolution_y=576
s.cycles.use_adaptive_sampling=True
def pivot(anchor,axis,angle):
 return Matrix.Translation(anchor)@Matrix.Rotation(angle,4,axis)@Matrix.Translation(-Vector(anchor))
import sys
for i in range(40 if '--land' in sys.argv else 0,48):
 flying=i<16 or i>=40
 blend=min(1,(47-i)/7)
 blend=blend*blend*(3-2*blend)
 phase=2*pi*(i/16 if flying else (i-16)/24)
 if i>=40:phase=pi*(i-40)/7
 wave=sin(phase)*blend
 breath=.035*(1-cos(phase))
 for o,m,p in rig:
  x,y,z=p
  k=1 if x>0 else -1
  delta=Matrix.Identity(4)
  wing=abs(y-.29)<.01 and 1<abs(x)<1.3
  if wing:
   delta=pivot((.69*k,.29,.99),'Y',k*(.59 if flying else .075)*wave)
  if z>1.9 or o.type=='CURVE' and len(o.data.splines[0].bezier_points)==3:
   delta=Matrix.Translation((0,0,breath))@pivot((0,0,1.65),'X',.047*wave)@pivot((0,0,1.65),'Z',.17*wave)
  if abs(z-1.04)<.01:
   delta=pivot((.59*k,-.5,1.26),'Y',-k*(.55*blend+.18*wave if flying else .11*wave))
  if .24<z<.37 and y<0 and flying:
   delta=pivot((k*.54,0,.62),'X',-.55*blend-.12*wave)
  if x>1.8 or o.type=='CURVE' and len(o.data.splines[0].bezier_points)==4:
   delta=pivot((0,.35,.8),'Z',.18*sin(phase-.65))
  if flying:delta=pivot((0,0,1.52),'X',.14*blend+.045*wave)@delta
  o.matrix_world=delta@m
 a=-.52*blend if flying else 0
 cam.location=(10*sin(a),-10*cos(a),3.52);look(cam,(0,0,1.96))
 out=Path(__file__).resolve().parent/'art'/'motion'
 out.mkdir(exist_ok=True)
 s.render.filepath=str(out/f'{i:02}.png')
 b.ops.render.render(write_still=True)
