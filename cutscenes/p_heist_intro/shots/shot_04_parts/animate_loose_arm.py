"""Shot 4: python3 animate.py <out folder> <folder of shot_04_raw.mp4 frames> <folder of street.mp4 frames> [frame,frame,...]
The guards walk down the street behind the column (the owner's demo, graded to night). The First Mate creeps low to the column's edge
and Morrow hauls him back. His startled face comes from the paid clip. animate_guards_in_front.py is the earlier staging."""
import sys, os, math, pathlib, numpy as np
from PIL import Image, ImageFilter, ImageDraw
from concurrent.futures import ProcessPoolExecutor
D=pathlib.Path(__file__).parent; W,H=1376,768; FPS=24; N=145
OUT,MEN,STREET=[a.rstrip('/')+'/' for a in sys.argv[1:4]]
REACH,GRAB,PIN=1.62,1.8,2.17; CALM=108
def rgb(n): return np.asarray(Image.open(n).convert('RGB')).astype(np.float32)
def spr(n):
    a=np.asarray(Image.open(D/n)).astype(np.float32); al=a[...,3:]/255; return [Image.fromarray(x) for x in np.moveaxis(np.dstack([a[...,:3]*al,al*255]),2,0)]
plate,reach=rgb(D/'plate.png'),rgb(D/'plate_reach.png'); wall=rgb(D/'wall.png'); fm,arm=spr('first_mate_full.png'),spr('arm.png')
yy,xx=np.mgrid[:H,:W].astype(np.float32); WARM=np.array([1.,.62,.26],np.float32); ez=lambda u:(lambda v:v*v*(3-2*v))(min(max(u,0),1))
q=Image.new('L',(W,H)); ImageDraw.Draw(q).polygon([(823,-9),(823,572),(842,592),(848,610),(846,632),(864,662),(866,690),(860,702),(922,706),(926,780),(W+9,780),(W+9,-9)],fill=255)
OPEN=np.asarray(q.filter(ImageFilter.GaussianBlur(1.2))).astype(np.float32)[...,None]/255
def put(im,s,src,dst,ang=0,sc=1,k=1,sl=None):   # source point lands on dst, turned clockwise by ang; sl squeezes it along its own length
    a=math.radians(ang); c,q=math.cos(a)/sc,math.sin(a)/sc; r=1 if sl is None else 1/max(sl,.05)
    M=(c,q,src[0]-c*dst[0]-q*dst[1],-q*r,c*r,src[1]+(q*dst[0]-c*dst[1])*r); l=np.dstack([np.asarray(x.transform((W,H),Image.AFFINE,M,Image.BICUBIC)) for x in s])
    al=np.clip(l[...,3:]/255,0,1)*k; return im*(1-al)+np.clip(l[...,:3],0,255)*k
def pose(t):       # how far he has crept out: 0 at the wall, 1 at the column's edge
    if t<GRAB: return .1+.9*ez(t/1.55)
    u=min((t-GRAB)/(PIN-GRAB),1)**1.5; return (1-u)
def men(t):
    f=pose(t); im=(reach if t>REACH else plate).copy()
    m=np.clip((452-xx)/30,0,1)[...,None]*(min(f/.2,1) if t>GRAB else 1); im=lean(im*(1-m)+wall*m,t)
    b=6*math.sin(t*9)*f if t<1.5 else 0; s=300*f; d=150*f
    im=put(im,fm,(270,800),(210+s,800+d+b),8.5*f,1+.06*f)
    if t>REACH:
        k=ez((t-REACH)/(GRAB-REACH)); im=put(im,arm,(697,452),(450+.86*s,412+.62*d),30+84*k+8*f,1.14,sl=.35+.65*k)
    return im
def pp(k,lo,hi):
    n=hi-lo; k%=2*n; return lo+(k if k<=n else 2*n-k)
def clip(k): return np.asarray(Image.open(f'{MEN}{k:03d}.png').convert('RGB').resize((W,H),Image.LANCZOS)).astype(np.float32)
FIX=None
def held(i):       # calm breathing from the clip's end, wide eyes until the guards have gone by
    global FIX
    if FIX is None: FIX=(np.median(rgb(D/'pose_end.png')/np.maximum(clip(120),6),axis=(0,1)))
    im=clip(pp(i-52,90,120)); k=min(max((CALM-i)/4,0),1)
    if k:
        m=k*np.exp(-(np.maximum(np.hypot((xx-285)/105,(yy-165)/112)-1,0)/.12)**2)[...,None]; im=im*(1-m)+clip(pp(i-52,57,85))*m
    return im*FIX
def lean(im,t):
    k=math.sin(math.pi*min(max((t-GRAB+.1)/.7,0),1))**1.5*20
    if k<.3: return im
    d=k*np.exp(-(((xx-585)/120)**4+((yy-230)/250)**4)); sx=np.clip(xx+d,0,W-1.01); x0=sx.astype(int); f=(sx-x0)[...,None]; y=yy.astype(int)
    return im[y,x0]*(1-f)+im[y,x0+1]*f
def street(i):     # night grade; whatever the lamps light stays warm
    a=np.asarray(Image.open(f'{STREET}{min(i,141):03d}.png').convert('RGB').resize((559,H),Image.LANCZOS)).astype(np.float32)
    w=np.clip((a[...,0]-a[...,2]-34)/70,0,1)*np.clip((a.max(2)-70)/90,0,1); w=np.asarray(Image.fromarray((w*255).astype('uint8')).filter(ImageFilter.GaussianBlur(3))).astype(np.float32)[...,None]/255
    o=np.zeros((H,W,3),np.float32); o[:,W-559:]=a*np.array([.50,.60,.82])*(1-w)+a*w*np.array([1.05,.98,.9]); return o
def scene(t,i):
    im=held(i) if t>=PIN else men(t); near=ez(t/3.6)*(1-.75*ez((t-4.2)/1.6)); fl=1+.05*math.sin(t*23)+.03*math.sin(t*37+1)
    im=im*(.80+(.75*near*fl*np.exp(-((xx-880)/150)**2)*np.exp(-((yy-480)/330)**2))[...,None]*WARM)
    return im*(1-OPEN)+street(i)*OPEN
def frame(i):
    t=i/FPS; n=6 if REACH-.03<t<PIN+.03 else 1; im=sum(scene(t+(k/n-.5*(n>1))*.5/FPS,i) for k in range(n))/n
    z=1.012+.05*ez(t/6); w=W/z; h=w*9/16; x0=(W-w)*.45; y0=(H-h)/2
    Image.fromarray(im.clip(0,255).astype('uint8')).resize((1280,720),Image.LANCZOS,box=(x0,max(y0,0),x0+w,max(y0,0)+h)).save(OUT+f'{i:03d}.png')
if __name__=='__main__':
    os.makedirs(OUT,exist_ok=True); fs=[int(x) for x in sys.argv[4].split(',')] if len(sys.argv)>4 else range(N)
    with ProcessPoolExecutor(6) as p: list(p.map(frame,fs))
    if len(sys.argv)>4:
        o=Image.new('RGB',(1920,-(-len(fs)//3)*360))
        for k,f in enumerate(fs): o.paste(Image.open(OUT+f'{f:03d}.png').resize((640,360)),((k%3)*640,(k//3)*360))
        o.save(OUT+'sheet.png')
