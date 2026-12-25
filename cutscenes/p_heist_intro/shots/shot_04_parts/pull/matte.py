import sys,numpy as np
from PIL import Image,ImageFilter,ImageDraw
from concurrent.futures import ProcessPoolExecutor
S=sys.argv[1]; W,H=1376,768
raw=lambda k:np.asarray(Image.open(f'{S}/raw/{k:03d}.png').convert('RGB').resize((W,H),Image.LANCZOS)).astype(np.float32)
bl=lambda a,r:np.asarray(Image.fromarray((a*255).clip(0,255).astype('uint8')).filter(ImageFilter.GaussianBlur(r))).astype(np.float32)/255
def grow(a,n): return np.asarray(Image.fromarray((a*255).astype('uint8')).filter(ImageFilter.MaxFilter(n))).astype(np.float32)/255
def plate():
    z=np.load(S+'/masks.npz'); b=np.asarray(Image.open(S+'/bgfull.png').convert('RGB')).astype(np.float32)
    early=np.median([raw(k) for k in (2,8,14,20)],0); late=np.median([raw(k) for k in (90,100,110,119)],0)
    cg=bl(grow((z['grab']>.05)*1.,31),5)[...,None]; ce=bl(grow((z['end']>.05)*1.,31),5)[...,None]
    fr=(ce[...,0]<.02)&(np.mgrid[:H,:W][1]<820); rt=np.median(late[fr]/np.maximum(b[fr],5),0); print('ratio',rt)
    p=b*rt; p=p*cg+early*(1-cg); return p*ce+late*(1-ce)
def matte(k,P):
    d=raw(k)-P; m=np.abs(d).max(2); m=np.asarray(Image.fromarray(m.clip(0,255).astype('uint8')).filter(ImageFilter.MedianFilter(5))).astype(np.float32)
    m=(m>13)*1.
    c=grow(m,9); c=1-grow(1-c,9)              # close gaps
    c=1-grow(1-c,5); c=grow(c,5)              # drop specks
    # fill holes: anything not reached from outside
    q=Image.fromarray((c*255).astype('uint8')).convert('L'); q=np.pad(np.asarray(q),1); q[-1]=0; I=Image.fromarray(q).copy(); ImageDraw.floodfill(I,(0,0),128); r=np.asarray(I)[1:-1,1:-1]
    return np.where(r==128,0,1).astype(np.float32)
if __name__=='__main__':
    P=plate(); np.save(S+'/P.npy',P); Image.fromarray(P.clip(0,255).astype('uint8')).save(S+'/P.png')
    o=Image.new('RGB',(4*480,3*268)); 
    for i,k in enumerate((0,32,38,42,44,46,48,50,54,60,90)):
        v=raw(k); m=matte(k,P)[...,None]; v=v*m+np.array([255,0,255.])*(1-m); o.paste(Image.fromarray(v.clip(0,255).astype('uint8')).resize((480,268)),(i%4*480,i//4*268))
    o.paste(Image.open(S+'/P.png').resize((480,268)),(3*480,2*268)); o.save(S+'/m.jpg',quality=90)
