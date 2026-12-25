"""Shot 4: swaps the First Mate's laced shirt for the plain white open-necked one he wears in every other shot.
Run after cut_out.py: python3 shirt.py <folder of shot_04_raw.mp4 frames>
Writes shirt.png (the painted patch, 6x size), first_mate_shirt.png (the cut-out wearing it) and shirt_track.json (where it sits in each clip frame)."""
import sys,json,pathlib,numpy as np
from PIL import Image,ImageDraw,ImageFilter
D=pathlib.Path(__file__).parent; MEN=sys.argv[1].rstrip('/')+'/'; W,H=1376,768; X0,Y0,P,Z=260,250,130,6
def curve(p,n=16):      # smooth line through the points
    p=np.array(p,float); q=np.vstack([2*p[0]-p[1],p,2*p[-1]-p[-2]]); o=[]
    for i in range(1,len(q)-2):
        for u in np.linspace(0,1,n,endpoint=False): o.append(.5*(2*q[i]+(q[i+1]-q[i-1])*u+(2*q[i-1]-5*q[i]+4*q[i+1]-q[i+2])*u*u+(3*q[i]-q[i-1]-3*q[i+1]+q[i+2])*u**3))
    return [tuple(v*Z) for v in o+[p[-1]]]
def mask(p,b=0):
    m=Image.new('L',(P*Z,P*Z)); ImageDraw.Draw(m).polygon(p,fill=255); return np.asarray(m.filter(ImageFilter.GaussianBlur(b*Z))).astype(float)/255
def ink(p,w,b=.35):
    m=Image.new('L',(P*Z,P*Z)); d=ImageDraw.Draw(m); n=len(p)
    for i,(a,c) in enumerate(zip(p,p[1:])):
        r=w*Z/2*(.45+.55*min(1,4*min(i+1,n-i)/n)); d.line([a,c],fill=255,width=max(1,int(2*r))); d.ellipse([c[0]-r,c[1]-r,c[0]+r,c[1]+r],fill=255)
    return np.asarray(m.filter(ImageFilter.GaussianBlur(b*Z))).astype(float)[...,None]/255
