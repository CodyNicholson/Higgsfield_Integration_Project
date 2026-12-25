"""Shot 2, made from the still: both men slide down their ropes, stop and hang while the searchlight passes under them.
python3 slide.py <still> <out folder> [frame,...]"""
import sys,os,numpy as np
from PIL import Image,ImageDraw,ImageFilter
from concurrent.futures import ProcessPoolExecutor
ST,OUT=sys.argv[1:3]; W,H=1376,768; N=97; D=140
st=np.asarray(Image.open(ST).convert('RGB')).astype(np.float32)
def poly(*ps,cut=(),blur=.8):
    q=Image.new('L',(W*2,H*2)); d=ImageDraw.Draw(q)
    for p in ps: d.polygon([(x*2,y*2) for x,y in p],fill=255)
    for p in cut: d.polygon([(x*2,y*2) for x,y in p],fill=0)
    return np.asarray(q.resize((W,H),Image.BOX).filter(ImageFilter.GaussianBlur(blur))).astype(np.float32)/255
FM=[(337,107),(347,101),(358,103),(370,114),(371,126),(361,141),(354,143),(346,172),(350,178),(356,168),(370,159),(385,156),(400,161),(413,175),(420,195),(418,207),(430,217),(444,225),(442,230),(427,229),(430,237),(419,235),(417,243),(421,251),(448,261),(459,274),(465,290),(464,309),(451,331),(439,356),(442,386),(436,391),(425,391),(414,430),(410,440),(411,479),(396,491),(358,504),(353,521),(346,556),(339,566),(330,563),(306,596),(298,613),(291,641),(281,653),(270,658),(263,656),(264,680),(268,719),(263,731),(250,733),(222,729),(222,723),(190,713),(184,712),(172,698),(171,685),(180,678),(192,645),(198,601),(193,560),(189,530),(188,505),(192,490),(204,474),(250,446),(263,424),(278,350),(290,303),(295,301),(282,282),(262,245),(249,215),(251,205),(262,190),(261,180),(276,167),(286,164),(300,147),(306,139),(325,122)]
FMCUT=[[(329,160),(343,152),(336,174),(322,180),(314,195),(318,178)],[(298,315),(290,372),(299,385),(298,408),(295,420),(272,432),(284,375)],[(264,522),(272,535),(270,555),(262,572),(262,545)],[(212,625),(213,675),(198,690),(203,650)]]
COIL=[(408,380),(416,377),(429,391),(430,412),(434,440),(438,455),(448,480),(463,512),(467,535),(464,556),(452,564),(440,563),(425,551),(413,530),(408,500),(407,440)]
COILIN=[(420,470),(432,466),(446,495),(454,520),(453,540),(445,547),(434,543),(424,525),(419,500)]
MO=[(650,167),(655,154),(662,148),(680,147),(689,157),(691,172),(685,180),(687,199),(700,199),(711,204),(720,216),(724,203),(730,205),(746,225),(755,243),(748,248),(779,273),(777,285),(791,305),(802,325),(796,346),(776,366),(757,379),(756,405),(763,425),(776,440),(796,462),(801,490),(816,520),(851,580),(868,620),(864,628),(836,641),(837,650),(853,700),(863,730),(873,741),(881,758),(881,768),(779,768),(775,740),(777,711),(770,719),(757,719),(741,706),(730,691),(681,701),(680,600),(676,582),(664,612),(641,670),(628,696),(610,686),(550,656),(539,646),(518,602),(525,594),(595,524),(591,515),(593,505),(599,480),(609,455),(621,440),(617,425),(609,390),(597,350),(590,335),(589,300),(592,270),(599,245),(614,222),(608,218),(614,200),(629,180),(631,174)]
MOCUT=[[(645,255),(648,262),(653,285),(650,296),(641,298),(638,280)],[(824,665),(828,665),(842,720),(836,726),(823,722)]]
FMH=[[(337,107),(347,101),(358,103),(370,114),(371,126),(361,141),(354,143),(346,146),(338,150),(325,160),(305,148),(306,139),(325,122)],[(317,196),(318,183),(325,173),(338,171),(349,180),(352,195),(352,210),(342,218),(328,212)]]
MOH=[[(650,167),(655,154),(662,148),(680,147),(689,157),(691,172),(685,180),(680,178),(676,190),(668,198),(655,185)],[(674,212),(680,206),(700,199),(711,204),(725,235),(728,250),(715,255),(700,248),(692,245),(686,243),(678,228)]]
YS=np.arange(H,dtype=np.float32); XS=np.arange(W,dtype=np.float32)
RP=[np.interp(YS,*zip(*p)) for p in ([(0,373),(100,354.5),(160,342),(225,321),(300,302),(400,271),(500,243),(600,212),(700,185),(768,163)],[(0,634),(130,665),(190,681),(275,707),(300,717),(400,750),(500,781),(600,811),(700,843),(768,864)])]
def sample(a,x,y):   # bilinear, a is HxWxC, outside is empty
    x0=np.floor(x).astype(int); y0=np.floor(y).astype(int); fx=(x-x0)[...,None]; fy=(y-y0)[...,None]; ok=((x0>=0)&(x0<W-1)&(y0>=0)&(y0<H-1))[...,None]
    x0=x0.clip(0,W-2); y0=y0.clip(0,H-2)
    return ((a[y0,x0]*(1-fx)+a[y0,x0+1]*fx)*(1-fy)+(a[y0+1,x0]*(1-fx)+a[y0+1,x0+1]*fx)*fy)*ok
