"""Shot 4, the pull: python3 animate.py <work folder holding raw/ and street/ frames, P.npy> <out folder> [frame,frame,...]
The First Mate creeps to the column's edge with Morrow behind him; Morrow's hand comes over his shoulder and clamps on (cut-outs from the
clip's own first frame), then the paid clip shot_04_pull_raw.mp4 takes over for the haul backwards. His lurch past the column is reined in,
and the owner's demo guards walk down the street beyond."""
import sys,os,math,pathlib,numpy as np
from PIL import Image,ImageFilter,ImageDraw
from concurrent.futures import ProcessPoolExecutor
S,OUT=sys.argv[1].rstrip('/'),sys.argv[2].rstrip('/')+'/'; W,H=1376,768; FPS,N=24,145
sys.path.insert(0,str(pathlib.Path(__file__).parent)); from matte import raw,matte,bl
P=np.load(S+'/P.npy'); Z=np.load(pathlib.Path(__file__).parent/'masks.npz'); yy,xx=np.mgrid[:H,:W].astype(np.float32); WARM=np.array([1.,.62,.26],np.float32)
ez=lambda u:(lambda v:v*v*(3-2*v))(min(max(u,0),1))
def pol(p,b=.7,k=3):
    q=Image.new('L',(W*k,H*k)); ImageDraw.Draw(q).polygon([(x*k,y*k) for x,y in p],fill=255); return np.asarray(q.resize((W,H),Image.LANCZOS).filter(ImageFilter.GaussianBlur(b))).astype(np.float32)[...,None]/255
OPEN=pol([(823,-9),(823,572),(842,592),(848,610),(846,632),(864,662),(866,690),(860,702),(922,706),(926,780),(W+9,780),(W+9,-9)],1.2)
P0=P.copy(); HZ=np.zeros((H,W,1),np.float32)
def heal(x0,x1,y0,y1,dx,f=14):   # stone from further along the same courses, over a smudge
    m=pol([(x0,y0),(x1,y0),(x1,y1),(x0,y1)],f); q=np.roll(P,dx,1); g=lambda z:np.asarray(Image.fromarray(z.clip(0,255).astype('uint8')).filter(ImageFilter.GaussianBlur(25))).astype(np.float32); HZ[:]=np.maximum(HZ,m); P[:]=P*(1-m)+(q*g(P)/np.maximum(g(q),3))*m
heal(345,520,585,790,190); heal(392,472,262,412,-85)
CL=35; ONE=raw(1)                                   # the frame Morrow's hand clamps on
HAND=[(410,402),(428,352),(440,340),(470,327),(516,331),(534,350),(531,368),(507,389),(480,394),(456,374),(440,380),(424,402)]
ARM=[(322,296),(345,308),(420,358)]+HAND[1:]+[(390,432),(322,416),(312,350)]
def layers():
    fm=ONE.copy(); a=pol([tuple(p) for p in Z['Fp']]); sh=pol([(403,440),(406,405),(419,387),(435,373),(457,361),(482,353),(520,344),(553,335),(560,420)],.8); h=pol(HAND,1.2)
    tone=np.median(ONE[405:425,440:500].reshape(-1,3),0)*(1.12-.004*(yy[...,None]-370)).clip(.8,1.2); fm=fm*(1-h)+tone*h; a=np.where(h>.01,np.minimum(a,np.maximum(sh,1-h)),a)
    I=Image.fromarray(fm.clip(0,255).astype('uint8')); d=ImageDraw.Draw(I); d.line([(408,408),(420,391),(436,377),(458,365),(482,357),(520,348),(552,339)],fill=(7,9,15),width=5,joint='curve'); fm=np.asarray(I).astype(np.float32)
    mo=pol([tuple(p) for p in Z['Mp']]); cut=pol([(322,270),(322,416),(305,500),(440,520),(440,270)],1); mo=mo*(1-cut)
    return np.dstack([fm*a,a*255]),np.dstack([ONE*mo,mo*255]),np.dstack([ONE*pol(ARM),pol(ARM)*255]),np.dstack([ONE*pol(HAND),pol(HAND)*255])
FM,MO,AR,HA=layers()
def put(im,l,src,dst,ang=0,sc=1.,sy=None):
    r=math.radians(ang); c,s=math.cos(r)/sc,math.sin(r)/sc; A=np.array([[c,s],[-s,c]]); t=np.array(src,float)-A@np.array(dst,float); M=(A[0,0],A[0,1],t[0],A[1,0],A[1,1],t[1])
    q=np.dstack([np.asarray(Image.fromarray(l[...,j]).transform((W,H),Image.AFFINE,M,Image.BICUBIC)) for j in range(4)]).clip(0,255); return im*(1-q[...,3:]/255)+q[...,:3]
