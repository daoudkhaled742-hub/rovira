# يبني main.js لفيديو "الكندي الثانية، تقطيع C" من أدوات ejar. استعمال: python3 build.py <مجلد mosul>
import sys,os,subprocess,tempfile
R0=os.path.abspath(sys.argv[1])
with tempfile.TemporaryDirectory() as d:
    subprocess.run([sys.executable,R0+'/ejar/build.py',R0],cwd=d,check=True);m=open(d+'/main.js').read()
def seg(a,z=None):
    i=m.index(a);return m[i:m.index(z,i+1)] if z else m[i:]
o=m[:m.index("\nconst PNS=PJ")].replace("'bal','gap']","'bal','gap','qm','ln','inv']").replace("(wp.x>520.&&wp.x<680.?0.:1.)","(wp.x>1700.?0.:1.)").replace("PlaneGeometry(3000,1400)","PlaneGeometry(4000,1400)").replace("far.position.set(450","far.position.set(1000")
o+='''
const PNS=[];const MD=await (await fetch('map.json')).json(),QX=p=>(p-448)*.02,QZ=p=>(p-555)*.02;
const GL=(g,pts,w,y,ma,close=1)=>{const G=new THREE.Group();g.add(G);const n=pts.length;for(let i=0;i<(close?n:n-1);i++){const a=pts[i],b=pts[(i+1)%n],x0=QX(a[0]),z0=QZ(a[1]),x1=QX(b[0]),z1=QZ(b[1]),l=Math.hypot(x1-x0,z1-z0);const q=box(G,l+w,w,w,(x0+x1)/2,y,(z0+z1)/2,ma);q.rotation.y=-Math.atan2(z1-z0,x1-x0)}return G};
const shp=(pts,k=0)=>{const s=new THREE.Shape();pts.forEach((p,i)=>i?s.lineTo(QX(p[0]),-QZ(p[1])):s.moveTo(QX(p[0]),-QZ(p[1])));return s};
// ===== خريطة التقطيع (كل بلوك من خريطة صاحب الفيديو) =====
const PL=[];let PLM;const HN=[],FEN=new THREE.Group(),FC=new THREE.Group();let OUT,K2O;
{const g=G0.qm;const rt=await new THREE.TextureLoader().loadAsync('roads.png');rt.anisotropy=16;const rp=plane(g,17.92,22.22,0,.006,.01,std('#5d5f63',.95,{alphaMap:rt,transparent:true}));
 const base=new THREE.Mesh(new THREE.ExtrudeGeometry(shp(MD.O),{depth:.05,bevelEnabled:false}),std('#c8ad7e',1));base.rotation.x=-Math.PI/2;base.position.y=.004;base.castShadow=base.receiveShadow=true;g.add(base);
 MD.B.forEach((b,bi)=>{if(bi==MD.park)return;let q=b.length==3?[...b,b[2]]:b;const D=(a,c)=>Math.hypot(a[0]-c[0],a[1]-c[1]);if(D(q[1],q[2])>D(q[0],q[1]))q=[q[1],q[2],q[3],q[0]];const N=Math.max(2,Math.round((D(q[0],q[1])+D(q[3],q[2]))/2/13.5)),P=(u,v)=>[0,1].map(i=>mix(mix(q[0][i],q[1][i],u),mix(q[3][i],q[2][i],u),v));
  for(let r=0;r<2;r++)for(let i=0;i<N;i++){const e=.055,f=.04,A=P((i+e)/N,(r+f)/2),B=P((i+1-e)/N,(r+f)/2),C=P((i+1-e)/N,(r+1-f)/2),E=P((i+e)/N,(r+1-f)/2);let ux=(B[0]-A[0]+C[0]-E[0])*.01,uz=(B[1]-A[1]+C[1]-E[1])*.01;const vx=(E[0]-A[0]+C[0]-B[0])*.01,vz=(E[1]-A[1]+C[1]-B[1])*.01;if(ux*vz-uz*vx<0){ux=-ux;uz=-uz}
   PL.push({x:QX((A[0]+B[0]+C[0]+E[0])/4),z:QZ((A[1]+B[1]+C[1]+E[1])/4),ux,uz,vx,vz,b:bi,c:['#6f9a45','#7ba650','#658f3e','#74a049'][R()*4|0]})}});
 PLM=inst(vg,std('#fff',.95),PL);g.add(PLM);PL.forEach(p=>p.C=new THREE.Color(p.c));
 {const pk=new THREE.Mesh(new THREE.ExtrudeGeometry(shp(MD.B[MD.park]),{depth:.02,bevelEnabled:false}),std('#5c8a3a',1));pk.rotation.x=-Math.PI/2;pk.position.y=.055;pk.receiveShadow=true;g.add(pk);const L=[];for(let i=0;i<9;i++)L.push({...T1(QX(338+(R()-.5)*34),QZ(594+(R()-.5)*44),.05+R()*.03,1.3)});const tr=trees(g,L);tr.position.y=.07}
 blds(g,MD.H.map(([x,y])=>({x:QX(x)+(R()-.5)*.04,z:QZ(y)+(R()-.5)*.04,w:.13+R()*.05,d:.13+R()*.05,h:.08+R()*R()*.26,a:.36*(x<330?-1:1)*(x<330?1:.9),c:['#e2d5bd','#d6c6a8','#eadfcb','#cdbb9b','#dccbb0'][R()*5|0]})));
 {const L=[];for(let i=0;i<150;i++){const h=MD.H[R()*MD.H.length|0];L.push(T1(QX(h[0])+.1,QZ(h[1])+.1,.04+R()*.035,1.3))}trees(g,L)}
 // أطراف المدينة حتى ما تبين حافة الخريطة
 blds(g,Array.from({length:2600},()=>{const s=R();return{x:s<.36?-9.2-R()*14:s<.72?9.2+R()*14:(R()-.5)*46,z:s<.72?QZ(430)+R()*22:11.3+R()*9,w:.13+R()*.06,d:.13+R()*.06,h:.08+R()*R()*.24,a:.3,c:['#e2d5bd','#d6c6a8','#eadfcb'][R()*3|0]}}).filter(b=>vn(b.x*.9+40,b.z*.9)>.36));
 OUT=GL(g,MD.O,.05,.1,glow('#ff8a2a',1.35));K2O=GL(g,[[196,596],[330,932],[505,872],[556,482],[886,408],[886,1100],[8,1100],[8,672]],.07,.3,glow('#ff3b2a',1.3));
 // السياج
 g.add(FEN);const F=[[206,146],[542,224],[894,302]];const fm=std('#e9e4d8',.7),ws=glow('#4fd2ff',1.2);for(let s=0;s<2;s++){const a=F[s],b=F[s+1],x0=QX(a[0]),z0=QZ(a[1]),x1=QX(b[0]),z1=QZ(b[1]),l=Math.hypot(x1-x0,z1-z0),n=Math.round(l/.34),ry=-Math.atan2(z1-z0,x1-x0);for(let i=0;i<n;i++){const p=new THREE.Group();p.position.set(mix(x0,x1,(i+.5)/n),0,mix(z0,z1,(i+.5)/n));p.rotation.y=ry;SB(p,l/n*.9,.24,.03,0,.12,0,fm);SB(p,.045,.32,.06,-l/n/2,.16,0,std('#b9b2a2'));box(p,l/n,.018,.018,0,.29,0,ws);FEN.add(p)}}
 // المصنع (توضيحي)
 g.add(FC);FC.position.set(3.4,0,-13.4);const sh=(x,z,w,d,h)=>{SB(FC,w,h,d,x,h/2,z,std('#cfd3d4',.6));for(let i=0;i<4;i++){const r=new THREE.Mesh(new THREE.CylinderGeometry(w/8,w/8,d,18,1,false,-Math.PI/2,Math.PI),std('#8fa3ad',.4,{metalness:.4}));r.rotation.x=-Math.PI/2;r.rotation.order='YXZ';r.position.set(x-w/2+w/8+i*w/4,h,z);r.castShadow=true;FC.add(r)}};sh(-3.2,0,2.6,1.5,.5);sh(.1,-.3,2.6,1.7,.6);sh(3.3,.1,2.2,1.4,.5);for(const x of[-1.55,1.75]){cyl(FC,.09,.13,1.9,x,.95,-.5,std('#d9d4c8'));cyl(FC,.1,.1,.16,x,1.75,-.5,std('#c9371f'))}for(const x of[4.9,5.6])cyl(FC,.3,.3,.55,x,.28,0,std('#e8e6df',.5),30);
 for(const[x,y,a]of[[300,214,1],[486,390,0],[446,700,2],[700,330,1],[212,500,0],[420,840,2],[610,420,1]]){const p=PL.reduce((b,q)=>Math.hypot(q.x-QX(x),q.z-QZ(y))<Math.hypot(b.x-QX(x),b.z-QZ(y))?q:b);const G=new THREE.Group();G.position.set(p.x,.07,p.z);G.rotation.y=-Math.atan2(p.uz,p.ux);const w=Math.hypot(p.ux,p.uz);SB(G,w*.95,.3,w*1.15,0,.15,0,std('#f1e8d6'));SB(G,w*1.02,.03,w*1.22,0,.3,0,std('#c9371f'));SB(G,w*.5,.12,w*.5,0,.37,0,std('#e2d5bd'));g.add(G);HN.push(G)}}
// ===== الأرض عن قرب (كل 1 = 10 متر) =====
const UT=new THREE.Group(),LN=G0.ln,SOL=[],SGN=[],BYR=[];{const g=LN;plane(g,60,1.3,0,.005,1.1,std('#a98f68',1));plane(g,60,.05,0,.007,.43,std('#e8dcc0'));plane(g,60,.05,0,.007,1.77,std('#e8dcc0'));
 const pt=std('#e9e2d0'),so=['#b8955f','#ad8a55','#c09d68'];for(const[z,d]of[[-.62,1.98],[-2.72,1.98],[2.85,1.98]])for(let i=-6;i<=6;i++){const q=SB(g,.96,.03,d,i*1.02,.015,z,std(so[(i+30)%3],1));for(const a of[-1,1])for(const b of[-1,1])if(R()<.8)cyl(g,.012,.014,.16,i*1.02+a*.46,.1,z+b*d/2*.96,pt,8);const e=std('#f6efdc',1);for(const a of[-1,1])plane(g,.014,d,i*1.02+a*.47,.032,z,e);for(const b of[-1,1])plane(g,.94,.014,i*1.02,.0325,z+b*d*.487,e)}
 {const L=[];for(let i=0;i<120;i++)L.push(T1((R()-.5)*16,-1.6-R()*2.6,.015+R()*.03,.7,'#8f8a4a'));for(let i=0;i<60;i++)L.push(T1((R()-.5)*16,2+R()*2,.015+R()*.025,.7,'#8f8a4a'));trees(g,L.filter(q=>Math.abs(q.x)>1.2))}
 // السياج والمصنع بالخلف
 for(let i=-24;i<24;i++){SB(g,.8,.42,.05,i*.84,.21,-5.2,std('#e4ddcd'));SB(g,.07,.56,.09,i*.84-.42,.28,-5.2,std('#b9b2a2'))}const f2=FC.clone();f2.position.set(1,0,-9.5);f2.scale.setScalar(1.35);g.add(f2);
 // بيت وحيد
 const h1=blk(g,[{x:4.1,z:-.8,w:.9,d:1.2,h:.62},{x:-5.1,z:-2.7,w:.9,d:1.1,h:.6}]);
 { // عمود كهرباء مقطوع سلكه
 const g=UT;const W=std('#7a5232'),wr=std('#1d2024',.5);const pole=(x,z)=>{cyl(g,.028,.036,1.7,x,.85,z,W);SB(g,.62,.04,.04,x,1.56,z,W);for(const a of[-.26,0,.26])cyl(g,.018,.018,.06,x+a,1.61,z,std('#dfe6ea',.3))};pole(-.8,.6);
 const wire=(p)=>{const q=new THREE.Mesh(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(p.map(a=>new THREE.Vector3(...a))),30,.008,6),wr);q.castShadow=true;g.add(q);return q};wire([[-1.06,1.62,.6],[-2.0,1.45,.62],[-4.5,1.5,.6],[-6.6,1.62,.6]]);pole(-6.6,.6);wire([[-.54,1.62,.6],[-.4,1.45,.62],[-.37,1.1,.64],[-.42,.8,.65]]);wire([[-.8,1.62,.6],[-.67,1.4,.68],[-.65,1.15,.7]]);
 // حنفية ناشفة
 const P=std('#7f8b93',.35,{metalness:.7});cyl(g,.03,.03,.6,.8,.3,.55,P);const el=cyl(g,.026,.026,.22,.8,.58,.65,P);el.rotation.x=Math.PI/2;cyl(g,.024,.028,.09,.8,.55,.76,P);cyl(g,.05,.05,.02,.8,.67,.62,std('#c9371f',.4));SB(g,.16,.03,.16,.8,.045,.55,std('#8d8676'));{const b=cyl(g,.1,.075,.14,.8,.1,.78,std('#2b7fb8',.5),24);const i=cyl(g,.088,.07,.13,.8,.108,.78,std('#154a6e'),24)}}
 const W=std('#7a5232');
 // المشترين
 [[-.1,.1,.2],[1.02,-.3,-.4],[-1.1,-.4,.3],[2.1,-.1,.1],[-2.3,-.2,-.2],[.55,-2.3,.3],[-1.7,-2.4,0]].forEach(([x,z,r],i)=>{BYR.push(FM(g,x,z,3.6,r));const s=new THREE.Group();s.position.set(x+.3,0,z-.35);cyl(s,.014,.014,.5,0,.25,0,W,8);SB(s,.36,.18,.02,0,.5,0,std('#fff'));lab(s,.34,.16,0,.5,.0115,'انباعت',i%2?'#1b78bb':'#c9371f',46);g.add(s);SGN.push(s)})}
const LFX={};G0.ln.add(UT);{const g=LN,e=glow(OR,1.35),b2=glow('#45c1ff',1.25),gr=glow('#6fe03a',1.2);const A=LFX.st=new THREE.Group();g.add(A);SB(A,.05,.05,1.0,0,.1,1.1,e);for(const s of[-1,1]){const c=new THREE.Mesh(new THREE.ConeGeometry(.09,.18,24),e);c.rotation.x=s*Math.PI/2;c.position.set(0,.1,1.1+s*.55);A.add(c)}
 const F=LFX.ar=new THREE.Group();g.add(F);F.f=box(F,.94,.02,1.92,0,.045,-.62,clear('#28a8ff',.5));for(const s of[-1,1]){box(F,.03,.05,1.95,s*.47,.06,-.62,b2);box(F,.97,.05,.03,0,.06,-.62+s*.965,b2)}
 const W=LFX.fa=new THREE.Group();g.add(W);box(W,.98,.07,.06,0,.07,.36,gr);W.f=box(W,.94,.62,.02,0,.35,.36,clear('#58c03a',.4))}
const PB=[[.8,1.0,'#ff7a2e'],[0,.9,'#ffb52e'],[-.8,1.4,'#d8402c']].map(([x,h,c])=>{const g=new THREE.Group();g.position.set(x,.03,-.35);LN.add(g);g.b=SB(g,.46,1,.46,0,.5,0,std(c,.35,{emissive:c,emissiveIntensity:.2}));SB(g,.6,.04,.6,0,.02,0,std('#22303c'));g.h=h;return g});
const MAG=new THREE.Group();{LN.add(MAG);const r=new THREE.Mesh(new THREE.TorusGeometry(.42,.045,18,60),std('#2a3138',.25,{metalness:.7}));MAG.add(r);const l=new THREE.Mesh(new THREE.CircleGeometry(.4,48),new THREE.MeshPhysicalMaterial({color:'#bfe6ff',transparent:true,opacity:.22,roughness:.05,side:2}));MAG.add(l);const h=new THREE.Mesh(new THREE.CapsuleGeometry(.055,.5,8,18),std('#8a4a26',.5));h.position.y=-.76;MAG.add(h);MAG.children.forEach(q=>q.castShadow=q!=l)}
// ===== استثمار لو سكن =====
const IV=G0.inv,IM=new THREE.Group(),IH=new THREE.Group(),HGL=new THREE.Group();let SDT,SDB,IX;{const g=IV;back0(g);plane(g,8,4,0,.004,0,std('#a79c86'));for(const s of[-1,1])cyl(g,.72,.8,.14,s*.86,.07,0,std('#d9d2c2'),60);g.add(IM,IH,HGL);IM.position.set(.86,.14,0);const q=mny(IM,'استثمار',0,-.05,1);q.scale.setScalar(.78);IH.position.set(-.86,.14,0);const v=villa(IH,0,.45,0);v.scale.setScalar(.92);
 const Y=std('#c79a3a',.3,{metalness:.7}),G=new THREE.MeshPhysicalMaterial({color:'#dff1fa',transparent:true,opacity:.28,roughness:.05,side:2}),S0=std('#e6b45a',.9);HGL.position.set(.86,1.02,0);for(const y of[-.36,.36])cyl(HGL,.25,.25,.05,0,y,0,Y,40);for(let i=0;i<3;i++)cyl(HGL,.014,.014,.7,Math.cos(i*2.094)*.21,0,Math.sin(i*2.094)*.21,Y,10);const a=cyl(HGL,.19,.018,.33,0,.165,0,G,36),b=cyl(HGL,.018,.19,.33,0,-.165,0,G,36);a.castShadow=b.castShadow=false;SDT=cyl(HGL,.15,.012,.25,0,.13,0,S0,30);SDB=cyl(HGL,.012,.16,.18,0,-.24,0,S0,30);cyl(HGL,.006,.006,.3,0,-.12,0,S0,8);
 IX=new THREE.Group();const r=glow('#ff3322',1.25);for(const s of[-1,1]){const k=box(IX,1.15,.13,.06,0,0,0,r);k.rotation.z=s*.78}IX.position.set(-.82,.62,.8);g.add(IX)}
// ===== سند الطابو =====
function doc2(t){const g=DOC.g,W0=900,h3=t>T.H1;g.fillStyle='#fbf6e6';g.fillRect(0,0,W0,1160);g.strokeStyle='#b7862f';g.lineWidth=10;g.strokeRect(26,26,848,1108);g.lineWidth=3;g.strokeRect(46,46,808,1068);
 const fl=(x,y,r,c)=>{for(let i=0;i<8;i++){g.fillStyle=c;g.beginPath();g.ellipse(x+Math.cos(i*.785)*r*.62,y+Math.sin(i*.785)*r*.62,r*.5,r*.26,i*.785,0,7);g.fill()}g.fillStyle='#e0b13a';g.beginPath();g.arc(x,y,r*.27,0,7);g.fill()};const FL=out((t-T.D1-1.4)/.5);for(const[x,y,c]of[[105,105,'#c9371f'],[795,105,'#c9371f'],[105,1055,'#c9371f'],[795,1055,'#c9371f'],[105,580,'#1b78bb'],[795,580,'#1b78bb']])fl(x,y,h3?48:48*(.55+.45*FL),c);
 RR(g,190,70,520,120,26,'#3f6d2a');TX(g,'سند طابو',450,136,88,'#fff');const rw=(y,a,b,k,hl)=>{RR(g,175,y-62,550,124,22,hl?'#ffd76a':'#efe6cd');TX(g,a,h3?495:450,y+2,h3?56:k,hl?'#7a3410':'#22303c')};
 if(!h3){rw(300,'الجنس: ملك صرف',0,52,t>T.D1+.75);rw(460,'طابو الزهور',0,72,t>T.D1+1.4);for(const[y,w]of[[580,440],[640,380],[700,460]])RR(g,450-w/2,y,w,22,11,'#ddd2b4');const s=(t-T.D1-.85)/.18;if(s>0){g.save();g.translate(450,880);g.rotate(-.12);const q=mix(1.9,1,out(s));g.scale(q,q);g.strokeStyle='#c9371f';g.lineWidth=14;g.strokeRect(-300,-90,600,180);TX(g,'ملك صرف',0,6,104,'#c9371f');g.restore()}}
 else{const u=t-T.H3;rw(300,'اسم المالك',0,66,u>.35);rw(460,'رقم القطعة',0,70,u>.95);rw(620,'المساحة',0,70,u>1.3);[[300,.35],[460,.95],[620,1.3]].forEach(([y,a])=>{const k=out((u-a)/.25);if(k>0)MK(g,235,y,38*k,1)});for(const[y,w]of[[740,440],[800,380]])RR(g,450-w/2,y,w,22,11,'#ddd2b4');const s=(u-1.55)/.18;if(s>0){g.save();g.translate(450,940);g.rotate(-.1);const q=mix(1.9,1,out(s));g.scale(q,q);g.strokeStyle='#3f8a2b';g.lineWidth=14;g.strokeRect(-250,-85,500,170);TX(g,'مدقق',0,4,120,'#3f8a2b');g.restore()}}
 DOC.t.needsUpdate=true}
function scr2(t){const g=SCN.g,W0=660;g.fillStyle='#eef1f0';g.fillRect(0,0,W0,1300);RR(g,0,0,W0,190,0,'#1b86d1');RR(g,250,22,160,30,15,'#1a2027');TX(g,'التعليقات',330,122,72,'#fff');const q=(y,a,s,c)=>{if(t<a)return;const k=back((t-a)/.3);g.save();g.translate(330,y);g.scale(k,k);RR(g,-290,-88,580,176,34,'#fff');g.fillStyle=c;g.beginPath();g.arc(215,0,54,0,7);g.fill();g.fillStyle='#fff';g.beginPath();g.arc(215,-16,19,0,7);g.fill();g.beginPath();g.ellipse(215,34,32,24,0,Math.PI,0);g.fill();TX(g,s,-68,4,49,'#22303c');g.restore()};q(320,T.I2+.15,'أشتري هسه','#c9552b');q(530,T.I3+.1,'أنتظر الخدمات','#4f9a35');q(740,T.I3+.75,'هسه أرخص','#2b6f86');q(950,T.J1+.1,'أصبر شوية','#7a4f86');RR(g,40,1090,580,130,60,'#fff');g.strokeStyle='#1b86d1';g.lineWidth=6;g.stroke();TX(g,'اكتب رأيك..'.slice(0,Math.max(0,(t-T.J1)*12|0)),370,1156,60,'#1b86d1');g.fillStyle='#1b86d1';g.beginPath();g.moveTo(75,1155);g.lineTo(130,1122);g.lineTo(130,1188);g.fill();SCN.t.needsUpdate=true}
let K;const SH=[
['ln',0,[[0,0,.5,.3,9.6,-24,18],[1.3,0,.58,.4,7.8,-13,13],[T.A2-.1,0,.58,.4,7.0,-4,11]]],
['ln',T.A2-.1,[[T.A2-.1,0,.25,-.5,10.5,18,26],[T.A3-.1,0,.25,-.5,8.0,8,21],[T.B1-.1,0,.25,-.5,7.0,4,19]]],
['qm',T.B1-.1,[[T.B1-.1,.2,0,-.4,54,-10,72],[T.B2,.1,0,-1.6,46,-2,63],[T.C1-.1,.1,0,-1.8,42,5,57]]],
['qm',T.C1-.1,[[T.C1-.1,0,0,.4,44,12,44],[T.C2+1.3,0,0,1.0,41,2,50],[T.C3-.15,0,0,.6,41,-3,50],[T.C3+.6,1,0,-5.2,22,-12,26],[T.D1-.1,1.4,0,-5.6,20,-15,24]]],
['doc',T.D1-.1,[[T.D1-.1,0,.95,0,7.4,-18,9],[T.D1+1.2,0,.93,0,6.1,2,8],[T.E1-.1,0,.92,0,5.9,6,8]]],
['ln',T.E1-.1,[[T.E1-.1,0,.45,-.3,10.4,-16,20],[T.E2+1,0,.6,-.3,9.2,-4,15],[T.E5-.1,0,.62,-.3,8.8,6,13]]],
['ln',T.E5-.1,[[T.E5-.1,0,.1,.7,6.8,34,30],[T.E5+1.1,0,.1,.2,6.8,22,33],[T.F1-.1,0,.15,.1,6.2,8,24]]],
['inv',T.F1-.1,[[T.F1-.1,0,.6,0,12,-16,13],[T.F2+1.6,0,.66,0,10.6,0,10],[T.G1-.1,0,.66,0,10.2,8,10]]],
['ln',T.G1-.1,[[T.G1-.1,0,.5,-.3,11,-22,11],[T.G2-.1,0,.55,.1,9,-9,10]]],
['ln',T.G2-.1,[[T.G2-.1,0,.68,.45,8.4,16,9],[T.G3-.1,0,.66,.45,7.0,5,10]]],
['qm',T.G3-.1,[[T.G3-.1,.1,0,-1.4,48,14,48],[T.G4-.1,.1,0,-2,40,2,48]]],
['inv',T.G4-.1,[[T.G4-.1,-.6,.55,0,6.4,-14,11],[T.G5-.1,-.55,.55,0,5.8,-4,10],[T.G5+.45,.55,.7,0,5.9,6,10],[T.H1-.1,.6,.7,0,5.5,12,10]]],
['ln',T.H1-.1,[[T.H1-.1,0,.3,-.2,8.6,-18,26],[T.H3-.1,0,.35,-.2,6.0,4,24]]],
['doc',T.H3-.1,[[T.H3-.1,0,.95,0,7.2,16,9],[T.I1-.1,0,.93,0,5.9,-3,8]]],
['ln',T.I1-.1,[[T.I1-.1,0,.74,2.4,7.0,-12,9],[T.R1-.45,0,.72,2.4,5.2,4,9]]],
['qm',T.R1-.45,[[T.R1-.45,.2,0,-.6,38,-14,46],[T.R1+6,.2,0,-.6,46,10,56]]]];
for(const s of SH)for(const k of s[2]){k[1]+=SX(s[0]);k[4]=Math.log(k[4])}
'''
o+=seg("function key(t,j)","const ov=document")+seg("const ov=document","\npp(")+"\n"
if "const n=s=>" not in o:o+=seg("const n=s=>","\npp(")+"\n"
o+='''
const PO={css:'background:linear-gradient(180deg,#dc6233,#bf4a22)'};
pp('أرض بالكندي الثانية','',540,240,100,0,-1,T.A2-.12);pp('بدون ماي!','r',540,385,96,0,1.35,T.A2-.12,'y',{css:BU});pp('بدون كهرباء!','r',540,525,96,0,2.1,T.A2-.12,'y');
pp('والناس عتشتريها!','gr',540,240,110,0,T.A2+.02,T.B1-.12,'y',{css:GN});pp('ليش؟','r',540,400,170,0,T.A3,T.B1-.12,'y');
pp('تقطيع الـ '+n('C'),'r',540,240,124,0,T.B1+.05,T.C1-.12,'y');pp('توزع للموظفين','',540,415,96,0,T.B2+.9,T.C1-.12,'y');
pp('وين صاير؟','',540,240,108,0,T.C1+.02,T.C2-.08);pp('بنهاية تقطيع الكندي الثانية','',540,240,80,0,T.C2+.02,T.C3-.1);pp('ملاصق لسياج مصنع الكندي','',540,240,82,0,T.C3+.02,T.D1-.12,'x',{css:BU});
pp('تقطيع '+n('C'),'r',0,0,52,0,T.C1+.1,T.C3-.1,'y',{w:at('qm',QX(400),.2,QZ(420)),dx:0,dy:-110,mn:480});pp('الكندي الثانية','r',0,0,52,0,T.C2+.35,T.C3-.1,'y',{w:at('qm',QX(690),.2,QZ(780)),dx:0,dy:-30,mn:480,css:'background:linear-gradient(180deg,#e2412c,#b52a18)'});pp('سياج المصنع','r',0,0,54,0,T.C3+.45,T.D1-.3,'y',{w:at('qm',QX(520),.3,QZ(220)),dx:0,dy:-190,mn:430,css:BU});
pp(n('1')+' &nbsp;السند','r',540,240,112,0,T.D1+.1,T.E1-.12,'x',PO);pp('ملك صرف، طابو الزهور','',540,400,86,0,T.D1+.85,T.E1-.12,'y');
pp(n('2')+' &nbsp;السعر','r',540,240,112,0,T.E1+.1,T.E5-.12,'x',{css:BU});pp('المتر بالدينار','',540,400,72,0,T.E2+.1,T.E5-.12,'y');
pp(n('500')+' ألف','r',0,0,60,0,T.E2+.75,T.E5-.35,'y',{w:at('ln',.8,1.03,-.35),dx:0,dy:-115,mn:560});pp('أقل بقليل','r',0,0,38,0,T.E3+.2,T.E5-.35,'y',{w:at('ln',0,.93,-.35),dx:0,dy:-72,mn:560,css:'background:linear-gradient(180deg,#e09a22,#b87510)'});pp(n('700')+' ألف','r',0,0,60,0,T.E4+.55,T.E5-.35,'y',{w:at('ln',-.8,1.43,-.35),dx:0,dy:-115,mn:545,css:'background:linear-gradient(180deg,#e2412c,#b52a18)'});
pp('السعر حسب','',540,240,80,0,T.E5+.02,T.F1-.12);pp('عرض الشارع','r',540,375,92,0,T.E5+.35,T.E5+.98,'y',PO);pp('المساحة','r',540,375,92,0,T.E5+1.02,T.E5+1.6,'y',{css:BU});pp('الواجهة','gr',540,375,92,0,T.E5+1.64,T.F1-.12,'y',{css:GN});
pp(n('3')+' &nbsp;للاستثمار','gr',540,240,112,0,T.F1+.1,T.G1-.12,'x',{css:GN});pp('ما للسكن هسه','r',540,405,92,0,T.F2+2.3,T.G1-.12,'y');
pp('استثمار','gr',0,0,54,0,T.F2+.9,T.G1-.35,'y',{w:at('inv',.86,1.45,0),dx:0,dy:-110,mn:560,css:GN});pp('سكن هسه','r',0,0,54,0,T.F2+2.35,T.G1-.35,'y',{w:at('inv',-.86,1.2,0),dx:0,dy:-120,mn:560});
pp('خليني أكون صريح وياك','',540,240,90,0,T.G1+.02,T.G2-.1);pp('الخدمات ما واصلة','r',540,240,100,0,T.G2+.02,T.G3-.12,'y');
pp('الماي','',0,0,48,0,T.G2+.45,T.G3-.3,'y',{w:at('ln',.8,.72,.6),dx:0,dy:-100,mn:480,css:BU});pp('الكهرباء','r',0,0,48,0,T.G2+.7,T.G3-.3,'y',{w:at('ln',-.8,1.7,.6),dx:0,dy:-95,mn:480});
pp('البيوت المبنية بيها','',540,240,88,0,T.G3+.02,T.G4-.12);pp('قليلة جدا','r',540,380,108,0,T.G3+1.1,T.G4-.12,'y');
pp('تريد تسكن هسه؟','',540,240,96,0,T.G4+.02,T.G5-.1);pp('احسبها زين','r',540,385,108,0,T.G4+1.3,T.G5-.1,'y');pp('تكدر تصبر؟','',540,240,100,0,T.G5+.02,T.H1-.12);pp('ادرسها','gr',540,390,120,0,T.G6,T.H1-.12,'y',{css:GN});
pp('قبل لا تدفع','',540,240,104,0,T.H1+.02,T.H3-.1);pp('شوف القطعة على الواقع','r',540,390,80,0,T.H2+.1,T.H3-.1,'y',PO);pp('دقق السند ورقم القطعة','',540,240,86,0,T.H3+.02,T.I1-.12);pp('بالطابو','gr',540,380,96,0,T.H3+1.55,T.I1-.12,'y',{css:GN});
pp('لو عندك المبلغ','',540,240,96,0,T.I1+.02,T.J1-.08);pp('تشتري هسه؟','r',540,385,92,0,T.I2+.05,T.J1-.08,'y');pp('لو تنتظر الخدمات؟','gr',540,525,84,0,T.I3+.05,T.J1-.08,'y',{css:GN});pp('اكتبلي بالتعليقات','r',540,240,98,0,T.J1+.02,T.R1-.45,'y');
const nt=(h,a,b)=>pp(h,'',540,1665,26,0,a,b,'f',{css:'background:rgba(10,18,26,.55);color:#e8edf0;box-shadow:none;border:0;font-weight:500;padding:6px 20px 9px;border-radius:9px'});nt('رسم توضيحي',3.4,T.B1-.15);nt('رسم حسب خريطة التقطيع، مكان السياج والمصنع تقريبي',T.B1,T.D1-.15);nt('رسم توضيحي للسند',T.D1,T.E1-.15);nt('أسعار تقريبية، تأكد من السعر الحالي قبل الشراء',T.E1,T.F1-.15);nt('رسم توضيحي',T.F1,T.G3-.15);nt('أماكن البيوت توضيحية',T.G3,T.G4-.15);nt('رسم توضيحي',T.G4,T.I1-.15);
'''
i=m.index("pp('عقارات داود'");o+=m[i:m.index("}\n",i)]+"\nfor(const p of P)if(p.css)p.e.style.cssText+=p.css;\n"
o+=seg("function setText","const SA=")
o+=seg("const SA="," on(TA,nm")
o+='''
 fam.visible=false;const ph=nm=='ln'&&t>T.I1-.11;pop(PHB,ph?wn(T.I1-.1,99)*1.05:0);PHB.position.set(SX('ln'),0,2.5);PHN.rotation.y=Math.sin(t*.9)*.09+(1-Math.min(wn(T.I1-.1,99),1))*2.2;PHN.position.y=.7+Math.sin(t*1.7)*.008;if(ph)scr2(t);
 if(nm=='qm'){const b=t<T.C1-.1,g3=t>T.G3-.11&&t<T.R1-.5,wv=(t-T.B2-.7)*5;PL.forEach((p,i)=>{const r=Math.hypot(p.x-.2,p.z+.4),k=b?back((t-T.B1-.05-r*.05)/.4)*(t>T.B1+.05+r*.05?1:0):1,f=b&&t>T.B2+.7?Math.exp(-((r-wv)**2)*1.1):0,h=Math.max(.004,(.045+f*.3)*k);M4.set(p.ux,0,p.vx,p.x,0,h,0,.054,p.uz,0,p.vz,p.z,0,0,0,1);PLM.setMatrixAt(i,M4);CC.copy(p.C).lerp(new THREE.Color('#ff8a2a'),Math.min(f*1.2,1));PLM.setColorAt(i,CC)});PLM.instanceMatrix.needsUpdate=true;PLM.instanceColor.needsUpdate=true;
  OUT.visible=t>T.B1+.5;OUT.position.y=.02*Math.sin(t*5);const k2=wn(T.C2+.2,T.C3+.3);K2O.visible=k2>.01;K2O.scale.y=1;K2O.position.y=(Math.min(k2,1)-1)*.2+.03*Math.sin(t*6);FEN.children.forEach((q,i)=>{const u=t>T.R1-.5||g3?1:t<T.C3?0:back((t-T.C3-.1-i*.018)/.3);q.visible=u>.01;q.scale.set(1,Math.max(u,.01)*1.5,1)});FC.visible=true;
  HN.forEach((q,i)=>{const u=t>T.R1-.5?1:g3?back((t-T.G3-.25-i*.17)/.35)*(t>T.G3+.25+i*.17?1:0):0;q.visible=u>.01;q.scale.setScalar(Math.max(u,.01)*(g3?1.35:1))})}
 UT.visible=t<T.A2-.1||(t>T.G1-.11&&t<T.G3);if(nm=='ln'){const s2=t>T.A2-.11&&t<T.B1;BYR.forEach((q,i)=>{const a=T.A2+.05+i*.16,u=s2?back((t-a)/.3)*(t>a?1:0):i==0&&t>T.H1-.2&&t<T.I1-.1?1:0;q.visible=u>.01;q.scale.setScalar(3.6*Math.max(u,.01));q.position.y=.03+(s2?Math.abs(Math.sin(t*7+i))*.02:0)});SGN.forEach((q,i)=>{const a=T.A2+.3+i*.16,u=s2&&t>a?back((t-a)/.3):0;q.visible=u>.01;q.scale.setScalar(Math.max(u,.01))});
  PB.forEach((g,i)=>{const a=[T.E2+.45,T.E3+.1,T.E4+.35][i],v=t>T.E1-.11&&t<T.E5-.1,h=v&&t>a?g.h*back((t-a)/.5):0;g.visible=h>.01;g.b.scale.y=Math.max(h,.01);g.b.position.y=Math.max(h,.01)/2+.03});
  const e=t>T.E5-.11&&t<T.F1;pop(LFX.st,e?wn(T.E5+.3,T.E5+1.1):0);const A=e?wn(T.E5+.98,T.F1):t>T.H1-.11&&t<T.I1-.2?wn(T.H1+.2,99):0;LFX.ar.visible=A>.01;LFX.ar.position.y=Math.min(A,1)*.02;LFX.ar.f.material.opacity=.5*Math.min(A,1)*(.7+.3*pu);const F=e?wn(T.E5+1.6,99):0;LFX.fa.visible=F>.01;LFX.fa.scale.y=Math.max(F,.01);
  const g=t>T.H1-.11&&t<T.H3?wn(T.H1+.3,99):0;MAG.visible=g>.01;if(MAG.visible){MAG.scale.setScalar(g);const u=t-T.H1;MAG.position.set(.12+Math.sin(u*2.2)*.3,.72+Math.sin(u*3)*.03,-.25+Math.cos(u*1.7)*.35);MAG.rotation.set(-.75,.15,-.55)}}
 if(nm=='inv'){const f=t<T.G1,g4=t>T.G4-.11;const a=f?wn(T.F1+.05,99):1,b=f?wn(T.F1+.25,99):1;IM.scale.setScalar(Math.max(a,.01));IM.position.y=.14+Math.abs(Math.sin(t*3))*.02;IH.scale.setScalar(Math.max(b,.01));const x=f?wn(T.F2+2.35,99,.28):0;IX.visible=x>.01;IX.scale.setScalar(Math.max(x,.01)*.85);IH.rotation.y=Math.sin(t*.8)*.06;const hg=f?wn(T.F2+1.1,99):1;HGL.visible=hg>.01;HGL.scale.setScalar(Math.max(hg,.01));HGL.rotation.z=Math.sin(t*1.5)*.04;const s=f?cl((t-T.F2-1.1)/5):cl((t-T.G4)/7);SDT.scale.setScalar(1-.6*s);SDT.position.y=.125*(1-.6*s);SDB.scale.set(.55+.45*s,.45+.6*s,.55+.45*s);SDB.position.y=-.33+.09*(.45+.6*s)}
 if(nm=='doc'){doc2(t);DCG.rotation.y=Math.sin(t*.9)*.05;DP.position.set(-.66+Math.sin(t*7)*.05,1.0+Math.sin(t*9)*.015,.2);DP.rotation.set(.45,0,.42)}
'''
o+=seg(" const tx=key(t,1)")
open('main.js','w').write(o)
