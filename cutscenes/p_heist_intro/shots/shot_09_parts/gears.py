"""Shot 9: the clip melts its gears after about 2 seconds. This keeps the first 52 frames, slowed to fill the shot, and turns the drawn gears as solid wheels.
Teeth and spokes turn; the light on them and the axles stay put. gears.json holds each gear's centre, size and tooth count.
python3 gears.py <frames of shot_09_raw.mp4> <slowed frames> <out folder> [frame,...]
The slowed frames come from the raw frames (numbered from 000) with this ffmpeg filter:
trim=end_frame=55,setpts='if(lt(N,12),N,if(lt(N,38),12+(N-12)*48/26,60+(N-38)*60/14))/24/TB',minterpolate=fps=24:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:vsbmc=1:scd=none"""
import sys,os,json,numpy as np
from PIL import Image,ImageFilter
from concurrent.futures import ProcessPoolExecutor
RAW,BASE,OUT=[a.rstrip('/')+'/' for a in sys.argv[1:4]]; HERE=os.path.dirname(os.path.abspath(__file__)); W,H=1284,716
START=66            # the key has turned: lock_turn.wav plays here
raw_at=lambda n:n if n<12 else 12+(n-12)*26/48 if n<60 else 38+(n-60)*14/60
GE=json.load(open(HERE+'/gears.json')); GE['C']=[[564.0,297.0,36.5,37.0,-.12],16]
arr=lambda f:np.asarray(Image.open(f).convert('RGB')).astype(np.float32)
P=arr(RAW+'044.png'); P0=arr(RAW+'000.png')
def samp(a,x,y):
    x=np.clip(x,0,W-1.01);y=np.clip(y,0,H-1.01);xi=x.astype(int);yi=y.astype(int);fx=(x-xi)[...,None];fy=(y-yi)[...,None]
    return (a[yi,xi]*(1-fx)+a[yi,xi+1]*fx)*(1-fy)+(a[yi+1,xi]*(1-fx)+a[yi+1,xi+1]*fx)*fy
# where the door is in raw frame k, as scale and shift from frame 0
BX=[(600,350,680,430),(820,40,920,130),(1080,200,1150,400),(700,40,780,100),(930,60,990,130)]
G0=P0.mean(2)
def door(k):
    a=arr(RAW+f'{k:03d}.png').mean(2); s=1+.046*k/52; A=[];b=[]
    for x0,y0,x1,y1 in BX:
        cx,cy=(x0+x1)/2,(y0+y1)/2; px,py=round(s*cx-29.4*k/52*1.0-cx),round(s*cy-13.1*k/52-cy); t=G0[y0:y1:2,x0:x1:2]; t=(t-t.mean())/t.std(); best=(-9,0,0)
        for dy in range(py-7,py+8):
            for dx in range(px-7,px+8):
                if y0+dy<0 or x1+dx>W: continue
                v=a[y0+dy:y1+dy:2,x0+dx:x1+dx:2]; q=((v-v.mean())/(v.std()+1e-3)*t).mean()
                if q>best[0]: best=(q,dx,dy)
        if best[0]>.7: A+=[[cx,1,0],[cy,0,1]]; b+=[cx+best[1],cy+best[2]]
    return np.linalg.lstsq(np.array(A),np.array(b),rcond=None)[0]
KS=list(range(36,53,2)); DF=None
def setup():
    d=np.array([door(k) for k in KS]); return [np.polyfit(np.array(KS)-44,d[:,i],2) for i in range(3)]
def T(k): return [np.polyval(f,k-44) for f in DF]
def shape(n): (cx,cy,rx,ry,sh),N=GE[n]; c=np.array([[rx*rx,sh*rx*ry],[sh*rx*ry,ry*ry]]); w,v=np.linalg.eigh(c); return cx,cy,v@np.diag(np.sqrt(w))@v.T,N
hub=lambda x,y:y>np.interp(x,[560,577,600,624,645,667,691,707,721,735],[352,326,305,290,284.4,285.6,293,303,319,345])-1.8
bar=lambda x,y:(y<312)&(x>742-(y-250)*.8-4)&(x<742-(y-250)*.8+33)
over=lambda n,x,y,g=1.11:(lambda q:np.hypot(*np.tensordot(np.linalg.inv(q[2]),np.stack([x-q[0],y-q[1]]),1))<g)(shape(n))
HID={'A':lambda x,y:hub(x,y)|bar(x,y),'B':bar,'C':lambda x,y:hub(x,y)|(y>272+(x-515)*.62)|over('A',x,y),'D':lambda x,y:over('E',x,y),'F':lambda x,y:x<0,'E':lambda x,y:x<0,
     'G':lambda x,y:over('E',x,y)|((x<673)&(y>612)&(y<630)),'H':lambda x,y:over('E',x,y)}