def creep(t):
    c=CL/FPS; u=ez(t/1.3); dx=-165*(1-u); step=math.sin(min(t/1.3,1)*math.pi*2.0)**2*(1-ez((t-1.1)/.2)); dy=7*step+14*(1-u); a=-3.5*(1-u)+.8*step
    r=ez((t-.8)/.45); k=ez((t-1.29)/(c-1.29-.02)); lean=1.6*r*(1-k)
    im=put(P,MO,(200,768),(200+4*r*(1-k),768),lean)
    sx,sy=325+5*lean,340+2*lean; ang=13*(1-r)-9*r*(1-k); im2=lambda z,l:put(z,l,(325,340),(sx,sy),ang)
    im=im2(im,AR)
    im=put(im,FM,(520,790),(520+dx,790+dy+3*k*(1-ez((t-c)/.1))),a)
    return im2(im,HA) if k>.35 else im
def src(i):         # which frame of the clip shows: the haul a little faster, the freeze a little slower
    return float(np.interp(i,[CL,CL+3,CL+3+29/1.3,79,144],[26,29,58,77,118]))
DX=([34,36,38,40,42,44,46,48,50,52,54,56,59],[0,-22,-50,-82,-100,-114,-126,-122,-102,-74,-44,-18,0]); SQ=([37,41,54,60],[1,.5,.5,1])
def clip(r):
    k=int(round(r)); im=raw(k); m=matte(k,P0); h=HZ*(1-bl(m,1.5))[...,None]; im=im*(1-h)+P*h; dx=np.interp(k,*DX); s=np.interp(k,*SQ)
    if not 35<=k<=60: return im,np.zeros((H,W,1),np.float32)
    for y in range(600,H):
        q=np.flatnonzero(m[y,:int(760+dx)]); 
        if len(q): m[y,q[0]:q[-1]]=1
    m=bl(m,1.3); x=np.arange(W,dtype=np.float32); f=np.clip((x-230)/330,0,1); f=f*f*(3-2*f); x1=x+dx*f; o=np.maximum(x1-800,0); x1=np.where(x1>800,800+o*s+(1-s)*20*(1-np.exp(-o/20)),x1)
    inv=np.interp(x,x1,x,right=W-1); i0=np.clip(inv.astype(int),0,W-2); g=(inv-i0)[None,:,None]; go=lambda z:z[:,i0]*(1-g)+z[:,i0+1]*g
    mw=go(m[...,None]); col=go(im); w=P*(1-mw)+col*mw; return w,mw
def street(i):
    a=np.asarray(Image.open(f'{S}/street/{min(i,141):03d}.png').convert('RGB').resize((559,H),Image.LANCZOS)).astype(np.float32)
    w=np.clip((a[...,0]-a[...,2]-34)/70,0,1)*np.clip((a.max(2)-70)/90,0,1); w=bl(w,3)[...,None]
    o=np.zeros((H,W,3),np.float32); o[:,W-559:]=a*np.array([.50,.60,.82])*(1-w)+a*w*np.array([1.05,.98,.9]); return o
def frame(i):
    t=i/FPS; arm=np.zeros((H,W,1),np.float32)
    if i<CL: im=creep(t)
    else:
        im,arm=clip(src(i))
        if i<CL+2: im=im*(.5+.5*(i-CL))+creep(t)*(.5-.5*(i-CL))
    near=ez(t/3.6)*(1-.75*ez((t-4.2)/1.6)); fl=1+.05*math.sin(t*23)+.03*math.sin(t*37+1)
    im=im*(.86+(.75*near*fl*np.exp(-((xx-880)/150)**2)*np.exp(-((yy-480)/330)**2))[...,None]*WARM*(1-.8*arm*np.clip((xx-690)/90,0,1)[...,None])); o=OPEN*(1-arm*(xx>805)[...,None]); im=im*(1-o)+street(i)*o
    z=1.012+.05*ez(t/6); w=W/z; h=w*9/16; x0=(W-w)*.25; y0=(H-h)/2
    Image.fromarray(im.clip(0,255).astype('uint8')).resize((1280,720),Image.LANCZOS,box=(x0,max(y0,0),x0+w,max(y0,0)+h)).save(OUT+f'{i:03d}.png')
if __name__=='__main__':
    os.makedirs(OUT,exist_ok=True); fs=[int(x) for x in sys.argv[3].split(',')] if len(sys.argv)>3 else range(N)
    with ProcessPoolExecutor(6) as p: list(p.map(frame,fs))
    if len(sys.argv)>3:
        o=Image.new('RGB',(1920,-(-len(fs)//4)*270)); d=ImageDraw.Draw(o)
        for k,f in enumerate(fs): o.paste(Image.open(OUT+f'{f:03d}.png').resize((480,270)),(k%4*480,k//4*270)); d.text((k%4*480+6,k//4*270+4),str(f),fill=(255,255,0))
        o.save(OUT+'sheet.jpg',quality=92)
