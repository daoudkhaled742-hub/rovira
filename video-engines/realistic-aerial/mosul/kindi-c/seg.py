# يحول صورة الخريطة لبيانات رسم: map.json (بلوكات وبيوت) وroads.png (شوارع). استعمال: python3 seg.py <صورة>
import cv2,numpy as np,json,sys
im=cv2.imread(sys.argv[1]);h=cv2.cvtColor(im,cv2.COLOR_BGR2HSV)
B=json.load(open('blocks.json'))
al=np.zeros(im.shape[:2],np.uint8)
for b in B['B']:cv2.fillPoly(al,[np.array(b)],255)
pl=np.zeros_like(al);cv2.fillPoly(pl,[np.array(B['O'])],255);wide=cv2.dilate(pl,np.ones((13,13),np.uint8))
I=cv2.bilateralFilter(im,7,30,5).astype(int);sat=I.max(2)-I.min(2);v=I.mean(2);bl=I[:,:,0]-I[:,:,2]
r=((sat<34)&(v>92)&(v<158)&(bl>-9)).astype(np.uint8)*255;r[wide>0]=0
r=cv2.morphologyEx(r,cv2.MORPH_OPEN,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(5,5)));r=cv2.morphologyEx(r,cv2.MORPH_CLOSE,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(11,11)))
n,lb,st,_=cv2.connectedComponentsWithStats(r)
for i in range(1,n):
    if st[i,4]<700:r[lb==i]=0
hs=r.copy();r[pl>0]=0
w=((v>150)&(sat<75)&(hs==0)&(wide==0)).astype(np.float32);d=cv2.blur(w,(15,15));oc=cv2.dilate(hs,np.ones((7,7),np.uint8));H=[]
for y in range(4,1107,9):
    for x in range(4,892,9):
        if d[y,x]>.16 and not oc[y,x] and (y>400 or x<100):H.append([x,y])
print(len(H));json.dump(dict(**B,H=H),open('map.json','w'))
rr=cv2.GaussianBlur(cv2.resize(r,None,fx=3,fy=3,interpolation=cv2.INTER_CUBIC),(0,0),3.5);cv2.imwrite('roads.png',cv2.GaussianBlur(np.where(rr>120,255,0).astype(np.uint8),(3,3),0))
o=np.full_like(im,(150,185,205));o[r>0]=(90,90,90)
for x,y in H:cv2.rectangle(o,(x-3,y-3),(x+3,y+3),(235,240,245),-1)
for b in B['B']:cv2.fillPoly(o,[np.array(b)],(60,130,60))
q=im.copy()
for b in B['B']:cv2.polylines(q,[np.array(b)],True,(0,255,255),2)
cv2.polylines(q,[np.array(B['O'])],True,(0,0,255),2);cv2.imwrite('seg.jpg',np.hstack([q,o]))
