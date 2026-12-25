"""Shot 9: the clip has the First Mate twist the key back and forth four times. This makes it one slow, strong turn.
He keeps the first twist only, slowed about 7 times. Morrow, on the right, keeps his own timing. The keyhole and the key's teeth turn with his hands.
python3 turn.py <raw frames> <slowed frames> <motion.npz from inbetween.py> <shot_09.png> <out folder> [frame,...]   then run gears.py on the result"""
import sys,os,numpy as np
from PIL import Image,ImageFilter,ImageDraw
from concurrent.futures import ProcessPoolExecutor
from inbetween import load,mid,samp,W as LW,H,K
RAW,BASE,MOT,STILL,OUT=sys.argv[1:6]; W=1284
raw_at=lambda n:n if n<12 else 12+(n-12)*26/48 if n<60 else 38+(n-60)*14/60
# his timeline: output frame -> raw frame. Reach and grip, wind back, one turn that ends with the third clunk of lock_turn.wav, then hold
PX=np.array([0,4,20,30,38,47,62,78,88,96,120.]); PY=np.array([0,2.2,14.5,20.8,23.9,25.1,28.0,30.9,32.0,32.35,32.8])
def his(n):
    d=np.diff(PY)/np.diff(PX); m=np.concatenate([[.5],2*d[:-1]*d[1:]/(d[:-1]+d[1:]),[d[-1]]]); i=min(int(np.searchsorted(PX,n,'right'))-1,len(PX)-2); h=PX[i+1]-PX[i]; t=(n-PX[i])/h
    return PY[i]*(2*t**3-3*t**2+1)+m[i]*h*(t**3-2*t**2+t)+PY[i+1]*(3*t**2-2*t**3)+m[i+1]*h*(t**3-t**2)
def turned(k): u=np.clip((k-24.6)/(31.8-24.6),0,1); return 86*u*u*(3-2*u)   # degrees
arr=lambda f:np.asarray(Image.open(f).convert('RGB')).astype(np.float32)
BX=[(600,300,680,345),(820,40,920,130),(1080,200,1150,400),(700,40,780,100),(930,60,990,130)]
def doors():   # the door's scale and shift against frame 0, smooth over time
    G0=arr(f'{RAW}/000.png').mean(2); ks=list(range(4,53,3)); R=[]; p=np.array([1.,0,0])
    for k in ks:
        a=arr(f'{RAW}/{k:03d}.png').mean(2); A=[];b=[]
        for x0,y0,x1,y1 in BX:
            cx,cy=(x0+x1)/2,(y0+y1)/2; px,py=round(p[0]*cx+p[1]-cx),round(p[0]*cy+p[2]-cy); t=G0[y0:y1:2,x0:x1:2]; t=(t-t.mean())/t.std(); S={}
            for dy in range(py-5,py+6):
                for dx in range(px-5,px+6):
                    if y0+dy<0 or x1+dx>W: continue
                    v=a[y0+dy:y1+dy:2,x0+dx:x1+dx:2]; S[dx,dy]=((v-v.mean())/(v.std()+1e-3)*t).mean()
            (dx,dy),q=max(S.items(),key=lambda e:e[1])
            if q<.7: continue
            sub=lambda l,c,r:0 if l is None or r is None or l+r-2*c>=0 else .5*(l-r)/(l+r-2*c)
            A+=[[cx,1,0],[cy,0,1]]; b+=[cx+dx+sub(S.get((dx-1,dy)),q,S.get((dx+1,dy))),cy+dy+sub(S.get((dx,dy-1)),q,S.get((dx,dy+1)))]
        p=np.linalg.lstsq(np.array(A),np.array(b),rcond=None)[0]; R.append(p)
    k=np.array(ks)/52; M=np.stack([k,k**2,k**3],1); return [np.linalg.lstsq(M,np.array(R)[:,i]-(i==0),rcond=None)[0] for i in range(3)]
