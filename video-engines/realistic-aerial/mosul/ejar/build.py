# يبني main.js لفيديو "إيجار لو قسط؟" (أربيل) من أدوات لافندر. استعمال: python3 build.py <مجلد mosul>
import sys,os,subprocess,tempfile
R0=os.path.abspath(sys.argv[1])
with tempfile.TemporaryDirectory() as d:
    subprocess.run([sys.executable,R0+'/lavender/build.py',R0],cwd=d,check=True);m=open(d+'/main.js').read()
def seg(a,z=None):
    i=m.index(a);return m[i:m.index(z,i+1)] if z else m[i:]
o=m[:m.index("function screen(t)")].replace(").daoud,T=TJ.T",")[BR],T=TJ.T").replace("'mp','bld']","'mp','bld','mon','lot','doc','bal','gap']")
o+='''
BEL[0].visible=PRF.visible=GNF.visible=false;for(const q of GF)q.visible=false;for(const h of HV)h.so.forEach(p=>p.visible=true);
const LT=(g,s,x,y,z,c)=>{g.direction='ltr';TX(g,s,x,y,z,c);g.direction='rtl'};
function screen(t){const g=SCN.g,W0=660,hd=(s,c)=>{RR(g,0,0,W0,190,0,c);RR(g,250,22,160,30,15,'#1a2027');TX(g,s,330,122,64,'#fff')};g.fillStyle='#eef1f0';g.fillRect(0,0,W0,1300);
 if(t<T.H1-1){hd('الحاسبة','#22303c');const on=(a,y,f)=>{const k=out((t-a)/.25);if(k>0){g.globalAlpha=k;f(y+(1-k)*40);g.globalAlpha=1}};RR(g,35,225,590,640,34,'#fff');on(T.B1+.4,320,y=>{TX(g,'إيجار الشهر',430,y-34,46,'#5a6a75',700);LT(g,'500 $',330,y+45,110)});on(T.B1+1.7,540,y=>{TX(g,'أشهر السنة',430,y-44,46,'#5a6a75',700);LT(g,'× 12',330,y+36,104,'#c9552b')});RR(g,75,675,510,6,3,'#d3dadc');on(T.B1+2.05,775,y=>{RR(g,55,y-72,550,146,28,'#ffd76a');LT(g,'= 6,000 $',330,y+4,104,'#7a3410')});['7','8','9','÷','4','5','6','×','1','2','3','−','0','.','=','+'].forEach((k,i)=>{const x=110+(i%4)*147,y=940+(i/4|0)*92,h=Math.sin(t*9+i*2.1)>.93;RR(g,x-62,y-38,124,78,22,i%4==3?'#ff8a3c':h?'#b9c6ce':'#fff');LT(g,k,x,y+4,50,i%4==3?'#fff':'#22303c')})}
 else{hd('شكد إيجارك؟','#1b86d1');const q=(y,a,s,c)=>{const k=back((t-a)/.3);if(t<a)return;g.save();g.translate(330,y);g.scale(k,k);RR(g,-290,-88,580,176,34,'#fff');g.fillStyle=c;g.beginPath();g.arc(215,0,54,0,7);g.fill();g.fillStyle='#fff';g.beginPath();g.arc(215,-16,19,0,7);g.fill();g.beginPath();g.ellipse(215,34,32,24,0,Math.PI,0);g.fill();LT(g,s,-55,4,84,'#22303c');g.restore()};q(320,T.H1+.1,'400 $','#c9552b');q(530,T.H1+.4,'600 $','#4f9a35');q(740,T.H2+.1,'350 $','#2b6f86');q(950,T.H2+.4,'500 $','#7a4f86');RR(g,40,1090,580,130,60,'#fff');g.strokeStyle='#1b86d1';g.lineWidth=6;g.stroke();TX(g,'وانت شكد؟'.slice(0,Math.max(0,(t-T.H1-.3)*12|0)),370,1156,60,'#1b86d1');g.fillStyle='#1b86d1';g.beginPath();g.moveTo(75,1155);g.lineTo(130,1122);g.lineTo(130,1188);g.fill()}
 SCN.t.needsUpdate=true}
const back0=(g,z=-5)=>{const L=[];for(let i=0;i<150;i++)L.push(T1((R()-.5)*26,z-1-R()*12,.14+R()*.2,1.15));trees(g,L);blk(g,Array.from({length:46},()=>({x:(R()-.5)*26,z:z-3-R()*12,w:.9+R()*.5,d:1+R()*.6,h:.6+R()*.5})))};
const lab=(g,w,h,x,y,z,s,c,z0=150,fg='#fff')=>{const k=CV2(w*600|0,h*600|0);RR(k.g,0,0,w*600,h*600,40,c);k.g.direction=/[0-9]/.test(s)?'ltr':'rtl';TX(k.g,s,w*300,h*305,z0,fg);k.t.needsUpdate=true;const q=new THREE.Mesh(new THREE.PlaneGeometry(w,h),new THREE.MeshBasicMaterial({map:k.t}));q.position.set(x,y,z);g.add(q);return q};
// ===== لوحة الإيجار على الشقة =====
const RS=new THREE.Group();RS.position.set(2.15,2.86,-1.86);G0.tow.add(RS);{const q=SB(RS,1.3,.5,.05,0,0,0,std('#fff'));lab(RS,1.22,.42,0,0,.028,'إيجار','#c9371f',150)}
// ===== أعمدة الفلوس: 5 سنين =====
const MC=[];{const g=G0.mon;back0(g);plane(g,7,3.4,0,.004,0,std('#a79c86'));const bt=tex(600,150,(k)=>{k.fillStyle='#86a271';k.fillRect(0,0,600,150);k.fillStyle='#f3ead0';k.fillRect(200,0,200,150);k.direction='ltr';TX(k,'1,000 $',300,78,54,'#4c6b38')}),bm1=new THREE.MeshStandardMaterial({map:bt,roughness:.85}),bm2=std('#7f9a6a');
 for(let i=0;i<5;i++){const c=new THREE.Group();c.position.set((2-i)*.74,0,0);g.add(c);SB(c,.68,.05,.44,0,.025,0,std('#4a3a2c'));lab(c,.6,.15,0,-.0,.0,'السنة '+(i+1),'#22303c',62).visible=false;const L=[];for(let j=0;j<6;j++){const q=new THREE.Mesh(new THREE.BoxGeometry(.6,.13,.34),[bm2,bm2,bm2,bm2,bm1,bm1]);q.castShadow=q.receiveShadow=true;q.position.set((j%2-.5)*.02,.115+j*.135,0);q.rotation.y=(j%3-1)*.05;c.add(q);L.push(q)}c.L=L;MC.push(c)}}
// ===== الأرض الفارغة والطابوقة =====
const BRK=new THREE.Group();{const g=G0.lot;back0(g);plane(g,2.6,2.2,0,.006,-.3,std('#b08d5e',1));const W=std('#c9b48a');for(let i=0;i<7;i++)for(const s of[-1,1]){cyl(g,.018,.018,.34,-1.3+i*2.6/6,.17,-.3+s*1.1,W,10);if(i<6)cyl(g,.018,.018,.34,s*1.3,.17,-1.4+i*2.2/6,W,10)}const ro=glow('#ffe08a',1.1);for(const s of[-1,1]){box(g,2.6,.012,.012,0,.29,-.3+s*1.1,ro);box(g,.012,.012,2.2,s*1.3,.29,-.3,ro)}
 SB(g,.05,.8,.05,-.32,.4,-.75,std('#6b4526'));SB(g,.05,.8,.05,.32,.4,-.75,std('#6b4526'));SB(g,1.15,.56,.05,0,.82,-.73,std('#fff'));lab(g,1.08,.48,0,.82,-.702,'باسمك: 0','#22303c',112);
 cyl(g,.22,.26,.16,0,.08,.15,std('#d9d2c2'),40);g.add(BRK);BRK.position.set(0,.16,.15);const bk=std('#b5532f',.9);SB(BRK,.3,.12,.16,0,.06,0,bk);for(const x of[-.08,0,.08])cyl(BRK,.022,.022,.004,x,.122,0,std('#5f2413'),16)}
const FM=(g,x,z,s,ry=0)=>{const f=fam.clone();f.position.set(x,.012,z);f.scale.setScalar(s);f.rotation.y=ry;f.visible=true;g.add(f);return f};FM(G0.lot,.62,.55,3.4,-.2);
const DUST=Array.from({length:26},(_,i)=>{const q=new THREE.Mesh(new THREE.BoxGeometry(.035,.03,.03),std(i%3?'#b5532f':'#d98a5e'));q.castShadow=true;q.visible=false;G0.lot.add(q);q.a=R()*6.28;q.v=.35+R()*.7;q.h=.8+R()*.9;return q});
// ===== دبابيس المشاريع على الخريطة =====
const PJ=[[521,452],[300,560],[610,640],[470,600],[250,470],[640,480]].map(p=>[...mp(...p)]);
// ===== أرقام 1 2 3 =====
const NB=['1','2','3'].map((s,i)=>{const t=tex(256,256,(g)=>{g.fillStyle=['#d8572f','#1b78bb','#3f8a2b'][i];g.fillRect(0,0,256,256);g.strokeStyle='rgba(255,255,255,.55)';g.lineWidth=10;g.strokeRect(14,14,228,228);TX(g,s,128,138,190,'#fff')}),q=new THREE.Mesh(new THREE.BoxGeometry(.44,.44,.44),new THREE.MeshStandardMaterial({map:t,roughness:.45}));q.castShadow=q.receiveShadow=true;G0.hero.add(q);return q});
// ===== الأعمدة: إيجار وقسط =====
const BAR=[['#ff7a2e',-.5],['#4fc22f',.5]].map(([c,x])=>{const g=new THREE.Group();g.position.set(x,.02,1.55);G0.cmp.add(g);const b=SB(g,.42,1,.42,0,.5,0,std(c,.35,{emissive:c,emissiveIntensity:.22}));g.b=b;SB(g,.56,.04,.56,0,0,0,std('#22303c'));return g});
// ===== ورقة الحساب والعقد =====
const DOC=CV2(900,1160),DCG=new THREE.Group();{const g=G0.doc;back0(g);plane(g,8,5,0,.004,0,std('#a79c86'));g.add(DCG);DCG.position.set(0,.96,0);DCG.rotation.x=-.08;const q=new THREE.Mesh(slabG(1.42,1.8,.05,.05),std('#7a5232'));q.castShadow=q.receiveShadow=true;DCG.add(q);const f=face(1.32,1.7,.02,DOC.t);f.position.z=.0325;DCG.add(f);SB(DCG,.5,.1,.07,0,.88,.03,std('#aeb4b8',.3,{metalness:.7}));for(const s of[-1,1])SB(g,.07,.5,.3,s*.5,.12,-.1,std('#6b4526'))}
const DP=new THREE.Group();{G0.doc.add(DP);cyl(DP,.022,.022,.5,0,.27,0,std('#1b5fa0',.3),20);cyl(DP,.022,.002,.06,0,-.01,0,std('#e3c08a'),20);cyl(DP,.023,.023,.05,0,.53,0,std('#d9b13c',.3,{metalness:.6}),20)}
function doc(t){const g=DOC.g,W0=900;g.fillStyle='#fbf8ef';g.fillRect(0,0,W0,1160);g.strokeStyle='#e4dcc6';g.lineWidth=3;for(let y=240;y<1150;y+=100){g.beginPath();g.moveTo(50,y);g.lineTo(850,y);g.stroke()}
 if(t<T.F1){RR(g,0,0,W0,170,0,'#2b6f86');TX(g,'التكلفة كل شهر',450,92,92,'#fff');const rw=(y,a,s,c,b)=>{const k=out((t-a)/.25);if(k<=0)return;g.globalAlpha=k;RR(g,50,y-78,800,150,26,b||'#eef3f4');g.direction='rtl';g.textAlign='right';TX(g,s,800,y+2,68,c||'#22303c');g.textAlign='center';MK(g,130,y-2,44,1);g.globalAlpha=1};rw(300,T.E1+.55,'القسط','#22303c','#ffe3cf');rw(490,T.E1+1.15,'الحراسة');rw(660,T.E1+1.4,'المولدة والمصعد');rw(830,T.E1+1.65,'التنظيف');const k=out((t-T.E1-1.95)/.3);if(k>0){g.globalAlpha=k;RR(g,50,935,800,170,30,'#ffd76a');TX(g,'المجموع = تكلفتك',450,1022,74,'#7a3410');g.globalAlpha=1}}
 else{RR(g,0,0,W0,170,0,'#3f6d2a');TX(g,'عقد شراء',450,92,104,'#fff');for(const[y,w]of[[270,760],[350,640],[430,720]])RR(g,850-w,y,w,26,13,'#d9d3c2');const u=out((t-T.G3-.1)/.4);RR(g,50,520,800,220,28,'#fff3c4');g.strokeStyle='#e0a21e';g.lineWidth=10*Math.max(u,.01);g.strokeRect(50,520,800,220);TX(g,'تاريخ التسليم',450,590,86,'#7a3410');TX(g,'يوم / شهر / سنة',450,688,64,'#22303c');for(const[y,w]of[[800,700],[870,560]])RR(g,850-w,y,w,26,13,'#d9d3c2');const s=(t-T.G4-1.2)/.18;if(s>0){g.save();g.translate(300,985);g.rotate(-.16);const q=mix(1.9,1,out(s));g.scale(q,q);g.strokeStyle='#c9371f';g.lineWidth=14;g.strokeRect(-210,-85,420,170);TX(g,'ثابت',0,6,130,'#c9371f');g.restore()}}
 DOC.t.needsUpdate=true}
// ===== الميزان: المقدمة وراحتك =====
const BM=new THREE.Group(),PNL=[],BLG=G0.bal;{const g=BLG;back0(g);plane(g,7,4,0,.004,0,std('#a79c86'));const Y=std('#c79a3a',.3,{metalness:.7});cyl(g,.42,.5,.1,0,.05,0,std('#4a3a2c'),50);cyl(g,.035,.05,1.5,0,.8,0,Y);const s0=new THREE.Mesh(new THREE.SphereGeometry(.075,24,18),Y);s0.position.set(0,1.58,0);s0.castShadow=true;g.add(s0);BM.position.set(0,1.5,0);g.add(BM);SB(BM,1.7,.05,.05,0,0,0,Y);for(const s of[-1,1]){const p=new THREE.Group();g.add(p);p.s=s;for(let i=0;i<3;i++){const a=i*2.094+.5,l=.72,q=new THREE.Mesh(new THREE.CylinderGeometry(.005,.005,l,6),Y);q.position.set(Math.cos(a)*.17,-.35,Math.sin(a)*.17);q.lookAt(0,0,0);q.quaternion.setFromUnitVectors(UP,new THREE.Vector3(-Math.cos(a)*.34,.7,-Math.sin(a)*.34).normalize());p.add(q)}cyl(p,.38,.3,.05,0,-.72,0,Y,50);PNL.push(p)}}
const BMO=mny(PNL[0],'المقدمة',0,0,1);BMO.position.y=-.695;BMO.scale.setScalar(.42);const BFM=FM(PNL[1],0,.05,4.6);BFM.position.y=-.69;
// ===== إيجار وقسط سوا =====
const GP=G0.gap;back0(GP,-4.5);plane(GP,30,1.1,0,.006,2.1,std('#55565a'));plane(GP,7,4,0,.004,-.6,std('#b39d78'));const GT=tower(GP,0,0,8);GT.position.set(-.78,0,-.7);GT.scale.setScalar(.46);const GA=apt(GT,5),GS=[BS[1].clone(),BS[2].clone()];GS.forEach(q=>{q.position.set(.72,0,-.3);q.scale.setScalar(.95);q.visible=true;GP.add(q)});const GV=villa(GP,.72,-.3,0),GF2=FM(GP,-.02,1.2,3.6),BIL=[];{const bt=tex(200,100,g=>{g.fillStyle='#7f9a6a';g.fillRect(0,0,200,100);g.strokeStyle='#eef3e0';g.lineWidth=6;g.strokeRect(8,8,184,84);TX(g,'$',100,54,70,'#fff')}),bm=new THREE.MeshStandardMaterial({map:bt,roughness:.8,side:2});for(const s of[-1,1])for(let i=0;i<9;i++){const q=new THREE.Mesh(new THREE.BoxGeometry(.17,.09,.012),bm);q.castShadow=true;q.s=s;q.i=i;GP.add(q);BIL.push(q)}}
const KEY=new THREE.Group();{const Y=std('#e0b13a',.25,{metalness:.75});GP.add(KEY);const r=new THREE.Mesh(new THREE.TorusGeometry(.1,.028,14,40),Y);r.position.y=.14;KEY.add(r);SB(KEY,.045,.3,.04,0,-.1,0,Y);SB(KEY,.09,.035,.04,.05,-.17,0,Y);SB(KEY,.07,.035,.04,.04,-.23,0,Y);KEY.children.forEach(q=>q.castShadow=true)}
'''
o+=seg("function pin(p,t0","\n")+"\nconst PNS=PJ.map(([x,z])=>{const g=pin(new THREE.Vector3(SX('map')+x,.12,z),0);g.sz=.42;return g});\n"
o+='''
let K;const SH=[
['tow',0,[[0,2.1,2.1,-2.4,11.5,-24,10],[1.6,2.15,2.35,-2.4,9.6,-14,9]]],
['tow',1.62,[[1.62,2.15,3.05,-2.2,6.2,-8,7],[T.A2-.1,2.15,3.1,-2.2,5.0,-2,6]]],
['tow',T.A2-.1,[[T.A2-.1,0,.8,1.6,6.8,-14,9],[T.B1+1.4,0,.76,1.6,5.0,-3,8],[T.B2-.1,0,.74,1.6,4.2,5,9]]],
['mon',T.B2-.1,[[T.B2-.1,.9,.4,0,8.5,-16,16],[T.B2+.95,0,.42,0,12.6,-4,15],[T.B3-.1,0,.45,0,11.6,3,13]]],
['lot',T.B3-.1,[[T.B3-.1,.05,.42,0,6.8,-18,17],[T.C1-.4,.05,.44,0,5.3,-4,13],[T.C1-.1,.05,.44,0,5.2,-2,13]]],
['map',T.C1-.1,[[T.C1-.1,0,0,-.6,38,-8,58],[T.C1+1.2,.3,0,-1.6,31,2,52]]],
['mp',T.C1+1.2,[[T.C1+1.2,.4,0,0,38,26,36],[T.C2-.1,.4,0,0,31,14,31]]],
['cmp',T.C2-.1,[[T.C2-.1,0,1.2,.6,13,-12,12],[T.D1-.1,0,1.05,.9,10.4,3,11]]],
['hero',T.D1-.1,[[T.D1-.1,0,.42,1.2,8.2,-16,13],[T.E1-.1,0,.42,1.4,6.4,6,12]]],
['doc',T.E1-.1,[[T.E1-.1,0,.95,0,7.4,-18,9],[T.F1-.1,0,.93,0,6.1,8,8]]],
['bal',T.F1-.1,[[T.F1-.1,0,.95,0,9.6,-18,12],[T.F2+1.9,0,.9,0,8.4,2,9],[T.G1-.1,0,.88,0,8.3,10,9]]],
['gap',T.G1-.1,[[T.G1-.1,0,.6,0,10.5,-12,14],[T.G2-.1,0,.55,.1,8.8,4,12]]],
['gap',T.G2-.1,[[T.G2-.1,.5,.5,0,6.6,24,12],[T.G3-.1,.6,.48,0,5.6,14,11]]],
['doc',T.G3-.1,[[T.G3-.1,0,.95,0,7.2,16,9],[T.G4+1.15,0,.93,0,6.0,2,8],[T.H1-.1,0,.92,0,5.8,-3,8]]],
['cmp',T.H1-.1,[[T.H1-.1,0,.78,2.7,6.4,-10,9],[T.R1-.45,0,.76,2.7,5.2,2,9]]],
['hero',T.R1-.45,[[T.R1-.45,0,.45,.1,5.6,-18,12],[T.R1+6,0,.55,.1,8.6,14,17]]]];
for(const s of SH)for(const k of s[2]){k[1]+=SX(s[0]);k[4]=Math.log(k[4])}
'''
o+=seg("function key(t,j)","const ov=document")+seg("const ov=document","\npp(")
i=o.rindex("const n=s=>") if "const n=s=>" in o else -1
if i<0:o+="\n"+seg("const n=s=>","\npp(")+"\n"
o+='''
pp('ساكن بالإيجار بأربيل؟','',540,240,96,0,-1,T.A2-.12);pp('هذا الفيديو إلك','r',540,395,92,0,1.75,T.A2-.12,'y');pp('خلي نحسبها سوا','',540,240,104,0,T.A2+.02,T.B1-.08,'y');
pp('إيجارك '+n('500$')+' بالشهر','',540,240,92,0,T.B1+.05,T.B2-.12);pp('يعني '+n('6,000$')+' بالسنة','r',540,385,96,0,T.B1+2.0,T.B2-.12,'y');
pp('وبخمس سنين','',540,240,100,0,T.B2+.02,T.B3-.12);pp(n('30')+' ألف دولار','r',540,390,124,0,T.B2+.95,T.B3-.12,'y');MC.forEach((c,i)=>pp('سنة '+n(i+1),'',0,0,31,0,T.B2+.1+i*.2,T.B3-.4,'y',{w:at('mon',(2-i)*.74,.0,.25),dx:0,dy:20,mn:500}));
pp('وبالأخير','',540,240,92,0,T.B3+.02,T.C1-.14);pp('ولا طابوقة باسمك!','r',540,385,104,0,T.B3+.62,T.C1-.13,'y');
pp('مشاريع بأربيل','',540,240,96,0,T.C1+.3,T.C2-.12);pp('بمقدمة قليلة','gr',540,390,104,0,T.C1+1.24,T.C2-.12,'y',{css:GN});pp('وأقساط لسنين','',540,540,88,0,T.C1+2.4,T.C2-.12,'y',{css:BU});
pp('وممكن القسط','',540,240,92,0,T.C2+.02,T.D1-.13);pp('أقل من إيجارك','gr',540,385,108,0,T.C2+.95,T.D1-.12,'y',{css:GN});
pp('الإيجار','r',0,0,58,0,T.C2+.2,T.D1-.35,'y',{w:at('cmp',-.5,1.62,1.55),dx:-20,dy:-125,mn:540});pp('القسط','gr',0,0,58,0,T.C2+.5,T.D1-.35,'y',{w:at('cmp',.5,1.1,1.55),dx:20,dy:-125,mn:540,css:GN});
pp('بس قبل لا تترك الإيجار','',540,240,88,0,T.D1+.02,T.E1-.12);pp('انتبه لثلاث أشياء','r',540,385,100,0,T.D1+1.7,T.E1-.12,'y');
const hd3=(i,s,c,a,b,z=92)=>pp(n(i)+' &nbsp;'+s,'r',540,240,z,0,a,b,'x',{css:c});
hd3(1,'القسط ويا الخدمات','background:linear-gradient(180deg,#dc6233,#bf4a22)',T.E1+.02,T.F1-.12,84);pp('القسط وحده ما يكفي!','',540,390,92,0,T.E2+.02,T.F1-.12,'y');
hd3(2,'المقدمة',BU,T.F1+.02,T.G1-.12,108);pp('تدفعها وانت مرتاح','gr',540,395,88,0,T.F2+.65,T.F2+2.05,'y',{css:GN});pp('لا تكسر نفسك بيها!','r',540,395,88,0,T.F2+2.1,T.G1-.12,'y');
hd3(3,'فترة إيجار وقسط سوا',GN,T.G1+.02,T.G3-.12,80);pp('لحد ما تستلم','',540,390,96,0,T.G2+.02,T.G3-.12,'y');
pp('إيجار','r',0,0,56,0,T.G1+1.9,T.G2-.35,'y',{w:at('gap',-.78,1.75,-.4),dx:0,dy:-60,mn:540});pp('قسط','gr',0,0,56,0,T.G1+2.35,T.G2-.35,'y',{w:at('gap',.72,1.1,-.3),dx:0,dy:-100,mn:540,css:BU});
pp('خلي تاريخ التسليم','',540,240,96,0,T.G3+.02,T.H1-.12);pp('ثابت بالعقد','gr',540,390,112,0,T.G4+1.2,T.H1-.12,'y',{css:GN});
pp('اكتب بالتعليقات','',540,240,96,0,T.H1+.02,T.R1-.45);pp('شكد تدفع إيجار هسه؟','r',540,390,84,0,T.H2+.02,T.R1-.45,'y');
const nt=(h,a,b)=>pp(h,'',540,1665,26,0,a,b,'f',{css:'background:rgba(10,18,26,.55);color:#e8edf0;box-shadow:none;border:0;font-weight:500;padding:6px 20px 9px;border-radius:9px'});nt('مثال للحساب، الإيجار يختلف من مكان لمكان',3.5,T.B3-.15);nt('رسم توضيحي، ما مشروع معين',T.C1,T.C2-.15);nt('مثال توضيحي، القسط يختلف حسب المشروع والمقدمة والمدة',T.C2,T.D1-.15);nt('رسم توضيحي',T.E1,T.H1-.15);
if(BR=='rovira'){pp('<img src="logo0.png" style="height:330px;display:block">','',540,500,40,0,T.R1-.2,99,'y',{css:'background:#fff;padding:46px 90px'});pp('تابع روڤيرا العقارية','r',540,975,84,0,T.R1+.2,99);pp('حتى تطلع من الإيجار وانت فاهم','g',540,1130,54,0,T.R2,99)}else{
'''
o+=seg("pp('عقارات داود'","\n")+"\nfor(const p of P)if(p.css)p.e.style.cssText+=p.css;\n"
o+=seg("function setText","const SA=")
o+=seg("const SA="," // الشقة المضوية")
o+='''
 on(TA,nm=='tow'&&t<T.A2?wn(.15,T.A2+1):0,.42);RS.visible=t<T.A2;RS.rotation.z=Math.sin(t*2.2)*.03;CA.visible=false;fam.visible=t>T.R1-.6;for(const q of[LOTF,GARF,CRN])q.visible=false;
 {const h=nm=='cmp'&&t>T.H1-.11,v=nm=='tow'&&t>T.A2-.11||h,a=h?wn(T.H1-.12,99):wn(T.A2-.1,T.B2+1);pop(PHB,v?a*1.05:0);PHB.position.set(SX(nm),0,h?2.7:1.6);PHN.rotation.y=Math.sin(t*.9)*.09+(1-Math.min(a,1))*2.2;PHN.position.y=.7+Math.sin(t*1.7)*.008;if(v)screen(t)}
 // فلوس السنين
 MC.forEach((c,i)=>c.L.forEach((q,j)=>{const a=(t-T.B2-.02-i*.2-j*.035)/.26,f=ss(T.B3-.55+i*.05,T.B3-.05,t);q.visible=a>0;q.position.y=.115+j*.135+(1-out(a))*1.4+f*f*(1.5+j*.25);q.rotation.y=(j%3-1)*.05+f*2*(j%2?1:-1)}));
 // الطابوقة
 {const b=T.B3+.95,u=wn(T.B3-.05,99,.4);BRK.visible=t<b;BRK.scale.setScalar(Math.max(u,.01)*1.15);BRK.rotation.y=t*.9;BRK.position.y=.16+.04*Math.abs(Math.sin(t*3))+ss(b-.35,b,t)*.12;const k=t-b;DUST.forEach(q=>{q.visible=k>0&&k<1.5;if(q.visible){const h=.3+q.h*k-1.9*k*k;q.position.set(Math.cos(q.a)*q.v*Math.min(k,.9),Math.max(.02,h),.15+Math.sin(q.a)*q.v*Math.min(k,.9));q.rotation.set(k*7+q.a,k*5,0);q.scale.setScalar(1-ss(1,1.5,k)*.99)}})}
 PNS.forEach((g,i)=>{const u=(t-T.C1-.2-i*.13)/.35;g.visible=nm=='map'&&u>0;g.position.set(g.p.x,g.p.y+(1-out(u))*6+Math.sin(t*3+i)*.03,g.p.z)});
 // الأعمدة
 BAR.forEach((g,i)=>{const v=nm=='cmp'&&t<T.D1,h=[1.6,1.08][i]*back((t-T.C2-.05-i*.3)/.55)*(t>T.C2+.05+i*.3?1:0);g.visible=v&&h>.01;g.b.scale.y=Math.max(h,.01);g.b.position.y=Math.max(h,.01)/2+.02});
 NB.forEach((q,i)=>{const v=nm=='hero'&&t<T.E1,u=(t-T.D1-1.7-i*.2)/.4;q.visible=v&&u>0;const k=cl(u),h=k<.7?(1-(k/.7)**2)*1.6:.12*Math.sin((k-.7)/.3*Math.PI);q.position.set((i-1)*-.56,.235+h,1.75);q.rotation.set(0,(1-out(u))*3+Math.sin(t*1.3+i)*.14,0)});
 if(nm=='doc'){doc(t);DCG.rotation.y=Math.sin(t*.9)*.05;const w=t<T.F1?T.E1:T.G3,y=t<T.F1?mix(1.35,.55,cl((t-w-.4)/1.7)):1.0;DP.position.set(-.66+Math.sin(t*7)*.05,y+Math.sin(t*9)*.015,.2);DP.rotation.set(.45,0,.42)}
 // الميزان
 {const c=ss(T.F2+1.95,T.F2+2.35,t),a=Math.sin(t*1.6)*.03*(1-c)+c*(.36+.03*Math.sin(t*11)*Math.exp(-(t-T.F2-2.2)*1.6));BM.rotation.z=a;PNL.forEach(p=>{p.position.set(Math.cos(a)*.82*p.s,1.5+Math.sin(a)*.82*p.s,0);p.rotation.z=Math.sin(t*2+p.s)*.02});BMO.scale.setScalar(.42*mix(1,1.4,back((t-T.F2-1.9)/.35)*(t>T.F2+1.9?1:0)))}
 // إيجار وقسط
 {const g2=t>T.G2-.12,bt=t>T.G2+.3;GS[0].visible=t<T.G1+2;GS[1].visible=!GS[0].visible&&!bt;GV.visible=bt;GV.scale.setScalar(.95*Math.max(.05,mix(.6,1,back((t-T.G2-.3)/.35))));on(GA,wn(T.G1+.3,T.G2+.1),.42);BIL.forEach(q=>{const s=q.s,a0=T.G1+(s<0?1.7:2.2),k=((t-a0)*.62-q.i*.111);const f=((k%1)+1)%1;q.visible=t>a0&&k>0&&(s>0?t<T.G2+.3:t<T.G2-.1);const x0=-.02+s*.08,x1=s<0?-.78:.72,z0=1.15,z1=s<0?-.1:-.2;q.position.set(mix(x0,x1,f),.35+Math.sin(f*Math.PI)*.75+f*.25*(s<0?1.6:.6),mix(z0,z1,f));q.rotation.set(t*2+q.i,t*1.5+q.i,0);q.scale.setScalar(Math.min(1,Math.min(f,1-f)*8)+.001)});const u=wn(T.G2+.45,99);KEY.visible=u>.01&&g2;KEY.scale.setScalar(Math.max(u,.01)*1.1);KEY.position.set(.55,.62+Math.sin(t*2.4)*.03,.75);KEY.rotation.y=t*2}
'''
o+=seg(" const tx=key(t,1)")
o=o.replace(";for(const h of HV)h.so.forEach(p=>p.visible=true);",";for(const h of HV)h.so.forEach(p=>{p.visible=true;p.position.y=.88});",1)
open('main.js','w').write(o)
