"""Shot 4: python3 animate.py <out folder> <folder of shot_04_raw.mp4 frames> <folder of street.mp4 frames> [frame,frame,...]
The guards walk down the street behind the column (the owner's demo, graded to night). The First Mate creeps low to the column's edge
and Morrow, a jointed cut-out, hauls him back. His startled face comes from the paid clip. animate_guards_in_front.py is the earlier staging."""
import sys, os, json, math, pathlib, numpy as np
from PIL import Image, ImageFilter, ImageDraw
from concurrent.futures import ProcessPoolExecutor
D=pathlib.Path(__file__).parent; W,H=1376,768; FPS=24; N=145
OUT,MEN,STREET=[a.rstrip('/')+'/' for a in sys.argv[1:4]]
REACH,GRAB,PIN,REST=1.42,1.78,2.22,2.85; SWAP=47.5/24; CALM=108
def rgb(n): return np.asarray(Image.open(n).convert('RGB')).astype(np.float32)
def spr(n):
    a=np.asarray(Image.open(D/n)).astype(np.float32); al=a[...,3:]/255; return [Image.fromarray(x) for x in np.moveaxis(np.dstack([a[...,:3]*al,al*255]),2,0)]
plate,reach=rgb(D/'plate.png'),rgb(D/'plate_reach.png'); wall=rgb(D/'wall.png'); fm,fore,upper=(spr(n+'.png') for n in ('first_mate_shirt','forearm','upper_arm')); empty=rgb(D/'empty.png'); b_=np.asarray(Image.open(D/'morrow.png')).astype(np.float32); body=np.dstack([b_[...,:3]*b_[...,3:]/255,b_[...,3]])
yy,xx=np.mgrid[:H,:W].astype(np.float32); WARM=np.array([1.,.62,.26],np.float32); ez=lambda u:(lambda v:v*v*(3-2*v))(min(max(u,0),1))
q=Image.new('L',(W,H)); ImageDraw.Draw(q).polygon([(823,-9),(823,572),(842,592),(848,610),(846,632),(864,662),(866,690),(860,702),(922,706),(926,780),(W+9,780),(W+9,-9)],fill=255)
OPEN=np.asarray(q.filter(ImageFilter.GaussianBlur(1.2))).astype(np.float32)[...,None]/255
def put(im,s,src,dst,ang=0,sc=1,k=1,sl=1,ax=0):   # source point lands on dst, turned clockwise by ang; sl squeezes it along its own axis ax
    r=math.radians(ang); R=np.array([[math.cos(r),math.sin(r)],[-math.sin(r),math.cos(r)]])/sc; u=np.array([math.cos(ax),math.sin(ax)])
    A=(np.eye(2)+(1/sl-1)*np.outer(u,u))@R; c=np.array(src)-A@np.array(dst); M=(A[0,0],A[0,1],c[0],A[1,0],A[1,1],c[1])
    l=np.dstack([np.asarray(x.transform((W,H),Image.AFFINE,M,Image.BICUBIC)) for x in s]); al=np.clip(l[...,3:]/255,0,1)*k; return im*(1-al)+np.clip(l[...,:3],0,255)*k
def keys(t,K):      # smooth curve through (time, values)
    T=[k[0] for k in K]
    if t<=T[0]: return np.array(K[0][1],float)
    if t>=T[-1]: return np.array(K[-1][1],float)
    i=max(j for j in range(len(T)) if T[j]<=t); P=[np.array(k[1],float) for k in K]; h=T[i+1]-T[i]; u=(t-T[i])/h
    tan=lambda j:(P[min(j+1,len(P)-1)]-P[max(j-1,0)])/(T[min(j+1,len(P)-1)]-T[max(j-1,0)]) if 0<j<len(P)-1 else P[0]*0
    return (2*u**3-3*u*u+1)*P[i]+(u**3-2*u*u+u)*h*tan(i)+(3*u*u-2*u**3)*P[i+1]+(u**3-u*u)*h*tan(i+1)
# Morrow: shift x, shift y, lean (degrees), chest turn, head turn
BODY=[(1.15,(0,0,0,0,0)),(1.5,(6,8,1.2,9,7)),(GRAB,(12,14,3.2,15,4)),(2.02,(-6,8,-1.5,-16,-6)),(PIN,(-10,3,-3.6,-32,-13)),(2.48,(-5,1,-1.8,-16,-6)),(REST,(0,0,0,0,0))]
def rigid(p,src,dst,ang,sc=1):
    a=math.radians(ang); x,y=(p[0]-src[0])*sc,(p[1]-src[1])*sc; return np.array([dst[0]+x*math.cos(a)-y*math.sin(a),dst[1]+x*math.sin(a)+y*math.cos(a)])
