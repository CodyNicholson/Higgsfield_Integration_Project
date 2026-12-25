"""Shot 3: the clip gave the First Mate long coat tails. Paints them out with the bare stone from the clip's first frame, so his jacket stays short.
python3 fix.py <folder of shot_03_raw.mp4 frames> <out folder> [frame,frame,...]"""
import sys,os,numpy as np
from PIL import Image,ImageDraw,ImageFilter
from concurrent.futures import ProcessPoolExecutor
SRC,OUT=[a.rstrip('/')+'/' for a in sys.argv[1:3]]; X,Y=120,360
rd=lambda k:Image.open(f'{SRC}{k:03d}.png').convert('RGB')
plate=np.asarray(rd(0)).astype(np.float32); g=lambda k:np.asarray(rd(k).convert('L')).astype(np.float32); G=g(30)
def track(a,b,r=(34,16)):   # how far the box b of frame 30 has moved
    x0,y0,x1,y1=b[0]+X,b[1]+Y,b[2]+X,b[3]+Y; t=G[y0:y1,x0:x1]; t=(t-t.mean())/t.std(); best=(-9,0,0)
    for dy in range(-r[1],r[1]+1):
        for dx in range(-r[0],r[0]+1):
            v=a[y0+dy:y1+dy,x0+dx:x1+dx]; s=((v-v.mean())/(v.std()+1e-3)*t).mean()
            if s>best[0]: best=(s,dx,dy)
    return best[1:]
def cam(a,b,r=22):   # how far the ground at the side has moved since frame 0
    x0,y0,x1,y1=b; t=G0[y0:y1,x0:x1]; t=(t-t.mean())/t.std(); best=(-9,0,0)
    for dy in range(-r,r+1):
        for dx in range(-r,r+1):
            if x0+dx<0 or x1+dx>1284 or y1+dy>716: continue
            v=a[y0+dy:y1+dy,x0+dx:x1+dx]; q=((v-v.mean())/(v.std()+1e-3)*t).mean()
            if q>best[0]: best=(q,dx,dy)
    return best
G0=g(0)
def drift(k): a=g(k); return cam(a,(30,390,120,475)),cam(a,(1130,500,1250,640))
def moved(pic,l,r):   # the plate, shifted by l at the left and r at the right
    y,x=np.mgrid[0:716,0:1284].astype(np.float32); u=np.clip((x-75)/1115,0,1); x-=l[0]+(r[0]-l[0])*u; y-=l[1]+(r[1]-l[1])*u
    x=x.clip(0,1282); y=y.clip(0,714); xi=x.astype(int); yi=y.astype(int); fx=(x-xi)[...,None]; fy=(y-yi)[...,None]
    return (pic[yi,xi]*(1-fx)+pic[yi,xi+1]*fx)*(1-fy)+(pic[yi+1,xi]*(1-fx)+pic[yi+1,xi+1]*fx)*fy
def badge():   # the clip put a small gold badge on Morrow's hat: follow it back from the end
    t=g(118)[150:182,944:968]; t=(t-t.mean())/t.std(); x,y=944,150; P={}
    for k in range(120,30,-1):
        a=g(k); best=(-9,0,0)
        for dy in range(-5,6):
            for dx in range(-7,8):
                v=a[y+dy:y+dy+32,x+dx:x+dx+24]; q=((v-v.mean())/(v.std()+1e-3)*t).mean()
                if q>best[0]: best=(q,dx,dy)
        x+=best[1]; y+=best[2]; P[k]=(x,y,best[0]); n=g(k)[y:y+32,x:x+24]; t=.6*t+.4*(n-n.mean())/n.std()
    return P
