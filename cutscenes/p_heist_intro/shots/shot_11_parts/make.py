"""Shot 11 from the owner's demo (heist.mp4, 28.0 to 32.0 s): the men walk into the vault. Free, no generation.
Slowed from 4 to 5 seconds. Starts close in, so the demo's open door on the right stays out of frame (ours opens to the left), then eases back.
python3 make.py <heist.mp4> <out folder for frames>   then encode the frames at 24 fps"""
import subprocess,sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageFilter
src,out=sys.argv[1],Path(sys.argv[2]); raw=out/'raw'; raw.mkdir(parents=True,exist_ok=True)
subprocess.run(['ffmpeg','-v','error','-y','-ss','28','-t','4','-i',src,'-vf','setpts=1.29*PTS,minterpolate=fps=24:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:vsbmc=1:scd=none',str(raw/'%03d.png')],check=True)
F=sorted(raw.glob('*.png')); N=121; W,H=1280,720
for i in range(N):
    im=Image.open(F[min(i,len(F)-1)]).convert('RGB'); s=i/1.29      # s = frame of the demo
    right=np.interp(s,[0,5,23,41,59,72],[942,952,1000,1085,1200,1280]); left=np.interp(s,[0,72],[62,0]); w=right-left; h=w*H/W
    top=(H-h)*.62; z=W/w
    im=im.transform((W,H),Image.AFFINE,(w/W,0,left,0,h/H,top),Image.BICUBIC)
    if z>1.02: im=im.filter(ImageFilter.UnsharpMask(1.6,int(110*(z-1)/.45),2))
    im.save(out/f'{i:03d}.png')
print(len(F),'frames in')
