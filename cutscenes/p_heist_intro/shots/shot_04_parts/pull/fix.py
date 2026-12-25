import sys,numpy as np
from PIL import Image,ImageDraw
S=sys.argv[1]; D='cutscenes/p_heist_intro/stills/'
a=Image.open(D+'shot_04_pulled.png').convert('RGB')
OUT=[(78,768),(118,690),(165,620),(150,590),(158,545),(178,520),(165,470),(136,462),(112,450),(100,478),(52,484),(29,447),(29,404),(12,372),(22,320),(34,286),(110,262),(165,250),(205,232),(192,205),(200,172),(134,146),(150,108),(215,86),(300,80),(357,98),(374,150),(344,178),(342,205),(322,240),(318,258),(380,262),(436,284),(450,250),(500,246),(522,262),(522,240),(560,205),(566,170),(590,140),(640,122),(700,140),(742,182),(735,212),(716,260),(690,300),(676,328),(692,350),(735,366),(770,430),(838,498),(858,550),(842,598),(815,628),(810,650),(790,720),(730,735),(696,700),(676,652),(640,640),(630,694),(612,705),(622,768)]

from PIL import ImageFilter
A=[(1368,862),(1440,885),(1510,935),(1525,1000),(1520,1065),(1490,1085),(1480,1105),(1420,1112),(1385,1130),(1362,1158),(1290,1160),(1262,1090),(1258,1060),(1275,985),(1335,930)]
B=[(803,690),(862,688),(868,830),(845,925),(836,970),(800,975),(777,905),(777,860)]
W,H=1376,768; DX=int(sys.argv[2]); k=4
def pol(p,z=0): 
    q=Image.new('L',(W*k,H*k)); ImageDraw.Draw(q).polygon([(x*k,y*k) for x,y in p],fill=255); return np.asarray(q.resize((W,H),Image.LANCZOS)).astype(float)/255
vw=lambda P:[(x/2,(y+140)/2) for x,y in P]
im=np.asarray(a).astype(float); g=np.asarray(Image.open(D+'shot_04_grab.png').convert('RGB')).astype(float)
# belt chain from the first picture, laid over the plain buckle
def patch(im,src_c,dst_c,ang,sc,poly,bl):
    r=np.radians(ang); c,n=np.cos(r)/sc,np.sin(r)/sc; A_=np.array([[c,n],[-n,c]]); t=np.array(src_c)-A_@np.array(dst_c); M=(A_[0,0],A_[0,1],t[0],A_[1,0],A_[1,1],t[1])
    l=np.asarray(Image.fromarray(g.astype('uint8')).transform((W,H),Image.AFFINE,M,Image.BICUBIC)).astype(float); m=Image.fromarray((pol(poly)*255).astype('uint8')).filter(ImageFilter.GaussianBlur(bl)).transform((W,H),Image.AFFINE,M,Image.BICUBIC)
    m=np.asarray(m).astype(float)[...,None]/255; return im*(1-m)+l*m
im=patch(im,(224,566),(243,588),2,1.0,[(200,543),(248,543),(249,588),(240,600),(243,622),(232,634),(212,636),(200,626),(204,608),(212,600),(200,590)],1.2)
for P in ([(14,168),(108,166),(97,225),(100,262),(112,302),(98,306),(40,284),(12,240)],[(140,292),(200,262),(228,300),(190,330),(135,318)]):
    m=np.asarray(Image.fromarray((pol([(x/3+130,y/3+370) for x,y in P])*255).astype('uint8')).filter(ImageFilter.GaussianBlur(.8))).astype(float)[...,None]/255; im=im*(1-m)+np.minimum(im*np.array([1.62,1.85,2.05]),[205,160,135])*m
