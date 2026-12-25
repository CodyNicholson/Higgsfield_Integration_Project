"""Cuts shot 7's stills into an empty floor, the musket and the hand. Free. Then run animate.py."""
import pathlib
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
P=str(pathlib.Path(__file__).parents[2]/'stills')+'/'; T=str(pathlib.Path(__file__).parent)+'/'
W,H=1376,768; rng=np.random.default_rng(1)
A=np.asarray(Image.open(P+'shot_07.png').convert('RGB')).astype(float); E=np.asarray(Image.open(P+'shot_07_end.png').convert('RGB')).astype(float)
def mask(p,holes=(),grow=0,bl=0):
    k=4; im=Image.new('L',(W*k,H*k)); d=ImageDraw.Draw(im); d.polygon([(x*k,y*k) for x,y in p],fill=255)
    for h in holes: d.polygon([(x*k,y*k) for x,y in h],fill=0)
    im=im.resize((W,H),Image.LANCZOS)
    if grow: im=im.filter(ImageFilter.MaxFilter(grow))
    if bl: im=im.filter(ImageFilter.GaussianBlur(bl))
    return np.asarray(im).astype(float)/255
gun=[(258,480),(262,470),(270,466),(340,437),(400,411),(425,397),(462,394),(480,383),(500,357),(520,336),(540,325),(553,321),(550,303),(543,288),(543,283),(549,282),(556,290),(553,281),(560,275),(568,279),(568,290),(586,296),(586,304),(574,309),(566,313),(566,319),(580,314),(592,308),(605,305),(602,295),(605,262),(610,257),(614.5,262),(614.5,292),(622,299),(640,293),(687,277),(686,272),(712,264),(716,269),(862,216),(862,211),(888,203.5),(892,210),(1026,161),(1026,157),(1052,147),(1058,152),(1200,98),(1236,85),(1236,79),(1246,76.5),(1250,81),(1262,78),(1271,88),(1273,102),(1263,107),(1265,117),(1259,122),(1254,121),(1210,138),(1067,189),(1067,194),(1042,203.5),(1038,200),(905,254),(904,259),(880,269),(876,265),(735,321),(733,325),(706,335.5),(702,335),(656,351),(654,358),(613,373),(610.5,390),(604,406),(590,418.5),(568,424),(548,419.5),(539,411),(520,419),(500,434),(440,486),(400,519),(318,583),(308,587),(301,583),(285,537)]
hole=[(573,389.5),(597,377),(599.5,380),(596,392),(588,404),(578,410),(576,409),(570,389)],[(546,402),(557,394),(562,404),(568,412),(560,412.5),(550,407.5)]
hand=[(1078,-2),(1070,30),(1055,48),(1054,65),(1036,67),(1033,90),(1019,160),(1005,198),(1004,219),(994,228),(995,240),(974,262),(948,282),(944,300),(942,318),(932,340),(944,349),(944,362),(957,384),(954,394),(934,399),(933,406),(944,423),(958,428),(972,425),(978,421),(988,426),(1003,428),(1015,419),(1030,421),(1042,417),(1055,419),(1068,411),(1076,390),(1075,365),(1067,351),(1080,349),(1085,335),(1091,318),(1091,300),(1098,286),(1098,275),(1112,271),(1122,259),(1165,221),(1200,186),(1212,172),(1200,154),(1185,137),(1206,110),(1213,76),(1231,55),(1241,30),(1247,-2)]
endgun=[(244,380),(440,366),(530,341),(568,334),(568,298),(655,298),(654,340),(1346,340),(1346,400),(1100,404),(930,412),(612,412),(606,446),(570,452),(526,434),(262,522),(244,500)]
m7=mask(gun,(),13)>.02; me=(mask(endgun,(),3)>.02)|(mask(hand,(),7)>.02)
pl=A.copy(); pl[m7]=E[m7]; hol=m7&me
# upper wall part of the hole: smooth
def diffuse(a,m,n,noise=1.5):
    ys,xs=np.where(m); y0,y1,x0,x1=max(ys.min()-2,0),ys.max()+3,max(xs.min()-2,0),xs.max()+3
    b=a[y0:y1,x0:x1].copy(); k=m[y0:y1,x0:x1]; b[k]=b[~k].mean(0)
    for _ in range(n):
        q=np.pad(b,((1,1),(1,1),(0,0)),'edge'); v=(q[:-2,1:-1]+q[2:,1:-1]+q[1:-1,:-2]+q[1:-1,2:])/4; b[k]=v[k]
    o=a.copy(); o[y0:y1,x0:x1]=b; return o
