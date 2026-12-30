# يبني main.js لفيديو "مبادرة وطن: سؤالين قبل التقديم" من مشهد الموصل. استعمال: python3 build.py <مجلد mosul>
import sys
R0=sys.argv[1];rd=lambda p:open(R0+'/'+p).read()
s=rd('main.js');b=rd('price/build.py');f=rd('farmland/build.py');w=rd('towers/build.py');st=rd('satir/build.py');kd=rd('kindi/build.py')
def seg(a,z=None,s=s):
    i=s.index(a);return s[i:s.index(z,i)] if z else s[i:]
o=s[:s.index("const roadH=new Map()")]
i=o.index(" vec2 sp=mat2(");j=o.index("float n5=",i);o=o[:i]+o[j:]
o=o.replace("sc.add(new THREE.HemisphereLight('#b4d0f2','#9a8a74',1.55));","const hemi=new THREE.HemisphereLight('#b4d0f2','#9a8a74',1.55);sc.add(hemi);")
o+=seg("const roadH=new Map()","const FR=(x,z)")+seg("// ===== أرض زراعية","'''\no+=seg(\"const FR",f)+seg("const FR=(x,z)","// ===== قطع وطن =====")
o+=seg("// ===== قطع سكنية وراء الساتر","'''\no+=seg(\"vg.setAttribute",st).replace("T.K2+1.7+l.o*1.7","T.L1-.2+l.o*2.2").replace("Math.hypot(u-MU[0],v-MU[1])<.62","Math.hypot(u-MU[0],v-MU[1])<.62||Math.hypot(u+.5,v+2.8)<.42")
o+=seg("vg.setAttribute('aS'","// أشجار")+seg("// أشجار","LOT.forEach((l,i)=>{if(i!=lotI&&R()<.55)")
o+='''
for(let i=0;i<90;i++){const a=R()*6.283,r=4.4+R()*3,x=FC[0]+Math.cos(a)*r,z=FC[1]+Math.sin(a)*r;if(Math.hypot(x,z)>12.2&&rivD(x,z)[0]>.9&&!onRoad(x,z,.05))tree(x,z,.03+R()*.035)}
for(let i=0;i<9;i++){const[x,z]=N(HV[0]-.42+R()*.1,HV[1]-.3+i*.08);tree(x,z,.03+R()*.015)}
'''
o+=seg("const ig=new THREE.IcosahedronGeometry","// آليات")+seg("// العائلة","{const[x,z]=frS(HL.u")
o+=seg("const CC=new THREE.Color();","function lot(P,c)",b)
o+="sun.shadow.normalBias=.006;const RE='#ff3b2a',GR='#58c03a',BL='#28a8ff';\n"+seg("function frame(P,c","'''\no+=seg(\"function col",f)+seg("function col(P,c,w","const cA=col",b)
o+=seg("HG=new THREE.Group()","const hf=frame(HM",f).replace("HG=new THREE.Group()","const HG=new THREE.Group()",1).replace("const[x,z]=N(0,0);HG.position","const[x,z]=N(...HV);HG.scale.setScalar(.8);HG.position")
o+=seg("const std=(c","// الساتر الترابي",st)
o+=seg("// بيوت شفافة","// مطرقة القاضي",st)
o+=seg("const mun=grp(...MU);","const TG=[",st)
o+='''
sc.add(fam);
await Promise.all([500,700,900].map(w=>document.fonts.load(w+' 40px A','أب')));
const FT='A',CV2=(w,h)=>{const c=document.createElement('canvas');c.width=w;c.height=h;const g=c.getContext('2d');g.direction='rtl';g.textAlign='center';g.textBaseline='middle';const t=new THREE.CanvasTexture(c);t.colorSpace=THREE.SRGBColorSpace;t.anisotropy=16;return{c,g,t}};
const rrs=(w,h,r)=>{const s=new THREE.Shape(),x=-w/2,y=-h/2;s.moveTo(x+r,y);s.lineTo(x+w-r,y);s.absarc(x+w-r,y+r,r,-Math.PI/2,0);s.lineTo(x+w,y+h-r);s.absarc(x+w-r,y+h-r,r,0,Math.PI/2);s.lineTo(x+r,y+h);s.absarc(x+r,y+h-r,r,Math.PI/2,Math.PI);s.lineTo(x,y+r);s.absarc(x+r,y+r,r,Math.PI,Math.PI*1.5);return s};
const slabG=(w,h,r,d)=>{const g=new THREE.ExtrudeGeometry(rrs(w,h,r),{depth:d,bevelEnabled:true,bevelSize:.006,bevelThickness:.006,bevelSegments:3,curveSegments:16});g.translate(0,0,-d/2);return g};
const face=(w,h,r,t)=>{const g=new THREE.ShapeGeometry(rrs(w,h,r),16),p=g.attributes.position,u=g.attributes.uv;for(let i=0;i<p.count;i++)u.setXY(i,p.getX(i)/w+.5,p.getY(i)/h+.5);return new THREE.Mesh(g,new THREE.MeshBasicMaterial({map:t}))};
// ===== الموبايل =====
const PW2=.66,PH2=1.3,SCN=CV2(660,1300),PHN=new THREE.Group(),PHB=grp(0,.1);PHB.add(PHN);{const q=new THREE.Mesh(slabG(PW2+.05,PH2+.05,.1,.05),std('#1a2027',.25,{metalness:.5}));q.castShadow=q.receiveShadow=true;PHN.add(q);const sf=face(PW2,PH2,.08,SCN.t);sf.position.z=.0325;PHN.add(sf);PHN.position.y=.7;PHN.rotation.x=-.1;SB(PHB,.62,.05,.3,0,.025,-.03,std('#d9d2c2'))}
const RR=(g,x,y,w,h,r,c)=>{g.fillStyle=c;g.beginPath();g.roundRect(x,y,w,h,r);g.fill()},TX=(g,s,x,y,z,c='#1c2a36',wt=900)=>{g.fillStyle=c;g.font=wt+' '+z+'px '+FT;g.fillText(s,x,y)},MK=(g,x,y,r,ok)=>{g.fillStyle=ok?'#4f9a35':'#d8402c';g.beginPath();g.arc(x,y,r,0,7);g.fill();g.strokeStyle='#fff';g.lineWidth=r*.24;g.lineCap=g.lineJoin='round';g.beginPath();if(ok){g.moveTo(x-r*.42,y+r*.05);g.lineTo(x-r*.1,y+r*.36);g.lineTo(x+r*.45,y-r*.32)}else{g.moveTo(x-r*.36,y-r*.36);g.lineTo(x+r*.36,y+r*.36);g.moveTo(x+r*.36,y-r*.36);g.lineTo(x-r*.36,y+r*.36)}g.stroke()};
function screen(t){const g=SCN.g,W0=660,q=(a)=>out((t-a)/.35);g.fillStyle='#eef1f0';g.fillRect(0,0,W0,1300);RR(g,0,0,W0,190,0,'#c9552b');RR(g,250,22,160,30,15,'#1a2027');TX(g,'طلب قطعة أرض',330,122,64,'#fff');
 const row=(y,s,a,ok,on=1)=>{RR(g,40,y,580,130,28,'#fff');TX(g,s,300,y+62,50,'#22303b',700);if(on&&t>a)MK(g,560,y+65,38*back((t-a)/.3),ok);else{g.strokeStyle='#b9c2c7';g.lineWidth=6;g.beginPath();g.arc(560,y+65,34,0,7);g.stroke()}};
 const big=(ok,s,k=1)=>{MK(g,330,560,170*k,ok);TX(g,s,330,870,s.length>9?88:100,ok?'#4f9a35':'#d8402c')};
 if(t<T.A2+.1||t>T.D1-.4&&t<T.D2+.02){const spin=t<T.A1+1.75,k=Math.floor(t*3.2)%2;RR(g,40,235,580,130,28,'#fff');TX(g,t<T.D1-.4?'الاسم: اسمك':'جوابك: إيه',330,297,58,'#22303b',700);t<T.A2+.1?(MK(g,330,500,112+8*Math.abs(Math.sin(t*10)),!k),TX(g,k?'مرفوض؟':'يطلع؟',330,695,100,k?'#d8402c':'#4f9a35')):(MK(g,330,640,170,0),TX(g,'انتبه',330,930,96,'#d8402c'))}
 else if(t<T.B1+.1){TX(g,'جاوب على',330,330,64,'#5a6a75',700);RR(g,60,420,540,250,40,'#fff');TX(g,'السؤال 1',330,540,104,'#c9552b');RR(g,60,720,540,250,40,'#fff');TX(g,'السؤال 2',330,840,104,'#c9552b')}
 else if(t<T.E1-.1){big(0,'ممكن ينرفض',.95+.05*Math.sin(t*9))}
 else if(t<T.F1-.05){TX(g,'تدقيق البيانات',330,285,68,'#22303b');row(370,'بيت مسجل',T.E2+.35,1);row(530,'قطعة أرض',T.E2+.65,1);row(690,'وحدة سكنية',T.E2+.95,1);const y=350+((t*.9)%1)*560;g.fillStyle='rgba(40,168,255,.25)';g.fillRect(0,y-60,W0,60);g.fillStyle='#28a8ff';g.fillRect(0,y,W0,8)}
 else if(t<T.I1){row(250,'السؤال 1: لا',T.F1+.45,1);row(410,'السؤال 2: لا',T.F2+.2,1);const p=t>T.G1+.62&&t<T.G1+.85?.95:1,on=t>T.G1+.62;RR(g,330-250*p,800-90*p,500*p,180*p,50,on?'#3f8a28':'#c9552b');TX(g,on?'انرسل':'قدّم هسه',330,798,86*p,'#fff')}
 else if(t<T.J1-.1){TX(g,'المستمسكات',330,290,72,'#22303b');row(390,'البطاقة الموحدة',T.I2+.15,1);row(550,'بطاقة السكن',T.I2+.45,1);RR(g,80,800,500,150,46,t>T.I2+.8?'#3f8a28':'#b9c2c7');TX(g,'دخول',330,872,80,'#fff')}
 else if(t<T.K1-.05){row(250,'فتح الحساب',T.J1-9,1);row(410,'تعبئة الطلب',T.J3+.25,1);row(570,'إرسال الطلب',T.J3+.85,1);const v=mix(.33,1,ss(T.J3,T.J3+.95,t));RR(g,50,790,560,60,30,'#d3dadc');RR(g,610-560*v,790,560*v,60,30,v>.99?'#3f8a28':'#e08a2c');TX(g,Math.round(v*100)+'%',330,940,110,v>.99?'#3f8a28':'#e08a2c');if(v>.99)TX(g,'كمل الطلب',330,1080,80,'#3f8a28');else TX(g,'بعده ناقص',330,1080,72,'#d8402c')}
 else{TX(g,'رسوم التقديم',330,320,72,'#22303b');TX(g,'0',330,600,340*back((t-T.K1-.1)/.4)+1,'#3f8a28');TX(g,'دينار',330,850,110,'#3f8a28');}
 SCN.t.needsUpdate=true}
// ===== تقويم الخميس =====
const CALT=CV2(800,800),CAL=grp(0,.15);{const g=CALT.g;g.fillStyle='#fbf8f0';g.fillRect(0,0,800,800);RR(g,0,0,800,230,0,'#c8371f');TX(g,'الخميس',400,122,150,'#fff');TX(g,'31',400,470,380,'#1c2a36');TX(g,'كانون الأول 2026',400,710,72,'#5a6a75',700);CALT.t.needsUpdate=true;const G=new THREE.Group();G.position.y=.52;G.rotation.x=-.12;CAL.add(G);const q=new THREE.Mesh(slabG(.92,.92,.05,.09),std('#e9e3d4'));q.castShadow=q.receiveShadow=true;G.add(q);const fc=face(.9,.9,.045,CALT.t);fc.position.z=.0525;G.add(fc);for(const x of[-.28,0,.28]){const r=new THREE.Mesh(new THREE.TorusGeometry(.055,.012,12,32),std('#3a4046',.3,{metalness:.7}));r.rotation.y=Math.PI/2;r.position.set(x,.46,0);r.castShadow=true;G.add(r)}SB(CAL,.7,.05,.34,0,.025,-.02,std('#8a5a32'))}
// ===== بطاقات توضيحية =====
const mkC=(ti,c,ic)=>{const k=CV2(860,540),g=k.g;g.fillStyle='#f7f8f6';g.fillRect(0,0,860,540);RR(g,0,0,860,130,0,c);TX(g,ti,430,66,82,'#fff');if(ic){RR(g,610,180,200,250,20,'#ccd5d9');g.fillStyle='#8a98a1';g.beginPath();g.arc(710,265,48,0,7);g.fill();g.beginPath();g.ellipse(710,410,82,78,0,Math.PI,0);g.fill()}else{g.fillStyle='#ccd5d9';g.beginPath();g.roundRect(610,190,200,230,20);g.fill();g.fillStyle='#8a98a1';g.beginPath();g.moveTo(710,215);g.lineTo(795,295);g.lineTo(625,295);g.fill();g.fillRect(645,295,130,100)}for(let i=0;i<4;i++)RR(g,90+(i%2)*90,205+i*62,440-(i%2)*90,26,13,'#d3dadc');TX(g,'نموذج',430,490,38,'#9aa5ab',500);k.t.needsUpdate=true;const G=new THREE.Group(),q=new THREE.Mesh(slabG(.72,.45,.035,.012),std('#e9ecec'));q.castShadow=true;G.add(q);const fc=face(.71,.445,.032,k.t);fc.position.z=.0135;G.add(fc);sc.add(G);return G};
const C_A=mkC('البطاقة الموحدة','#2b6f86',1),C_B=mkC('بطاقة السكن','#5f8a3a',0);
// ===== شقق من الدولة =====
const AP=[-.5,-2.8],apt=grp(...AP);{SB(apt,.36,.62,.26,0,.31,0,std('#e9dfc9'));SB(apt,.39,.02,.29,0,.63,0,std('#f6f2e8'));for(let y=0;y<8;y++){SB(apt,.37,.006,.275,0,.055+y*.072,0,std('#cdbb9c'));for(let i=0;i<5;i++)box(apt,.04,.042,.006,-.136+i*.068,.092+y*.07,.131,std('#2b3d4a',.15))}}
const HM={u:0,v:-1.16},hq=frame(HM,OR,PW+.03,PD+.03,1.9,.034),hhv=frame({u:HV[0],v:HV[1]},OR,.62,.6,1.8,.03),hap=frame({u:AP[0],v:AP[1]},OR,.5,.42,1.8,.03);
const arc=(a,c,h,col0,wd=.035,y0=.3,y1=.12)=>{const A=N(...a),C=N(...c),r=ribbon(new THREE.LineCurve3(new THREE.Vector3(A[0],0,A[1]),new THREE.Vector3(C[0],0,C[1])),wd,90,0,'#000',{flat:1,yf:u=>mix(y0,y1,u)+h*Math.sin(Math.PI*u),m:{emissive:col0,emissiveIntensity:1.5}});r.receiveShadow=false;return r};
const FAp=[.35,-2.2],l1=arc([HV[0],HV[1]],FAp,.25,OR,.03,.34,.1),l2=arc([0,-1.16],FAp,.25,OR,.03,.06,.1),g1=arc(MU,[0,-1.16],.5,OR,.04,.36,.06),g2=arc(MU,AP,.42,OR,.04,.36,.66);
// ===== ماسح البيانات =====
const SCP=grp(0,.29);{const q=new THREE.Mesh(new THREE.PlaneGeometry(4.2,.95),new THREE.MeshBasicMaterial({color:'#28a8ff',transparent:true,opacity:.24,side:2,depthWrite:false}));q.rotation.y=Math.PI/2;q.position.y=.475;SCP.add(q);const e=glow(BL,1.9);box(SCP,.03,.03,4.2,0,.95,0,e);box(SCP,.035,.02,4.2,0,.03,0,e);for(const z of[-2.1,2.1])box(SCP,.03,.95,.03,0,.475,z,e)}
// ===== زحمة المتقدمين =====
'''
o+=seg("const pdg=(()=>","PD0=[]",kd).rstrip().rstrip(',')+';'
o+='''
const CW=[];for(let i=0;i<3600;i++){const r=.55+Math.sqrt(i/3600)*4.1+R()*.05,a=i*2.39996+R()*.2,u=Math.cos(a)*r,v=.1+Math.sin(a)*r*.86;if(v<-2.1||Math.abs(u)<.42&&Math.abs(v-.1)<.3)continue;CW.push({u,v,r,q:R(),c:['#2f5d8a','#8a2f3a','#3a3f46','#c9a23a','#4f7a4a','#e8e2d6','#6b4a7a','#c65a2e'][R()*8|0]})}
const cwm=inst(pdg,std('#fff',.9),CW),cwh=inst(new THREE.SphereGeometry(.0068,10,8).translate(0,.0425,0),std('#fff',.8),CW.map(()=>({c:'#c99b76'})));
// أعمدة النقاط
const PT0=[.84,.42,0,-.42,-.84].map((u,i)=>col({u,v:.35},[OR,TE,'#ffc247',GR,BL][i],.27,.42,1.4));
'''
o+=seg("function pin(p,t0","const PN=[")
o+='''
const pH=pin(Nv(HV[0],.42,HV[1]),0),pQ=pin(Nv(0,.06,-1.16),0),pM=pin(Nv(MU[0],.42,MU[1]),0),PNS=[pH,pQ,pM];
const D=180/Math.PI*FA,k=(t,u,v,y,d,az,el)=>[t,N(u,v)[0],y,N(u,v)[1],d,D+az,el];
const K=[k(0,.1,.1,.8,3.9,-26,9),k(1.6,0,.1,.82,4.3,-12,10),k(T.A2-.1,0,.1,.82,4.4,6,11),k(T.A2+.55,0,.1,.8,4.1,10,11),k(T.A3+.75,0,.15,.62,3.8,-8,12),k(T.B1-.35,0,.15,.62,3.9,-14,13),k(T.B1+.75,.35,-2.45,.24,2.5,-14,19),k(T.B1+2.2,.35,-2.4,.24,2.4,2,20),k(T.B2+.75,.22,-1.95,.2,4.3,10,28),k(T.C1-.2,.22,-1.95,.2,4.2,14,28),k(T.C1+1.1,-.95,-2.6,.28,3.6,-10,19),k(T.C2+.7,-.66,-2.1,.3,4.9,-4,26),k(T.C3+.7,-.62,-2.15,.32,4.7,8,24),k(T.D1-.3,-.6,-2.1,.34,4.7,12,23),k(T.D1+.35,0,.1,.82,4.5,-10,11),k(T.D2+1.9,0,.1,.84,3.9,6,9),k(T.E1+.6,0,.2,.12,6.8,-10,31),k(T.E2+.6,0,.2,.12,6.4,8,33),k(T.F1+.3,0,.1,.8,4.2,-10,11),k(T.G1+.75,0,.1,.8,3.9,6,11),k(T.G1+2.3,0,.1,.5,6.0,12,23),k(T.G1+4.4,0,.2,.25,9.6,-4,33),k(T.H1+.75,0,.35,.55,7.6,-6,16),k(T.H3+.6,0,.35,.55,7.5,3,16),k(T.H3+3.1,0,.35,.55,7.3,7,15),k(T.I1+.4,0,.1,.82,4.5,-10,10),k(T.I1+2.3,0,.1,.82,4.3,4,10),k(T.I2+1.2,0,.1,.82,3.9,10,9),k(T.J1+.4,0,.1,.84,4.3,-4,9),k(T.J2+1.8,0,.1,.86,4.2,-12,9),k(T.J3+1.2,0,.1,.86,4.1,8,9),k(T.K1+.6,0,.1,.86,4.4,14,10),k(T.K2+1.9,0,.1,.86,4.5,-6,11),k(T.L1+.55,0,.15,.62,4.0,-12,13),k(T.L2+1.2,0,.15,.6,4.3,6,16),k(T.R1+.6,0,.1,.4,5.4,8,25),k(T.R1+7,0,-.2,.2,8.6,20,33)];
'''
o+="for(const k of K)k[4]=Math.log(k[4]);\n"+seg("function key(t,j)","const ov=document")
o+=seg("const ov=document","pp('بعدك بالإيجار'").replace("""<div id="vg"></div>""","""<div id="vg"></div><svg id="ld" width="1080" height="1920" style="position:absolute;inset:0"></svg>""")
o+='''
const RD0='background:linear-gradient(180deg,#d8402c,#a92a1c)',TL0='background:linear-gradient(180deg,#1f97a3,#15727c)',BL0='background:linear-gradient(180deg,#1b86d1,#1263a0)';
pp('مبادرة وطن','g',540,240,76,0,-1,T.A2-.12);pp('اسمك يطلع لو ينرفض؟','r',540,375,100,0,-1,T.A2-.1,'y');
pp('جاوب على سؤالين','r',540,250,108,0,T.A2+.02,T.A3-.1,'y');
pp('التقديم ينسد','',540,250,92,0,T.A3-.02,T.B1-.3);pp('هذا الخميس!','r',540,410,116,0,T.A3+.75,T.B1-.28,'y',{css:RD0});
pp('السؤال الأول','r',540,240,92,0,T.B1+.02,T.C1-.25);pp('أكو واحد بعائلتك مسجل باسمه','',540,385,66,0,T.B1+1.0,T.C1-.24,'y');
pp('بيت؟','r',0,0,72,0,T.B2+.02,T.C1-.22,'y',{w:Nv(HV[0],.4,HV[1]),dx:250,dy:-40,ln:1,mn:620});pp('قطعة أرض؟','r',0,0,72,0,T.B2+.5,T.C1-.2,'y',{w:Nv(0,.03,-1.16),dx:250,dy:-60,ln:1,mn:700});
pp('السؤال الثاني','r',540,240,92,0,T.C1+.02,T.D1-.25);pp('أخذت قبل من الدولة','',540,385,82,0,T.C2+.05,T.D1-.24,'y');
pp('قطعة أرض؟','r',0,0,66,0,T.C2+.95,T.D1-.22,'y',{w:Nv(0,.03,-1.16),dx:-230,dy:-150,ln:1,mn:700});pp('وحدة سكنية؟','r',0,0,66,0,T.C3+.2,T.D1-.2,'y',{w:Nv(AP[0],.6,AP[1]),dx:270,dy:-110,ln:1,mn:560});
pp('إذا جوابك «إيه»','',540,240,84,0,T.D1+.05,T.E1-.2);pp('على وحدة منهم','g',540,385,66,0,T.D2+.02,T.E1-.19);pp('اسمك ممكن ينرفض','r',540,520,96,0,T.D2+.95,T.E1-.18,'y',{css:RD0});
pp(X+'لا تقول محد يعرف','',540,250,84,0,T.E1+.02,T.F1-.2);pp('البيانات راح تتدقق','r',540,400,96,0,T.E2+.05,T.F1-.18,'y',{css:BL0});
pp('جوابك «لا» على الاثنين؟','',540,240,80,0,T.F1+.02,T.G1-.1);pp(OK+'لا تنتظر، قدّم هسه','gr',540,380,90,0,T.G1+.02,T.G1+1.55,'y');
pp('قدموا قبلك','g',540,240,72,0,T.G1+1.5,T.H1-.25);pp('+<span id="n1">0</span>','r',540,375,150,0,T.G1+1.55,T.H1-.22,'y');
pp('والاختيار بالنقاط','r',540,250,104,0,T.H1+.02,T.I1-.25,'y');
[['عائلتك',.84,T.H2,0,OR],['عمرك',.42,T.H3+.05,0,TE],['راتبك',0,T.H3+.75,0],['سكنك',-.42,T.H3+1.45,0],['وضعك<br>الاجتماعي',-.84,T.H3+2.1,0]].forEach(([h,u,a,dy],i)=>pp(h,'',0,0,i==4?31:38,0,a,T.I1-.2,'y',{w:Nv(u,1.02,.35),dx:0,dy:dy-40,mn:480,css:'text-align:center;line-height:1.15;'+['background:#d2602c','background:#17808b','background:#b9831a','background:#4c8a32','background:#1b78bb'][i]}));
pp('جهّز','g',540,240,74,0,T.I1+.02,T.I2-.05);pp('البطاقة الموحدة','',540,365,80,0,T.I1+.35,T.I2-.05,'y',{css:'background:#2b6f86'});pp('وبطاقة السكن','',540,505,80,0,T.I1+1.3,T.I2-.05,'y',{css:'background:#4f7d2f'});
pp('وادخل على','g',540,240,74,0,T.I2+.02,T.J1-.2);pp('التطبيق الرسمي','r',540,370,108,0,T.I2+.55,T.J1-.18,'y');
pp('انتبه!','r',540,240,100,0,T.J1-.05,T.K1-.2,'y');pp(X+'فتح الحساب وحده ما تقديم','',540,390,70,0,T.J2+.02,T.K1-.19,'y');pp(OK+'كمّل الطلب للأخير','gr',540,530,82,0,T.J3+.02,T.K1-.18,'y');
pp('التقديم','g',540,240,74,0,T.K1+.02,T.L1-.25);pp('ببلاش','gr',540,370,130,0,T.K1+.5,T.L1-.24,'y');pp(X+'لا تدفع دينار لأي واحد','r',540,555,78,0,T.K2+.05,T.L1-.22,'y',{css:RD0});
pp('آخر يوم','',540,250,92,0,T.L1+.02,T.R1-.35);pp('الخميس 31 بالشهر','r',540,405,104,0,T.L1+.55,T.R1-.33,'y',{css:RD0});
const nt=(h,a,b)=>pp(h,'',540,1665,26,0,a,b,'f',{css:'background:rgba(10,18,26,.55);color:#e8edf0;box-shadow:none;border:0;font-weight:500;padding:6px 20px 9px;border-radius:9px'});nt('رسم توضيحي، ما شكل التطبيق الرسمي',3.0,T.B1-.2);nt('رسم توضيحي، التفاصيل بالتطبيق الرسمي',T.B1,T.G1+1.3);nt('أكثر من 2.8 مليون متقدم، حسب مجلس الوزراء',T.G1+1.6,T.H1-.2);nt('ارتفاع الأعمدة توضيحي، ما وزن النقاط الحقيقي',T.H1+.1,T.I1-.2);nt('رسم توضيحي، ما شكل التطبيق الرسمي',T.I1,T.L1-.2);nt('تابع أي تغيير بالموعد من القنوات الرسمية',T.L1+.1,T.R1-.4);
'''
fx=w.index('''o+=seg("pp('عقارات داود'"''');exec(w[fx:w.index("o+='''",fx)].strip())
o+=seg("// تباعد تلقائي","'''\nd=seg",w)
d=seg("window.draw=t=>{")
o+="const C1=new THREE.Color(),C2=new THREE.Color(),SA=+(Q.get('sa')||3.42);"+d[:d.index(" // موجة القطع")]
o+='''
 const pu=.5+.5*Math.sin(t*5),wn=(a,b0,f0=.35)=>back((t-a)/f0)*(t>a?1:0)*(1-ss(b0-.3,b0,t));
 // الموبايل والتقويم يتبادلون المكان
 {const p=Math.max(t<T.A3-.05?1-ss(T.A3-.4,T.A3-.05,t):0,wn(T.D1-.1,T.E1+.25),wn(T.F1-.1,T.H1+.05),wn(T.I1-.1,T.L1+.05));PHB.visible=p>.01;PHB.scale.setScalar(Math.max(p,.001));PHN.rotation.y=Math.sin(t*.9)*.07+(1-Math.min(p,1))*2.4;PHN.position.y=.7+Math.sin(t*1.7)*.008;if(p>.01)screen(t)}
 {const p=Math.max(wn(T.A3-.12,T.B1+.15),wn(T.L1-.05,T.R1+60));CAL.visible=p>.01;CAL.scale.setScalar(Math.max(p,.001)*(1+.018*pu));CAL.rotation.y=NA+(1-Math.min(p,1))*2.2+Math.sin(t*1.1)*.06}
 // حدود القطع والماسح
 const su=mix(-3.4,3.4,((t-T.E1-.25)/2.7)),sc0=t>T.E1+.1&&t<T.F1+.1;SCP.visible=sc0;{const[x,z]=N(su,.29);SCP.position.set(x,0,z)}
 LT.forEach((l,i)=>{const past=sc0&&l.u<su,fl=sc0?Math.max(0,1-Math.abs(l.u-su)*2.4):0,g0=ss(T.L1+l.o*.8,T.L1+.4+l.o*.8,t);C1.set('#d8cfb8').multiplyScalar(.75);if(past)C1.set(l.q<.22?RE:GR).multiplyScalar(1.1);C1.lerp(C2.set(BL).multiplyScalar(2.2),fl);C1.lerp(C2.set(GR).multiplyScalar(1.1),g0);gl.setColorAt(i,C1)});gl.instanceColor.needsUpdate=true;
 // العائلة والأسئلة
 fam.visible=t>T.B1-.6&&t<T.C1+.3;{const[x,z]=N(...FAp);fam.position.set(x,.012,z);fam.rotation.y=NA;fam.scale.setScalar(1.7)}fam.children.forEach((g,i)=>{g.position.y=Math.max(0,Math.sin(t*2.1+i*1.7))*.0006;g.rotation.z=Math.sin(t*1.5+i*2)*.02});
 [[l1,T.B2,T.C1],[l2,T.B2+.5,T.C1],[g1,T.C2+.7,T.D1],[g2,T.C3+.05,T.D1]].forEach(([r,a,b0])=>{const u=ss(a,a+.7,t);r.reveal(u);r.visible=u>.01&&t<b0+.15;r.material.emissiveIntensity=1.2+.6*pu});
 hhv.visible=t>T.B2&&t<T.C1+.2;hq.visible=t>T.B2+.5&&t<T.C1+.2||t>T.C2+1.2&&t<T.D1+.2;hap.visible=t>T.C3+.5&&t<T.D1+.2;
 [[pH,99,0,.08],[pQ,99,T.C1+.1,.08],[pM,T.C1+.6,T.C2+.6,.1]].forEach(([g,a,b0,z])=>{const u=(t-a)/.35;g.visible=u>0&&t<b0;g.position.set(g.p.x,g.p.y+(1-out(u))*2+Math.sin(t*3)*.012,g.p.z);g.sz=z});
 // بيوت الي عندهم عقار تنكشف بالمسح
 {const e=sc0?1:0;GH1.visible=GH2.visible=!!e;if(e)GHL.forEach((l,i)=>{const u=l.q<.22?Math.max(0,back((su-l.u)/.5)):0,h=.2*u+.0001,q=u>0?1:.0001,[x,z]=N(l.u,l.v-.02);M4.compose(V.set(x,.02,z),qN,S.set(q,h,q));GH1.setMatrixAt(i,M4);GH2.setMatrixAt(i,M4)});GH1.instanceMatrix.needsUpdate=GH2.instanceMatrix.needsUpdate=true}
 // المتقدمين
 {const a=T.G1+1.2,on=t>a&&t<T.H1+.45;cwm.visible=cwh.visible=on;if(on){const lim=mix(.5,4.8,out((t-a)/2.9)),of=ss(T.H1-.1,T.H1+.4,t);CW.forEach((p,i)=>{const u=back((lim-p.r)/.35)*(lim>p.r?1:0)*(1-of),e=Math.max(u,.0001)*2.1,[x,z]=N(p.u,p.v);M4.compose(V.set(x,.014+Math.abs(Math.sin(t*5+p.q*30))*.012,z),QQ.setFromAxisAngle(UP,p.q*6),S.set(e,e,e));cwm.setMatrixAt(i,M4);cwh.setMatrixAt(i,M4)});cwm.instanceMatrix.needsUpdate=cwh.instanceMatrix.needsUpdate=true}}
 document.getElementById('n1').textContent=(Math.round(28*out((t-T.G1-1.6)/1.6))*1e5).toLocaleString('en-US');
 // أعمدة النقاط
 [T.H2,T.H3+.05,T.H3+.75,T.H3+1.45,T.H3+2.1].forEach((a,i)=>PT0[i].set(t>a?.95*Math.max(0,back((t-a)/.55))*(1-ss(T.I1-.2,T.I1+.15,t)):0));
 // البطاقات تدخل للموبايل
 [[C_A,T.I1+.3,-.0,.92,0],[C_B,T.I1+1.25,.0,.42,1]].forEach(([g,a,u0,y,i])=>{const u=back((t-a)/.5)*(t>a?1:0),q=ss(T.I2+.0+i*.22,T.I2+.42+i*.22,t),s0=i?1:-1;g.visible=u>.01&&q<.995;const[x,z]=N(mix(s0*1.3,s0*.1,Math.min(u,1))*(1-q),.1+mix(.5,.06,q));g.position.set(x,mix(y,.7,q)+Math.sin(t*2+i)*.012,z);g.rotation.set(0,NA+(1-Math.min(u,1))*3+Math.sin(t*1.3+i)*.1,0);g.scale.setScalar(Math.max(.01,u*(1-q*.9))*.95)});
'''
dd=seg(" const tx=key(t,1)"," const gh=ss(T.H2",b).replace("PN.forEach(g=>{if(!g.visible)return;","PNS.forEach(g=>{if(!g.visible)return;").replace("cam.near=d*.12","cam.near=d*.06")
o+=dd+" const gh=ss(T.L1,T.R1+1,t);\n "+d[d.index("sun.color.set('#ffe6c4')"):d.index(" post(d,t);")].replace('mix(1.25,.85,gh)','mix(.88,.7,gh)').replace('sa=3.72+t*.008','sa=SA+t*.005').replace('sr*.0011','sr*.0026')
o+=" sun.intensity=5.5;hemi.intensity=.98;U.fd.value=1;\n post(d,t);\n document.getElementById('dim').style.opacity=ss(T.R1-.4,T.R1+.3,t)*.62;\n"
e=d[d.index(" for(const p of P){const i=(t-p.a)"):]
i=w.index('old="V.y=hgt');exec(w[i:w.index("o+=e",i)])
o+=e;open('main.js','w').write(o)
