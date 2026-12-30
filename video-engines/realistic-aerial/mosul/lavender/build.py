# يبني main.js لفيديو "لافندر: شقة لو فيلا" (أربيل). استعمال: python3 build.py <مجلد mosul>
import sys,os,subprocess,tempfile
R0=os.path.abspath(sys.argv[1])
with tempfile.TemporaryDirectory() as d:
    subprocess.run([sys.executable,R0+'/kindi2/build.py',R0],cwd=d,check=True);m=open(d+'/main.js').read()
def seg(a,z=None):
    i=m.index(a);return m[i:m.index(z,i+1)] if z else m[i:]
o=m[:m.index("// ===== الموصل")]+"const hgt=()=>0,ST=150;\n"
o+=seg("const vh=(x,y)","function hgt")
g=seg("const gm=","const SZ=").replace("vec2 p=wp.xz;","vec2 p=wp.xz-vec2(floor(wp.x/150.+.5)*150.,0.);")
i=g.index(" // أرض المدينة");j=g.index("float n5=",i);g=g[:i]+g[j:]
g=g.replace("smoothstep(12.,14.5,R)","smoothstep(9.,13.,R)*(wp.x>520.&&wp.x<680.?0.:1.)")
o+=g+"const far=new THREE.Mesh(new THREE.PlaneGeometry(3000,1400),gm);far.rotation.x=-Math.PI/2;far.position.set(450,-.004,0);far.receiveShadow=true;sc.add(far);\n"
o+=seg("function ribbon(","const river")+seg("const vg=","function sh()")+seg("const M4=","const B=[]")+seg("const bmat=","const bm=inst")+seg("const ig=","const tm=inst")
o+=seg("// العائلة","sc.add(fam)")+seg("const CC=new","sun.shadow.normalBias")+"const RE='#ff3b2a',GR='#58c03a',BL='#28a8ff';\n"
o+=seg("const std=(c",",grp=")+";const SB=(g,...a)=>{const q=box(g,...a);q.castShadow=q.receiveShadow=true;return q};\n"
o+=seg("await Promise.all([500,700,900].map(w=>document.fonts.load(w+' 40px","// ===== الموبايل")
o+='''
// ===== مسارح: كل مشهد بمكانه، ويظهر وحده =====
const NS=['cmp','tow','hero','plan','map','mp','bld'],G0={};NS.forEach((n,i)=>{const g=new THREE.Group();g.position.x=i*ST;sc.add(g);G0[n]=g});const SX=n=>NS.indexOf(n)*ST;
const trees=(g,L)=>{const o=inst(ig,tmt,L);g.add(o);L.forEach((q,i)=>{const s=q.s,h=q.h||1;M4.compose(V.set(q.x,s*.72*h,q.z),QQ.setFromAxisAngle(UP,i),S.set(s,s*h,s));o.setMatrixAt(i,M4)});return o};
const GC=['#5a7034','#6a8040','#4b6230','#74874c','#526a38'],tc=()=>GC[R()*5|0],T1=(x,z,s,h,c)=>({x,z,s,h,c:c||tc()});
const blds=(g,L)=>{const ge=vg.clone();ge.setAttribute('aS',new THREE.InstancedBufferAttribute(new Float32Array(L.flatMap(b=>[b.w,b.h,b.d,(b.g?1:0)+R()*.98])),4));const o=inst(ge,bmat,L);g.add(o);L.forEach((b,i)=>{M4.compose(V.set(b.x,0,b.z),QQ.setFromAxisAngle(UP,b.a||0),S.set(b.w,b.h,b.d));o.setMatrixAt(i,M4)});return o};
const plane=(g,w,d,x,y,z,ma)=>{const q=new THREE.Mesh(new THREE.PlaneGeometry(w,d),ma);q.rotation.x=-Math.PI/2;q.position.set(x,y,z);q.receiveShadow=true;g.add(q);return q};
const cyl=(g,r1,r2,h,x,y,z,ma,n=20)=>{const q=new THREE.Mesh(new THREE.CylinderGeometry(r1,r2,h,n),ma);q.position.set(x,y,z);q.castShadow=q.receiveShadow=true;g.add(q);return q};
const tex=(w,h,f,rx,ry)=>{const k=CV2(w,h);f(k.g,w,h);if(rx){k.t.wrapS=k.t.wrapT=THREE.RepeatWrapping;k.t.repeat.set(rx,ry)}k.t.needsUpdate=true;return k.t};
// جبال بالأفق
{const g=new THREE.PlaneGeometry(130,26,150,30);g.rotateX(-Math.PI/2);const p=g.attributes.position;for(let i=0;i<p.count;i++){const x=p.getX(i),z=p.getZ(i);p.setY(i,ridge(x*.06+3,z*.06)*7*ss(13,2,Math.abs(z))*ss(65,40,Math.abs(x)))}g.computeVertexNormals();for(const n of NS){const q=new THREE.Mesh(g,std('#8f8a72',1));q.position.set(0,-.2,-62);G0[n].add(q)}}
// ===== خامات الفيلا =====
const stoneT=tex(512,512,(g,w,h)=>{g.fillStyle='#d3bd9c';g.fillRect(0,0,w,h);for(let y=0;y<8;y++)for(let x=-1;x<4;x++){const v=R()*26-13;g.fillStyle=`rgb(${211+v|0},${188+v|0},${155+v|0})`;g.fillRect(x*170+(y%2)*85,y*64,168,62)}for(let i=0;i<1500;i++){g.fillStyle=R()<.5?'rgba(120,90,55,.07)':'rgba(255,245,225,.1)';g.fillRect(R()*w,R()*h,30+R()*90,1.5)}},2,2);
const ST1=new THREE.MeshStandardMaterial({map:stoneT,roughness:.85}),WH=std('#efeae0',.8),GY=std('#d6d2c9',.75),DK=std('#24272c',.4,{metalness:.3}),PV=new THREE.MeshStandardMaterial({roughness:.9,map:tex(512,512,(g,w,h)=>{g.fillStyle='#b9ad9b';g.fillRect(0,0,w,h);for(let y=0;y<8;y++)for(let x=0;x<8;x++){const v=R()*22-11;g.fillStyle=`rgb(${188+v|0},${176+v|0},${158+v|0})`;g.fillRect(x*64+1,y*64+1,62,62)}},1,2)});
const LW=new THREE.MeshStandardMaterial({roughness:1,map:tex(512,512,(g,w,h)=>{g.fillStyle='#4d7030';g.fillRect(0,0,w,h);for(let i=0;i<30000;i++){const v=R();g.fillStyle=`rgba(${70+v*60|0},${100+v*60|0},${36+v*30|0},.5)`;g.fillRect(R()*w,R()*h,1.5,4)}},1,1)});
const winT=tex(256,384,(g,w,h)=>{const q=g.createLinearGradient(0,0,0,h);q.addColorStop(0,'#ffdf9e');q.addColorStop(.6,'#f0b566');q.addColorStop(1,'#b97a3c');g.fillStyle=q;g.fillRect(0,0,w,h);for(const s of[0,1])for(let i=0;i<7;i++){g.fillStyle=`rgba(255,246,228,${.5+.25*(i%2)})`;g.fillRect(s?w-(i+1)*11:i*11,0,11,h)}g.fillStyle='rgba(60,80,110,.32)';g.beginPath();g.moveTo(90,0);g.lineTo(190,0);g.lineTo(80,h);g.lineTo(0,h);g.fill();g.fillStyle='#1d2024';g.fillRect(0,0,w,14);g.fillRect(0,h-14,w,14);g.fillRect(0,0,14,h);g.fillRect(w-14,0,14,h);g.fillRect(w/2-9,0,18,h)}),WN=new THREE.MeshBasicMaterial({map:winT});WN.color.setScalar(1.0);
const doorT=tex(400,620,(g,w,h)=>{g.fillStyle='#1b1d21';g.fillRect(0,0,w,h);for(const s of[0,1]){const x=20+s*190;g.fillStyle='#e0a85e';g.fillRect(x,24,170,400);g.save();g.beginPath();g.rect(x,24,170,400);g.clip();g.strokeStyle='#15171a';g.lineWidth=11;for(const c of[-20,190]){g.beginPath();g.ellipse(x+c,224,120,170,0,0,7);g.stroke()}g.beginPath();g.ellipse(x+85,224,46,150,0,0,7);g.stroke();g.restore();g.strokeStyle='#b98a45';g.lineWidth=5;g.strokeRect(x,24,170,400);for(const c of[50,120]){g.save();g.translate(x+c,515);g.rotate(.785);g.strokeRect(-24,-24,48,48);g.restore()}}g.fillStyle='#d9b66a';g.fillRect(188,290,8,60);g.fillRect(204,290,8,60)}),DR=new THREE.MeshBasicMaterial({map:doorT});
const railT=tex(512,160,(g,w,h)=>{g.strokeStyle='#1c1e22';g.lineWidth=9;g.strokeRect(4,6,w-8,h-12);g.lineWidth=6;for(let i=0;i<=16;i++){g.beginPath();g.moveTo(i*32,0);g.lineTo(i*32,h);g.stroke();if(i<16&&i%2){g.beginPath();g.arc(i*32+16,h/2,13,0,7);g.stroke()}}}),RL=new THREE.MeshBasicMaterial({map:railT,transparent:true,side:2,alphaTest:.3});
const archS=(w,h,k=.32)=>{const s=new THREE.Shape();s.moveTo(-w/2,0);s.lineTo(w/2,0);s.lineTo(w/2,h*(1-k));s.quadraticCurveTo(w/2,h,0,h);s.quadraticCurveTo(-w/2,h,-w/2,h*(1-k));s.closePath();return s};
const uvf=(ge,w,h)=>{const p=ge.attributes.position,u=ge.attributes.uv;for(let i=0;i<p.count;i++)u.setXY(i,p.getX(i)/w+.5,p.getY(i)/h);return ge};
const archP=(g,w,h,x,y,z,ma,k)=>{const q=new THREE.Mesh(uvf(new THREE.ShapeGeometry(archS(w,h,k),14),w,h),ma);q.position.set(x,y,z);g.add(q);return q};
const archF=(g,w,h,b,d,x,y,z,ma,k)=>{const s=archS(w+2*b,h+b,k);s.holes.push(new THREE.Path(archS(w,h,k).getPoints(14)));const q=new THREE.Mesh(new THREE.ExtrudeGeometry(s,{depth:d,bevelEnabled:false,curveSegments:14}),ma);q.position.set(x,y,z);q.castShadow=q.receiveShadow=true;g.add(q);return q};
const corn=(g,w,d,x,y,z)=>{SB(g,w,.016,d,x,y,z,GY);SB(g,w+.03,.014,d+.03,x,y+.015,z,WH);SB(g,w+.055,.012,d+.055,x,y+.028,z,GY)};
const leaf=std('#3f6a34',.9),lampM=glow('#ffd28a',1.7);
const palm=(g,x,y,z,s)=>{const q=new THREE.Group();q.position.set(x,y,z);cyl(q,.016,.012,.03,0,.015,0,std('#cfc7b6'),12);for(let i=0;i<11;i++){const l=new THREE.Mesh(new THREE.ConeGeometry(.009,.085,4),leaf),a=i*2.4,e=.35+R()*.8;l.scale.z=.35;l.position.set(Math.cos(a)*Math.sin(e)*.04,.045+Math.cos(e)*.04,Math.sin(a)*Math.sin(e)*.04);l.rotation.set(Math.sin(a)*e,0,-Math.cos(a)*e);l.castShadow=true;q.add(l)}q.scale.setScalar(s);g.add(q)};
const car=(g,x,z,ry,co)=>{const c=new THREE.Group();c.position.set(x,0,z);c.rotation.y=ry;SB(c,.17,.045,.42,0,.055,0,std(co,.25,{metalness:.4}));SB(c,.15,.045,.23,0,.097,-.02,std('#10151b',.12));SB(c,.14,.01,.2,0,.122,-.02,std(co,.25,{metalness:.4}));for(const s of[-1,1]){SB(c,.035,.014,.006,s*.06,.06,.211,std('#fff',.3,{emissive:'#fff',emissiveIntensity:.6}));SB(c,.035,.014,.006,s*.06,.06,-.211,std('#b3201a',.4))}for(const a of[-1,1])for(const b of[-1,1]){const w=cyl(c,.032,.032,.03,a*.08,.032,b*.13,std('#15161a'),16);w.rotation.z=Math.PI/2}g.add(c)};
// بيوت الخلفية
const bkT=tex(768,512,(g,w,h)=>{g.fillStyle='#dccbad';g.fillRect(0,0,w,h);for(let y=0;y<16;y++){g.fillStyle='rgba(140,110,70,.12)';g.fillRect(0,y*32,w,2)}g.fillStyle='#f0ebe0';g.fillRect(0,0,w,34);g.fillRect(0,246,w,18);for(const y of[70,300])for(let i=0;i<4;i++){const x=48+i*180;g.fillStyle='#f0ebe0';g.fillRect(x-12,y-12,124,164);g.fillStyle=(i+y)%3?'#3b4a58':'#e9bd7c';g.fillRect(x,y,100,140);g.fillStyle='#23272c';g.fillRect(x+47,y,6,140)}}),bkM=[new THREE.MeshStandardMaterial({map:bkT,roughness:.85})];const blk=(g,L)=>{const a=bkM[0],rf=std('#ddd5c6',.9),o=inst(new THREE.BoxGeometry(1,1,1).translate(0,.5,0),[a,a,rf,rf,a,a],L.map(q=>({...q,c:'#fff'})));g.add(o);L.forEach((b,i)=>{M4.compose(V.set(b.x,0,b.z),QQ.identity(),S.set(b.w,b.h,b.d));o.setMatrixAt(i,M4)})};
// ===== الفيلا: منقولة من صور المشروع (كل 1 = 10 متر) =====
function villa(par,x,z,yard=1){const g=new THREE.Group();g.position.set(x,0,z);par.add(g);const D0=1.5,H0=.68;
 SB(g,.96,H0,D0,0,H0/2,-D0/2,ST1);SB(g,.98,.05,D0+.02,0,.025,-D0/2,GY);corn(g,.98,D0+.02,0,H0,-D0/2);
 SB(g,.94,.12,D0-.04,0,H0+.09,-D0/2,WH);SB(g,.86,.11,D0-.14,0,H0+.12,-D0/2,GY);SB(g,.6,.24,.5,0,H0+.14,-.24,WH);corn(g,.62,.52,0,H0+.26,-.24);
 // البرج الوسطي
 SB(g,.42,.72,.12,0,.36,.05,ST1);corn(g,.44,.15,0,.72,.045);for(const s of[-1,1]){SB(g,.07,.38,.07,s*.185,.19,.145,ST1);SB(g,.09,.05,.09,s*.185,.025,.145,GY);corn(g,.075,.075,s*.185,.375,.145);SB(g,.05,.17,.03,s*.17,.6,.12,ST1);corn(g,.05,.03,s*.17,.68,.12)}
 SB(g,.44,.085,.13,0,.445,.12,ST1);corn(g,.46,.16,0,.487,.115);archF(g,.23,.36,.028,.05,0,.0,.11,WH,.24);archP(g,.23,.36,0,.0,.1125,WH,.24);const dr=new THREE.Mesh(new THREE.PlaneGeometry(.19,.285),DR);dr.position.set(0,.152,.1145);g.add(dr);SB(g,.03,.045,.03,0,.385,.165,GY);SB(g,.34,.02,.12,0,.01,.2,GY);
 archF(g,.19,.17,.018,.02,0,.52,.108,WH,.4);archP(g,.19,.17,0,.52,.111,WH,.4);
 for(const s of[-1,1]){const X=s*.345;// جناح
  const a=new THREE.Mesh(new THREE.PlaneGeometry(.17,.25),WN);a.position.set(X,.165,.004);g.add(a);SB(g,.2,.02,.025,X,.3,.006,WH);for(const e of[-1,1])SB(g,.014,.26,.022,X+e*.093,.165,.004,WH);
  archP(g,.16,.24,X,.4,.004,WN,.2);archF(g,.16,.24,.018,.02,X,.4,0,WH,.2);SB(g,.02,.035,.03,X,.65,.01,GY);
  SB(g,.28,.055,.15,X+s*.01,.365,.075,WH);SB(g,.3,.014,.17,X+s*.01,.398,.075,GY);const r=new THREE.Mesh(new THREE.PlaneGeometry(.285,.08),RL);r.position.set(X+s*.01,.443,.152);g.add(r);const r2=new THREE.Mesh(new THREE.PlaneGeometry(.14,.08),RL);r2.rotation.y=Math.PI/2;r2.position.set(X+s*.152,.443,.082);g.add(r2);
  for(const e of[-.09,0,.09]){const l=new THREE.Mesh(new THREE.SphereGeometry(.008,10,8),lampM);l.position.set(X+e,.336,.12);g.add(l)}palm(g,X+s*.06,.405,.11,1.25);palm(g,s*.13,.53,.15,1.1);
  for(const zz of[-.35,-.8,-1.2])for(const y of[.15,.42]){const w1=new THREE.Mesh(new THREE.PlaneGeometry(.13,.17),WN);w1.rotation.y=s*Math.PI/2;w1.position.set(s*.4815,y+.05,zz);g.add(w1)}}
 // ألواح شمسية
 const so=[];for(let i=0;i<3;i++)for(let j=0;j<3;j++){const p=new THREE.Group();p.position.set(-.25+i*.25,H0+.2,-.68-j*.24);const b=SB(p,.22,.012,.19,0,.05,0,new THREE.MeshStandardMaterial({map:solT(),roughness:.18,metalness:.4,emissive:'#0a2350',emissiveIntensity:.5}));b.rotation.x=.42;SB(p,.01,.05,.01,-.08,.03,-.06,GY);SB(p,.01,.05,.01,.08,.03,-.06,GY);p.visible=false;g.add(p);so.push(p)}g.so=so;
 if(yard){plane(g,1.16,2.56,0,.004,-.28,PV);plane(g,.54,.92,.29,.008,.52,LW);plane(g,.1,.5,-.2,.009,.68,LW);for(const s of[-1,1])SB(g,.022,.15,.95,s*.575,.075,.52,WH);SB(g,.022,.2,1.6,-.575,.1,-.76,WH);SB(g,.022,.2,1.6,.575,.1,-.76,WH);SB(g,1.16,.2,.022,0,.1,-1.57,WH);for(let i=0;i<4;i++)plane(g,.3,.06,.28,.0105,.3+i*.1,GY);
  const L=[];for(const[a,b]of[[.5,.2],[.5,.45],[.5,.7],[.5,.93],[-.2,.5],[-.2,.72],[-.2,.92]])L.push(T1(a,b,.036,3.2,'#46632c'));for(const[a,b,s]of[[.42,.32,.04],[.42,.58,.045],[.1,.92,.045],[.2,.94,.038],[.35,.92,.045],[.42,.82,.04],[-.2,.6,.034],[-.2,.83,.034],[.12,.17,.035],[.2,.15,.03]])L.push(T1(a,b,s,1,R()<.35?'#b06a72':'#557a35'));trees(g,L);
  car(g,-.4,.5,0,'#2c4668')}
 return g}
let _s;function solT(){return _s||(_s=tex(256,220,(g,w,h)=>{g.fillStyle='#d5dbe0';g.fillRect(0,0,w,h);for(let i=0;i<6;i++)for(let j=0;j<5;j++){g.fillStyle='#17386e';g.fillRect(i*42+4,j*43+4,38,39);g.fillStyle='rgba(120,170,230,.25)';g.fillRect(i*42+4,j*43+4,38,10)}}))}
// ===== البرج =====
const FHT=.34,facT=tex(1024,232,(g,w,h)=>{g.fillStyle='#cfc9bf';g.fillRect(0,0,w,h);g.fillStyle='#8d8f92';g.fillRect(0,h-22,w,22);for(let i=0;i<6;i++){const x=20+i*170,lit=i%3==1;g.fillStyle=lit?'#e8bd78':'#3f5468';g.fillRect(x,34,134,160);g.fillStyle='rgba(255,255,255,.16)';g.beginPath();g.moveTo(x+30,34);g.lineTo(x+80,34);g.lineTo(x+30,194);g.lineTo(x,194);g.fill();g.fillStyle='#2a2e33';g.fillRect(x+64,34,7,160)}});facT.wrapS=facT.wrapT=THREE.RepeatWrapping;facT.repeat.set(1,1);
function tower(par,x,z,n=14,ry=0,c='#ffffff'){const g=new THREE.Group();g.position.set(x,0,z);g.rotation.y=ry;par.add(g);const t=facT.clone();t.repeat.set(1,n);t.needsUpdate=true;const h=n*FHT,ma=new THREE.MeshStandardMaterial({map:t,roughness:.55,color:c}),b=SB(g,1.5,h,1.3,0,h/2+.2,0,ma);b.material=[ma,ma,std('#bdb6a8'),std('#777'),ma,ma];SB(g,1.75,.2,1.6,0,.1,0,std('#6f6a62'));
 const L=[];for(let i=1;i<n;i++)for(const s of[-1,1])L.push({x:s*.46,y:.2+i*FHT,c:'#e9e5dc'});const bl=inst(new THREE.BoxGeometry(.46,.03,.2),std('#fff'),L),gl2=inst(new THREE.BoxGeometry(.46,.1,.012),std('#fff',.1,{transparent:true,opacity:.55}),L.map(q=>({...q,c:'#9db7c6'})));L.forEach((q,i)=>{M4.makeTranslation(q.x,q.y,.74);bl.setMatrixAt(i,M4);M4.makeTranslation(q.x,q.y+.065,.835);gl2.setMatrixAt(i,M4)});g.add(bl,gl2);
 for(const s of[-1,1])SB(g,.06,h+.25,.06,s*.75,h/2+.25,.65,std('#e6e0d4'));SB(g,1.6,.06,1.4,0,h+.23,0,std('#e6e0d4'));SB(g,.7,.25,.6,.1,h+.38,-.1,std('#c7c0b2'));SB(g,.5,.16,.05,0,.1,.82,lampM);return g}
const apt=(g,n)=>{const q=new THREE.Group(),e=glow(OR,1.6),y=.2+(n-.5)*FHT;q.position.set(0,y,.03);const w=1.62,h=FHT+.02,d=1.5,b=.028;for(const a of[-1,1])for(const s of[-1,1]){box(q,w,b,b,0,a*h/2,s*d/2,e);box(q,b,b,d,s*w/2,a*h/2,0,e);box(q,b,h,b,a*w/2,0,s*d/2,e)}q.f=box(q,w,h,d,0,0,0,clear(OR,.35));g.add(q);return q};
// ===== 1) البرج والفيلا سوا =====
{const g=G0.cmp;plane(g,60,1.5,0,.006,2.15,std('#55565a'));plane(g,60,.24,0,.008,1.28,std('#cfc8b8'));for(let i=-20;i<20;i++)plane(g,.5,.035,i*1.1,.009,2.15,std('#e9e6da'));plane(g,9,5,0,.002,-1.2,std('#a79c86'));}
const CT=tower(G0.cmp,-1.15,-.7),CA=apt(CT,10),CV=villa(G0.cmp,.95,0);
{const L=[];for(let i=0;i<150;i++){const x=(R()-.5)*26,z=-3-R()*16;L.push(T1(x,z,.12+R()*.2,1.2))}for(let i=0;i<14;i++)L.push(T1(-9+i*1.35,1.05,.1+R()*.04,1.6));trees(G0.cmp,L.filter(q=>!(q.z>1&&Math.abs(q.x-.95)<.75)));blk(G0.cmp,Array.from({length:60},()=>({x:(R()-.5)*30,z:-10-R()*16,w:.8+R(),d:.8+R(),h:.35+R()*.5,c:'#d8ccb4'})))}
// ===== 2) مجمع أبراج =====
const TWR=[[-2.1,-2.6,14],[0,-5.2,16],[2.15,-2.8,14],[-3.9,-6.6,15],[3.9,-6.8,15],[-1.8,-9,16],[2,-9.4,17]].map(([x,z,n],i)=>tower(G0.tow,x,z,n,0,['#fff','#f3e9d8','#fff'][i%3])),TA=apt(TWR[2],10);
{const g=G0.tow;plane(g,18,17,0,.003,-5,std('#9c9486'));plane(g,60,1.4,0,.006,3.4,std('#55565a'));for(const[x,z,w,d]of[[0,-2.2,2,2.4],[-2,-4.7,1.6,1.4],[2,-5,1.6,1.4],[0,-7.3,2,1.4]])plane(g,w,d,x,.007,z,LW);plane(g,1.1,.6,0,.012,-2.4,std('#2aa3bf',.1,{emissive:'#0c5d73',emissiveIntensity:.5}));const L=[];for(let i=0;i<120;i++){const x=(R()-.5)*2,z=-1.2-R()*2;if(Math.hypot(x/1.2,(z+2.4)/.8)>.7)L.push(T1(x,z,.05+R()*.07,1.3))}for(let i=0;i<170;i++)L.push(T1((R()-.5)*34,-13-R()*14,.12+R()*.22,1.2));for(let i=0;i<30;i++)if(Math.abs(-7+i*.48)>1.3)L.push(T1(-7+i*.48,2.35,.09+R()*.03,1.5));trees(g,L);blk(g,Array.from({length:70},()=>({x:(R()-.5)*36,z:-14-R()*16,w:.8+R()*1.2,d:.8+R(),h:.4+R()*1.6,c:'#cfc4ae'})));
 for(let i=0;i<14;i++)if(Math.abs(-5+i*.75)>.9)car(g,-5+i*.75,.3+(i%2)*.62,Math.PI/2,['#e9e9e6','#2b2d31','#a3281f','#7d8186'][i%4]);for(let i=0;i<4;i++)car(g,-4+i*2.7,3.15+(i%2)*.5,Math.PI/2,['#a3281f','#e9e9e6','#2c4668','#7d8186'][i])}
// ===== 3) شارع الفلل =====
const HV=[-2.4,-1.2,0,1.2,2.4].map(x=>villa(G0.hero,x,0)),HM=HV[2];
{const g=G0.hero;plane(g,60,1.3,0,.006,1.95,std('#55565a'));plane(g,60,.2,0,.01,1.13,std('#d2cab9'));plane(g,60,.2,0,.01,2.75,std('#d2cab9'));for(let i=-20;i<20;i++)plane(g,.45,.03,i,.009,1.95,std('#e9e6da'));plane(g,60,1.2,0,.004,3.5,LW);
 const L=[];for(let i=0;i<30;i++)L.push(T1(-9+i*.6+R()*.2,3.6+R()*.8,.12+R()*.08,1.3));for(let i=0;i<200;i++)L.push(T1((R()-.5)*30,-5.2-R()*12,.14+R()*.16,1.1));trees(g,L);const M=[];for(let k=0;k<2;k++)for(let i=-9;i<=9;i++)if(k||Math.abs(i)>2)M.push({x:i*1.2,z:k?-3.1:-.75,w:.96,d:1.5,h:.78,c:'#dccbad'});blk(g,M)}
fam.scale.setScalar(2.7);fam.position.set(.27,.012,.62);G0.hero.add(fam);
const gfr=(g,w,d,x,z,c,y=.03,b=.016)=>{const q=new THREE.Group(),e=glow(c,1.6);q.position.set(x,y,z);for(const s of[-1,1]){box(q,w+b,b,b,0,0,s*d/2,e);box(q,b,b,d,s*w/2,0,0,e)}q.f=plane(q,w,d,0,0,0,clear(c,.3));q.f.receiveShadow=false;g.add(q);return q};
const LOTF=gfr(G0.hero,1.18,2.62,0,-.28,OR,.05,.022),GARF=gfr(G0.hero,.56,.94,.29,.52,'#7dff4a',.03,.018);
// ===== 4) مخطط البيت من الداخل (من ملف التوزيع) =====
const PK=200,wallM=std('#f6f1e6',.8),woodT=tex(512,512,(g,w,h)=>{for(let y=0;y<16;y++)for(let x=-1;x<4;x++){const v=R()*26-13;g.fillStyle=`rgb(${176+v|0},${134+v|0},${92+v|0})`;g.fillRect(x*170+(y%3)*56,y*32,169,31)}},2,3),FLW=new THREE.MeshStandardMaterial({map:woodT,roughness:.6}),TIL=std('#cfe0e4',.35);
const PLN=(ox,oz,W0,H0)=>{const g=new THREE.Group();g.position.set(ox,.06,oz);G0.plan.add(g);SB(g,W0/PK+.08,.06,H0/PK+.08,0,-.03,0,std('#4a3547'));g.X=x=>(x-W0/2)/PK;g.Z=y=>(y-H0/2)/PK;plane(g,W0/PK,H0/PK,0,.002,0,FLW);
 g.w=(x1,y1,x2,y2)=>{const h=x1!=x2;SB(g,h?Math.abs(x2-x1)/PK+.035:.035,.26,h?.035:Math.abs(y2-y1)/PK+.035,g.X((x1+x2)/2),.13,g.Z((y1+y2)/2),wallM)};
 g.b=(x,y,w,d,h,c,y0=0)=>SB(g,w/PK,h,d/PK,g.X(x),y0+h/2,g.Z(y),typeof c=='string'?std(c):c);
 g.bed=(x,y,c)=>{g.b(x,y,64,78,.06,'#7a5636');g.b(x,y+4,58,66,.05,'#f7f2e8',.05);g.b(x,y+18,60,40,.03,c,.085);for(const s of[-1,1])g.b(x+s*15,y-27,22,14,.03,'#ffffff',.1);g.b(x,y-40,66,5,.16,'#7a5636');for(const s of[-1,1])g.b(x+s*42,y-32,13,13,.07,'#8b6847')};
 g.bath=(x,y,w,d)=>{plane(g,w/PK,d/PK,g.X(x),.004,g.Z(y),TIL);g.b(x-w/2+20,y,28,Math.min(d-14,50),.09,'#ffffff');g.b(x-w/2+20,y,20,Math.min(d-24,40),.012,std('#6fc3d8',.1),.085);g.b(x+6,y-d/2+14,13,18,.07,'#ffffff');g.b(x+w/2-13,y-d/2+13,18,16,.13,'#e9eef0')};
 g.sofa=(x,y,w,d,c)=>{g.b(x,y,w,d,.06,c);if(w>d)g.b(x,y-d/2+4,w,8,.14,c);else g.b(x-w/2+4,y,8,d,.14,c)};g.pt=(x,y,h=0)=>new THREE.Vector3(SXP+ox+g.X(x),.06+h,oz+g.Z(y));return g},SXP=ST*3;
const P0=PLN(-.84,0,277,411),P1=PLN(.84,0,277,423);
{const g=P0;for(const a of[[0,0,277,0],[0,0,0,411],[277,0,277,70],[277,140,277,411],[0,411,108,411],[168,411,277,411],[138,0,138,108],[0,146,108,146],[209,0,209,146],[209,146,277,146],[75,146,75,218],[138,146,138,170],[138,205,138,320],[138,375,138,411],[0,218,138,218]])g.w(...a);g.bed(66,55,'#7a5f8f');g.b(120,60,16,90,.24,'#a98358');g.bath(37,182,70,68);g.bath(106,182,58,68);plane(g,.58,.86,g.X(70),.005,g.Z(320),std('#8c5a52'));g.sofa(66,238,80,24,'#c9b9a0');g.sofa(20,315,24,90,'#c9b9a0');g.b(70,320,34,26,.05,'#6d4c33');plane(g,.52,.8,g.X(208),.005,g.Z(330),std('#5b6f86'));g.sofa(255,330,24,90,'#8aa0b5');g.b(208,330,34,30,.05,'#6d4c33');g.b(208,200,60,30,.09,'#8a6242');for(const s of[-20,0,20])for(const e of[-1,1])g.b(208+s,200+e*25,13,13,.06,'#d8c7ab');g.b(222,70,18,120,.11,'#e8e3da');g.b(255,14,40,18,.11,'#e8e3da');for(let i=0;i<8;i++)g.b(173,130-i*15,62,14,.03+i*.028,'#c8b59a')}
{const g=P1;for(const a of[[0,0,211,0],[0,0,0,423],[211,0,211,280],[211,280,277,280],[277,280,277,423],[0,423,277,423],[138,0,138,110],[0,150,100,150],[97,150,97,170],[97,205,97,225],[97,225,97,240],[97,272,97,280],[0,223,97,223],[0,280,105,280],[138,280,150,280],[185,280,211,280],[139,280,139,423]])g.w(...a);g.bed(66,55,'#4f7f8f');g.b(122,60,16,90,.24,'#a98358');g.bath(48,187,92,66);g.bath(48,251,92,50);plane(g,.42,.5,g.X(155),.005,g.Z(215),std('#7a6a52'));g.sofa(185,195,24,24,'#c9b9a0');g.sofa(185,240,24,24,'#c9b9a0');g.bed(50,350,'#b0705a');g.b(124,350,16,90,.24,'#a98358');g.bed(222,355,'#6f8a4f');g.b(225,293,80,16,.24,'#a98358');for(let i=0;i<8;i++)g.b(174,30+i*13,62,12,.2-i*.022,'#c8b59a');plane(g,64/PK,278/PK,g.X(245),.006,g.Z(140),std('#c5bcae'))}
const RMS=[[P0,69,73,130,136],[P1,69,75,130,142],[P1,69,351,132,136],[P1,208,351,132,136]].map(([p,x,y,w,d])=>{const q=gfr(p,w/PK,d/PK,p.X(x),p.Z(y),'#ffb030',.285,.016);q.p=p.pt(x,y,.3);return q}),BTS=[[P0,37,182,70,66],[P0,106,182,58,66],[P1,48,187,90,68],[P1,48,251,90,52]].map(([p,x,y,w,d])=>{const q=gfr(p,w/PK,d/PK,p.X(x),p.Z(y),BL,.285,.016);q.p=p.pt(x,y,.3);return q});
// شوفاج: رادياتير وأنابيب
const HTM=glow('#ff5a26',1.3),HT=[],HPM=glow('#ff7a3a',1.5);for(const[p,L]of[[P0,[[66,136,1],[10,75,0],[10,320,0],[205,402,1],[70,402,1]]],[P1,[[66,140,1],[10,75,0],[66,413,1],[215,413,1],[10,350,0],[200,215,0]]]]){for(const[x,y,h]of L){const q=new THREE.Group();q.position.set(p.X(x),.1,p.Z(y));for(let i=-4;i<=4;i++)box(q,h?.028:.03,.13,h?.03:.028,h?i*.036:0,0,h?0:i*.036,HTM);p.add(q);HT.push(q)}const pts=L.map(q=>new THREE.Vector3(p.X(q[0]),.02,p.Z(q[1])));for(const a of pts){const c=new THREE.CatmullRomCurve3([new THREE.Vector3(p.X(150),.02,p.Z(210)),new THREE.Vector3(p.X(150),.02,a.z),a],false,'catmullrom',.02);const q=new THREE.Mesh(new THREE.TubeGeometry(c,60,.009,6),HPM);p.add(q);q.pipe=1;HT.push(q)}}
const heatL=new THREE.PointLight('#ff7a3a',0,6,1.2);heatL.position.set(0,1,0);G0.plan.add(heatL);
{const L=[];for(let i=0;i<260;i++){const a=R()*6.28,r=4+R()*9;L.push(T1(Math.cos(a)*r,Math.sin(a)*r,.16+R()*.2,1.1))}trees(G0.plan,L);plane(G0.plan,7,6.4,0,.004,0,LW);plane(G0.plan,4.2,3,0,.008,0,PV)}
// ===== 5) خريطة أربيل: منقولة من خريطة الموقع بملفات المشروع =====
const MQ=60,mp=(x,y)=>[(x-395)/MQ,(y-700)/MQ],RG=[[378,868,45],[378,868,72],[378,868,105],[372,868,195],[392,870,366]],BE=[395,905,462,500],PRJ=[521,452],GNJ=[505,497],rdD=(x,y)=>{let q=99;for(const[a,b,r]of RG)q=Math.min(q,Math.abs(Math.hypot(x-a,y-b)-r));return q};
const RADS=[[378,868,395,495],[378,868,625,585],[378,868,735,805],[378,868,195,550],[378,868,60,930],[378,868,560,1130],[378,868,300,1240],[378,868,760,1010],[395,495,430,330],[625,585,770,360],[735,805,960,760],[195,550,90,410]],sgD=(x,y,[a,b,c,d])=>{const dx=c-a,dy=d-b,k=cl(((x-a)*dx+(y-b)*dy)/(dx*dx+dy*dy));return Math.hypot(x-a-k*dx,y-b-k*dy)},rrD=(x,y)=>Math.min(rdD(x,y),...RADS.map(q=>sgD(x,y,q)));
{const g=G0.map,Q0=2.4,X0=-250,Y0=270,CW=1290,CH=1200,t=tex(CW*Q0,CH*Q0,(c,w,h)=>{c.scale(Q0,Q0);c.translate(-X0,-Y0);c.fillStyle='#a8966f';c.fillRect(X0,Y0,CW,CH);for(let i=0;i<420;i++){c.save();c.translate(X0+R()*CW,Y0+R()*CH);c.rotate(.4+(R()<.5?0:1.57));c.fillStyle=['rgba(112,128,62,.5)','rgba(196,170,112,.5)','rgba(134,106,70,.4)','rgba(92,112,48,.45)'][R()*4|0];c.fillRect(0,0,20+R()*44,14+R()*30);c.restore()}
  const ci=(a,b,r)=>{c.beginPath();c.arc(a,b,r,0,7)};c.fillStyle='rgba(150,143,130,.9)';ci(385,868,212);c.fill();c.fillStyle='rgba(158,150,134,.45)';ci(392,870,366);c.fill();c.fillStyle='#54702f';ci(BE[0],BE[1],BE[3]);c.lineWidth=0;c.beginPath();c.arc(BE[0],BE[1],BE[3],0,7);c.arc(BE[0],BE[1],BE[2]-14,0,7,true);c.fill('evenodd');
  c.fillStyle='#9fa6a0';c.save();c.translate(187,645);c.rotate(-.06);c.fillRect(-55,-85,110,170);c.fillStyle='#4a4d52';c.fillRect(-20,-80,11,160);c.fillRect(12,-70,9,140);c.restore();c.fillStyle='#5d8a3c';c.beginPath();c.ellipse(300,860,30,26,0,0,7);c.fill();
  c.lineCap='round';for(const[wd,co]of[[1,'#d8d0ba'],[0,'#4b4c50']]){for(const q of RADS){c.beginPath();c.moveTo(q[0],q[1]);c.lineTo(q[2],q[3]);c.strokeStyle=co;c.lineWidth=5.5+wd*2.5;c.stroke()}RG.forEach(([a,b,r],i)=>{ci(a,b,r);c.strokeStyle=co;c.lineWidth=(i>3?10:i>2?8:5)+wd*3;c.stroke()})}c.strokeStyle='#e8e2c8';c.lineWidth=1;c.setLineDash([6,6]);for(const[a,b,r]of RG.slice(3)){ci(a,b,r);c.stroke()}});
 const a0=mp(X0+CW/2,Y0+CH/2);const al=tex(256,256,(c)=>{c.fillStyle='#000';c.fillRect(0,0,256,256);c.filter='blur(9px)';c.fillStyle='#fff';c.fillRect(20,20,216,216)});plane(g,CW/MQ,CH/MQ,a0[0],.01,a0[1],new THREE.MeshStandardMaterial({map:t,alphaMap:al,transparent:true,roughness:1}));
 const L=[];for(let i=0;i<9500;i++){const a=R()*6.283,r=Math.sqrt(R())*362,x=390+Math.cos(a)*r,y=868+Math.sin(a)*r,q=Math.hypot(x-378,y-868);if(q<24||rrD(x,y)<8||Math.hypot(x-187,y-645)<95||Math.hypot((x-300)/30,(y-860)/26)<1.1)continue;if(q>200&&vn(x*.022,y*.022)<.5)continue;const[u,v]=mp(x,y),tw=q>60&&q<190&&R()<.05;L.push({x:u,z:v,w:.08+R()*.05,d:.08+R()*.05,h:tw?.3+R()*.3:.05+R()*.07,a:Math.atan2(y-868,x-378),g:tw?1:0,c:['#d6c6aa','#c4b192','#e4dccb','#e8e3d8'][R()*4|0]})}
 for(let i=0;i<9;i++)for(let j=0;j<3;j++){const[u,v]=mp(GNJ[0]-26+i*6.2,GNJ[1]-8+j*8);L.push({x:u,z:v,w:.07,d:.08,h:.1,a:-.25,c:'#f0d9a8'})}
 for(let i=0;i<8;i++)for(let j=0;j<4;j++){const[u,v]=mp(PRJ[0]-19+i*5.4-j*1.6,PRJ[1]-11+j*6.4+i*1.7);L.push({x:u,z:v,w:.062,d:.07,h:.09,a:-.3,c:'#ffffff'})}blds(g,L);
 const Tq=[];for(let i=0;i<5200;i++){const a=R()*6.283,r=BE[2]-10+R()*46,x=BE[0]+Math.cos(a)*r,y=BE[1]+Math.sin(a)*r;if(Math.abs(x-PRJ[0])<27&&Math.abs(y-PRJ[1])<19||RADS.some(q=>sgD(x,y,q)<6))continue;const[u,v]=mp(x,y);Tq.push(T1(u,v,.05+R()*.05,1.1))}for(let i=0;i<120;i++){const a=R()*6.28,r=Math.sqrt(R()),[u,v]=mp(300+Math.cos(a)*r*28,860+Math.sin(a)*r*24);Tq.push(T1(u,v,.05+R()*.04))}trees(g,Tq);
 const[cu,cv]=mp(378,868);const cm=cyl(g,.34,.46,.2,cu,.1,cv,std('#96734f',1),50);const C=[];for(let i=0;i<60;i++){const a=R()*6.28,r=Math.sqrt(R())*.28;C.push([Math.cos(a)*r,Math.sin(a)*r])}for(const[a,b]of C)SB(g,.05,.06,.05,cu+a,.23,cv+b,std('#b08a62'))}
const BEL=[];{const g=new THREE.Group(),[u,v]=mp(BE[0],BE[1]);g.position.set(u,0,v);for(const r of[BE[2]-14,BE[3]]){const q=new THREE.Mesh(new THREE.TorusGeometry(r/MQ,.035,8,260),glow('#8dff4e',1.3));q.rotation.x=Math.PI/2;q.position.y=.1;g.add(q)}const rq=new THREE.Mesh(new THREE.RingGeometry((BE[2]-14)/MQ,BE[3]/MQ,200),clear('#8dff4e',.3));rq.rotation.x=-Math.PI/2;rq.position.y=.16;g.add(rq);g.f=rq.material;G0.map.add(g);BEL.push(g)}
const PRF=gfr(G0.map,.95,.62,...mp(...PRJ),'#c77dff',.16,.03),GNF=gfr(G0.map,1.02,.48,...mp(GNJ[0]-1,GNJ[1]),'#ffc247',.16,.03);PRF.rotation.y=-.3;GNF.rotation.y=-.0;
// ===== 6) مخطط لافندر من فوق: منقول من صورة المشروع =====
const mq=(x,y)=>[(x-405)/60,(y-662)/60];const GRD=[[251,555,42,92],[543,555,42,92],[251,768,42,92],[543,768,42,92],[397,662,80,208],[166,516,70,66]],BKS=[[486,[[210,287],[297,372],[420,495],[505,580],[590,675]]],[534,[[280,340],[450,512],[572,675]]],[582,[[125,218],[280,332],[460,512],[572,675]]],[630,[[125,218],[228,332],[460,565],[572,675]]],[696,[[125,218],[228,332],[460,565],[572,675]]],[744,[[125,218],[280,332],[460,512],[572,675]]],[791,[[125,218],[280,340],[450,512],[572,675]]],[841,[[125,200],[210,287],[297,372],[420,495],[505,580],[590,675]]]];
{const g=G0.mp,Q0=2.6,X0=-60,Y0=330,CW=1100,CH=720,t=tex(CW*Q0,CH*Q0,(c)=>{c.scale(Q0,Q0);c.translate(-X0,-Y0);c.fillStyle='#8f8259';c.fillRect(X0,Y0,CW,CH);for(let i=0;i<160;i++){c.fillStyle=R()<.5?'rgba(80,104,44,.35)':'rgba(150,130,84,.35)';c.beginPath();c.arc(X0+R()*CW,Y0+R()*CH,10+R()*34,0,7);c.fill()}
  c.fillStyle='#4f6a2c';c.fillRect(100,372,900,64);c.fillRect(716,372,300,640);c.fillRect(100,892,900,120);c.fillStyle='#4a4b4f';c.fillRect(776,340,16,700);c.fillRect(60,896,730,14);c.fillStyle='#5a5b5f';c.fillRect(112,436,590,450);c.fillRect(700,652,80,16);
  c.fillStyle='#d9d1bf';for(const[y,L]of BKS)for(const[a,b]of L)c.fillRect(a-3,y-22,b-a+6,44);c.fillStyle='#5f8a38';for(const[y,L]of BKS)for(const[a,b]of L)c.fillRect(a,y+4,b-a,15);for(const[x,y,w,h]of GRD){c.fillStyle='#d9d1bf';c.fillRect(x-w/2-3,y-h/2-3,w+6,h+6);c.fillStyle='#58863a';c.fillRect(x-w/2,y-h/2,w,h);c.strokeStyle='#e6dcc4';c.lineWidth=2.5;c.beginPath();c.moveTo(x,y-h/2);c.lineTo(x,y+h/2);c.moveTo(x-w/2,y);c.lineTo(x+w/2,y);c.stroke()}
  c.fillStyle='#5f8a38';c.fillRect(125,657,222,9);c.fillRect(446,657,230,9);c.fillRect(391,465,10,86);c.fillRect(391,775,10,86);c.strokeStyle='rgba(240,236,220,.8)';c.lineWidth=1;c.setLineDash([6,7]);c.beginPath();c.moveTo(784,340);c.lineTo(784,1040);c.moveTo(60,903);c.lineTo(776,903);c.stroke()});
 const a0=mq(X0+CW/2,Y0+CH/2),al=tex(256,256,(c)=>{c.fillStyle='#000';c.fillRect(0,0,256,256);c.filter='blur(8px)';c.fillStyle='#fff';c.fillRect(18,18,220,220)});plane(g,CW/60,CH/60,a0[0],.006,a0[1],new THREE.MeshStandardMaterial({map:t,alphaMap:al,transparent:true,roughness:1}));
 const L=[],H=(x,y,w,d,h)=>{const[u,v]=mq(x,y);L.push({x:u,z:v,w:w/60,d:d/60,h:h||.105+R()*.012,c:['#efe6d4','#e6d9c0','#f4eee2'][R()*3|0]})};for(const[y,B0]of BKS)for(const[a,b]of B0){const n=Math.round((b-a)/9.4),s=(b-a)/n;for(let i=0;i<n;i++)H(a+(i+.5)*s,y-9,s*.84,19)}for(let x=196;x<690;x+=9.4)H(x,448,8,14,.12);for(let y=446;y<884;y+=9.4)if(Math.abs(y-660)>12)H(693,y,13,8,.12);for(let x=120;x<688;x+=9.4)if(Math.abs(x-397)>12)H(x,877,8,13,.12);blds(g,L);
 const[bu,bv]=mq(390,662);SB(g,.55,.2,1.05,bu,.1,bv,WH);SB(g,.35,.3,.4,bu-.1,.15,bv,std('#6fb2d6',.1,{metalness:.3}));cyl(g,.15,.15,.1,bu+.18,.25,bv-.35,std('#6fb2d6',.1));for(let i=0;i<4;i++){const[u,v]=mq(GRD[i][0],GRD[i][1]);cyl(g,.13,.14,.05,u,.03,v,WH,30);cyl(g,.11,.11,.02,u,.055,v,std('#46b5d0',.1),30)}
 const Tq=[],P=(x,y,s,c)=>{const[u,v]=mq(x,y);Tq.push(T1(u,v,s,1.15,c))};const ok=(x,y)=>!(x>770&&x<798)&&!(y>888&&y<914&&x<798)&&!(x>98&&x<706&&y>430&&y<892);for(let i=0;i<3600;i++){let x,y;const k=R();if(k<.22){x=60+R()*940;y=366+R()*62}else if(k<.72){x=716+R()*300;y=372+R()*640}else{x=60+R()*940;y=916+R()*90}if(ok(x,y))P(x,y,.06+R()*.06,x>714&&x<770&&R()<.35?'#b56a2c':0)}
 for(const[x,y,w,h]of GRD)for(let i=0;i<w*h/130;i++){const a=x+(R()-.5)*w*.94,b=y+(R()-.5)*h*.94;if(Math.hypot(a-x,b-y)>12&&!(x==397&&Math.abs(a-390)<21&&Math.abs(b-662)<38))P(a,b,.035+R()*.035,R()<.25?'#c07a34':0)}for(let x=128;x<676;x+=8)if(x<346||x>448)P(x,661,.04+R()*.02,R()<.4?'#c07a34':0);for(let y=468;y<858;y+=8)if(y<550||y>774)P(396,y,.04+R()*.02);trees(g,Tq)}
const GF=GRD.map(([x,y,w,h])=>gfr(G0.mp,w/60,h/60,...mq(x,y),'#8dff4e',.17,.028));
// بستان الفستق والزيتون: لقطة قريبة
const ORC=mq(905,650);
// ===== 7) البناء على مراحل =====
const BG=G0.bld,BV=villa(BG,0,-.3,1),BS=[new THREE.Group(),new THREE.Group(),new THREE.Group()],CO=std('#b7b3aa',.95),RB=std('#a5522e',.8);{BS.forEach(q=>{q.position.z=-.3;BG.add(q)});const cl0=(g,h)=>{for(const x of[-.44,-.15,.15,.44])for(const z of[-.04,-.5,-1,-1.46])SB(g,.05,h,.05,x,h/2,z,CO)};
 SB(BS[0],1.02,.06,1.56,0,.03,-.75,CO);for(const x of[-.44,-.15,.15,.44])for(const z of[-.04,-.5,-1,-1.46])for(const a of[-1,1])for(const b of[-1,1])SB(BS[0],.006,.2,.006,x+a*.015,.14,z+b*.015,RB);
 SB(BS[1],1.02,.06,1.56,0,.03,-.75,CO);cl0(BS[1],.68);for(const y of[.35,.7])SB(BS[1],1.02,.04,1.56,0,y,-.75,CO);for(const x of[-.3,0,.3])for(const z of[-.3,-.75,-1.2])cyl(BS[1],.006,.006,.33,x,.52,z,std('#c98a3a'),8);
 const g=BS[2],bk=new THREE.MeshStandardMaterial({roughness:.95,map:tex(512,512,(g,w,h)=>{g.fillStyle='#8f8a80';g.fillRect(0,0,w,h);for(let y=0;y<16;y++)for(let x=-1;x<9;x++){const v=R()*30-15;g.fillStyle=`rgb(${168+v|0},${163+v|0},${153+v|0})`;g.fillRect(x*64+(y%2)*32+1,y*32+1,61,29)}},2,2)});SB(g,.98,.7,1.5,0,.35,-.75,bk);SB(g,.42,.72,.12,0,.36,.05,bk);SB(g,1.02,.04,1.56,0,.71,-.75,CO);for(const s of[-1,1])for(const y of[.17,.5])box(g,.16,.22,.01,s*.345,y,.004,std('#22242a'));box(g,.19,.29,.01,0,.15,.112,std('#22242a'));for(const x of[-.56,-.28,.28,.56])for(const z of[.16,.26])cyl(g,.007,.007,.85,x,.42,z,std('#c9a23a'),8);for(const y of[.28,.58])SB(g,1.16,.012,.12,0,y,.21,std('#a9793f'))}
const CRN=new THREE.Group();{CRN.position.set(-1.25,0,-1.3);BG.add(CRN);const Y=std('#e7a91f',.6);for(const a of[-1,1])for(const b of[-1,1])SB(CRN,.018,2.2,.018,a*.05,1.1,b*.05,Y);for(let i=0;i<20;i++){const q=SB(CRN,.14,.01,.01,0,.08+i*.11,.05,Y);q.rotation.z=i%2?.7:-.7;const p=SB(CRN,.01,.01,.14,.05,.08+i*.11,0,Y);p.rotation.x=i%2?.7:-.7}const J=new THREE.Group();J.position.y=2.2;CRN.add(J);CRN.J=J;SB(J,2.1,.03,.05,.75,.02,0,Y);SB(J,.6,.03,.05,-.5,.02,0,Y);SB(J,.16,.14,.12,-.68,-.06,0,CO);SB(J,.1,.12,.1,0,-.05,.08,std('#dfe6ea',.2));SB(J,.02,.3,.02,0,.16,0,Y);for(const[x,l]of[[1.5,1.53],[-.6,.67]]){const q=SB(J,l,.008,.008,x/2,.16,0,DK);q.rotation.z=-Math.atan2(.28,x)}cyl(J,.003,.003,.7,1.3,-.33,0,DK,6);SB(J,.2,.03,.12,1.3,-.69,0,CO)}
{plane(BG,8,7,0,.002,0,std('#b39d78'));const L=[];for(let i=0;i<140;i++)L.push(T1((R()-.5)*22,-5-R()*11,.15+R()*.18,1.1));trees(BG,L);const M=[];for(const k of[0,1])for(let i=-7;i<=7;i++)if(k||Math.abs(i)>1)M.push({x:i*1.35,z:k?-3.7:-1.05,w:.96,d:1.5,h:.75,c:'#dccbad'});blk(BG,M);for(let i=0;i<5;i++)SB(BG,.2,.09,.14,.75+(i%2)*.22,.045+(i>1?.09:0)+(i>3?.09:0),.85+(i%3)*.04,std('#b8794e'))}
const mny=(par,lb,x,z,s)=>{const MN=new THREE.Group();MN.position.set(x,0,z);par.add(MN);const t=tex(600,280,g=>{g.fillStyle='#7f9a6a';g.fillRect(0,0,600,280);g.strokeStyle='#e9efdc';g.lineWidth=10;g.strokeRect(18,18,564,244);g.direction='ltr';TX(g,lb,300,146,120,'#f6f7ec')});for(const[X,y,Z,r]of[[-.42,.06,0,.05],[.42,.06,.03,-.06],[0,.06,.3,.02],[-.2,.18,.08,-.08],[.25,.18,.1,.09],[.02,.3,.1,.03]]){const G=new THREE.Group();G.position.set(X,y,Z);G.rotation.y=r;MN.add(G);SB(G,.7,.11,.33,0,0,0,std('#8aa574'));for(let i=-2;i<3;i++)SB(G,.704,.004,.334,0,i*.02,0,std('#6d8759'));SB(G,.12,.114,.336,0,0,0,std('#f3ead0'));const q=new THREE.Mesh(new THREE.PlaneGeometry(.68,.31),new THREE.MeshStandardMaterial({map:t,roughness:.9}));q.rotation.x=-Math.PI/2;q.position.y=.058;q.receiveShadow=true;G.add(q)}MN.sz=s;return MN};
'''
ph=seg("const PW2=","// ===== أرض الحي").replace("PHB=grp(...L(...STG))","PHB=new THREE.Group();sc.add(PHB)")
i=ph.index("const RR=");o=o.replace("// ===== مسارح:",ph[i:]+"// ===== مسارح:",1)+ph[:i]
o+='''
const MNY=mny(BG,'27,000$',0,1.75,.62);
function screen(t){const g=SCN.g,W0=660,hd=(s,c)=>{RR(g,0,0,W0,190,0,c);RR(g,250,22,160,30,15,'#1a2027');TX(g,s,330,122,64,'#fff')},LT=(s,x,y,z,c)=>{g.direction='ltr';TX(g,s,x,y,z,c);g.direction='rtl'};g.fillStyle='#eef1f0';g.fillRect(0,0,W0,1300);
 if(t<T.C1){hd('الحاسبة','#22303c');const on=(a,y,f)=>{const k=out((t-a)/.25);if(k>0){g.globalAlpha=k;f(y+(1-k)*40);g.globalAlpha=1}};RR(g,35,225,590,640,34,'#fff');on(T.A4+.35,320,y=>{TX(g,'مساحة الشقة',420,y-30,46,'#5a6a75',700);LT('190 m²',330,y+45,104)});on(T.B3+.35,540,y=>{TX(g,'سعر المتر',455,y-40,46,'#5a6a75',700);LT('× 750 $',330,y+40,104,'#c9552b')});RR(g,75,675,510,6,3,'#d3dadc');on(T.B4+.75,775,y=>{RR(g,55,y-72,550,146,28,'#ffd76a');LT('= 142,500 $',330,y+4,92,'#7a3410')});const KY=['7','8','9','÷','4','5','6','×','1','2','3','−','0','.','=','+'];KY.forEach((k,i)=>{const x=110+(i%4)*147,y=940+(i/4|0)*92,h=Math.sin(t*9+i*2.1)>.93&&t<T.B4+.8;RR(g,x-62,y-38,124,78,22,i%4==3?'#ff8a3c':h?'#b9c6ce':'#fff');LT(k,x,y+4,50,i%4==3?'#fff':'#22303c')})}
 else if(t<T.G1){hd('آخر دفعة: أقساط','#6b3f86');TX(g,'المتبقي',330,262,50,'#5a6a75',700);LT('30,000 $',330,350,116,'#6b3f86');const n=cl((t-T.F4+.2)/1.7)*60;for(let i=0;i<60;i++){const x=65+(9-i%10)*59,y=450+(i/10|0)*74,o=i<n;RR(g,x-25,y-29,50,58,12,o?'#58a13c':'#fff');if(o){g.strokeStyle='#fff';g.lineWidth=7;g.beginPath();g.moveTo(x-12,y);g.lineTo(x-3,y+10);g.lineTo(x+13,y-11);g.stroke()}}RR(g,45,920,570,170,30,'#ffd76a');LT('500 $',450,1006,84,'#7a3410');TX(g,'بالشهر',180,1006,60,'#7a3410');TX(g,'60 شهر = 5 سنين',330,1190,68,'#22303c')}
 else{hd('التعليقات','#1b86d1');const q=(y,a,s,c,w)=>{const k=back((t-a)/.3);if(t<a)return;g.save();g.translate(330,y);g.scale(k,k);RR(g,-290,-88,580,176,34,w||'#fff');g.fillStyle=c;g.beginPath();g.arc(215,0,54,0,7);g.fill();g.fillStyle='#fff';g.beginPath();g.arc(215,-16,19,0,7);g.fill();g.beginPath();g.ellipse(215,34,32,24,0,Math.PI,0);g.fill();TX(g,s,-55,4,58);g.restore()};q(320,T.H1+.1,'الشقة','#c9552b');q(530,T.H1+.3,'فيلا بحديقة','#4f9a35');q(740,T.H1+.5,'الشقة أريح','#2b6f86');q(950,T.H1+.7,'فيلا أكيد','#7a4f86');RR(g,40,1090,580,130,60,'#fff');g.strokeStyle='#1b86d1';g.lineWidth=6;g.stroke();const s='اكتب رأيك...';TX(g,s.slice(0,Math.max(0,(t-T.H1-.15)*16|0)),360,1156,56,'#1b86d1');g.fillStyle='#1b86d1';g.beginPath();g.moveTo(75,1155);g.lineTo(130,1122);g.lineTo(130,1188);g.fill()}
 SCN.t.needsUpdate=true}
'''
o+=seg("function pin(p,t0","\n")+"\nconst PNP=pin(new THREE.Vector3(SX('map')+mp(...PRJ)[0],.3,mp(...PRJ)[1]),0),PNS=[PNP];PNP.sz=.2;\n"
o+='''
// ===== الكاميرا: لقطات بقطع نظيف =====
let K;const TS=T.D1+1.93,SH=[
['cmp',0,[[0,-.7,2.6,0,14.5,-14,9],[1.4,-.6,2.5,0,12.8,-8,8]]],
['cmp',T.A2-.1,[[T.A2-.1,.75,.62,0,6.4,16,10],[T.A3+.1,.95,.42,0,4.5,5,8],[T.A4,.95,.4,0,4.2,0,8]]],
['tow',T.A4-.1,[[T.A4-.1,0,.8,1.6,6.6,-12,9],[T.B1,0,.78,1.6,5.4,-3,8]]],
['tow',T.B1-.08,[[T.B1-.08,2.1,3.1,-2.6,9.5,-26,10],[T.B2,2.15,3.2,-2.6,7.2,-14,7]]],
['tow',T.B2-.08,[[T.B2-.08,0,1.9,-3.5,25,16,13],[T.B3,0,2.1,-3.5,21,4,11]]],
['tow',T.B3-.08,[[T.B3-.08,0,.8,1.6,5.8,12,9],[T.B4,0,.76,1.6,4.7,4,9],[T.C1,0,.74,1.6,4.1,-4,9]]],
['hero',T.C1-.1,[[T.C1-.1,0,.5,.1,8.8,30,16],[T.C2+.1,0,.42,.1,5.4,12,9],[T.C3-.1,0,.4,.1,4.7,2,8]]],
['hero',T.C3-.1,[[T.C3-.1,0,.12,-.2,9.2,-32,40],[T.C4,0,.12,-.2,8.0,-22,37]]],
['hero',T.C4-.08,[[T.C4-.08,.22,.14,.45,4.4,34,30],[T.D1-.1,.25,.12,.45,3.5,16,24]]],
['plan',T.D1-.1,[[T.D1-.1,0,.1,.05,12.8,-10,62],[T.D1+.95,0,.1,0,11.6,-3,57],[TS,0,.1,-.05,11.2,2,55]]],
['hero',TS-.02,[[TS-.02,0,.75,-.85,5.2,-34,34],[T.D2-.05,0,.75,-.8,4.2,-18,30]]],
['plan',T.D2-.08,[[T.D2-.08,0,.1,.05,11.9,12,50],[T.E1-.1,0,.1,0,10.8,4,46]]],
['map',T.E1-.1,[[T.E1-.1,0,0,.2,39,-8,60],[T.E2+.3,.1,0,-.4,33,-3,56],[T.E3,1.2,0,-2.8,19,4,48],[T.E3+.75,2.05,0,-3.85,7.6,8,44],[T.E4,2.05,0,-3.85,6.6,12,42]]],
['mp',T.E4-.1,[[T.E4-.1,.6,0,-.2,38,30,34],[T.E4+.75,1.2,0,-.2,33,24,33],[T.E5+.1,4.6,.1,0,15,14,24],[T.E6-.1,5.2,.1,0,12.5,10,22]]],
['mp',T.E6-.1,[[T.E6-.1,-.1,0,0,37,-10,64],[T.E7-.1,-.1,0,0,34,-4,60]]],
['bld',T.E7-.1,[[T.E7-.1,-.1,.75,-.5,10.5,-22,13],[T.F1-.1,-.1,.7,-.5,9.0,-14,12]]],
['bld',T.F1-.1,[[T.F1-.1,0,.2,1.5,4.6,-10,20],[T.F2-.1,0,.2,1.45,4.0,2,19]]],
['bld',T.F2-.1,[[T.F2-.1,0,.42,-.3,8.4,26,15],[T.F3-.1,0,.42,-.3,7.0,12,12]]],
['bld',T.F3-.1,[[T.F3-.1,0,.76,1.8,5.6,-14,10],[T.G1-.1,0,.76,1.8,4.2,4,9]]],
['cmp',T.G1-.1,[[T.G1-.1,-1.15,3.1,-.2,10.5,-22,6],[T.G2-.1,-1.15,3.2,-.2,8.6,-14,4]]],
['cmp',T.G2-.1,[[T.G2-.1,.95,.42,.1,5.0,24,12],[T.H1-.1,.95,.4,.1,4.2,12,9]]],
['cmp',T.H1-.1,[[T.H1-.1,0,.78,2.7,6.4,-10,9],[T.R1-.45,0,.76,2.7,5.2,0,9]]],
['hero',T.R1-.45,[[T.R1-.45,0,.45,.1,5.6,-18,12],[T.R1+6,0,.55,.1,8.6,14,17]]]];
for(const s of SH)for(const k of s[2]){k[1]+=SX(s[0]);k[4]=Math.log(k[4])}
'''
o+=seg("function key(t,j)","const ov=document").replace("const sl=n=>","if(K.length<3)return mix(a[j],b[j],u);const sl=n=>")+seg("const ov=document","\npp(")
o=o.rstrip('\n')+"\n"
o+='''
const n=s=>`<span class="n">${s}</span>`,PU='background:linear-gradient(180deg,#7d4a99,#57306e)',GN='background:linear-gradient(180deg,#4f9a35,#356e22)',BU='background:linear-gradient(180deg,#1b86d1,#1263a0)';
const at=(s,x,y,z)=>new THREE.Vector3(SX(s)+x,y,z);
pp('بسعر شقة بأربيل','',540,240,104,0,-1,T.A2-.12);pp('تاخذ فيلا بحديقة','gr',540,240,108,0,T.A2+.02,T.A4-.14,'y',{css:GN});pp('ما أبالغ!','r',540,395,92,0,T.A3+.02,T.A4-.13,'y');
pp('خليني أحسبها وياك','',540,240,96,0,T.A4+.02,T.B1-.12,'y');
pp('شقة بمجمع أبراج','',540,240,98,0,T.B1+.02,T.B3-.12);pp(n('190')+' متر','r',540,395,118,0,T.B1+.7,T.B3-.12,'y');
pp(n('750$')+' للمتر','r',540,240,112,0,T.B3+.4,T.B4-.05,'y');pp('توصلك بحدود','',540,240,86,0,T.B4+.02,T.C1-.13);pp(n('145')+' ألف دولار','r',540,380,120,0,T.B4+1.0,T.C1-.12,'y');
pp('وبلافندر سيتي','',540,240,108,0,T.C1+.02,T.C3-.12,'y',{css:PU});pp(n('159')+' ألف دولار','r',540,400,122,0,T.C2+.1,T.C3-.12,'y');
pp('فيلا '+n('275')+' متر','r',540,240,120,0,T.C3+.02,T.C4-.1,'y');
pp(n('55')+' متر حديقة','gr',540,240,120,0,T.C4+.02,T.D1-.12,'y',{css:GN});pp('إلك وحدك','',540,400,96,0,T.C4+1.75,T.D1-.12,'y');
pp(n('4')+' غرف نوم','r',540,240,108,0,T.D1+.05,TS-.05,'x',{css:'background:linear-gradient(180deg,#e08a1e,#b3640c)'});pp(n('4')+' حمامات','',540,400,108,0,T.D1+.95,TS-.05,'x',{css:BU});
RMS.forEach((q,i)=>pp(n(i+1),'r',0,0,46,0,T.D1+.15+i*.17,TS-.06,'y',{w:q.p,dx:0,dy:-40,mn:520,css:'background:#c9730f;padding:2px 22px 8px'}));BTS.forEach((q,i)=>pp(n(i+1),'',0,0,40,0,T.D1+1.0+i*.17,TS-.06,'y',{w:q.p,dx:0,dy:-34,mn:520,css:'background:#1b78bb;padding:2px 18px 8px'}));
pp('الطابق الأرضي','',300,1330,46,0,T.D1+.05,TS-.06,'f');pp('الطابق الأول','',780,1330,46,0,T.D1+.05,TS-.06,'f');
pp('طاقة شمسية','',540,240,112,0,TS+.02,T.D2-.1,'y',{css:BU});pp('وشوفاج مركزي','r',540,240,112,0,T.D2+.02,T.E1-.12,'y');
pp('المشروع بالحزام الأخضر','gr',540,240,92,0,T.E1+.05,T.E3-.05,'x',{css:GN});pp('خلف گنجان سيتي','',540,240,100,0,T.E3+.02,T.E4-.12,'y');
pp('أربيل','',0,0,54,0,T.E1+.1,T.E3+.2,'y',{w:at('map',mp(378,868)[0],.3,mp(378,868)[1]),dx:0,dy:-90,mn:420});pp('شارع 150','',0,0,40,0,T.E2-.1,T.E3+.45,'y',{w:at('map',mp(650,610)[0],.1,mp(650,610)[1]),dx:40,dy:30,mn:420});
pp('لافندر سيتي','',0,0,60,0,T.E3+.35,T.E4-.12,'y',{w:at('map',mp(...PRJ)[0],.7,mp(...PRJ)[1]),dx:0,dy:-190,mn:430,css:PU});pp('گنجان سيتي','',0,0,54,0,T.E3+.2,T.E4-.12,'y',{w:at('map',mp(...GNJ)[0],0,mp(...GNJ)[1]+.3),dx:0,dy:12,mn:430,css:'background:#b9831a'});
pp('محاوط بأشجار','',540,240,92,0,T.E4+.02,T.E6-.12);pp('الفستق والزيتون','gr',540,385,108,0,T.E4+.7,T.E6-.12,'y',{css:GN});
pp(n('6')+' حدائق بالداخل','gr',540,240,108,0,T.E6+.02,T.E7-.12,'y',{css:GN});GF.forEach((q,i)=>pp(n(i+1),'',0,0,44,0,T.E6+.18+i*.13,T.E7-.12,'y',{w:at('mp',mq(...GRD[i])[0],.2,mq(...GRD[i])[1]),dx:0,dy:-38,mn:430,css:'background:#3d7a28;padding:2px 20px 8px'}));
pp('وما تدفعها مرة وحدة!','r',540,240,96,0,T.E7+.02,T.F1-.12,'y');
pp('مقدمة','',540,240,92,0,T.F1+.02,T.F2-.1);pp(n('27')+' ألف دولار','r',540,385,122,0,T.F1+.45,T.F2-.1,'y');
pp('وتدفع ويا البناء','',540,240,96,0,T.F2+.02,T.F3-.12);pp('على مراحل','r',540,385,104,0,T.F2+.95,T.F3-.12,'y');
{const rw=(a,b)=>`<div style="display:flex;justify-content:space-between;gap:70px;line-height:1.5"><span>${a}</span><span class="n">${b}</span></div>`;pp(rw('المقدمة','27,000$')+rw('ويا الهيكل','25,000$')+rw('بعد 5 أشهر','25,000$')+rw('بعد 5 أشهر','25,000$')+rw('ويا المفتاح','27,000$')+rw('أقساط','30,000$'),'',540,1200,44,0,T.F2+.05,T.F3-.12,'y',{css:'font-weight:700;padding:16px 44px 22px'})}
pp('وآخر '+n('30')+' ألف أقساط','',540,240,92,0,T.F3+.02,T.G1-.12);pp(n('500$')+' بالشهر','r',540,385,120,0,T.F4+.62,T.G1-.12,'y');
pp('شقة بالطابق العاشر','',540,240,96,0,T.G1+.02,T.H1-.12);pp('لو فيلا بحديقة؟','gr',540,395,108,0,T.G2+.02,T.H1-.12,'y',{css:GN});
pp('اكتبلي رأيك','r',540,240,112,0,T.H1+.02,T.R1-.45,'y');pp('بالتعليقات','',540,395,92,0,T.H1+.75,T.R1-.45,'y');
const nt=(h,a,b)=>pp(h,'',540,1665,26,0,a,b,'f',{css:'background:rgba(10,18,26,.55);color:#e8edf0;box-shadow:none;border:0;font-weight:500;padding:6px 20px 9px;border-radius:9px'});nt('رسم توضيحي للمقارنة، ما مجمع معين',3.5,T.C1-.15);nt('رسم مستوحى من صور المشروع، السعر حسب ملف الأسعار ويختلف بالموقع',T.C1+.1,T.D1-.15);nt('رسم حسب مخطط البيت بملف المشروع',T.D1,T.E1-.15);nt('رسم توضيحي حسب خريطة المشروع، المسافات تقريبية',T.E1,T.E7-.15);nt('الدفعات حسب جدول المشروع، تأكد من السعر الحالي قبل الشراء',T.E7,T.G1-.15);
if(BR=='rovira'){const lg=pp('<img src="logo0.png" style="height:330px;display:block">','',540,600,40,0,T.R1-.2,99,'y',{css:'background:rgba(250,246,238,.95);padding:46px 90px'});pp('تابع روڤيرا','r',540,1090,92,0,T.R1+.35,99);pp('لأن التفاصيل تصنع الفرق','g',540,1260,62,0,T.R2,99)}else{
'''
o+=seg("pp('عقارات داود'","\n")+"}\nfor(const p of P)if(p.css)p.e.style.cssText+=p.css;\n"
o+=seg("function setText","const TN=new THREE.Vector3()")
o+='''
const SA=+(Q.get('sa')||3.75);let LST=-1;window.draw=t=>{
 const pu=.5+.5*Math.sin(t*5),wn=(a,b0,f0=.35)=>back((t-a)/f0)*(t>a?1:0)*(1-ss(b0-.3,b0,t)),pop=(g,p)=>{g.visible=p>.01;g.scale.setScalar(Math.max(p,.001))},on=(g,p,o0=.3)=>{g.visible=p>.01;g.f.material.opacity=o0*Math.min(p,1)*(.8+.35*pu);g.scale.y=1};
 let si=0;while(si<SH.length-1&&t>=SH[si+1][1])si++;const nm=SH[si][0],dt=t-SH[si][1];K=SH[si][2];for(const q of NS)G0[q].visible=q==nm;
 // الشقة المضوية
 on(CA,t>T.G1-.2?wn(T.G1+.3,T.H1+3):0,.4);on(TA,wn(T.B1+.1,T.B2+.1),.4);
 // الموبايل
 {const a=t<T.B1?wn(T.A4-.1,T.B1+.4):t<T.C1+.2?1:t<T.G1?wn(T.F3-.1,T.G1+.4):wn(T.H1-.12,T.R1+.3),v=nm=='tow'&&(si==2||si==5)||nm=='bld'&&t>T.F3-.11||nm=='cmp'&&t>T.H1-.11;pop(PHB,v?a*1.05:0);PHB.position.set(SX(nm),0,nm=='tow'?1.6:nm=='bld'?1.8:2.7);PHN.rotation.y=Math.sin(t*.9)*.09+(1-Math.min(a,1))*2.2;PHN.position.y=.7+Math.sin(t*1.7)*.008;if(v)screen(t)}
 // الفيلا
 on(LOTF,wn(T.C3+.1,T.C4-.05),.22);on(GARF,wn(T.C4+.05,T.D1),.38);fam.visible=t>T.C4-.1;fam.children.forEach((g,i)=>{g.position.y=Math.max(0,Math.sin(t*2.1+i*1.7))*.0012;g.rotation.z=Math.sin(t*1.5+i*2)*.03});
 HV.forEach((h,k)=>h.so.forEach((p,i)=>{const u=k==2?(t-TS-.05-i*.07)/.3:t>TS-.1?1:0;p.visible=u>0;p.position.y=.88+(1-out(u))*.5;p.scale.setScalar(Math.max(.01,back(u)))}));
 // الغرف والشوفاج
 RMS.forEach((q,i)=>on(q,wn(T.D1+.15+i*.17,TS+.3),.42));BTS.forEach((q,i)=>on(q,wn(T.D1+1.0+i*.17,TS+.3),.45));{const h=t>T.D2-.1;HT.forEach((q,i)=>{q.visible=h;if(q.pipe)q.geometry.setDrawRange(0,Math.floor(cl((t-T.D2+.05)/.7)*q.geometry.index.count/3)*3)});const k=ss(T.D2+.1,T.D2+.7,t);HTM.color.set('#ff5a26').multiplyScalar(.35+k*(1.1+.25*pu));heatL.intensity=h?k*7:0}
 // الخريطة
 {const u=wn(T.E2-.05,T.E4+.2,.5);BEL[0].visible=u>.01;BEL[0].f.opacity=.34*Math.min(u,1)*(.75+.4*pu)*(1-ss(T.E3,T.E3+.6,t)*.6)}on(PRF,wn(T.E2+.35,T.E4+.2),.5);on(GNF,wn(T.E3+.1,T.E4+.2),.4);{const u=(t-T.E2-.25)/.35;PNP.visible=nm=='map'&&u>0&&t<T.E3+.35;PNP.position.set(PNP.p.x,PNP.p.y+(1-out(u))*6+Math.sin(t*3)*.03,PNP.p.z);PNP.sz=.5}
 GF.forEach((q,i)=>on(q,wn(T.E6+.15+i*.13,T.E7+.2),.45));
 // البناء
 {const st=[T.E7-.3,T.F2+.12,T.F2+.62,T.F2+1.2];let k=0;st.forEach((a,i)=>{if(t>=a)k=i});if(t<T.F1-.1)k=1;const u=back((t-st[k])/.3);BS.forEach((g,i)=>{g.visible=i==k;g.scale.set(1,t<T.F1?1:Math.max(.05,mix(.55,1,u)),1)});BV.visible=k==3;BV.scale.y=Math.max(.05,mix(.6,1,u));CRN.J.rotation.y=.5+Math.sin(t*.55)*.9;CRN.visible=t<T.F3-.1}
 {const u=wn(T.F1+.15,T.F2-.05);pop(MNY,u*MNY.sz)}
'''
dd=seg(" const tx=key(t,1)"," const gh=ss(T.I1").replace("d=Math.exp(key(t,4))","d=Math.exp(key(t,4))*(1+(si?.1:0)*Math.exp(-dt*7))")
e=m[m.index(" sun.color.set('#ffe6c4')"):]
o+=dd+" const gh=ss(T.R1-.45,T.R1-.4,t)*.9;\n"+e.replace("sa=FA+SA+t*.005-gh*.35","sa=SA+t*.004-gh*.25").replace("sun.target.position.set(tx,0,tz)","sun.target.position.set(tx,0,tz)").replace("cam.far=Math.max(d*7,40)","cam.far=Math.max(d*7,95)")
o=o.replace("hemi.intensity=.98","hemi.intensity=1.05")
open('main.js','w').write(o)
