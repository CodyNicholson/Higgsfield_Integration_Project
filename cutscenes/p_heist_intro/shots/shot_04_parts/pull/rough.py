import math,sys,numpy as np
from PIL import Image,ImageDraw,ImageFont
S=sys.argv[1]; W,H=1376,768
o=lambda n:Image.open(n).convert('RGBA')
fm,mo,fore,up=o('first_mate_shirt.png'),o('morrow.png'),o('forearm.png'),o('upper_arm.png')
e=np.asarray(Image.open('empty.png').convert('RGB')).astype(float); w=np.asarray(Image.open('wall.png').convert('RGB')).astype(float); xx=np.mgrid[:H,:W][1]; m=np.clip((452-xx)/30,0,1)[...,None]
bg=Image.fromarray((e*(1-m)+w*m).astype('uint8')).convert('RGBA')
b_=np.asarray(bg).copy(); b_[560:H,440:800]=np.asarray(Image.fromarray(b_[440:560,440:800]).resize((360,H-560),Image.LANCZOS)); b_[560:H,440:574]=np.asarray(bg)[H-1-np.arange(H-560)-208,300:434]
pl=np.asarray(Image.open('plate.png').convert('RGBA')); b_[:,823:]=pl[:,823:]; b_[600:H,800:823]=pl[600:H,800:823]; bg=Image.fromarray(b_)
def put(im,s,src,dst,ang=0,sx=1,sy=None):
    sy=sy or sx; r=math.radians(ang); c,n=math.cos(r),math.sin(r); A=np.array([[c/sx,n/sx],[-n/sy,c/sy]]); t=np.array(src)-A@np.array(dst)
    a=np.asarray(s).astype(np.float32); al=a[...,3:]/255; p=Image.fromarray(np.dstack([a[...,:3]*al,a[...,3]]).clip(0,255).astype('uint8'),'RGBA')
    q=np.asarray(p.transform((W,H),Image.AFFINE,(A[0,0],A[0,1],t[0],A[1,0],A[1,1],t[1]),Image.BICUBIC)).astype(float); b=np.asarray(im).astype(float)
    r_=b[...,:3]*(1-q[...,3:]/255)+q[...,:3]; return Image.fromarray(np.dstack([r_.clip(0,255),np.full((H,W),255.)]).astype('uint8'),'RGBA')
def bone(im,s,a0,b0,a,b,sc):
    v0,v=np.subtract(b0,a0),np.subtract(b,a); ang=math.degrees(math.atan2(v[1],v[0])-math.atan2(v0[1],v0[0])); return put(im,s,a0,a,ang,sc)
def scene(mx,my,mang,fx,fy,fang,Sh,El,Ha):
    im=put(bg,mo,(600,768),(600+mx,768+my),mang,1.04); im=put(im,fm,(270,800),(fx,fy),fang,1.06)
    im=bone(im,fore,(697,452),(757,660),El,Ha,1.0); return bone(im,up,(468,322),(450,412),Sh,El,1.15)
A=scene(-400,20,3,500,935,8.5,(262,345),(330,455),(455,420)); B=scene(-440,30,-7,395,850,-9,(190,340),(235,470),(395,430))
f=ImageFont.truetype('/System/Library/Fonts/Supplemental/Arial Bold.ttf',34)
out=Image.new('RGB',(W,H*2+140),(18,20,26)); d=ImageDraw.Draw(out)
for k,(im,t) in enumerate(((A,'1. Morrow is behind him and grabs his shoulder'),(B,'2. Morrow leans back and hauls him in against the wall'))):
    y=k*(H+70); d.text((20,y+14),t,font=f,fill=(240,220,170)); out.paste(im.convert('RGB'),(0,y+66)); im.convert('RGB').save(f'{S}/rough_{k}.png')
out.save(S+'/rough.png')