ALSO={'A':lambda x,y:hub(x,y+7)|bar(x-4,y)|bar(x+5,y)|(over('C',x,y,1.1)&~over('A',x,y,1.0)),'E':lambda x,y:(x>638)&(x<661)&(y<549),'F':lambda x,y:(y>556)&(x>700)}   # odd backgrounds, not to be carried round
BEST={'B':(168,232),'C':(222,300),'H':(130,222),'D':(170,262)}   # the clearest teeth, in degrees clockwise from the right; the rest are copies
RIN={'A':.42,'B':.8,'C':.8,'D':.82,'E':.83,'F':.82,'G':.82,'H':.82}
NT=1440; RR=np.arange(.36,1.26,.01)
TIP={'A':1.075}; BG={'A':1.14}   # where the teeth end, and where the clean background starts
def smooth(a,deg):
    w=np.exp(-.5*(np.minimum(np.arange(NT),NT-np.arange(NT))/(deg*NT/360))**2); return np.real(np.fft.ifft(np.fft.fft(a,axis=0)*np.fft.fft(w)[:,None,None],axis=0))/w.sum()
def rep(d,h,step):   # every tooth as its nearest visible twin would draw it
    o=d.copy(); left=np.ones_like(h)
    for j in sorted(range(1,step),key=lambda j:min(j,step-j)):
        q=round(j*NT/step); ok=left&~np.roll(h,q,0); o[ok]=np.roll(d,q,0)[ok]; left&=~ok
    return o
def texture(n):   # the gear unrolled: angle by radius
    cx,cy,M,N=shape(n); th=np.arange(NT)*2*np.pi/NT; u=np.stack([np.cos(th)[:,None]*RR,np.sin(th)[:,None]*RR]); x,y=np.tensordot(M,u,1); x+=cx; y+=cy
    s,a,b=(1,0,0) if n=='C' else T(44); t=samp(P0 if n=='C' else P,s*x+a,s*y+b); h=HID[n](x,y)
    S0=smooth(t*~h[...,None],22)/np.maximum(smooth((~h[...,None])*1.,22),.02); d=np.clip(t/np.maximum(S0,8),.2,1.4); step=6 if n=='A' else N; out=d.copy()
    if n in ALSO: h=h|ALSO[n](x,y)
    if n in BEST: a0,a1=BEST[n]; deg=np.arange(NT)*360/NT; h=h|(((deg-a0)%360)>(a1-a0))[:,None]
    left=h.copy(); h0=HID[n](x,y)
    for j in sorted(range(1,step),key=lambda j:min(j,step-j)):   # hidden teeth are copies of the nearest ones that show
        q=round(j*NT/step); src=np.roll(d,q,0); ok=left&~np.roll(h,q,0); out[ok]=src[ok]; left&=~ok
    out[left]=1
    w=smooth((~h)[...,None]*1.,1.2)[...,0]; w=np.clip((w-.5)*2,0,1)[...,None]; out=np.where(h[...,None],out,d*w+rep(d,h,step)*(1-w))
    if n=='A':   # spokes run straight out, so carry each one on under the hub's edge
        lo,hi=int(round((.45-RR[0])/.01)),int(round((.79-RR[0])/.01))
        for q in range(NT):
            z=np.flatnonzero(h[q,lo:hi])
            if len(z) and z[0]>8: j=lo+z[0]-2; w=np.clip((hi-np.arange(j,hi))/3,0,1)[:,None]; out[q,j:hi]=out[q,j-3:j].mean(0)*w+out[q,j:hi]*(1-w)
    if n=='A': i=int(round((.45-RR[0])/.01)); out[:,:i]=out[:,i:i+1]   # nothing of the old hub
    i=int(round((BG.get(n,1.19)-RR[0])/.01)); bg=t[:,i:i+3].mean(1,keepdims=True); hb=h0[:,i:i+1]; bg=smooth(bg*~hb[...,None],1.5)/np.maximum(smooth((~hb[...,None])*1.,1.5),.02); sure=smooth((~hb[...,None])*1.,1.5)[...,0]>.3
    return out,S0,np.repeat(bg,len(RR),1),np.repeat(sure[...,None]*1.,len(RR),1)
