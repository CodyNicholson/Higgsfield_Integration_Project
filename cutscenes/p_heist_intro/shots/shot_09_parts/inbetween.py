"""Draws smooth in-betweens of two frames by working out how every part moves (dense motion, coarse to fine).
python3 inbetween.py <frames of shot_09_raw.mp4> <out.npz> : motion between raw frames 0..34, left part of the picture"""
import sys,numpy as np
from PIL import Image,ImageFilter
from concurrent.futures import ProcessPoolExecutor
W,H=700,716; K=list(range(0,34))
def load(d,k): return np.asarray(Image.open(f'{d}/{k:03d}.png').convert('RGB').crop((0,0,W,H))).astype(np.float32)
def samp(a,x,y):
    h,w=a.shape[:2]; x=np.clip(x,0,w-1.01);y=np.clip(y,0,h-1.01);i=x.astype(int);j=y.astype(int);fx=(x-i)[...,None];fy=(y-j)[...,None]
    return (a[j,i]*(1-fx)+a[j,i+1]*fx)*(1-fy)+(a[j+1,i]*(1-fx)+a[j+1,i+1]*fx)*fy
def rs(a,w,h): return np.stack([np.asarray(Image.fromarray(a[...,c]).resize((w,h),Image.BILINEAR)) for c in range(a.shape[2])],2)
def med(u):
    p=np.pad(u,2,'edge'); return np.median(np.lib.stride_tricks.sliding_window_view(p,(5,5))[...,::1,::1].reshape(*u.shape,25)[...,::2],-1).astype(np.float32)
def avg(u): p=np.pad(u,1,'edge'); return (p[:-2,1:-1]+p[2:,1:-1]+p[1:-1,:-2]+p[1:-1,2:])/6+(p[:-2,:-2]+p[:-2,2:]+p[2:,:-2]+p[2:,2:])/12
def flow(A,B,box=(330,190,680,560),al=9.):
    x0,y0,x1,y1=box; A=A[y0:y1,x0:x1]; B=B[y0:y1,x0:x1]; bl=lambda a:np.asarray(Image.fromarray(a.astype('uint8')).filter(ImageFilter.GaussianBlur(.8))).astype(np.float32)
    A=bl(A);B=bl(B); h,w=A.shape[:2]; f=None
    for s in (.12,.18,.27,.4,.6,1.):
        ws,hs=int(w*s),int(h*s); a=rs(A,ws,hs); b=rs(B,ws,hs)
        f=np.zeros((hs,ws,2),np.float32) if f is None else rs(f,ws,hs)*np.array([ws/f.shape[1],hs/f.shape[0]],np.float32)
        y,x=np.mgrid[0:hs,0:ws].astype(np.float32); gy,gx=np.gradient(b,axis=(0,1))
        for it in range(6):
            X,Y=x+f[...,0],y+f[...,1]; bw=samp(b,X,Y); Ix=samp(gx,X,Y); Iy=samp(gy,X,Y); r=bw-a; wt=1/np.sqrt((r**2).mean(2)+16)*12
            a11=(Ix*Ix).sum(2)*wt; a22=(Iy*Iy).sum(2)*wt; a12=(Ix*Iy).sum(2)*wt; b1=(Ix*r).sum(2)*wt-a11*f[...,0]-a12*f[...,1]; b2=(Iy*r).sum(2)*wt-a12*f[...,0]-a22*f[...,1]
            q=al**2; D=(a11+q)*(a22+q)-a12**2; u,v=f[...,0],f[...,1]
            for _ in range(30): ub,vb=avg(u)*q-b1,avg(v)*q-b2; u=((a22+q)*ub-a12*vb)/D; v=((a11+q)*vb-a12*ub)/D
            f=np.stack([med(u),med(v)],2)
    out=np.zeros((H,W,2),np.float32); out[y0:y1,x0:x1]=f; return out
def pair(a): d,k=a; A,B=load(d,k),load(d,k+1); return flow(A,B),flow(B,A)
def mid(A,B,f,g,t):   # picture at time t between A and B
    y,x=np.mgrid[0:H,0:W].astype(np.float32); ft,gt=f*t,g*(1-t)
    for _ in range(3): ft=samp(f,x-ft[...,0],y-ft[...,1])*t; gt=samp(g,x-gt[...,0],y-gt[...,1])*(1-t)
    a=samp(A,x-ft[...,0],y-ft[...,1]); b=samp(B,x-gt[...,0],y-gt[...,1]); return a*(1-t)+b*t
if __name__=='__main__':
    with ProcessPoolExecutor(6) as p: R=list(p.map(pair,[(sys.argv[1],k) for k in K]))
    np.savez(sys.argv[2],f=np.array([r[0] for r in R]),g=np.array([r[1] for r in R]))
