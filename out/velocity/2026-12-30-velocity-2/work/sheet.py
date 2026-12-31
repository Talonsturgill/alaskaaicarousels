import sys,glob
from PIL import Image, ImageDraw
d=sys.argv[1]; out=sys.argv[2]; cols=int(sys.argv[3]) if len(sys.argv)>3 else 6
fs=sorted(glob.glob(d+'/f*.png')); w,h=360,640
rows=(len(fs)+cols-1)//cols
S=Image.new('RGB',(cols*w,rows*h),'white')
for i,f in enumerate(fs):
    im=Image.open(f).convert('RGB').resize((w,h)); dr=ImageDraw.Draw(im); dr.text((6,6),f.split('/')[-1],fill='red')
    S.paste(im,((i%cols)*w,(i//cols)*h))
S.save(out)
