import sys
from PIL import Image
n,x0,y0,x1,y1=sys.argv[1],*map(int,sys.argv[2:6])
im=Image.open(f'/Users/laurentthevenet/Documents/four-suns/renders/current/mexica/{n}.jpg')
c=im.crop((x0,y0,x1,y1));s=1280/c.width
c.resize((1280,int(c.height*s)),Image.LANCZOS).save(f'/Users/laurentthevenet/Documents/four-suns/work/sweep/qa/mexica/z_{n}_{x0}_{y0}.jpg')
