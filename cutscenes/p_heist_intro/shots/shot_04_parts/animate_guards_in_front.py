"""Shot 4: python3 animate.py <out folder> [folder of shot_04_raw.mp4 frames|-] [frame,frame,...]
The step and the yank are cut-outs moved here. With the paid clip's frames, its startled First Mate takes over when he hits the wall.
The guards and the light are always added here."""
import sys, os, math, pathlib, numpy as np
from PIL import Image, ImageFilter
from concurrent.futures import ProcessPoolExecutor
D=pathlib.Path(__file__).parent; W,H=1376,768; FPS=24; N=145
OUT=sys.argv[1].rstrip('/')+'/' if len(sys.argv)>1 else ''; MEN=sys.argv[2] if len(sys.argv)>2 and sys.argv[2]!='-' else None
GRAB,PIN=1.35,1.72; IN,OUTT=2.15,5.15
def rgb(n): return np.asarray(Image.open(D/n).convert('RGB')).astype(np.float32)
def spr(n):
    a=np.asarray(Image.open(D/n)).astype(np.float32); al=a[...,3:]/255; return [Image.fromarray(x) for x in np.moveaxis(np.dstack([a[...,:3]*al,al*255]),2,0)]
wall,plate,reach=rgb('wall.png'),rgb('plate.png'),rgb('plate_reach.png'); fm,gf,gb,lan,arm=(spr(n+'.png') for n in ('first_mate','guard_front','guard_back','lantern','arm'))
yy,xx=np.mgrid[:H,:W].astype(np.float32); WARM=np.array([1.,.62,.26],np.float32)
def put(im,s,src,dst,ang=0,sc=1,k=1):   # source point lands on dst, turned clockwise by ang
    a=math.radians(ang); c,q=math.cos(a)/sc,math.sin(a)/sc
    M=(c,q,src[0]-c*dst[0]-q*dst[1],-q,c,src[1]+q*dst[0]-c*dst[1]); l=np.dstack([np.asarray(x.transform((W,H),Image.AFFINE,M,Image.BICUBIC)) for x in s])
    al=np.clip(l[...,3:]/255,0,1)*k; return im*(1-al)+np.clip(l[...,:3],0,255)*k
def men(t):
    u=min(max((t-GRAB)/(PIN-GRAB),0),1); u=u**1.6; o=.08*math.sin(math.pi*min(max((t-PIN)/.3,0),1))
    step=min(t/GRAB,1); f=(1-u)*(.75+.25*step*step*(3-2*step))-o*.5
    im=(reach if u>.15 else plate).copy()
    if f>.004 or f<0:
        m=np.clip((470-xx)/30,0,1)[...,None]; im=im*(1-m)+np.where(True,wall,0)*m if f>.02 else im
        im=put(im,fm,(210,800),(210+22*f,800+40*f),2.5*f,1+.25*f)
    else: im=im
    if u>.15: im=put(im,arm,(697,452),(450,412),30+84*min(u*1.05,1),1.14)
    return im
def pp(k,lo,hi):   # back and forth through a run of frames
    n=hi-lo; k%=2*n; return lo+(k if k<=n else 2*n-k)
def clip(k): return np.asarray(Image.open(f'{MEN}/{k:03d}.png').convert('RGB').resize((W,H),Image.LANCZOS)).astype(np.float32)
FIX=None
def held(i):       # calm breathing from the clip's end; wide eyes until the second guard hides his face
    global FIX
    if FIX is None: FIX=(np.median(rgb('pose_end.png')/np.maximum(clip(120),6),axis=(0,1)))
    im=clip(pp(i-41,90,120)); 
    if i<93:
        m=np.exp(-(np.maximum(np.hypot((xx-285)/105,(yy-165)/112)-1,0)/.12)**2)[...,None]; im=im*(1-m)+clip(pp(i-41,57,85))*m
    return im*FIX
def lean(im,t):    # Morrow throws his weight into the pull
    k=math.sin(math.pi*min(max((t-GRAB+.12)/.75,0),1))**1.5*20
    if k<.3: return im
    d=k*np.exp(-(((xx-585)/120)**4+((yy-230)/250)**4)); sx=np.clip(xx+d,0,W-1.01); x0=sx.astype(int); f=(sx-x0)[...,None]; y=yy.astype(int)
    return im[y,x0]*(1-f)+im[y,x0+1]*f
def guards(t): return [(gb,(t-IN)/(OUTT-IN)*2150-1090,1.04,.31),(gf,(t-IN)/(OUTT-IN)*2150-520,1.06,0)]
def bob(t,p): return -11*abs(math.sin(math.pi*(t*1.9+p)))
def light(im,t):
    x=guards(t)[1][1]+430 if t>IN else -90-(IN-t)*170
    fl=1+.05*math.sin(t*23)+.03*math.sin(t*37+1); d=np.exp(-(((xx-x)/330)**2+((yy-560)/430)**2)); near=np.exp(-(((xx-x)/900)**2))
    return im*(.86+(1.25*d+.22*near)[...,None]*fl*WARM)+(d*26*fl)[...,None]*WARM
def scene(t,i):
    im=held(i) if MEN and t>=PIN else men(t)
    im=lean(im,t)
    im=light(im,t)
    for s,x,sc,p in guards(t):
        if -560<x<W+80:
            dy=bob(t,p); im=put(im,s,(120,768),(120+x,800+dy),.8*math.sin(math.pi*(t*1.9+p)),sc)
            if s is gf:
                hx,hy=120+x+(428-120)*sc,800+dy+(492-768)*sc; im=put(im,lan,(428,492),(hx,hy),5*math.sin(t*6),sc)
                r=np.exp(-(((xx-hx)**2+(yy-hy-150)**2)/(2*95**2))); im+=(r*95)[...,None]*WARM
    return im
def frame(i):
    t=i/FPS; n=5 if IN-.1<t<OUTT+.6 or GRAB-.05<t<PIN+.1 else 1; im=sum(scene(t+(k/n-.5*(n>1))*.5/FPS,i) for k in range(n))/n
    z=1.012+.035*t/6; w=W/z; h=w*9/16; x0=(W-w)*.3; y0=(H-h)/2
    Image.fromarray(im.clip(0,255).astype('uint8')).resize((1280,720),Image.LANCZOS,box=(x0,max(y0,0),x0+w,max(y0,0)+h)).save(OUT+f'{i:03d}.png')
if __name__=='__main__':
    os.makedirs(OUT,exist_ok=True); fs=[int(x) for x in sys.argv[3].split(',')] if len(sys.argv)>3 else range(N)
    with ProcessPoolExecutor(6) as p: list(p.map(frame,fs))
    if len(sys.argv)>3:
        o=Image.new('RGB',(1920,-(-len(fs)//3)*360))
        for k,f in enumerate(fs): o.paste(Image.open(OUT+f'{f:03d}.png').resize((640,360)),((k%3)*640,(k//3)*360))
        o.save(OUT+'sheet.png')