def ypull(x,y,turn): return turn*np.clip((575-y)/230,0,1)*np.maximum(1-((x-592)/118)**2,0)
def morrow(im,s,k): # the chest slides across the torso as it turns, the head follows, the hips stay put
    dx,dy,ang,turn,head=k; X0,X1=360,860; w=np.clip((700-yy[:,X0:X1])/230,0,1); w=w*w*(3-2*w); a=np.radians(ang)*w; x=xx[:,X0:X1]-600-dx*w; y=yy[:,X0:X1]-800-dy*w
    px=x*np.cos(a)+y*np.sin(a)+600; py=-x*np.sin(a)+y*np.cos(a)+800
    hw=np.clip((285-py)/30,0,1); px=px-ypull(px,py,turn)*(1-hw)-hw*(head+turn*.25+head*.8*np.maximum(1-((px-625)/105)**2,0))
    px=np.clip(px,0,W-1.01); py=np.clip(py,0,H-1.01); x0,y0=px.astype(int),py.astype(int); f,g=(px-x0)[...,None],(py-y0)[...,None]
    l=(s[y0,x0]*(1-f)+s[y0,x0+1]*f)*(1-g)+(s[y0+1,x0]*(1-f)+s[y0+1,x0+1]*f)*g
    o=im.copy(); al=l[...,3:]/255; o[:,X0:X1]=im[:,X0:X1]*(1-al)+l[...,:3]; return o
def bone(im,s,a0,b0,a,b,sc):    # a limb picture drawn from joint a0 to b0, laid from a to b
    v0,v=np.subtract(b0,a0),np.subtract(b,a); L0,L=np.hypot(*v0)*sc,np.hypot(*v); return put(im,s,a0,a,math.degrees(math.atan2(v[1],v[0])-math.atan2(v0[1],v0[0])),sc,sl=min(max(L/L0,.42),1.15),ax=math.atan2(v0[1],v0[0]))
def pose(t):       # how far the First Mate has crept out: 0 at the wall, 1 at the column's edge
    if t<GRAB: return .1+.9*ez(t/1.5)-.02*ez((t-REACH-.12)/.15)
    if t<PIN: u=(t-GRAB)/(PIN-GRAB); return .98*(1-(.35*u*u+.65*u**1.5*(1.6-.6*u)))
    return .035*math.sin(min((t-PIN)/.22,1)*math.pi)
def men(t):
    f=pose(t); k=keys(t,BODY); im=empty.copy()
    m=np.clip((452-xx)/30,0,1)[...,None]; im=im*(1-m)+wall*m; im=morrow(im,body,k)
    s=300*f; d=150*f; b=6*math.sin(t*9)*f if t<1.45 else 0; fa=((210,800),(210+s,800+d+b),8.5*f,1+.06*f)
    S=rigid((468,322),(600,800),(600+k[0],800+k[1]),k[2]); S=S+[k[3]*.35,0]
    r=ez((t-REACH)/(GRAB-REACH)); p=min(max((t-GRAB)/(PIN-GRAB),0),1); p=p*p*(3-2*p)
    off=np.array([-18,90.])*(1-r)+np.array([-58,44.])*r if t<GRAB else np.array([-58,44.])*(1-p)+np.array([-18,90.])*p; E=S+off
    grip=np.array([112,322.])*(1-p)+np.array([206,377.])*p; G=rigid(grip,*fa)
    if t<GRAB: P0=E+[-14,190]; P1=np.array([300,350.]); Q=(1-r)**2*P0+2*r*(1-r)*P1+r*r*G
    else: Q=G
    def limb(z): return bone(bone(z,fore,(697,452),(757,660),E,Q,1.14),upper,(468,322),(450,412),S,E,1.)
    over=t>SWAP
    if r<.45: im=limb(im)
    im=put(im,fm2 if t>=PIN-.04 else fm,(fa[0][0]+60,fa[0][1]),*fa[1:])
    if r<.45: return im
    if over: return limb(morrow(im,body,k))      # he has turned in front of him by now, so the shoulder shows
    im=limb(im); return put(im,fmh,(fa[0][0]+60,fa[0][1]),*fa[1:]) if t>GRAB-.02 else im
def pp(k,lo,hi):
    n=hi-lo; k%=2*n; return lo+(k if k<=n else 2*n-k)
