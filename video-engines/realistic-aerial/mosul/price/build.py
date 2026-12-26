s=open('../m/main.js').read()
def seg(a,b=None):
    i=s.index(a);return s[i:s.index(b,i)] if b else s[i:]
o=s[:s.index("const roadH=new Map()")]
# الأرض: بدون موقع وطن
i=o.index(" vec2 sp=mat2(");j=o.index("float n5=",i);o=o[:i]+o[j:]
o+=seg("const roadH=new Map()","const FR=(x,z)")
o+='''
// ===== الحي النموذجي: أوسع فراغ بين الطرق بالساحل الأيسر =====
let NC=[0,0,0];for(let x=1;x<9;x+=.2)for(let z=-9;z<5;z+=.2){const r=Math.hypot(x,z);if(r>9.3)continue;const[d,sd2]=rivD(x,z);if(sd2>0||d<2||inW(x,-z))continue;let m=d-.9;for(const w of WL)m=Math.min(m,Math.hypot(w[0]-x,w[1]+z)-.3);for(const p of roadP){m=Math.min(m,Math.hypot(p[0]-x,p[1]-z)-p[2]);if(m<NC[2])break}if(m>NC[2])NC=[x,z,m]}
console.log('NC',NC.map(v=>v.toFixed(2)).join(' '));
const NR=Math.min(NC[2],2.1),NA=.3,nca=Math.cos(NA),nsa=Math.sin(NA),N=(u,v)=>[NC[0]+u*nca+v*nsa,NC[1]-u*nsa+v*nca];// u يمين، v للأمام (باتجاه الكاميرا)
const Nv=(u,y,v)=>{const a=N(u,v);return new THREE.Vector3(a[0],y,a[1])};
'''
o+=seg("const FR=(x,z)","// المدينة القديمة: بيوت").replace("||R()<.09)continue;","||R()<.09||Math.hypot(x-NC[0],z-NC[1])<NR+.1)continue;")
o+=seg("// المدينة القديمة: بيوت","// ===== قطع وطن =====")
o+='''
// تخطيط الحي: شارع عريض v=.62، زقاق v=-.52
const inN=(u,v,e=.12)=>Math.hypot(u,v)<NR-e,VW=.62,VA=-.52,hw=v=>Math.sqrt(Math.max(.01,(NR+.05)**2-v*v));
const lin=(a,b)=>new THREE.LineCurve3(a,b);
ribbon(lin(Nv(-hw(VW),0,VW),Nv(hw(VW),0,VW)),.46,60,.02,'#fff',{flat:1,m:{map:rt}});ribbon(lin(Nv(-hw(VA),0,VA),Nv(hw(VA),0,VA)),.15,60,.018,'#5b5a58',{flat:1});
for(const v of[VW-.27,VW+.27])ribbon(lin(Nv(-hw(v),0,v),Nv(hw(v),0,v)),.07,40,.022,'#a9a398',{flat:1});ribbon(lin(Nv(-1.02,0,VA),Nv(-1.02,0,VW)),.12,30,.017,'#5b5a58',{flat:1});ribbon(lin(Nv(1.0,0,VA),Nv(1.0,0,VW)),.12,30,.017,'#5b5a58',{flat:1});
{const c=lin(Nv(-hw(VW)+.1,0,VW),Nv(hw(VW)-.1,0,VW));RD.push({c,w:.46,yf:()=>-.05,L:c.getLength(),slow:1})}
// صفوف القطع: [v الوجه، اتجاه، عمق]
const P1={u:.36,w:.46,v:.125,d:.36},P2={u:-.42,w:.17,v:-.245,d:.38};
const rows=[[.31,-1,.36],[-.44,1,.38],[-.6,-1,.36],[.94,1,.36],[-1.34,1,.36],[1.68,-1,.34]];
rows.forEach(([v0,s0,dp],ri)=>{for(let u=-2.2;u<2.2;u+=.245){const v=v0+s0*dp/2;if(!inN(u,v,.1)||Math.abs(u+1.02)<.17||Math.abs(u-1)<.17)continue;if(ri==0&&Math.abs(u-P1.u)<P1.w/2+.11)continue;if(ri==1&&Math.abs(u-P2.u)<P2.w/2+.11)continue;const[x,z]=N(u,v);add(x,z,.19+R()*.025,dp*.62+R()*.03,R()<.12?.17:.068+R()*.05,NA)}});
'''
o+=seg("vg.setAttribute('aS'","// أشجار")
t=seg("// أشجار","LOT.forEach((l,i)=>{if(i!=lotI&&R()<.55)")
t=t.replace("Math.hypot(x-HB.x,z-HB.z)<.3)continue;","Math.hypot(x-HB.x,z-HB.z)<.3||Math.hypot(x-NC[0],z-NC[1])<NR+.05)continue;")
o+=t+'''
for(let u=-2.2;u<2.2;u+=.21)for(const v of[VW-.275,VW+.275])if(inN(u,v)&&Math.abs(u-P1.u)>.3){const[x,z]=N(u,v);tree(x,z,.03+R()*.016)}
for(let i=0;i<60;i++){const u=R()*4-2,v=[-.02,-.98,1.32][i%3]+R()*.03;if(inN(u,v)&&Math.abs(u-P1.u)>.3&&Math.abs(u-P2.u)>.18){const[x,z]=N(u,v);tree(x,z,.022+R()*.02)}}
'''
o+=seg("const ig=new THREE.IcosahedronGeometry","// آليات").replace("if(R()>q.L/16)continue;","if(i>14&&R()>q.L/16)continue;").replace("const q=RD[R()*RD.length|0]","const q=i<9?RD[RD.length-1]:RD[R()*RD.length|0]")
o+='''
const CC=new THREE.Color();
const glow=(c,k)=>new THREE.MeshBasicMaterial({color:new THREE.Color(c).multiplyScalar(k)}),clear=(c,o)=>new THREE.MeshBasicMaterial({color:c,transparent:true,opacity:o,side:2,depthWrite:false});
const box=(p,w,h,d,x,y,z,m)=>{const q=new THREE.Mesh(new THREE.BoxGeometry(w,h,d),m);q.position.set(x,y,z);p.add(q);return q};
const OR='#ff7a2e',TE='#25b7c4';
function lot(P,c){const g=new THREE.Group(),[x,z]=N(P.u,P.v);g.position.set(x,0,z);g.rotation.y=NA;const s0=box(g,P.w,.012,P.d,0,.01,0,new THREE.MeshStandardMaterial({color:'#b08c62',roughness:1}));s0.receiveShadow=true;const e=glow(c,1.8),b=.012;for(const s of[-1,1]){box(g,P.w+b,.014,b,0,.024,s*P.d/2,e);box(g,b,.014,P.d,s*P.w/2,.024,0,e)}for(const a of[-1,1])for(const s of[-1,1]){const q=box(g,.009,.09,.009,a*P.w/2,.045,s*P.d/2,new THREE.MeshStandardMaterial({color:'#f4f3ee'}));q.castShadow=true}sc.add(g);return g}
const g1=lot(P1,OR),g2=lot(P2,TE);
// أعمدة السعر
function col(P,c,w,o1,k=1.5){const g=new THREE.Group(),[x,z]=N(P.u,P.v);g.position.set(x,.03,z);g.rotation.y=NA;const f=new THREE.Mesh(new THREE.BoxGeometry(w,1,w),clear(c,o1));f.position.y=.5;g.add(f);const e=glow(c,k),b=.008;for(const a of[-1,1])for(const s of[-1,1])box(g,b,1,b,a*w/2,.5,s*w/2,e);const tp=new THREE.Group();for(const s of[-1,1]){box(tp,w+b,b,b,0,0,s*w/2,e);box(tp,b,b,w+b,s*w/2,0,0,e)}const cp=new THREE.Mesh(new THREE.PlaneGeometry(w,w),clear(c,.55));cp.rotation.x=-Math.PI/2;tp.add(cp);g.add(tp);g.set=h=>{g.visible=h>.004;g.children.forEach(q=>{if(q==tp)q.position.y=h;else{q.scale.y=Math.max(h,.001);q.position.y=h/2}});g.h=h};sc.add(g);return g}
const cA=col(P1,OR,.25,.2),cB=col(P1,TE,.15,.45,1.3),c1=col(P1,OR,.2,.34),c2=col(P2,TE,.12,.42,1.3);
// أعمدة المدينة: 750 ألف إلى مليون و300 (توضيحي)
const CL=[];{const cc=[new THREE.Color(TE),new THREE.Color('#ffc247'),new THREE.Color('#ff5f22')];for(let i=0;i<4000&&CL.length<62;i++){const a=R()*6.283,r=1.6+Math.sqrt(R())*8,x=Math.cos(a)*r,z=Math.sin(a)*r;if(rivD(x,z)[0]<1.1||inW(x,-z)||Math.hypot(x-OC[0],z+OC[1])<1.4||CL.some(q=>Math.hypot(q.x-x,q.z-z)<.95)||onRoad(x,z,.05)||FR(x,z)&&rivD(x,z)[1]<0&&rivD(x,z)[0]<2)continue;const p=.75+.55*Math.pow(R(),1.25),k=(p-.75)/.55;CL.push({x,z,p,k,h:.35+k*1.5,c:(k<.5?cc[0].clone().lerp(cc[1],k*2):cc[1].clone().lerp(cc[2],k*2-1))})}}
const cgm=new THREE.BoxGeometry(1,1,1);cgm.translate(0,.5,0);const cmA=new THREE.InstancedMesh(cgm,new THREE.MeshBasicMaterial({transparent:true,opacity:.62,depthWrite:false}),CL.length),cmT=new THREE.InstancedMesh(cgm,new THREE.MeshBasicMaterial({}),CL.length);for(const m of[cmA,cmT]){m.frustumCulled=false;sc.add(m)}CL.forEach((q,i)=>{cmA.setColorAt(i,q.c);cmT.setColorAt(i,q.c.clone().multiplyScalar(1.7))});
// عرض الشارع والواجهة: خطوط قياس
function meas(a,b,c,w=.02){const L=a.distanceTo(b),g=new THREE.Group();g.position.copy(a).lerp(b,.5);g.rotation.y=Math.atan2(-(b.z-a.z),b.x-a.x);const e=glow(c,1.15);box(g,L-.08,.012,w,0,0,0,e);for(const s of[-1,1]){const q=new THREE.Mesh(new THREE.ConeGeometry(w*1.6,.06,20),e);q.rotation.z=-s*Math.PI/2;q.position.x=s*(L/2-.035);g.add(q);box(g,.01,.012,.1,s*L/2,0,0,e)}sc.add(g);return g}
const mS=meas(Nv(P1.u-.02,.06,VW-.23),Nv(P1.u-.02,.06,VW+.23),'#ffd23c',.024),mS2=meas(Nv(P2.u,.05,VA-.075),Nv(P2.u,.05,VA+.075),'#ffd23c',.014);
const mF=meas(Nv(P1.u-P1.w/2,.05,P1.v+P1.d/2+.035),Nv(P1.u+P1.w/2,.05,P1.v+P1.d/2+.035),'#ffffff',.02),mF2=meas(Nv(P2.u-P2.w/2,.05,P2.v-P2.d/2-.0),Nv(P2.u+P2.w/2,.05,P2.v-P2.d/2-.0),'#ffffff',.014);
// خدمات: أعمدة كهرباء وأنابيب
const PO=[];{const m=new THREE.MeshStandardMaterial({color:'#8f9498',roughness:.5,metalness:.4});for(let u=-1.7;u<=1.75;u+=.42){if(!inN(u,VW-.21))continue;const[x,z]=N(u,VW-.215),g=new THREE.Group();g.position.set(x,0,z);g.rotation.y=NA;const a=box(g,.011,.27,.011,0,.135,0,m);box(g,.009,.009,.1,0,.255,0,m);box(g,.02,.008,.05,0,.268,.055,m);a.castShadow=true;sc.add(g);PO.push({u,g})}}
const wires=[];for(let i=0;i<PO.length-1;i++)for(const o1 of[-.045,.045]){const a=Nv(PO[i].u,.258,VW-.215+o1),b=Nv(PO[i+1].u,.258,VW-.215+o1),c=a.clone().lerp(b,.5);c.y-=.028;const m=new THREE.Mesh(new THREE.TubeGeometry(new THREE.QuadraticBezierCurve3(a,c,b),12,.0032,5),glow('#ffd23c',1));sc.add(m);wires.push({m,k:i/(PO.length-1)})}
const wd=new THREE.Mesh(new THREE.TubeGeometry(new THREE.QuadraticBezierCurve3(Nv(PO.reduce((a,b)=>Math.abs(b.u-P1.u)<Math.abs(a.u-P1.u)?b:a).u,.25,VW-.215),Nv(P1.u,.17,.33),Nv(P1.u+.1,.05,P1.v+.12)),16,.004,5),glow('#ffd23c',1.7));sc.add(wd);
const pipe=ribbon(lin(Nv(-hw(VW)+.1,0,VW-.07),Nv(hw(VW)-.1,0,VW-.07)),.035,60,.034,'#000',{flat:1,m:{emissive:'#28a8ff',emissiveIntensity:1.1}}),pipe2=ribbon(lin(Nv(P1.u-.12,0,VW-.07),Nv(P1.u-.12,0,P1.v)),.03,20,.036,'#000',{flat:1,m:{emissive:'#28a8ff',emissiveIntensity:1.1}});
'''
pf=seg("function pin(p,t0","const PN=[")
o+=pf+'''
// دبابيس أسئلة على المدينة
const PN=[];{const sp=[];for(let i=0;i<3000&&sp.length<20;i++){const a=R()*6.283,r=Math.sqrt(R())*8.6,x=Math.cos(a)*r,z=Math.sin(a)*r;if(rivD(x,z)[0]<1||inW(x,-z)||sp.some(q=>Math.hypot(q[0]-x,q[1]-z)<1.7))continue;sp.push([x,z])}sp.forEach((q,i)=>{const p=pin(new THREE.Vector3(q[0],.12,q[1]),0);p.i=i;PN.push(p)})}
// كاميرا: زمن، هدف، مسافة، دوران، ارتفاع
const [nx,nz]=[NC[0],NC[1]],Nc=(u,v)=>N(u,v),m1=N(P1.u,P1.v),mm=N(-.02,.02);
const K=[[0,.6,.1,-1.4,5.2,-52,17],[1.7,.3,.1,-1.0,8.5,-38,27],[3.7,.2,0,-.6,21,-20,38],[5.6,.3,0,-.2,31,-4,44],[8.4,.6,0,-.4,27,20,37],[9.7,nx-.6,0,nz+.4,14,30,34],[10.8,m1[0],.27,m1[1],4.1,34,24],[13.4,m1[0],.27,m1[1],3.6,10,23],[14.7,mm[0],.12,mm[1],4.4,18,38],[17.6,mm[0],.12,mm[1],3.9,-4,42],[19.0,...(a=>[a[0],.05,a[1]])(N(.18,.36)),3.3,8,37],[20.2,...(a=>[a[0],.05,a[1]])(N(.2,.3)),2.7,22,34],[21.4,...(a=>[a[0],.05,a[1]])(N(.12,.3)),3.0,34,27],[22.7,mm[0],.2,mm[1],4.6,26,30],[25.6,mm[0],.3,mm[1],5.4,-6,30],[26.8,nx-1.2,.1,nz+.6,11,-18,38],[28.6,.4,0,-.3,25,-6,46],[30.6,-.2,0,0,31,12,52],[33,-.8,0,.2,34,20,54],[37,-1,0,.2,36,27,54]];
'''
o+="for(const k of K)k[4]=Math.log(k[4]);\n"+seg("function key(t,j)","const ov=document")
o+=seg("const ov=document","pp('بعدك بالإيجار'")
o+='''
const wA=(P,y=0)=>Nv(P.u,y,P.v);
pp('المتر بيش؟','r',540,270,150,0,-1,T.B-.3);pp('إذا هذا أول سؤالك','s',540,515,58,0,.35,T.B-.3);pp('راح تنغش!','',540,640,110,0,2.35,T.B-.28,'y',{css:'background:rgba(13,23,33,.92);color:#ffb03a'});
const tc=pp('<span class="n">0</span>','r',540,255,158,0,T.B+.05,T.D-.35,'y');pp('دينار للمتر: السعر الوسط بالإعلانات','s',540,505,48,0,T.B+.55,T.D-.3);
const bar=pp('<div style="width:800px"><div style="display:flex;justify-content:space-between;font-size:50px"><span>750 ألف</span><span class="bz" style="opacity:0">مليون و300</span></div><div style="position:relative;height:24px;border-radius:12px;background:rgba(255,255,255,.16);margin-top:16px"><div class="bf" style="position:absolute;right:0;top:0;height:24px;border-radius:12px;width:0;background:linear-gradient(270deg,#25b7c4,#ffc247 50%,#ff5f22)"></div><div class="bm" style="position:absolute;right:45.5%;top:-11px;width:12px;height:46px;border-radius:6px;background:#fff;transform:translateX(50%);opacity:0"></div></div><div style="font-size:34px;font-weight:700;text-align:center;margin-top:20px;opacity:.9">أغلب الأسعار المعروضة</div></div>','',540,1255,50,0,T.C1+.05,T.D-.3,'y',{css:'padding:24px 40px 26px'}),bf=bar.e.querySelector('.bf'),bz=bar.e.querySelector('.bz'),bmk=bar.e.querySelector('.bm');
pp('السعر سعرين','g',540,270,84,0,T.D+.05,T.E1-.3);const lA=pp('يطلبه البايع','r',0,0,60,0,T.D+.95,T.E1-.3,'y',{w:wA(P1),hy:()=>cA.h,dx:60,dy:-120}),lB=pp('ينباع بيه','',0,0,56,0,T.D+2.45,T.E1-.3,'y',{w:wA(P1),hy:()=>cB.h,dx:-265,dy:-50,css:'background:rgba(16,112,124,.94)'});
pp('قطعتين بنفس الحي','g',540,270,80,0,T.E1+.35,T.F-.35);pp('والفرق ملايين!','r',540,425,96,0,T.E2+.15,T.F-.3,'y');
pp('4 أشياء تحدد السعر','g',540,250,72,0,T.F+.02,T.H1-.3);
const ch=(n,h,t,x,y)=>pp(`<b style="display:inline-block;width:1.35em;height:1.35em;line-height:1.3em;border-radius:50%;background:#dc6233;text-align:center;margin-left:.45em;font-size:.86em">${n}</b>${h}`,'',x,y,49,0,t,T.H1-.3,'y',{css:'width:472px;padding:14px 26px 20px 16px;text-align:right'});
const G=T.G1,tq=[G,G+1.0,G+1.55,T.G2];ch(1,'عرض الشارع',tq[0],786,395);ch(2,'عرض الواجهة',tq[1],294,395);ch(3,'السند',tq[2],786,510);ch(4,'الخدمات',tq[3],294,510);
const ln=w=>`<div style="height:13px;width:${w}%;border-radius:7px;background:rgba(28,40,50,.28);margin-top:17px"></div>`;
pp(`<div style="width:330px;color:#22303b"><div style="font-size:42px;text-align:center">سند الملك</div><div style="height:4px;background:#b88a3e;margin:12px 0 6px"></div>${ln(92)}${ln(78)}${ln(86)}${ln(60)}<div style="width:92px;height:92px;border-radius:50%;border:7px solid #5f8a3a;margin:22px auto 0;display:grid;place-items:center"><svg viewBox="0 0 40 40" width="62"><path d="M9 21L17 29L31 12" stroke="#5f8a3a" stroke-width="6" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg></div></div>`,'',262,1010,40,0,tq[2]+.05,T.H1-.35,'y',{css:'background:#f6f1e4;padding:22px 32px 30px;border-radius:14px;border:3px solid #d8c9a4'});
pp(X+'المتر بيش؟','',540,270,92,0,T.H1+.45,T.M-.35,'y');pp(OK+'ليش هذا المتر بهذا السعر؟','gr',540,445,57,0,T.H1+1.75,T.M-.3,'y');
pp('اكتب اسم منطقتك','r',540,270,96,0,T.M+.05,T.R1-.35,'y');const cm0=pp('<div style="display:flex;align-items:center;gap:24px;width:760px"><div style="width:84px;height:84px;border-radius:50%;background:#dfe5ea;display:grid;place-items:center"><svg viewBox="0 0 40 40" width="56"><circle cx="20" cy="14" r="8" fill="#8794a0"/><path d="M5 38a15 14 0 0 1 30 0Z" fill="#8794a0"/></svg></div><div style="flex:1;font-size:48px;font-weight:700;background:#eef1f4;border-radius:40px;padding:14px 32px 20px"><span class="ty"></span><span class="cu" style="color:#dc6233">|</span></div></div>','',540,455,48,0,T.M+.55,T.R1-.3,'y',{css:'background:#fff;color:#17212b;border-radius:50px;padding:20px 26px'}),ty=cm0.e.querySelector('.ty'),cu=cm0.e.querySelector('.cu');pp('وأكلك المتر بيها بيش','',540,640,66,0,T.M+1.95,T.R1-.28,'y');
let NCs;const nt=(h,a,b)=>pp(h,'',540,1530,25,0,a,b,'f',{css:'background:rgba(10,18,26,.5);color:#e8edf0;box-shadow:none;border:0;font-weight:500;padding:6px 20px 9px;border-radius:9px'});nt('أسعار مطلوبة بالإعلانات، أواخر 2026. الأعمدة توضيحية',T.B+.5,T.D-.3);nt('مثال توضيحي',T.D+.4,T.M-.3);
'''
o+=seg("pp('عقارات داود'","for(const p of P)if(p.css)")
o+=seg("for(const p of P)if(p.css)","window.draw=t=>{")
d=seg("window.draw=t=>{")
o+=d[:d.index(" // موجة القطع")].replace("p.z+n.x*q.o*q.s)","p.z+n.x*q.o*q.s)")
o+='''
 // دبابيس: بالهوك وبالتعليقات
 PN.forEach(g=>{const a=-.2+g.i*.07,b=T.M+.7+g.i*.08,u=t<T.B?(t-a)/.35:(t-b)/.35,ou=t<T.B?1-ss(T.B-.4,T.B-.05,t):1-ss(T.R1-.3,T.R1+.2,t);g.visible=u>0&&ou>0;g.position.set(g.p.x,.1+(1-out(u))*3,g.p.z);g.sz=Math.max(ou,.001)*(t<T.B?.4:.42)});
 // أعمدة المدينة
 const cx=1-ss(T.D-.3,T.D+.25,t);cmA.visible=cmT.visible=t>T.B&&cx>0;CL.forEach((q,i)=>{const k=Math.max(0,back((t-T.B-.25-Math.hypot(q.x,q.z)*.12)/.6))*cx,h=Math.max(q.h*k,.0001),w=.33*Math.min(1,k*2)+.0001;QQ.identity();M4.compose(V.set(q.x,.05,q.z),QQ,S.set(w,h,w));cmA.setMatrixAt(i,M4);M4.compose(V.set(q.x,.05+h,q.z),QQ,S.set(w*1.12,.035*Math.min(k,1)+.0001,w*1.12));cmT.setMatrixAt(i,M4)});cmA.instanceMatrix.needsUpdate=cmT.instanceMatrix.needsUpdate=true;
 // سعر الطلب وسعر البيع
 const e0=1-ss(T.E1-.25,T.E1+.2,t);cA.set(.86*Math.max(0,back((t-T.D-.8)/.6))*e0);cB.set(.55*Math.max(0,back((t-T.D-2.3)/.6))*e0);
 const f0=1-ss(T.F-.2,T.F+.3,t),f1=ss(T.H1+.2,T.H1+1,t)*(1-ss(T.M,T.M+.6,t));c1.set(.95*Math.max(0,back((t-T.E2-.05)/.6))*f0+.95*f1);c2.set(.36*Math.max(0,back((t-T.E2-.05)/.6))*f0+.36*f1);
 g1.visible=t>T.C2;g2.visible=t>T.D;
 const on=(q,a,b)=>{const u=ss(a,a+.35,t)*(1-ss(b,b+.25,t));q.visible=u>.01;q.scale.x=Math.max(u,.01)},ge=T.H1-.25;on(mS,tq[0]+.1,ge);on(mS2,tq[0]+.3,ge);on(mF,tq[1]+.1,ge);on(mF2,tq[1]+.3,ge);
 const sv=(t-tq[3])/.7,sx=1-ss(T.M-.2,T.M+.2,t);wires.forEach(w=>{const k=cl(sv*1.6-w.k)*sx;w.m.material.color.set('#3a3d40').lerp(CC.set('#ffd23c').multiplyScalar(1.8),k)});wd.visible=sv>.5&&sx>0;pipe.reveal(ss(0,.8,sv));pipe2.reveal(ss(.5,1.1,sv));pipe.visible=pipe2.visible=sv>0&&sx>0;
 const tx=key(t,1),ty0=key(t,2),tz=key(t,3),d=Math.exp(key(t,4)),az=(key(t,5)+Math.sin(t*.7)*.5)*Math.PI/180,el=key(t,6)*Math.PI/180;cam.position.set(tx+Math.sin(az)*Math.cos(el)*d,ty0+Math.sin(el)*d,tz+Math.cos(az)*Math.cos(el)*d);
 // الموضوع بالثلث الأوسط تحت النصوص
 const lift=d*.045;cam.lookAt(tx,ty0+lift,tz);cam.near=d*.12;cam.updateProjectionMatrix();cam.updateMatrixWorld();PN.forEach(g=>{if(!g.visible)return;g.scale.setScalar(g.sz);g.rotation.set(0,0,0);g.updateMatrixWorld();V.copy(cam.position);g.worldToLocal(V);V.y-=1.85;V.normalize();g.dot.position.set(V.x*.775,1.85+V.y*.775,V.z*.775);g.dot.lookAt(cam.position)});
 const gh=ss(T.H2,T.M+1.5,t);
'''
u=d[d.index("sun.color.set('#ffe6c4')"):d.index(" setText(tc")]
o+=" "+u
o+=''' setText(tc,Math.round(1e6*out((t-T.B-.05)/1.0)/1e3)*1e3==1e6?'1,000,000':(Math.round(1e3*out((t-T.B-.05)/1.0))*1e3).toLocaleString('en-US'));
 bf.style.width=100*ss(T.C1+.8,T.C2+.5,t)+'%';bz.style.opacity=ss(T.C2-.05,T.C2+.3,t);bmk.style.opacity=ss(T.C1+1.7,T.C1+2.1,t);
 {const w='منطقتي: حي ...',n=Math.floor(cl((t-T.M-.85)/.9)*w.length);if(ty.textContent.length!=n)ty.textContent=w.slice(0,n);cu.style.opacity=Math.sin(t*9)>0?1:0}
 document.getElementById('dim').style.opacity=ss(T.R1-.4,T.R1+.3,t)*.62;
'''
e=d[d.index(" for(const p of P){const i=(t-p.a)"):]
e=e.replace("V.y=hgt(V.x,V.z)+1;","V.y=p.hy?.03+p.hy():hgt(V.x,V.z)+1;").replace("y=Math.max(y,790)","y=Math.max(y,430)").replace("y>1480||y<-200","y>1700||y<-300")
o+=e
o=o.replace("CR.forEach((q,i)=>{const k=((q.k+q.v*q.s*t)","CR.forEach((q,i)=>{const k=((q.k+q.v*(q.q.slow?.7:1)*q.s*t)")
open('main.js','w').write(o)
