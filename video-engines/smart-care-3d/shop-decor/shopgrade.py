import cv2,numpy as np
for c in('decor','wasl'):
  x=cv2.resize(cv2.imread(f'shop_{c}.png'),(1080,1920),interpolation=cv2.INTER_LANCZOS4).astype('f4');x=np.clip(x+.6*(x-cv2.GaussianBlur(x,(0,0),1.5)),0,255)
  b,g,r=cv2.split(x);s=np.clip((r-np.maximum(b,g))/60,0,1);x[:,:,0]*=1-.45*s;x[:,:,1]*=1-.5*s
  x=255*np.clip(x/255,0,1)**1.12;br=np.clip(x-205,0,255);x+=cv2.GaussianBlur(br,(0,0),22)*.45
  cv2.imwrite(f'smart-care-{c}-preview.jpg',np.clip(x,0,255).astype('u1'),[1,94])