def T(D,k): u=np.array([k/52,(k/52)**2,(k/52)**3]); return 1+D[0]@u,D[1]@u,D[2]@u
def poly(pts,z=8,box=(590,330,690,430)):   # soft mask of an outline, in frame 0's pixels
    m=Image.new('L',((box[2]-box[0])*z,(box[3]-box[1])*z)); ImageDraw.Draw(m).polygon([((x-box[0]+.5)*z,(y-box[1]+.5)*z) for x,y in pts],fill=255); return np.asarray(m.resize((box[2]-box[0],box[3]-box[1]),Image.BOX)).astype(np.float32)/255
B0=(590,330,690,430); PV=(637.,366.)
def parts():   # clean plate, keyhole and key, each cut from the approved still
    s=np.asarray(Image.open(STILL).convert('RGB').resize((W,H),Image.LANCZOS)).astype(np.float32)[330:430,590:690]; y,x=np.mgrid[330:430,590:690].astype(np.float32)
    a=np.linspace(-1.13,np.pi+1.03,40); ring=lambda r:[(PV[0]+r*np.cos(t),PV[1]-r*np.sin(t)) for t in a]
    hole=lambda g:[(646.6+g,380)]+ring(15.2+g)+[(626.4-g,380.5),(620.3-g,408+g),(650.6+g,406+g)]
    shaft=[(612,351.6),(641.6,364),(641.8,368.5),(639.6,372),(612,364.6)]; bit=[(619.3,365.5),(637.6,371.2),(636.4,384.4),(629,383.6),(626,382.2),(617.4,380)]
    dil=lambda p,g:np.asarray(Image.fromarray((poly(p)*255).astype('uint8')).filter(ImageFilter.MaxFilter(g))).astype(np.float32)/255
    key=np.maximum(dil(shaft,5),dil(bit,5)); hull=np.maximum(poly(hole(2.6)),key)>.02; unk=hull|(x<618.5-np.clip((y-366)*.35,0,6))
    plate=np.where(unk[...,None],s[~unk].mean(0),s)
    for _ in range(4000):
        q=np.pad(plate,((1,1),(1,1),(0,0)),'edge'); plate=np.where(unk[...,None],(q[:-2,1:-1]+q[2:,1:-1]+q[1:-1,:-2]+q[1:-1,2:])/4,s)
    band=np.clip(s[80:85].mean(0)/np.maximum(plate[72:78].mean((0,1)),1),0,1).mean(1); up=np.clip((y-376)/28,0,1)*unk; plate=plate*(1-up*(1-np.where((x[0]>621)&(x[0]<640),band,1)))[...,None]   # the dark reflection runs on behind the lock
    ax=637-.036*(y-365); mir=samp(s,2*ax-x-590,y-330); l=np.clip(ax-x+.5,0,1)*np.clip((398-y)/6,0,1); e=s*(1-l[...,None])+mir*l[...,None]   # the side of the keyhole hidden by the key is a mirror of the other side
    a=np.linspace(-.98,np.pi+.9,40); slot=poly([(PV[0]+8.2*np.cos(t),PV[1]-.8-9.6*np.sin(t)) for t in a]+[(633.4,378),(629.5,400),(642,399),(640.3,378)])*np.clip((390-y)/6,0,1); e=e*(1-slot[...,None])+np.array([10,10,9.])*slot[...,None]
    return plate,e,poly(hole(1.6)),s,poly(shaft),poly(bit),hull
