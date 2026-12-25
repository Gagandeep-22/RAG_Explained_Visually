"""blender -b -t 6 -P walk.py. Render a planted stride and turn from Ember's model."""
from pathlib import Path
import math
source=Path(__file__).with_name('ember.py').read_text()
# Reuse the exact geometry, materials, camera and light rig.
exec(source.split('for i in range(9):')[0])
rig=[(o,o.location.copy(),o.rotation_euler.copy()) for o in s.objects if o.type in ('MESH','CURVE')]
s.cycles.samples=16
s.render.resolution_x=s.render.resolution_y=480
for i in range(27):
 phase=(i%20)/20 if i<20 else 0
 settle=max(0,(i-19)/7)
 weight=1-settle*settle*(3-2*settle)
 for o,p,r in rig:
  x,y,z=p
  o.location=p;o.rotation_euler=r
  k=1 if x>0 else -1
  stride=(phase+(.5 if k<0 else 0))%1
  swing=math.sin(pi*2*phase)
  if .25<z<.36 and y<0:
   # A planted foot moves back at exactly the speed of the body.
   v=2*stride
   travel=v if v<=1 else (1+math.cos((v-1)*pi))/2
   lift=max(0,-math.sin(2*pi*stride))
   o.location.y+=weight*(travel-.5)*1.02
   o.location.z+=weight*.291*lift
  else:
   o.location.z+=weight*(.055-.055*math.cos(4*pi*phase))
   o.location.x+=weight*.066*swing
   if abs(z-1.04)<.01 and y<0:
    o.location.y+=weight*k*.26*math.cos(2*pi*phase)
    o.rotation_euler.x+=.48*weight*k*math.cos(2*pi*phase)
   if y>0 and x!=0 and abs(x)<1.48:
    o.rotation_euler.y+=weight*k*.16*swing
   if o.type=='CURVE' and len(o.data.splines[0].bezier_points)==4:
    o.rotation_euler.z=.16*swing*weight
   if x>1.8:o.location.y+=.30*swing*weight
 a=-.27-.90*weight
 cam.location=(10*sin(a),-10*cos(a),3.52);look(cam,(0,0,1.96))
 s.render.filepath=str(Path(__file__).resolve().parent/'art'/'steps'/f'{i:02}.png')
 b.ops.render.render(write_still=True)
