"""Acting cues are indexed by dialogue line, independent of the voice or its speed."""
from functools import lru_cache
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from scipy.ndimage import map_coordinates, maximum_filter

sheet=Image.open('reveal/pose5.webp').convert('RGBA')
robot=Image.open('turn/zeno_0084.png').convert('RGBA')
# Remove only the glowing features. Preserve reflections and blush on the visor.
for region in [(170,177,222,209),(258,177,310,209),(221,209,259,231)]:
    a=np.array(robot.crop(region))
    m=maximum_filter(a[:,:,0],size=3)>135
    a[m,:3]=[48,38,66]
    robot.paste(Image.fromarray(a),region)

@lru_cache(8)
def arm(step):
    return Image.open(f'turn/reach{84-step}.webp').convert('RGBA').crop((65,267,179,380))

def zeno(mood,level,blink,reach=0):
    im=robot.copy()
    if reach:im.paste(arm(reach),(65,267))
    d=ImageDraw.Draw(im)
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

@lru_cache(10)
def eyes(mood,blink):
    # Warp only the original eye areas. Feather the distortion to zero at the edges.
    patch=np.array(sheet.crop((100,163,300,235)))
    y,x=np.indices(patch.shape[:2],dtype=float)
    src=y.copy()
    for sign,cx,cy in [(-1,65,44),(1,143,40)]:
        dx=x-cx
        dy=y-cy+dx*.06
        mask=np.clip(4*(1-(dx/37)**2-(dy/24)**2),0,1)
        if blink:
            continue
        else:
            stretch={'S':.23,'J':-.16,'D':-.12,'Q':.18*sign,'W':-.24*sign}.get(mood,0)
            src+=mask*(-stretch*dy+(.17*sign*dx if mood=='D' else 0))
    arr=np.stack([map_coordinates(a,[src,x],order=1,mode='nearest') for a in patch.transpose(2,0,1)],axis=2)
    im=Image.fromarray(arr)
    if blink:
        d=ImageDraw.Draw(im)
        for cx,cy in [(65,44),(143,40)]:
            for i in range(-37,38):
                middle=cy-i*.06
                for j in range(-24,25):
                    blend=np.clip((1-(i/38)**4-(j/26)**4)*4,0,1)
                    pt=cx+i,round(middle+j)
                    skin=np.array([249,171,120])+j*.5
                    im.putpixel(pt,tuple(np.rint(skin*blend+arr[pt[1],pt[0],:3]*(1-blend)).astype(int))+(255,))
            d.line([(cx+i,round(cy-i*.06+4*(1-(i/29)**2))) for i in range(-29,30)],'#472731',5)
    return im

# A full Blender pose per syllable also changes the curls, clothes and laptop.
# Anchor to frame 46, aligning the mouth poses by the centre of the moustache.
seated=sheet.crop((0,0,512,512))
lip_mask=Image.new('L',(80,48))
ImageDraw.Draw(lip_mask).ellipse((4,4,75,43),fill=255)
lip_mask=lip_mask.filter(ImageFilter.GaussianBlur(2))

def obscure(mood,level,blink):
    idle=5 if mood in 'DQ' else 6
    tile=[idle,4,7,1,0][level]
    if mood=='S' and not level:tile=1
    x,y=512*(tile%3),512*(tile//3)
    x+=[0,1,1,2,2,3,3,3,3][tile]
    im=seated.copy()
    im.paste(sheet.crop((165+x,224+y,245+x,272+y)),(165,224),lip_mask)
    im.paste(eyes(mood,blink),(100,163))
    return im

@lru_cache(52)
def sprite(side,mood,level,blink,size,reach=0):
    im=obscure(mood,level,blink) if side=='O' else zeno(mood,level,blink,reach)
    if side=='Z' and not reach and mood in 'QWD':
        im=im.rotate({'Q':-9,'W':6,'D':-4}[mood],Image.Resampling.BICUBIC)
    return im.resize(size,Image.Resampling.LANCZOS)
