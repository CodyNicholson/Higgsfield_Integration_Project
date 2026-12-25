"""Shot 6: keeps the clip up to the moment his eyes go to the musket, then holds him and tips the musket (the clip had him grab it).
python3 tip.py <folder of shot_06_raw.mp4 frames> <empty desk picture> <out folder> [frame,...]"""
import sys,os,math,numpy as np
from PIL import Image,ImageDraw,ImageFilter,ImageChops
SRC,PL,OUT=sys.argv[1:4]; os.makedirs(OUT,exist_ok=True); W,H=1284,716
rd=lambda k:Image.open(f'{SRC}/{k:03d}.png').convert('RGB')
Z=300/512; P=[(984+(x-600)*Z,60+y*Z) for x,y in [(1034,80),(1058,78),(1078,86),(1078,106),(1096,104),(1112,116),(1106,142),(1062,300),(1048,352),(1020,450),(985,620),(988,650),(962,780),(930,880),(952,925),(956,975),(945,1015),(905,1040),(896,1040),(890,1070),(892,1125),(830,1125),(822,1040),(816,1000),(800,965),(770,955),(738,935),(738,905),(785,895),(785,870),(840,868),(860,790),(905,600),(945,420),(1000,240),(1014,150)]]
HOLD,TIP=87,80
BODY=[(984+(x-600)*Z,60+y*Z) for x,y in [(1040,90),(1070,92),(1056,190),(1056,250),(1040,345),(1012,480),(988,600),(980,650),(955,750),(932,830),(922,890),(912,960),(896,1010),(886,1125),(834,1125),(824,1040),(824,1000),(846,935),(852,870),(870,800),(896,700),(923,600),(948,500),(971,400),(996,300),(1018,200)]]
im=rd(TIP); plate=Image.open(PL).convert('RGB').resize((W,H),Image.LANCZOS)
poly=Image.new('L',(W*2,H*2)); ImageDraw.Draw(poly).polygon([(x*2,y*2) for x,y in P],fill=255); poly=poly.resize((W,H),Image.BOX)
d=np.abs(np.asarray(im).astype(float)-np.asarray(plate).astype(float)).max(2)*(np.asarray(poly)>127); m=Image.fromarray(((d>26)*255).astype('uint8'))
m=m.filter(ImageFilter.MaxFilter(7)).filter(ImageFilter.MinFilter(9)).filter(ImageFilter.MaxFilter(3))   # close the holes in the wood
LEFT=[(984+(x-600)*Z,60+y*Z) for x,y in [(866,790),(917,600),(941,500),(965,400),(990,300),(1011,200),(1022,140),(1019,110),(1034,80),(900,80),(700,790)]]   # nothing left of the barrel belongs to it
c=Image.new('L',(W*2,H*2)); ImageDraw.Draw(c).polygon([(x*2,y*2) for x,y in LEFT],fill=255); m=ImageChops.subtract(m,c.resize((W,H),Image.BOX))
b=Image.new('L',(W*2,H*2)); ImageDraw.Draw(b).polygon([(x*2,y*2) for x,y in BODY],fill=255); m=ImageChops.lighter(m,b.resize((W,H),Image.BOX))
mus=m.filter(ImageFilter.GaussianBlur(.7)); hole=poly.filter(ImageFilter.MaxFilter(9)).filter(ImageFilter.GaussianBlur(3))
q=Image.new('L',(W,H)); PIV=(1105,800)
def tip(k):
    f=rd(k if k<HOLD-1 else HOLD)
    if k<TIP: return f
    # match the lamp's flicker in the empty desk to this frame
    a=np.asarray(f).astype(float); p=np.asarray(plate).astype(float); r=(slice(120,400),slice(1010,1130)); p=p*(a[r].mean((0,1))/p[r].mean((0,1)))
    f=Image.composite(Image.fromarray(p.clip(0,255).astype('uint8')),f,hole)
    t=(k-TIP)/16; ang=-13*t**2.2; big=4; n=3 if k>TIP+6 else 1; out=np.zeros((H,W,3))
    for j in range(n):   # a little motion blur
        g=ang-(j/ n)*1.1*t if n>1 else ang
        rot=lambda x:x.rotate(g,Image.BICUBIC,center=PIV)
        out+=np.asarray(Image.composite(rot(im),f,rot(mus))).astype(float)/n
    return Image.fromarray(out.clip(0,255).astype('uint8'))
for k in ([int(v) for v in sys.argv[4].split(',')] if len(sys.argv)>4 else range(97)): tip(k).save(f'{OUT}/{k:03d}.png')
mus.save(OUT+'_mask.png')
