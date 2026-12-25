"""Animates the falling musket: python3 -I animate.py <folder for frames> [frame,frame,...]. Free."""
import numpy as np, math, os, sys, pathlib
from PIL import Image, ImageFilter
from concurrent.futures import ProcessPoolExecutor
T=str(pathlib.Path(__file__).parent)+'/'; F=sys.argv[1].rstrip('/')+'/'; os.makedirs(F,exist_ok=True)
W,H=1376,768; FPS=24; N=121; CATCH=3.75; SC=.92; TOE=(285,600); SRC=(308,585); UP=420
END=-25.1; START=48
plate=np.asarray(Image.open(T+'plate.png').convert('RGB')).astype(np.float32)
def pre(p):
    a=np.asarray(Image.open(p)).astype(np.float32); al=a[...,3:]/255; return [Image.fromarray(x) for x in np.moveaxis(np.dstack([a[...,:3]*al,al*255]),2,0)]
gun=pre(T+'gun.png'); hand=pre(T+'handx.png')
# speed: creeps, tips faster, then slows to a crawl just above the stone
ts=np.linspace(0,CATCH,400); v=np.where(ts<2.45,5+34*(ts/2.45)**1.6,0)
r=(ts>=2.45)&(ts<2.85); v[r]=39-29*((ts[r]-2.45)/.4); v[ts>=2.85]=10
cum=np.concatenate([[0],np.cumsum((v[1:]+v[:-1])/2*np.diff(ts))]); cum*=(START-END)/cum[-1]
def rot(t):
    if t<CATCH: return START-np.interp(t,ts,cum)
    d=t-CATCH; return END-1.3*math.sin(min(d*26,math.pi))*math.exp(-d*7)
def warp(ch,ang,off=(0,0),src=SRC,oy=0):
    a=math.radians(ang); c,s=math.cos(a)/SC,math.sin(a)/SC; tx,ty=TOE[0]+off[0],TOE[1]+off[1]
    # out -> in, rotate counter-clockwise by ang about the toe
    M=(c,-s,src[0]-c*tx+s*ty, s,c,src[1]+oy-s*tx-c*ty)
    return np.dstack([np.asarray(x.transform((W,H),Image.AFFINE,M,Image.BICUBIC)) for x in ch])
yy,xx=np.mgrid[:H,:W].astype(np.float32)
rng=np.random.default_rng(5); M=[(rng.uniform(230,1100),rng.uniform(40,560),rng.uniform(-9,9),rng.uniform(-10,4),rng.uniform(1.,2.1),rng.uniform(0,6.3)) for _ in range(46)]
# the hand picture was drawn on a level musket, 20 degrees lower than the falling one
HS=(1000,372)
def grip(ang):   # middle of the barrel between the bands, in frame coordinates
    a=math.radians(ang); dx,dy=968-SRC[0],210-SRC[1]; return TOE[0]+SC*(dx*math.cos(a)+dy*math.sin(a)), TOE[1]+SC*(-dx*math.sin(a)+dy*math.cos(a))
def handlayer(t):
    g=grip(rot(max(t,CATCH))); d=max(0,(CATCH-t)/.17)
    if d>1.6: return None
    k=d**1.15; ox,oy=g[0]+190*k,g[1]-560*k; ang=(rot(max(t,CATCH))+19.6)+10*k
    a=math.radians(ang); c,s=math.cos(a)/SC,math.sin(a)/SC; sx,sy=HS[0],HS[1]+UP
    m=(c,-s,sx-c*ox+s*oy, s,c,sy-s*ox-c*oy)
    return np.dstack([np.asarray(x.transform((W,H),Image.AFFINE,m,Image.BICUBIC)) for x in hand])
def under(ang):  # height of the underside above the stone along x
    a=math.radians(ang); pts=[(308,586),(440,486),(568,424),(706,336),(880,268),(1042,203),(1265,117)]
    P=[(TOE[0]+SC*((x-SRC[0])*math.cos(a)+(y-SRC[1])*math.sin(a)),SC*((x-SRC[0])*math.sin(a)-(y-SRC[1])*math.cos(a))) for x,y in pts]
    P=sorted(P); return np.array([p[0] for p in P]),np.array([p[1] for p in P])
def scene(t):
    ang=rot(t); im=plate.copy(); X,Hh=under(ang); x=np.arange(W); h=np.maximum(np.interp(x,X,Hh),0)
    al=.62*np.exp(-h/120)*np.clip((x-X[0]+12)/16,0,1)*np.clip((X[-1]+10-x)/30,0,1); th=6+h*.05
    im*=1-(al[None]*np.exp(-((yy-(606+h*.02))/th[None])**2))[...,None]
    for x0,y0,vx,vy,r,p in M:
        px,py=x0+vx*t+5*math.sin(t*.8+p),y0+vy*t; X0,Y0=int(px)-8,int(py)-8
        if 0<X0<W-17 and 0<Y0<H-17:
            b=np.exp(-((xx[Y0:Y0+17,X0:X0+17]-px)**2+(yy[Y0:Y0+17,X0:X0+17]-py)**2)/(2*r*r))*(.30+.2*math.sin(t*1.7+p))*np.clip(1.25-px/900,.12,1)
            im[Y0:Y0+17,X0:X0+17]+=b[...,None]*np.array([255,205,130],np.float32)*.8
    g=warp(gun,ang); im=im*(1-np.clip(g[...,3:],0,255)/255)+np.clip(g[...,:3],0,255)
    hl=handlayer(t)
    if hl is not None: im=im*(1-np.clip(hl[...,3:],0,255)/255)+np.clip(hl[...,:3],0,255)
    return im
def frame(i):
    t=i/FPS; fast=CATCH-.3<t<CATCH+.08; n=16 if fast else 4
    im=sum(scene(t+(k/n-.5)*.5/FPS*(1 if not fast else 1.3)) for k in range(n))/n
    if t>CATCH:   # a little dust knocked up under the muzzle
        d=t-CATCH
        for q in range(16):
            r2=np.random.default_rng(q); px=1230+r2.uniform(-150,40)+r2.uniform(-60,60)*(1-math.exp(-2*d)); py=600-r2.uniform(5,45)*(1-math.exp(-2.5*d)); s=5+16*d
            im+=(np.exp(-((xx-px)**2+(yy-py)**2)/(2*s*s))*.05*math.exp(-1.6*d)*min(1,d*12))[...,None]*np.array([190,180,170],np.float32)
    e=t/((N-1)/FPS); e=e*e*(3-2*e); z=1.03+.2*e; cx,cy=690+150*e,392+64*e
    if t>CATCH: d=t-CATCH; cy+=4*math.sin(d*60)*math.exp(-d*14)
    w=W/z; h=w*9/16; x0=min(max(cx-w/2,0),W-w); y0=min(max(cy-h/2,0),H-h)
    Image.fromarray(im.clip(0,255).astype('uint8')).resize((1280,720),Image.LANCZOS,box=(x0,y0,x0+w,y0+h)).save(F+f'{i:03d}.png')
if __name__=='__main__':
    fs=[int(x) for x in sys.argv[2].split(',')] if len(sys.argv)>2 else range(N)
    with ProcessPoolExecutor(6) as p: list(p.map(frame,fs))
    if len(sys.argv)>2:
        c=3; o=Image.new('RGB',(c*640,-(-len(fs)//c)*360))
        for k,f in enumerate(fs): o.paste(Image.open(F+f'{f:03d}.png').resize((640,360),Image.LANCZOS),((k%c)*640,(k//c)*360))
        o.save(F+'sheet.png')
