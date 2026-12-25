"""Optional Blender source export. Run against the original character files."""
import bpy as b
from pathlib import Path
import sys
s=b.context.scene
folder=Path(sys.argv[sys.argv.index('--')+1])
robot='Zeno' in b.data.filepath
s.render.engine='CYCLES'
s.cycles.samples=48
s.cycles.max_bounces=5
s.cycles.use_denoising=False
s.cycles.use_adaptive_sampling=True
s.cycles.adaptive_threshold=.025
s.render.film_transparent=True
s.render.resolution_percentage=100
s.render.resolution_x=s.render.resolution_y=960 if robot else 1024
s.render.image_settings.file_format='PNG'
s.render.image_settings.color_mode='RGBA'
for i in (range(84,75,-1) if robot else [46,47,50,51,52,53]):
 s.frame_set(i)
 if not robot and i!=46:
  s.render.use_border=True
  s.render.border_min_x=.30;s.render.border_max_x=.52
  s.render.border_min_y=.45;s.render.border_max_y=.58
 s.render.filepath=str(folder/(('zeno' if robot else 'student')+str(i)+'.png'))
 b.ops.render.render(write_still=True)