def lock(f,D,k,deg,P,h):
    plate,e,em,s,sm,bm,hull=P; sc,a,b=T(D,k); x0,y0,x1,y1=int(sc*606+a),int(sc*340+b),int(sc*686+a)+1,int(sc*418+b)+1; ry=np.deg2rad(deg)
    SS=3; y,x=np.mgrid[0:(y1-y0)*SS,0:(x1-x0)*SS].astype(np.float32); x=((x+.5)/SS-.5+x0-a)/sc; y=((y+.5)/SS-.5+y0-b)/sc; g=lambda A,X,Y:samp(A if A.ndim==3 else A[...,None],X-590,Y-330)
    c,n=np.cos(ry),np.sin(ry); dx,dy=x-PV[0],y-PV[1]; X,Y=PV[0]+c*dx-n*dy,PV[1]+n*dx+c*dy; Y=PV[1]+(Y-PV[1])*(1+np.clip((Y-PV[1])/14,0,1)*.17*n)   # turns anticlockwise, and stays inside the round plate
    r=g(plate,x,y); m=g(em,X,Y); r=r*(1-m)+g(e,X,Y)*m
    sh=np.clip(1-np.hypot((x-629)/9,(y-376)/7),0,1)[...,None]*n*.25; r=r*(1-sh)
    ly=365.2+(x-615)*.262; Yb=ly+(y-ly)/max(c,.06); m=g(bm,x,Yb)*(y>ly-.5)[...,None]*np.clip((c-.12)/.3,0,1); r=r*(1-m)+g(s,x,Yb)*(1-.25*n)*m
    tp=lambda x:353.4+(x-617)*.458; bt=lambda x:365.4+(x-615)*.262; q=np.maximum(x,620.); v=(y-tp(x))/(bt(x)-tp(x)); Ys=np.where(x<620,tp(q)+v*(bt(q)-tp(q)),y)   # the shaft, carried on behind his hand
    m=np.where(x<620,(np.clip((v+.14)*8,0,1)*np.clip((1.06-v)*8,0,1)),g(sm,x,y)[...,0])[...,None]; r=r*(1-m)+g(s,q,Ys)*m
    dn=lambda A:A.reshape(y1-y0,SS,x1-x0,SS,-1).mean((1,3)); r=dn(r); x=dn(x)[...,0]; y=dn(y)[...,0]; dx=dn(dx)[...,0]; dy=dn(dy)[...,0]; ly=dn(ly)[...,0]
    R=np.hypot(dx,dy); reach=np.clip((46.5-R)/2,0,1); hx=np.interp(h,[25,28.8,31],[618.6,617.0,613.6]); edge=np.where(y<ly,hx+.3,np.minimum(hx,616.6)-np.clip((y-370)*.5,0,4)); w=np.clip((x-edge)/1.6,0,1)*reach
    inside=(np.abs(g(plate,x,y)-r).max(2)>2)|(g(hull.astype(np.float32),x,y)[...,0]>.02)
    w=w*np.asarray(Image.fromarray((inside*255).astype('uint8')).filter(ImageFilter.MaxFilter(3)).filter(ImageFilter.GaussianBlur(.6))).astype(np.float32)/255*min(1,deg/3)
    Bk=f[y0:y1,x0:x1]; ref=(g(hull.astype(np.float32),x,y)[...,0]<.01)&(R<34)&(x>640); gain=np.median(Bk[ref],0)/np.maximum(np.median(g(plate,x,y)[ref],0),1); f[y0:y1,x0:x1]=Bk*(1-w[...,None])+r*gain*w[...,None]
def init(d): global D,P,Z; D=d; P=parts(); z=np.load(MOT); Z=(z['f'],z['g'])
def frame(n):
    f=arr(f'{BASE}/{n:03d}.png'); k=raw_at(n); h=his(n)
    if n>0:
        i=min(int(h),K[-1]); im=mid(load(RAW,i),load(RAW,i+1),Z[0][i-K[0]],Z[1][i-K[0]],h-i); s0,a0,b0=T(D,h); s1,a1,b1=T(D,k); q=s0/s1
        L=np.zeros((H,W,3),np.uint8); L[:,:LW]=im.clip(0,255); L[:,LW:]=L[:,LW-1:LW]
        L=np.asarray(Image.fromarray(L).transform((W,H),Image.AFFINE,(q,0,a0-q*a1+.5*(q-1),0,q,b0-q*b1+.5*(q-1)),Image.BICUBIC)).astype(np.float32)
        y,x=np.mgrid[0:H,0:W]; edge=np.interp(y[:,0],[0,430,480,560,716],[684,684,590,532,520])[:,None]; w=np.clip((edge-x)/8+.5,0,1)[...,None]; f=f*(1-w)+L*w
    d=turned(h)
    if d>0: lock(f,D,k,d,P,h)
    Image.fromarray(f.clip(0,255).astype('uint8')).save(f'{OUT}/{n:03d}.png')
if __name__=='__main__':
    os.makedirs(OUT,exist_ok=True); fs=[int(v) for v in sys.argv[6].split(',')] if len(sys.argv)>6 else range(121)
    with ProcessPoolExecutor(6,initializer=init,initargs=(doors(),)) as p: list(p.map(frame,fs))