def draw(f,n,phi,k,tex,ease=1):
    cx,cy,M,N=shape(n); s,a,b=T(k); X,Y=s*cx+a,s*cy+b; R=int(s*max(np.abs(M).sum(1))*1.24)+3; x0,x1,y0,y1=int(X)-R,int(X)+R,int(Y)-R,int(Y)+R
    y,x=np.mgrid[y0:y1,x0:x1].astype(np.float32); x=(x-a)/s; y=(y-b)/s; u=np.tensordot(np.linalg.inv(M),np.stack([x-cx,y-cy]),1); r=np.hypot(*u); th=np.arctan2(u[1],u[0])
    d,S0,bg,sure=tex; ri=((r-RR[0])/.01).clip(0,len(RR)-1.01); i=ri.astype(int); fr=(ri-i)[...,None]
    def pol(A,t): t=(t%(2*np.pi))*NT/(2*np.pi); j=t.astype(int)%NT; ft=(t-np.floor(t))[...,None]; j2=(j+1)%NT; return (A[j,i]*(1-ft)+A[j2,i]*ft)*(1-fr)+(A[j,i+1]*(1-ft)+A[j2,i+1]*ft)*fr
    g=pol(d,th-phi)*pol(S0,th); inner=RIN[n]; tp=TIP.get(n,1.12); e=np.clip((r-tp)/.03,0,1)[...,None]; g=g*(1-e)+pol(bg,th)*e; end=np.where(pol(sure,th)[...,0]>.5,BG.get(n,1.19),tp)
    m=np.clip((r-inner)/.03,0,1)*np.clip((end-r)/.03,0,1)
    if n=='A': m=np.clip((np.hypot((x-661.5)/27.4,(y-230.5)/27.2)-1)/.04,0,1)*np.clip((end-r)/.03,0,1)
    sub=4; vis=0
    for ox in (-.4,.4):
        for oy in (-.4,.4): vis=vis+(~HID[n](x+ox,y+oy))/sub
    m=m*vis*ease; B=f[y0:y1,x0:x1]
    if n=='C':   # his hand is in front of this one
        pic=pol(d,th)*pol(S0,th); hi=pic.copy(); lo=pic.copy()
        for ax in (0,1):
            for q in (-2,-1,1,2): z=np.roll(pic,q,ax); hi=np.maximum(hi,z); lo=np.minimum(lo,z)
        e=np.maximum(B-hi,lo-B).max(2); o=Image.fromarray(((e>26)*255).astype('uint8')).filter(ImageFilter.MedianFilter(3)).filter(ImageFilter.MaxFilter(9)).filter(ImageFilter.MinFilter(5)); m=m*(1-np.asarray(o.filter(ImageFilter.GaussianBlur(1))).astype(np.float32)/255)
    f[y0:y1,x0:x1]=B*(1-m[...,None])+g*m[...,None]
# degrees a second; gears that touch turn opposite ways at speeds set by their teeth
SP={'A':26.}; SP['B']=-26*30/17; SP['C']=-26*30/16; SP['E']=-38.
for n in 'DFGH': SP[n]=38*19/GE[n][1]
def init(df): global DF,TX; DF=df; TX={n:texture(n) for n in GE}
def frame(n):
    f=arr(BASE+f'{n:03d}.png'); k=raw_at(n); t=(n-START)/24
    if t>0:
        go=t-.55*(1-np.exp(-t/.55))   # they start slowly
        for g in 'CBAHDFGE': draw(f,g,np.deg2rad(SP[g]*go),k,TX[g],min(1,t/.25))
        # the runes brighten as it unlocks
        c=np.clip((np.minimum(f[...,1],f[...,2])-f[...,0]-28)/45,0,1)*(f[...,2]>135); y,x=np.mgrid[0:H,0:W]; c=c*((np.hypot((x-690)/470,(y-385)/400)<1)&(np.hypot((x-655)/235,(y-385)/245)>1)); up=np.clip(t/1.4,0,1)
        bl=np.asarray(Image.fromarray((c*255).astype('uint8')).filter(ImageFilter.GaussianBlur(9))).astype(np.float32)[...,None]/255; f=f+up*(c[...,None]*np.array([30,38,34])+bl*np.array([10,62,70]))
    z=(1+.075*n/120)/(1+.046*k/52); z=max(z,1); w,h=W/z,H/z; x0,y0=(W-w)*.5,(H-h)*.5
    Image.fromarray(f.clip(0,255).astype('uint8')).resize((W,H),Image.LANCZOS,box=(x0,y0,x0+w,y0+h)).save(f'{OUT}{n:03d}.png')
if __name__=='__main__':
    os.makedirs(OUT,exist_ok=True); DF=setup(); fs=[int(v) for v in sys.argv[4].split(',')] if len(sys.argv)>4 else range(121)
    with ProcessPoolExecutor(6,initializer=init,initargs=(DF,)) as p: list(p.map(frame,fs))
