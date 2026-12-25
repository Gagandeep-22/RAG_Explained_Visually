"""Acting cues are indexed by dialogue line, independent of the voice or its speed."""
from functools import lru_cache
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from scipy.ndimage import map_coordinates, maximum_filter

sheet=Image.open('art/cast/student46.webp').convert('RGBA')
robot=Image.open('art/cast/zeno84.webp').convert('RGBA')
# Remove only the glowing features. Preserve reflections and blush on the visor.
for region in [(170,177,222,209),(258,177,310,209),(221,209,259,231)]:
    region=tuple(2*c for c in region)
    a=np.array(robot.crop(region))
    m=maximum_filter(a[:,:,0],size=5)>125
    a[m,:3]=[48,38,66]
    robot.paste(Image.fromarray(a),region)

@lru_cache(8)
def arm(step):
    return Image.open(f'art/cast/arm{84-step}.webp').convert('RGBA')

class Visor:
    """Project the face controls onto the full resolution visor."""
    def __init__(self,im):self.pen=ImageDraw.Draw(im)
    def ellipse(self,box,c):self.pen.ellipse(tuple(x*2 for x in box),c)
    def line(self,pts,c,w,**opts):self.pen.line([(2*x,2*y) for x,y in pts],c,2*w,**opts)
    def rounded_rectangle(self,box,r,c):self.pen.rounded_rectangle(tuple(x*2 for x in box),r*2,c)
    def chord(self,box,a,b,c):self.pen.chord(tuple(x*2 for x in box),a,b,c)

def zeno(mood,level,blink,reach=0):
    im=robot.copy()
    if reach:im.paste(arm(reach),(130,534))
    d=Visor(im)
    def stroke(points,col,w):
        d.line(points,col,w,joint='curve')
        for x,y in (points[0],points[-1]):
            r=w//2
            d.ellipse((x-r,y-r,x+r,y+r),col)
    for sign in (-1,1):
        x=240+44*sign
        if blink or (mood=='W' and sign==1):
            stroke([(x-16,199),(x,197),(x+16,199)],'white',7)
        elif mood in 'JW':
            stroke([(x+i,round(202-19*np.sqrt(1-(i/19)**2))) for i in range(-19,20)],'white',9)
        elif mood=='S':
            d.ellipse((x-14,174,x+14,208),'white')
            d.ellipse((x-7,181,x+7,201),'#423355')
        else:
            y=192+(sign*5 if mood=='Q' else 0)
            d.rounded_rectangle((x-9,y-14,x+9,y+14),9,'white')
            if mood=='D' or (mood=='Q' and sign==-1):
                stroke([(x-13,169-5*sign),(x+13,169+5*sign)],'white',5)
    col='#ff54cf'
    if not level:
        if mood=='S':d.ellipse((232,211,248,227),col)
        else:
            bend={'D':-4,'Q':1,'W':4}.get(mood,6)
            stroke([(240+i,round(217+bend*(1-(i/14)**2))) for i in range(-14,15)],col,5)
    else:
        w=[0,11,15,14,18][level]
        h=[0,7,12,18,23][level]
        top=216-h//3
        if mood=='S' or level==3:d.ellipse((240-w+3,top,240+w-3,top+h),col)
        else:
            d.chord((240-w,top-h,240+w,top+h),0,180,col)
        if level>=3:d.ellipse((233,top+h-7,247,top+h-2),'#ffaae6')
    return im

@lru_cache(18)
def eyes(mood,blink):
    patch=np.array(sheet.crop((200,326,600,470)))
    y,x=np.indices(patch.shape[:2],dtype=float)
    src=y.copy()
    for sign,cx,cy in [(-1,130,88),(1,286,80)]:
        dx=x-cx
        dy=y-cy+dx*.06
        mask=np.clip(4*(1-(dx/74)**2-(dy/48)**2),0,1)
        stretch={'S':.19,'J':-.14,'D':-.12,'Q':.16*sign,'W':-.22*sign}.get(mood,0)
        if blink:stretch=-.65
        src+=mask*(-stretch*dy+(.15*sign*dx if mood=='D' else 0))
    arr=np.stack([map_coordinates(a,[src,x],order=1,mode='nearest') for a in patch.transpose(2,0,1)],axis=2)
    if blink==2:
        for cx,cy in [(130,88),(286,80)]:
            dx=x-cx
            dy=y-cy+dx*.06
            mask=np.clip((1-(dx/75)**4-(dy/50)**4)*4,0,1)[:,:,None]
            skin=np.array([245,165,114])+dy[:,:,None]*.31
            arr[:,:,:3]=np.clip(arr[:,:,:3]*(1-mask)+skin*mask,0,255)
    im=Image.fromarray(arr)
    if blink==2:
        for cx,cy in [(130,88),(286,80)]:
            ImageDraw.Draw(im).line([(cx+i,round(cy-i*.06+8*(1-(i/58)**2))) for i in range(-58,59)],'#472731',9)
    return im

lip_mask=Image.new('L',(160,96))
ImageDraw.Draw(lip_mask).ellipse((7,8,151,87),fill=255)
lip_mask=lip_mask.filter(ImageFilter.GaussianBlur(4))
@lru_cache(6)
def lips(tile):
    if not tile:return sheet.crop((330,448,490,544))
    x=10+[0,2,2,4,4,6,6,6][tile]
    return Image.open(f'art/cast/lip{46+tile}.webp').convert('RGBA').crop((x,8,x+160,104))

def obscure(mood,level,blink):
    tile=[5 if mood in 'DQ' else 6,4,7,1,0][level]
    if mood=='S' and not level:tile=1
    im=sheet.copy()
    im.paste(lips(tile),(330,448),lip_mask)
    im.paste(eyes(mood,blink),(200,326))
    return im

@lru_cache(24)
def sprite(side,mood,level,blink,size,reach=0):
    im=obscure(mood,level,blink) if side=='O' else zeno(mood,level,blink,reach)
    if side=='Z' and mood in 'QWD':
        im=im.rotate({'Q':-4,'W':3,'D':-2}[mood],Image.Resampling.BICUBIC)
    return im.resize(size,Image.Resampling.LANCZOS)