K=pol(OUT)*(1-pol(vw(A)))*(1-pol(vw(B))); K=np.asarray(Image.fromarray((K*255).astype('uint8')).filter(ImageFilter.GaussianBlur(.8))).astype(float)/255
# background: this picture where nobody ever stands, the tidy plate elsewhere, matched in colour
src=open(S+'/rough.py').read(); src=src[:src.index('A=scene(')].replace('sys.argv[1]','S'); import os; cw=os.getcwd(); os.chdir('cutscenes/p_heist_intro/shots/shot_04_parts'); ns={'S':S}; exec(src,ns); os.chdir(cw)
b=np.asarray(ns['bg'].convert('RGB')).astype(float)
o0=np.asarray(a).astype(float); Y,X=np.mgrid[:H,:W]
# wall: mirror clean stones over the old shadow, one stone colour
w=b.copy(); w[200:,432:574]=b[200:,864-np.arange(432,574)]; f=np.clip((Y[:,420:574]-190)/40,0,1)[...,None]; b[:,420:574]=b[:,420:574]*(1-f)+w[:,420:574]*f
l=b[:,:574]@np.array([.3,.55,.15]); t=np.array([33,50,68.]); t=t/(t@np.array([.3,.55,.15])); u=np.clip((Y[:,:574]-90)/80,0,1)[...,None]; b[:,:574]=b[:,:574]*(1-.7*u)+(l[...,None]*t)*.7*u
# column: its own clean flutes carried down, with the joint redrawn
rng=np.random.default_rng(2); fl=o0[14:88,576:822].mean(0)[None]; dn=np.interp(np.arange(H),[0,100,560,768],[1.,.98,.80,.68])[:,None,None]; n=np.asarray(Image.fromarray(rng.uniform(0,255,(H,246)).astype('uint8')).filter(ImageFilter.GaussianBlur(5))).astype(float); n=(n-n.mean())/n.std()
c=fl*np.array([1.34,1.22,1.17])*dn*(1+.05*n[...,None]); jy=258+10*((np.arange(246)-60)/186)**2*.8; d_=np.arange(H)[:,None]-jy[None]; c*=(1-.75*np.exp(-(d_/1.6)**2))[...,None]; c*=(1+.35*np.exp(-((d_-5)/2.2)**2))[...,None]
x1=np.where(np.arange(H)<575,821,799); cm=((X>=576)&(X<x1[:,None])).astype(float)[...,None]; full=np.zeros_like(b); full[:,576:822]=c; b=b*(1-cm)+full*cm; np.save(S+'/bg.npy',b)
far=np.asarray(Image.fromarray(((K>.02)*255).astype('uint8')).filter(ImageFilter.MaxFilter(25)).filter(ImageFilter.GaussianBlur(10))).astype(float)[...,None]/255
free=far[...,0]<.02; lo=lambda z:np.asarray(Image.fromarray(z.clip(0,255).astype('uint8')).filter(ImageFilter.GaussianBlur(1))).astype(float)
wl=free.copy(); wl[:,570:]=0; cl=free.copy(); cl[:,:576]=0; cl[:,820:]=0
print('ratio wall',(im[wl].mean(0)/b[wl].mean(0)).round(2),'col',(im[cl].mean(0)/b[cl].mean(0)).round(2))
far[:,:822]=1; bg=im*(1-far)+b*far
q_=(np.clip((X-796)/5,0,1)*np.clip((Y-571)/6,0,1)*(X<823))[...,None]; bg=bg*(1-q_)+np.where(K[...,None]>.02,g,im)*q_
Image.fromarray(bg.clip(0,255).astype('uint8')).save(S+'/bg.png')
sh=lambda z:np.roll(z,-DX,1); K2=sh(K); K2[:,W-DX:]=0; I2=sh(im); fin=bg*(1-K2[...,None])+I2*K2[...,None]
fin=Image.fromarray(fin.clip(0,255).astype('uint8')); fin.save(S+'/fin.png')
# same clean column and wall behind the grab picture
e=open(S+'/end.py').read(); F=eval(e[e.index('F=cut(')+6:e.index(')\nM=cut')]); M=eval(e[e.index('M=cut(')+6:e.index(')\nim=put')])
F=[(x,y) for x,y in F]; kg=np.maximum(pol(F),pol(M)); kg=np.asarray(Image.fromarray((kg*255).astype('uint8')).filter(ImageFilter.MaxFilter(5)).filter(ImageFilter.GaussianBlur(1))).astype(float)[...,None]/255
zone=(X<x1[:,None]).astype(float); zone=zone[...,None]*(1-kg); G2=g*(1-zone)+bg*zone; G2=G2*(X<823)[...,None]+np.where((X>=823)[...,None],g,0); G2=Image.fromarray(G2.clip(0,255).astype('uint8')); G2.save(S+'/grab.png')
o=Image.new('RGB',(W,H*2)); o.paste(fin,(0,0)); o.paste(G2,(0,H)); o.save(S+'/chk.png')

np.savez(S+'/masks.npz',grab=kg[...,0],end=K2,Fp=np.array(F),Mp=np.array(M))
Image.fromarray(b.clip(0,255).astype('uint8')).save(S+'/b.png'); bg_=bg.copy(); Image.fromarray(bg_.clip(0,255).astype('uint8')).save(S+'/bgfull.png')
