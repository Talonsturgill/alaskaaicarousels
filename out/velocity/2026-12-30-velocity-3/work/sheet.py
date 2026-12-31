import sys, glob
from PIL import Image, ImageDraw
d=sys.argv[1]; out=sys.argv[2]; w=int(sys.argv[3]) if len(sys.argv)>3 else 270
fs=sorted(glob.glob(d+'/f*.png')); h=int(w*16/9); cols=5
rows=(len(fs)+cols-1)//cols
S=Image.new('RGB',(cols*w,rows*(h+20)),'white')
for i,f in enumerate(fs):
    im=Image.open(f).convert('RGB').resize((w,h))
    x=(i%cols)*w; y=(i//cols)*(h+20)
    S.paste(im,(x,y+20)); ImageDraw.Draw(S).text((x+4,y+4),f.split('/')[-1],fill='black')
S.save(out)