BADGE=badge()
LEFT=[(116,95),(118,112),(127,138),(140,152),(150,158),(151,200),(150,222),(146,240),(128,254),(108,272),(100,282)]   # his shin and boot, frame 30
RIGHT=[(497,62),(496,84),(484,108),(474,127),(462,143),(463,160),(474,186),(486,214),(488,234),(486,258),(476,278)]                    # sleeve and knee
MID=rd(75); MID=np.asarray(MID).astype(np.float32)   # a frame with bare stone between his legs
def work(a_):
    k,dl,dr,ml,mr=a_; plate_=moved(plate,dl,dr); mid=moved(MID,ml,mr)
    im=np.asarray(rd(k)).astype(np.float32); a=g(k); l=track(a,(118,92,205,148)); r=track(a,(398,188,462,248)); q=Image.new('L',(1284*2,716*2)); d=ImageDraw.Draw(q)
    P=lambda p,o:[((x+o[0]+X)*2,(y+o[1]+Y)*2) for x,y in p]
    d.polygon(P(LEFT,l)+P([(-40,300),(-40,95)],(0,0)),fill=255); d.polygon(P(RIGHT,r)+P([(565,282),(571,215),(577,120),(570,62)],(0,0)),fill=255)
    m=np.asarray(q.resize((1284,716),Image.BOX).filter(ImageFilter.GaussianBlur(1.1))).astype(np.float32)[...,None]/255*min(k/2,1)
    xx=np.arange(1284,dtype=np.float32)[None,:,None]; m=m*np.where(xx<500,np.clip((xx-90)/45,0,1),np.clip((697-xx)/14,0,1))   # soft outer edges
    z=im*(1-m)+plate_*m; q=Image.new('L',(1284*2,716*2)); hem=[(300,148),(262,157),(232,152)]
    ImageDraw.Draw(q).polygon(P([(209,150),(208,172),(206,218)],(max(l[0],-9),l[1]))+P([(352,222),(354,196),(346,172),(333,147)],r)+P(hem,(0,l[1]*.5)),fill=255)
    m=np.asarray(q.resize((1284,716),Image.BOX).filter(ImageFilter.GaussianBlur(1.1))).astype(np.float32)[...,None]/255*min(max((k-15)/7,0),1); z=z*(1-m)+mid*m
    if k in BADGE:
        x,y,_=BADGE[k]; yy,xx2=np.mgrid[0:716,0:1284]; e=np.clip(1.6-np.hypot((xx2-x-12)/7.5,(yy-y-15)/12.5)*1.25,0,1)[...,None]
        L=z[:,x-1:x+2].mean(1)[:,None]; Q=z[:,x+22:x+25].mean(1)[:,None]; u=np.clip((np.arange(1284)-x)/24,0,1)[None,:,None]; z=z*(1-e)+np.minimum(L*(1-u)+Q*u,60)*e
    Z=1.15; Image.fromarray(z.clip(0,255).astype('uint8')).resize((1284,716),Image.LANCZOS,box=(1284*(1-1/Z)*.42,716*(1-1/Z),1284*(1-1/Z)*.42+1284/Z,716)).filter(ImageFilter.UnsharpMask(1.2,45,2)).save(f'{OUT}{k:03d}.png'); return k,l,r
if __name__=='__main__':
    os.makedirs(OUT,exist_ok=True); fs=[int(v) for v in sys.argv[3].split(',')] if len(sys.argv)>3 else range(121)
    with ProcessPoolExecutor(6) as p: 
        ks=list(range(0,121,6)); D=list(p.map(drift,ks)); print('badge',{k:(v[0],v[1],round(float(v[2]),2)) for k,v in BADGE.items() if k%15==0}); C=[]
        for j in (0,1):
            for c in (1,2):
                v=np.array([d[j][c] for d in D],float); w=np.array([d[j][0] for d in D])>.5; w[0]=True; f=np.polyfit(np.array(ks)[w],v[w],3); f=np.polyfit(np.array(ks)[w],np.where(abs(np.polyval(f,np.array(ks)[w])-v[w])<4,v[w],np.polyval(f,np.array(ks)[w])),3); C.append(lambda k,f=f:float(np.polyval(f,k)))
        at=lambda k:((C[0](k),C[1](k)),(C[2](k),C[3](k))); m=at(75); sub=lambda a,b:(a[0]-b[0],a[1]-b[1])
        R=list(p.map(work,[(k,*at(k),sub(at(k)[0],m[0]),sub(at(k)[1],m[1])) for k in fs]))
    
