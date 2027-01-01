import subprocess,base64,json
b=lambda p:base64.b64encode(open(p,'rb').read()).decode()
from PIL import Image
import numpy as np
m=np.array(Image.open('wolf_mask.png').convert('L'));Image.fromarray(np.dstack([np.zeros_like(m)+20]*3+[m])).crop((120,260,1640,1860)).save('wolf_dark.png')
F="@font-face{font-family:L;font-weight:900;src:url(data:font/woff2;base64,"+b('l900.woff2')+")}"+"@font-face{font-family:A;font-weight:900;src:url(data:font/woff2;base64,%s)}@font-face{font-family:A;font-weight:700;src:url(data:font/woff2;base64,%s)}"%(b('a900.woff2'),b('a700.woff2'))
open('cert.html','w').write(f'''<meta charset=utf-8><style>{F}body{{margin:0;width:1050px;height:1485px;background:#f7f4ee;font-family:A;direction:rtl;color:#161616;position:relative;text-align:center}}
.b{{position:absolute;inset:36px;border:5px solid #b3121a}}.c{{position:absolute;inset:52px;border:2px solid #222}}img{{width:210px;margin-top:95px}}h1{{font-size:118px;margin:20px 0 0;font-weight:900}}
.y{{font-size:78px;color:#c0121a;font-weight:900;margin:8px 0 34px}}.r{{margin:0 130px;border-bottom:3px dotted #999;height:66px;text-align:right;font-size:36px;font-weight:700;line-height:66px}}
.s{{position:absolute;bottom:120px;right:150px;font-size:36px;font-weight:700}}.t{{position:absolute;bottom:120px;left:190px;font-size:36px;font-weight:700}}</style>
<div class=b></div><div class=c></div><img src="data:image/png;base64,{b('wolf_dark.png')}"><h1>وصل ضمان</h1><div class=y>اثنا عشر سنة</div><div class=r>الاسم:</div><div class=r>السيارة:</div><div class=r>التغليف:</div><div class=r>التاريخ:</div><div class=t>الختم</div><div class=s>التوقيع</div>''')
open('stamp.html','w').write(f'''<meta charset=utf-8><style>{F}body{{margin:0;width:600px;height:600px}}.o{{position:absolute;inset:14px;border:20px solid #b00;border-radius:50%}}.i{{position:absolute;inset:52px;border:6px solid #b00;border-radius:50%}}
.x{{position:absolute;inset:0;display:flex;align-items:center;justify-content:center;flex-direction:column;font:900 118px/1.25 A;color:#b00;direction:rtl}}.x small{{font-size:52px}}</style><div class=o></div><div class=i></div><div class=x>مضمون<small style="font-family:L;font-size:44px;direction:ltr;letter-spacing:1px">SMART CARE</small></div>''')
open('sh.cjs','w').write('''const{chromium}=require('playwright');(async()=>{const b=await chromium.launch();for(const[f,w,h]of[['cert',1050,1485],['stamp',600,600]]){const p=await b.newPage({viewport:{width:w,height:h}});await p.goto('file://'+process.cwd()+'/'+f+'.html');await p.evaluate(()=>document.fonts.ready);await p.screenshot({path:f+'.png',omitBackground:true})}await b.close()})()''')
subprocess.run(['node','sh.cjs'],check=True)
