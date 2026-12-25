"""Shot 4 parts, free: a guard-free night plate, the First Mate stepped out (start pose), and two walking guards."""
import pathlib, numpy as np
from PIL import Image, ImageFilter, ImageDraw
D=pathlib.Path(__file__).parent; R=D.parents[3]; ST=D.parents[1]/'stills'; W,H=1376,768
F=np.asarray(Image.open(R/'bible/locations/FramePatrol.png').convert('RGB').resize((W,H),Image.LANCZOS)).astype(float); F=np.roll(F,1,0)
A=np.asarray(Image.open(ST/'shot_04_v1.png').convert('RGB')).astype(float); B=np.asarray(Image.open(ST/'shot_04_reject1.png').convert('RGB')).astype(float)
def im(a,m=None): return Image.fromarray(a.clip(0,255).astype('uint8'),m)
def g(a,s): return np.asarray(im(a).filter(ImageFilter.GaussianBlur(s))).astype(float)
def poly(p,bl=0,size=(W,H),k=3):
    q=Image.new('L',(size[0]*k,size[1]*k)); ImageDraw.Draw(q).polygon([(x*k,y*k) for x,y in p],fill=255); q=q.resize(size,Image.LANCZOS)
    return np.asarray(q.filter(ImageFilter.GaussianBlur(bl)) if bl else q).astype(float)/255
m=np.zeros((H,W),bool); m[20:240,390:560]=1; m[270:470,440:740]=1; m[70:430,290:395]=1; m[80:150,235:360]=1
fb,ab=g(F,2)[m],g(A,2)[m]; X=lambda c:np.concatenate([c,np.full(c.shape[:-1]+(1,),255.)],-1)
C,*_=np.linalg.lstsq(np.vstack([X(fb),np.eye(4)*[600,600,600,0]]),np.vstack([ab,np.eye(4,3)*330]),rcond=None); N=(X(F)@C).clip(0,255)
use=poly([(-9,-9),(395,-9),(408,300),(425,400),(500,440),(585,520),(585,780),(-9,780)],9)[...,None]
plate=A*(1-use)+N*use; im(plate).save(D/'plate.png')
# First Mate cut out of the night plate
fm=[(-5,372),(30,320),(75,268),(150,250),(185,232),(198,238),(196,222),(186,214),(192,168),(203,160),(202,110),(222,80),(262,64),(300,68),(325,62),(352,76),(372,92),(383,122),(366,140),(362,158),(359,180),(364,210),(350,236),(344,252),(334,258),(350,286),(385,300),(400,335),(412,400),(424,460),(440,520),(446,556),(436,578),(442,640),(446,700),(436,768),(-5,768)]
hand=poly([(359,598),(392,600),(400,640),(404,690),(400,724),(372,706),(362,668),(352,640)],2); hand=hand[...,None]; a=poly(fm,.6)*(1-hand[...,0]); im(np.dstack([plate,a*255]),'RGBA').save(D/'first_mate.png')
# guards: solid black with the amber rim they already have
def guard(src,box,keep):
    k=poly(box)>.5; lum=src.max(2); blk=(lum<20)&k; q=im(blk*255.).filter(ImageFilter.MaxFilter(5)).filter(ImageFilter.MinFilter(3)); al=np.asarray(q.filter(ImageFilter.GaussianBlur(.7))).astype(float)
    solid=poly(keep)*255; al=np.maximum(al,solid); c=src.copy(); c[(solid>128)]=np.minimum(c[solid>128],10); return np.dstack([c,al])
g1=guard(A,[(-5,768),(-5,285),(50,250),(90,180),(55,60),(60,30),(195,15),(203,0),(230,0),(236,140),(262,172),(236,185),(236,250),(200,275),(180,300),(210,350),(225,430),(262,458),(385,452),(440,444),(462,480),(455,503),(385,512),(380,528),(215,540),(200,610),(196,690),(228,768)],
 [(0,768),(0,310),(75,268),(98,190),(90,150),(70,60),(205,28),(222,150),(218,200),(200,255),(172,265),(180,330),(205,430),(225,470),(300,470),(380,468),(440,456),(446,485),(384,495),(375,515),(220,525),(200,540),(192,640),(192,700),(215,768)])
