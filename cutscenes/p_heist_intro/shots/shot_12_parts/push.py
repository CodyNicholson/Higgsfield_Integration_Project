"""Shot 12: a slow push over the slowed clip, holding its last frame. python3 push.py <frames> <out folder>"""
import sys,os
from PIL import Image
A,O=sys.argv[1:3]; os.makedirs(O,exist_ok=True); n=len([f for f in os.listdir(A) if f.endswith('.png')])
for k in range(121):
    z=1+.06*k/120; w,h=1284/z,716/z; x,y=(1284-w)*.55,(716-h)*.4
    Image.open(f'{A}/{min(k,n-1):03d}.png').convert('RGB').resize((1284,716),Image.LANCZOS,box=(x,y,x+w,y+h)).save(f'{O}/{k:03d}.png')