L=curve([(10.5,42.5),(11,52),(12.5,62),(16,75),(21,89),(27,103),(33,115),(38.5,125)]); R=curve([(90,53),(84.5,62),(76,76),(67.5,88.5),(58,100),(48,112),(38.5,125)])
topL=curve([(10.5,42.5),(18,47),(27.5,51)]); topR=curve([(90,53),(83,57),(75.5,58.5)])
vL=curve([(27.5,51),(28.8,58),(30.5,66),(34,76),(39,86),(43.5,92)]); vR=curve([(75.5,58.5),(71.5,66),(64,75),(54,85),(43.5,92)])
cloth=mask(topL+vL+vR[::-1]+topR[::-1]+R+L[::-1],.25); skinarea=mask(vL+vR[::-1],.25); yy,xx=np.mgrid[:P*Z,:P*Z]/Z
# cloth: pale, turned away from the light at both lapels, soft folds
base=np.array([150,163,166.]); sh=np.array([84,98,108.])
def dist(p): q=np.array(p[::2])/Z; return np.min(np.hypot(xx[...,None]-q[:,0],yy[...,None]-q[:,1]),-1)
s=.62*np.exp(-(dist(L)/5)**2)+.5*np.exp(-(dist(R)/3.4)**2)+.30*np.clip((yy-88)/36,0,1)
for f,w,k in ((curve([(43,93),(40,106),(37.5,121)]),2.6,.42),(curve([(20,58),(25,74),(33,92)]),2.2,.3),(curve([(74,68),(62,84),(50,97)]),2.,.28)): s=s+k*np.exp(-(dist(f)/w)**2)
s=np.clip(s,0,1)[...,None]; col=base*(1-s)+sh*s
hl=np.exp(-(dist(curve([(24,54),(28,70),(36,88)]))/1.6)**2)+.8*np.exp(-(dist(curve([(77,62),(67,76),(55,88)]))/1.4)**2); col=col+hl[...,None]*np.array([20,20,18.])
# skin in the opening: the colour just above the laces, darker towards the point and under the cloth's edge
a=np.asarray(Image.open(D/'first_mate_full.png').convert('RGB')).astype(float); sk=np.median(a[Y0+56:Y0+61,X0+40:X0+66],axis=(0,1))
t=np.clip((yy-58)/34,0,1); e=np.exp(-(np.minimum(dist(vL),dist(vR))/3.)**2)*np.clip((yy-52)/8,0,1); skin=sk*(1-.30*t-.26*e)[...,None]*np.array([1,.985,.98])
mid=np.exp(-(dist(curve([(49,66),(46.5,76),(44,87)]))/1.5)**2); skin=skin*(1-.10*mid[...,None])
rgb=skin*(1-cloth[...,None])+col*cloth[...,None]; K=np.array([12,12,20.])
for p,w,k in ((topL,1.3,.95),(topR,1.3,.95),(vL,1.45,.95),(vR,1.45,.95),(curve([(43.5,92),(41.5,103),(39,114)]),.9,.75),(curve([(22,66),(26,78),(31,88)]),.6,.45),(curve([(66,81),(59,89),(53,95)]),.6,.45),(curve([(31,99),(34,107)]),.6,.4)): m=ink(p,w)*k; rgb=rgb*(1-m)+K*m
al=np.clip(cloth+skinarea*np.clip((yy-57)/5,0,1),0,1); 
for p in (vL,vR,topL,topR): al=np.maximum(al,ink(p,1.45)[...,0])
al=al*np.clip(mask(L+R[::-1]+topR+vR[:1]+vL[:1]+topL[::-1],.0)+ink(topL,2)[...,0]+ink(topR,2)[...,0]+skinarea,0,1)
Image.fromarray(np.dstack([rgb,al*255]).clip(0,255).astype('uint8'),'RGBA').save(D/'shirt.png')
full=np.asarray(Image.open(D/'first_mate_full.png')).astype(float); s=Image.open(D/'shirt.png').resize((P,P),Image.LANCZOS); s=np.asarray(s).astype(float); q=s[...,3:]/255
full[Y0:Y0+P,X0:X0+P,:3]=full[Y0:Y0+P,X0:X0+P,:3]*(1-q)+s[...,:3]*q; Image.fromarray(full.clip(0,255).astype('uint8'),'RGBA').save(D/'first_mate_shirt.png')
# where the neck sits in each clip frame, to an eighth of a pixel
U=8; norm=lambda z:(z-z.mean())/z.std(); box=(X0+4,Y0+20,X0+100,Y0+88)
def g(im,b): return np.asarray(im.convert('L').crop(b).resize(((b[2]-b[0])*U,(b[3]-b[1])*U),Image.BICUBIC)).astype(np.float32)[::3,::3]
ref=norm(g(Image.open(D/'first_mate_full.png'),box)); tr={}
fr=lambda k:Image.open(f'{MEN}{k:03d}.png').convert('RGB').resize((W,H),Image.LANCZOS)
for k in range(90,121):
    im=fr(k); best=None; c=tr.get(k-1,(0,0)); R1=6 if k==90 else 2
    for st,r in ((1,R1),(.25,.75),(.125,.125)):
        o=c if best is None else best[1]; best=None
        for dx in np.arange(-r,r+1e-6,st):
            for dy in np.arange(-r,r+1e-6,st):
                x,y=o[0]+dx,o[1]+dy; b=(box[0]-60+x,box[1]+y,box[2]-60+x,box[3]+y)
                v=np.asarray(im.convert('L').resize(((box[2]-box[0])*U//3,(box[3]-box[1])*U//3),Image.BICUBIC,box=b)).astype(np.float32); w=np.asarray(Image.fromarray(ref).resize((v.shape[1],v.shape[0])))
                c_=float((norm(v)*w).mean())
                if best is None or c_>best[0]: best=(c_,(float(x),float(y)))
    tr[k]=best[1]
    if k in (90,105,120): print(k,best)
json.dump(tr,open(D/'shirt_track.json','w'))