# the ropes, whole, with the parts behind the hands filled from clean rope lower down
def rope(k):
    p=RP[k]; y=YS.copy(); lo,hi=((99,318),(140,292))[k]; b=(y>=lo)&(y<hi); y[b]+=hi-lo; b=y>705; y[b]-=60
    X=XS[None]-p[:,None]; col=sample(st,np.interp(y,YS,p)[:,None]+X,np.repeat(y[:,None],W,1)); a=np.clip(7.3-np.abs(X),0,1)
    return np.dstack([col*a[...,None],a])
ROPES=[rope(0),rope(1)]
bm=[poly(FM,cut=FMCUT),poly(MO,cut=MOCUT)]; co=poly(COIL,cut=[COILIN]); bm[0]=np.maximum(bm[0],co)
SPR=[np.dstack([st*m[...,None],m]) for m in bm]; HAND=[np.dstack([st*m[...,None],m]) for m in (poly(*FMH),poly(*MOH))]
def plate():
    m=np.maximum(poly(FM,COIL,[(148,745),(190,745),(190,768),(148,768)],blur=0),poly(MO,blur=0))
    for p in RP: m=np.maximum(m,(np.abs(XS[None]-p[:,None])<10)*1.)
    m=np.asarray(Image.fromarray((m*255).astype('uint8')).filter(ImageFilter.MaxFilter(9)))>10; o=st.copy()
    for y in range(H):   # each gap is filled by mirroring the picture on both sides of it
        r=m[y]; e=np.flatnonzero(np.diff(np.r_[0,r.astype(int),0])); runs=list(zip(e[::2],e[1::2]))
        for j,(a,b) in enumerate(runs):
            L0=runs[j-1][1] if j else 0; R1=runs[j+1][0] if j+1<len(runs) else W; i=np.arange(b-a); nl=a-L0; nr=R1-b
            tri=lambda v,n:np.where((v//n)%2==0,v%n,n-1-v%n)
            wL=1-i/max(1,b-a-1); wL=np.clip((wL-.5)*2.2+.5,0,1)
            if nl<25: wL=wL*0
            if nr<25: wL=wL*0+1
            o[y,a:b]=st[y,a-1-tri(i,max(nl,1))]*wL[:,None]+st[y,(b+tri(i[::-1],max(nr,1))).clip(0,W-1)]*(1-wL[:,None])
    sm=np.asarray(Image.fromarray(o.clip(0,255).astype('uint8')).filter(ImageFilter.GaussianBlur(1.2))).astype(np.float32); mm=np.asarray(Image.fromarray((m*255).astype('uint8')).filter(ImageFilter.GaussianBlur(2))).astype(np.float32)[...,None]/255
    o=o*(1-mm)+sm*mm
    # take the painted beam out (mirror the clouds beside it), so the moving one can replace it
    e=np.interp(YS,[250,768],[150,78])[:,None]; q=sample(o,np.repeat(2*e-XS[None],1,0).clip(0,W-2),np.repeat(np.minimum(YS,H-2)[:,None],W,1)); w=(np.clip((e-XS[None])/14,0,1)*np.clip((YS[:,None]-238)/22,0,1))[...,None]; u=np.clip((YS[:,None]-505)/14,0,1)[...,None]; q=q*(1-u)+np.roll(o,-890,1)*u; o=o*(1-w)+q*w
    # the mirrored cloud between the men looks too even: use a real one from further right
    w=(np.clip((XS[None]-478)/26,0,1)*np.clip((712-XS[None])/26,0,1)*np.clip((YS[:,None]-203)/12,0,1)*np.clip((352-YS[:,None])/16,0,1))[...,None]; q=np.roll(o,-335,1); o=o*(1-w)+q*w
    # and any amber left at the edges of the men
    e=np.clip(o[...,0]-.8*o[...,2],0,None)*np.clip((YS[:,None]-430)/20,0,1); w=np.asarray(Image.fromarray(np.clip(e*6,0,255).astype('uint8')).filter(ImageFilter.GaussianBlur(3))).astype(np.float32)[...,None]/255
    return o*(1-w)+o.mean(2,keepdims=True)*np.array([.74,.95,1.2],np.float32)*w
PLATE=plate()
def frame(k):
    out=0; subs=3 if k<36 else 1
    for s in range(subs): out=out+one((k+s/subs*.6)/24)/subs
    z=1+.05*(k/N); cw,ch=W/z,H/z; x0,y0=(W-cw)*.42,(H-ch)*.45
    im=Image.fromarray(out.clip(0,255).astype('uint8')).resize((1284,716),Image.LANCZOS,box=(x0,y0,x0+cw,y0+ch)); im.save(f'{OUT}/{k:03d}.png')
def one(t):
    # clouds: the far sea drifts, faster nearer to us
    dr=np.where(YS>498,(YS-498)/270*9*t,0)[:,None]; pl=sample(PLATE,np.clip(XS[None]-dr,0,W-2),np.repeat(np.minimum(YS,H-2)[:,None],W,1))
    # searchlight, low, left to right
    ang=np.deg2rad(-58+116*(t/4.05)**1.05); bx,by=600.,1010.; dx=XS[None]-bx; dy=by-YS[:,None]; al=dx*np.sin(ang)+dy*np.cos(ang); ac=dx*np.cos(ang)-dy*np.sin(ang)
    wd=20+np.maximum(al,0)*.075; b=np.exp(-(np.abs(ac)/wd)**3)*(al>0)*np.clip((YS[:,None]-330)/300,0,1)**.8*np.clip(1.15-al/1500,0,1)
    pl=pl+b[...,None]*(np.array([150,98,30],np.float32)*.42+pl*np.array([.85,.45,.0],np.float32))
    A=5*np.exp(-t*.12)*np.sin(2*np.pi*(t/3.1)+.4); sh=A*np.clip((YS-60)/700,0,None)[:,None]
    f=pl
    for r in ROPES:
        q=sample(r,XS[None]-sh,np.repeat(np.minimum(YS,H-1.01)[:,None],W,1)); f=f*(1-q[...,3:])+q[...,:3]
    for j in (1,0):
        T=(1.36,1.5)[j]; u=min(t/T,1); d=D*(1-(1-u)**1.7); s=max(t-T,0); d+=(5*np.exp(-s*4)*np.sin(s*13) if s else 0)+(1.2*np.sin(s*1.9) if s else 0)
        y=np.repeat((YS-d)[:,None],W,1); yh=(160,200)[j]; ox=np.interp(yh+d,YS,RP[j])-np.interp(yh,YS,RP[j])
        amp=(7*(1-u)+2.2); wv=amp*np.clip((y-470)/230,0,1.2)*np.sin(2*np.pi*(t*1.15-y/330+j*.4)); x=XS[None]-ox-sh-wv
        q=sample(SPR[j],x,y); f=f*(1-q[...,3:])+q[...,:3]
        r=sample(ROPES[j],XS[None]-sh,np.repeat(np.minimum(YS,H-1.01)[:,None],W,1)); r=r*((YS[:,None]>95+d*.0)[...,None]); f=f*(1-r[...,3:])+r[...,:3]
        q=sample(HAND[j],x,y); f=f*(1-q[...,3:])+q[...,:3]
    return f
if __name__=='__main__':
    os.makedirs(OUT,exist_ok=True); fs=[int(v) for v in sys.argv[3].split(',')] if len(sys.argv)>3 else range(N)
    Image.fromarray(PLATE.clip(0,255).astype('uint8')).save(OUT+'_plate.png')
    with ProcessPoolExecutor(5) as p: list(p.map(frame,fs))
