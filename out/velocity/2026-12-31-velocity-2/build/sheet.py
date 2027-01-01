import sys,glob
from PIL import Image, ImageDraw
d=sys.argv[1]; out=sys.argv[2]; cols=int(sys.argv[3]) if len(sys.argv)>3 else 6
fs=sorted(glob.glob(f'{d}/f*.png')); w,h=270,480
rows=(len(fs)+cols-1)//cols
S=Image.new('RGB',(cols*w,rows*(h+20)),'white'); dr=ImageDraw.Draw(S)
for i,f in enumerate(fs):
    im=Image.open(f).convert('RGB').resize((w,h)); x=(i%cols)*w; y=(i//cols)*(h+20)
    S.paste(im,(x,y+20)); dr.text((x+4,y+4),f.split('/')[-1],fill='black')
S.save(out)