def clip(k): return np.asarray(Image.open(f'{MEN}{k:03d}.png').convert('RGB').resize((W,H),Image.LANCZOS)).astype(np.float32)
FIX=None
SHIRT=[Image.fromarray(q) for q in np.moveaxis((lambda z:np.dstack([z[...,:3]*z[...,3:]/255,z[...,3]]))(np.asarray(Image.open(D/'shirt.png')).astype(np.float32)),2,0)]; TR=json.load(open(D/'shirt_track.json'))
def dress(im,o):   # the plain white shirt, moved with his chest, behind Morrow's glove and cuff
    x0,y0=200+o[0],250+o[1]; l=np.dstack([np.asarray(q.resize((780//6,780//6),Image.BOX).transform((W,H),Image.AFFINE,(1,0,-x0,0,1,-y0),Image.BICUBIC)) for q in SHIRT])
    q=Image.new('L',(W*4,H*4),255); g=[(-6,90),(8,90.5),(20,92.5),(31,94),(41,95.5),(50,98.5),(57,101),(63,99),(70,99.5),(80,103),(84,140),(-6,140)]
    ImageDraw.Draw(q).polygon([((x0+u)*4,(y0+v)*4) for u,v in g],fill=0); k=np.asarray(q.resize((W,H),Image.BOX).filter(ImageFilter.GaussianBlur(.5))).astype(np.float32)[...,None]/255
    al=np.clip(l[...,3:]/255,0,1)*k; return im*(1-al)+l[...,:3]*k
def held(i):       # calm breathing from the clip's end, wide eyes until the guards have gone by
    global FIX
    if FIX is None: FIX=(np.median(rgb(D/'pose_end.png')/np.maximum(clip(120),6),axis=(0,1)))
    im=clip(pp(i-68,90,120)); k=min(max((CALM-i)/4,0),1)
    if k:
        m=k*np.exp(-(np.maximum(np.hypot((xx-285)/105,(yy-165)/112)-1,0)/.12)**2)[...,None]; im=im*(1-m)+clip(pp(i-68,57,85))*m
    return dress(im*FIX,TR[str(pp(i-68,90,120))])
def street(i):     # night grade; whatever the lamps light stays warm
    a=np.asarray(Image.open(f'{STREET}{min(i,141):03d}.png').convert('RGB').resize((559,H),Image.LANCZOS)).astype(np.float32)
    w=np.clip((a[...,0]-a[...,2]-34)/70,0,1)*np.clip((a.max(2)-70)/90,0,1); w=np.asarray(Image.fromarray((w*255).astype('uint8')).filter(ImageFilter.GaussianBlur(3))).astype(np.float32)[...,None]/255
    o=np.zeros((H,W,3),np.float32); o[:,W-559:]=a*np.array([.50,.60,.82])*(1-w)+a*w*np.array([1.05,.98,.9]); return o
def startled():
    z=np.asarray(Image.open(D/'first_mate_shirt.png')).astype(np.float32); c=np.zeros_like(z[...,:3]); fx=np.median(rgb(D/'pose_end.png')/np.maximum(clip(120),6),axis=(0,1)); c[:,60:]=clip(60)*fx
    X=np.mgrid[:H,:W+60][1]; Y=np.mgrid[:H,:W+60][0]; m=np.exp(-(np.maximum(np.hypot((X-345)/105,(Y-165)/112)-1,0)/.12)**2)[...,None]; z[...,:3]=z[...,:3]*(1-m)+c*m; al=z[...,3:]/255
    return [Image.fromarray(q) for q in np.moveaxis(np.dstack([z[...,:3]*al,al*255]).astype(np.float32),2,0)]
def headonly():
    z=np.asarray(Image.open(D/'first_mate_shirt.png')).astype(np.float32); Y,X=np.mgrid[:H,:W+60]; m=np.clip((262-Y+(X-330)*.35)/14,0,1)*(X>255); al=z[...,3:]/255*m[...,None]
    return [Image.fromarray(q) for q in np.moveaxis(np.dstack([z[...,:3]*al,al*255]).astype(np.float32),2,0)]
fm2,fmh=startled(),headonly()
def scene(t,i):
    im=held(i) if t>=REST else men(t); near=ez(t/3.6)*(1-.75*ez((t-4.2)/1.6)); fl=1+.05*math.sin(t*23)+.03*math.sin(t*37+1)
    im=im*(.80+(.75*near*fl*np.exp(-((xx-880)/150)**2)*np.exp(-((yy-480)/330)**2))[...,None]*WARM)
    return im*(1-OPEN)+street(i)*OPEN
def frame(i):
    t=i/FPS; n=14 if REACH-.03<t<PIN+.25 else 1; im=sum(scene(t+(k/n-.5*(n>1))*.5/FPS,i) for k in range(n))/n
    z=1.012+.05*ez(t/6); w=W/z; h=w*9/16; x0=(W-w)*.45; y0=(H-h)/2
    Image.fromarray(im.clip(0,255).astype('uint8')).resize((1280,720),Image.LANCZOS,box=(x0,max(y0,0),x0+w,max(y0,0)+h)).save(OUT+f'{i:03d}.png')
if __name__=='__main__':
    os.makedirs(OUT,exist_ok=True); fs=[int(x) for x in sys.argv[4].split(',')] if len(sys.argv)>4 else range(N)
    with ProcessPoolExecutor(6) as p: list(p.map(frame,fs))
    if len(sys.argv)>4:
        o=Image.new('RGB',(1920,-(-len(fs)//3)*360))
        for k,f in enumerate(fs): o.paste(Image.open(OUT+f'{f:03d}.png').resize((640,360)),((k%3)*640,(k//3)*360))
        o.save(OUT+'sheet.png')
