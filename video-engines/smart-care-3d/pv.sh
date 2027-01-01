# $1=times, rest=shots: two at a time, then contact sheet
T=$1;shift;rm -rf pv; printf '%s\n' "$@" | xargs -P2 -I{} sh -c "python3 scenes.py prev $T {} > pv_{}.log 2>&1 || grep -A6 Traceback pv_{}.log"
python3 - "$@" <<'P'
import sys,glob
from PIL import Image,ImageDraw
L=[(n,p) for n in sys.argv[1:] for p in sorted(glob.glob(f'pv/{n}/*.png'))];c=6;W=Image.new('RGB',(c*300,533*((len(L)+c-1)//c)))
for i,(n,p) in enumerate(L):
  m=Image.open(p).convert('RGB').resize((300,533));ImageDraw.Draw(m).text((6,6),n+' '+p[-8:-4],fill='yellow');W.paste(m,(i%c*300,i//c*533))
W.save('pv.jpg',quality=88)
P