yy,xx=np.mgrid[:H,:W]
# joint band: carry each row straight across
band=hol&(yy>=348)&(yy<414)
band|=m7&(yy>=356)&(yy<402)&(xx>560)&(xx<640)
for y in range(348,414):
    xs=np.where(band[y])[0]
    if len(xs):
        for s in np.split(xs,np.where(np.diff(xs)>1)[0]+1):
            l,r=max(s[0]-2,0),min(s[-1]+2,W-1); u=((s-l)/(r-l))[:,None]
            R=pl[y,640:660].mean(0) if r<640 else pl[y,r+1:r+4].mean(0); pl[y,s]=(pl[y,l-3:l].mean(0)*(1-u)+R*u)*(1+rng.normal(0,.02,(len(s),1)))
# slab: smooth light, plus the texture of the clean stone to the right
slab=hol&(yy>=414); low=diffuse(pl,slab,5000)
bl=np.asarray(Image.fromarray(pl.clip(0,255).astype('uint8')).filter(ImageFilter.GaussianBlur(14))).astype(float)
tex=np.roll(pl/np.maximum(bl,1),-290,1); tex=np.where(np.roll(slab,-290,1)[...,None],1,tex)
fw=np.clip((np.abs(np.arange(W)-493)-12)/22,0,1)[None,:,None]; tex=1+(tex-1)*fw; pl[slab]=(low*(1+(tex-1)*.8))[slab]
# wall last, so nothing dark leaks in
wall=hol&(yy<348); pl=diffuse(pl,wall,6000); pl[wall]+=rng.normal(0,1.5,(wall.sum(),1))
# take out the painted shadow
def sm(v): return np.stack([np.convolve(np.pad(v[:,c],24,'edge'),np.ones(49)/49,'valid') for c in range(3)],1)
top,bot=sm(np.median(pl[582:588],0)),sm(np.median(pl[628:634],0))
for y in range(588,628):
    u=(y-588)/40; want=top*(1-u)+bot*u; g=np.clip(want/sm(pl[y]),.9,1.9); g[:232]=1; g[1320:]=1; pl[y]*=g
Image.fromarray(pl.clip(0,255).astype('uint8')).save(T+'plate.png')
g=np.dstack([A,mask(gun,hole)*255]); Image.fromarray(g.clip(0,255).astype('uint8'),'RGBA').save(T+'gun.png')
# hand, with the sleeve carried on above the frame
UP=420; hm=mask(hand); ex=np.zeros((H+UP,W+300,4)); ex[UP:,:W,:3]=E; ex[UP:,:W,3]=hm*255
for k in range(1,UP+1):
    r=max(1,k%52 if (k//52)%2==0 else 52-k%52); row=ex[UP+r]; xs=np.where(row[:W,3]>128)[0]; L,R=xs[0]-1,xs[-1]+1
    if r>45: xs=xs[xs>0]
    l2,r2=1078+.42*k,1247+.36*k; X=np.arange(int(l2)-2,min(int(r2)+3,W+300)); s=L+(X-l2)/(r2-l2)*(R-L)
    i=np.clip(s.astype(int),0,W-2); w=(s-i)[:,None]; ex[UP-k,X]=row[i]*(1-w)+row[i+1]*w
Image.fromarray(ex.clip(0,255).astype('uint8'),'RGBA').save(T+'handx.png')