im(g1,'RGBA').save(D/'guard_front.png')
lan=np.zeros((H,W,4)); lan[...,:3]=A; la=poly([(410,556),(430,551),(448,556),(450,570),(466,588),(469,680),(464,716),(428,718),(392,716),(386,682),(388,590),(406,572)],.6); lan[...,3]=la*255
q=im(lan,'RGBA'); L=ImageDraw.Draw(q); L.line([(389,600),(396,520),(404,498)],fill=(18,12,8,255),width=3); L.line([(467,600),(461,520),(452,496)],fill=(18,12,8,255),width=3); q.save(D/'lantern.png')
# second guard: the first one without the lantern arm, a musket on his shoulder
b=g1.copy(); keep=poly([(-5,768),(-5,-5),(262,-5),(262,240),(205,330),(222,440),(214,540),(205,640),(214,768)]); b[...,3]*=keep; q=im(b,'RGBA'); L=ImageDraw.Draw(q)
L.line([(196,470),(60,60)],fill=(6,6,8,255),width=15); L.line([(60,60),(38,-6)],fill=(6,6,8,255),width=8); q.save(D/'guard_back.png')
# wall with nobody at the left, for behind the First Mate
def diffuse(a,m,n=1500):
    s=im(a).resize((W//4,H//4),Image.BOX); a4=np.asarray(s).astype(float); m4=np.asarray(im(m*255.).resize((W//4,H//4),Image.BOX))>0; b=a4.copy(); b[m4]=a4[~m4][:].mean(0)
    for _ in range(n):
        p=np.pad(b,((1,1),(1,1),(0,0)),'edge'); b[m4]=((p[:-2,1:-1]+p[2:,1:-1]+p[1:-1,:-2]+p[1:-1,2:])/4)[m4]
    o=a.copy(); o[m]=np.asarray(im(b).resize((W,H),Image.BICUBIC)).astype(float)[m]; return o
mm=np.asarray(im(a*255).filter(ImageFilter.MaxFilter(9)))>5; w=diffuse(plate,mm); ft=np.asarray(im(mm*255.).filter(ImageFilter.GaussianBlur(14))).astype(float)[...,None]/255; w*=1-.16*ft; w[mm]+=np.random.default_rng(1).normal(0,2,(mm.sum(),1)); im(w).save(D/'wall.png')
# Morrow's hanging sleeve painted away, for when his arm is across the First Mate
hang=poly([(417,436),(440,446),(464,448),(486,452),(487,500),(484,545),(470,600),(452,560),(444,530),(432,490)],1.5)[...,None]
r=plate*(1-hang)+np.array([13,22,38.])*hang
r=r*(1-hand)+np.array([20,27,36.])*hand
im(r).save(D/'plate_reach.png')
arm=[(674,452),(682,440),(698,434),(712,440),(719,470),(727,500),(734,522),(745,528),(752,560),(760,586),(770,603),(757,612),(773,638),(770,664),(760,695),(748,688),(745,664),(748,650),(742,640),(736,646),(735,664),(728,668),(722,660),(718,630),(716,626),(710,618),(712,602),(700,592),(694,572),(688,552),(690,540),(684,518),(676,480)]
im(np.dstack([plate,poly(arm,.6)*255]),'RGBA').save(D/'arm.png')
if __name__=='__main__':
    o=Image.new('RGB',(W*2,H*2),(150,60,150)); o.paste(im(plate),(0,0))
    for i,n in enumerate(('first_mate','arm','guard_back')):
        s=Image.open(D/f'{n}.png'); p=((i+1)%2*W,(i+1)//2*H); o.paste(s,p,s)
        pass
    o.resize((1900,1060)).save('/private/tmp/claude-501/s/077935445374/scratchpad/retake/c4.png')
# First Mate with the bit of arm the frame used to crop off, on a canvas 60 px wider at the left
P=60; s=np.asarray(Image.open(D/'first_mate.png')).astype(float); o=np.zeros((H,W+P,4)); o[:,P:]=s; o[:,:P+3,:3]=g(s[...,:3],2)[:,3:4]
ex=[(62,366),(40,408),(28,458),(25,506),(31,540),(33,600),(26,648),(34,700),(50,730),(64,728)]
e=poly(ex+[(66,366)],.6,(W+P,H)); o[:,:P+2,3]=e[:,:P+2]*255; q=im(o,'RGBA'); L=ImageDraw.Draw(q); L.line(ex,fill=(8,9,14,255),width=4,joint='curve'); pass
q.save(D/'first_mate_full.png')

# stonework behind where he stood: painted light, blotchy stone, then inked joints that meet the ones on either side
rng=np.random.default_rng(4); yy,xx=np.mgrid[:H,:W]
lum=np.interp(yy,[0,120,300,520,768],[1.,1.05,.86,.62,.46])*np.interp(xx,[0,200,400,470],[.72,.86,1.05,1.])
stone=np.array([33,50,68.])*lum[...,None]
for s_,k in ((34,7),(12,5),(4,3.2)):
    n=np.asarray(im(rng.uniform(0,255,(H,W))).filter(ImageFilter.GaussianBlur(s_))).astype(float); n=(n-n.mean())/n.std(); stone*=1+n[...,None]*k/100
ink=Image.new('L',(W*2,H*2)); hi=Image.new('L',(W*2,H*2)); I,J=ImageDraw.Draw(ink),ImageDraw.Draw(hi)
def joint(p,w):
    q=[]
    for (x0,y0),(x1,y1) in zip(p,p[1:]):
        for u in np.linspace(0,1,14,endpoint=False): q.append((x0+(x1-x0)*u,y0+(y1-y0)*u))
    q.append(p[-1]); wob=np.convolve(rng.normal(0,1.6,len(q)+4),np.ones(5)/5,'valid'); q=[((x+o)*2,(y+o)*2) for (x,y),o in zip(q,wob)]
    I.line(q,fill=235,width=int(w*2),joint='curve'); J.line([(x+5,y+7) for x,y in q],fill=120,width=4,joint='curve')
joint([(-5,63),(130,67),(280,80),(420,90),(590,100)],3); joint([(-5,228),(130,232),(300,238),(590,250)],3)
joint([(-5,392),(200,396),(590,408)],3); joint([(-5,552),(240,558),(590,568)],3); joint([(-5,704),(590,716)],3)
for x,y0,y1 in ((132,-5,66),(300,82,236),(36,66,229),(180,234,394),(395,242,401),(60,394,553),(290,399,559),(170,557,707),(400,563,711),(80,706,770),(330,710,770)): joint([(x,y0),(x+4,(y0+y1)/2),(x+1,y1)],2.6)
for _ in range(46):
    x,y=rng.uniform(0,440),rng.uniform(0,760); l=rng.uniform(6,26); I.line([(x*2,y*2),((x+l)*2,(y+rng.uniform(-3,3))*2)],fill=150,width=2)
ink,hi=(np.asarray(z.resize((W,H),Image.LANCZOS)).astype(float)[...,None]/255 for z in (ink,hi))
stone=stone*(1+.35*hi)*(1-ink)+np.array([7,10,17.])*ink
low=diffuse(plate,mm,2500); det=stone/np.maximum(g(stone,22),4); fe=np.asarray(im(mm*255.).filter(ImageFilter.GaussianBlur(3))).astype(float)[...,None]/255
im(plate*(1-fe)+np.minimum(low,g(low,30)*1.05)*det*fe).save(D/'wall.png')

# Morrow in parts: body without his near arm, upper arm, and the wall and column behind him
mo=[(511,168),(510,152),(524,131),(560,120),(590,117),(620,107),(655,105),(690,117),(716,140),(729,160),(722,170),(702,186),(692,191),(695,206),(691,225),(683,233),(685,248),(669,263),(662,279),(650,283),(657,290),(690,308),(699,330),(702,380),(707,410),(720,465),(728,500),(736,523),(746,528),(761,585),(772,602),(759,613),(775,640),(772,666),(762,697),(746,690),(744,670),(728,670),(716,660),(712,680),(720,730),(726,768),(484,768),(490,705),(498,650),(470,640),(452,640),(446,575),(470,585),(488,560),(478,520),(489,500),(486,450),(496,400),(497,350),(487,318),(470,298),(498,284),(540,270),(550,240),(553,205),(546,190),(524,181)]
body=poly(mo,.6); im(np.dstack([plate,body*255]),'RGBA').save(D/'morrow.png')
up=[(449,302),(462,295),(478,294),(490,312),(498,345),(498,385),(490,420),(480,452),(446,456),(416,444),(410,408),(421,368),(431,332)]
fade=np.clip((452-yy)/22,0,1)*np.clip((yy-292)/8+.3,0,1); im(np.dstack([plate,poly(up,.6)*fade*255]),'RGBA').save(D/'upper_arm.png')
armf=np.clip((yy-434)/16,0,1); im(np.dstack([plate,poly(arm,.6)*armf*255]),'RGBA').save(D/'forearm.png')
flute=plate[14:92].mean(0); down=np.interp(yy,[0,100,560,768],[1.,.98,.72,.6])[...,None]; col=flute[None]*down+rng.normal(0,1.6,(H,W,1))
behind=np.where((xx<574)[...,None],stone,col); mk=np.asarray(im(np.maximum(body,poly(up))*255).filter(ImageFilter.MaxFilter(9)).filter(ImageFilter.GaussianBlur(3))).astype(float)[...,None]/255
keep=np.clip((yy-590)/40,0,1)[...,None]; pr=np.asarray(Image.open(D/'plate_reach.png')).astype(float); mk=mk*(1-keep)
im(pr*(1-mk)+behind*mk).save(D/'empty.png')
