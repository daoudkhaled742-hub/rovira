# يبني main.js لفيديو "الأبراج: منو راح يسكنها؟" من مشهد الموصل. استعمال: python3 build.py <مجلد mosul>
import sys
R0=sys.argv[1];s=open(R0+'/main.js').read();b=open(R0+'/price/build.py').read();f=open(R0+'/farmland/build.py').read()
def seg(a,z=None,s=s):
    i=s.index(a);return s[i:s.index(z,i)] if z else s[i:]
o=s[:s.index("const roadH=new Map()")]
i=o.index(" vec2 sp=mat2(");j=o.index("float n5=",i);o=o[:i]+o[j:]
o=o.replace("sc.add(new THREE.HemisphereLight('#b4d0f2','#9a8a74',1.55));","const hemi=new THREE.HemisphereLight('#b4d0f2','#9a8a74',1.55);sc.add(hemi);")
o+=seg("const roadH=new Map()","// ===== قطع وطن =====")
o+='''
// ===== موقع الأبراج: داخل المدينة قريب من دجلة =====
let FC=[0,0],fb=-9;const NA=-.35,ca=Math.cos(NA),sa=Math.sin(NA);
for(let x=-6;x<6.5;x+=.15)for(let n=-6.5;n<5;n+=.15){if(inW(x,n)||Math.hypot(x-OC[0],n-OC[1])<2.5||FR(x,-n))continue;const rd=rivD(x,-n)[0];if(rd<1.7)continue;let m=1.5;for(let i=0;i<roadP.length;i+=2){const p=roadP[i];m=Math.min(m,Math.hypot(p[0]-x,p[1]+n)-p[2])}m-=Math.abs(rd-2.2)*.12+Math.hypot(x,n)*.03;if(m>fb){fb=m;FC=[x,-n]}}
console.log('SITE',FC.map(v=>v.toFixed(2)).join(),fb.toFixed(2));
const N=(u,v)=>[FC[0]+u*ca+v*sa,FC[1]-u*sa+v*ca],Nv=(u,y,v)=>{const a=N(u,v);return new THREE.Vector3(a[0],y,a[1])},inv=(x,z)=>{x-=FC[0];z-=FC[1];return[x*ca-z*sa,x*sa+z*ca]};
const inS=(x,z,e=0)=>{const[u,v]=inv(x,z);return u>-1-e&&u<.98+e&&v>-.8-e&&v<.72+e};
for(let i=B.length;i--;){const b=B[i];if(inS(b.x,b.z,.08)||Math.hypot(b.x-FC[0],b.z-FC[1])<2.6&&b.h>.2)B.splice(i,1)}
// حي بيوت بين الموقع والمدينة
for(let i=-5;i<=5;i++)for(let j=0;j<3;j++){const[x,z]=N(i*.21+.02,[.62,-.72,.62][j]);if(j==2||onRoad(x,z)||Math.abs(i)<5&&0)continue;if(j==0&&i>0&&i<5)continue;add(x,z,.15+R()*.03,.14+R()*.02,.07+R()*.05,NA)}
for(const[u,v]of[[-.33,1.02],[.5,1.02]])for(let i=B.length;i--;){const[a,c]=inv(B[i].x,B[i].z);if(Math.hypot(a-u,(c-v)*1.2)<.27)B.splice(i,1)}
{let q=N(-.33,1.02);add(q[0],q[1],.2,.17,.3,NA,{g:1});q=N(.5,1.06);add(q[0],q[1],.4,.09,.11,NA,{c:'#e8c27a'});q=N(.35,.97);add(q[0],q[1],.09,.16,.11,NA,{c:'#e8c27a'});q=N(.65,.97);add(q[0],q[1],.09,.16,.11,NA,{c:'#e8c27a'})}
// الأبراج الجاية
const NTW=[];for(let i=0;i<9000&&NTW.length<64;i++){const a=R()*6.283,r=1.7+Math.sqrt(R())*7.6,x=FC[0]+Math.cos(a)*r,z=FC[1]+Math.sin(a)*r;if(Math.hypot(x,z)>9.6||rivD(x,z)[0]<1.05||inW(x,-z)||Math.hypot(x-OC[0],z+OC[1])<1.7||onRoad(x,z,.12)||FR(x,z)||NTW.some(q=>Math.hypot(q[0]-x,q[1]-z)<.62))continue;NTW.push([x,z,r])}
NTW.sort((a,b)=>a[2]-b[2]).forEach(([x,z,r],i)=>add(x,z,.2+R()*.08,.18+R()*.07,.45+R()*.65,NA+(R()<.5?0:1.57),{g:R()<.35?1:0,t0:i<30?T.F+1.15+i*.055:T.G1+.35+(i-30)*.04,c:['#efe9dc','#d9c7a8','#e6ddca','#cfd3d4'][i%4]}));
'''
o+=seg("vg.setAttribute('aS'","// أشجار")
o+=seg("// أشجار","LOT.forEach((l,i)=>{if(i!=lotI&&R()<.55)")
o+='''
for(let i=TR.length;i--;)if(inS(TR[i].x,TR[i].z,.05))TR.splice(i,1);
for(const[u0,u1,v,n]of[[-.92,.28,.4,17],[-.95,.9,-.68,22]])for(let i=0;i<n;i++){const[x,z]=N(mix(u0,u1,i/(n-1)),v+(R()-.5)*.02);if(!onRoad(x,z))tree(x,z,.02+R()*.012)}
for(let i=0;i<14;i++){const[x,z]=N(-.93+R()*.1,-.5+R()*.8);tree(x,z,.02+R()*.014)}
for(let i=0;i<26;i++){const e=i%2,[x,z]=N(e?.84+R()*.05:.4+R()*.44,e?-.42+R()*.55:R()<.5?-.4+R()*.05:.1+R()*.05);tree(x,z,.018+R()*.016)}
'''
o+=seg("const ig=new THREE.IcosahedronGeometry","// آليات")
o+=seg("// العائلة","{const[x,z]=frS(HL.u")
o+=seg("const CC=new THREE.Color();","function lot(P,c)",b)
o+="const HM={u:.6,v:.36};\n"+seg("const HG=new THREE.Group()" if "const HG=new THREE.Group()" in f else "HG=new THREE.Group()","const hf=frame(HM",f).replace("HG=new THREE.Group()","const HG=new THREE.Group()",1).replace("const[x,z]=N(0,0);HG.position","const[x,z]=N(HM.u,HM.v);HG.scale.setScalar(.42);HG.position").replace("const const","const").replace(" sc.add(HG)}",'''
 // حديقة واستقبال
 b(.36,.008,.15,-.16,.033,.165,w('#5f8f35',1));b(.17,.1,.2,.235,.085,-.14,w('#dccaa6'));b(.185,.012,.215,.235,.14,-.14,WH);b(.05,.075,.006,.27,.07,-.037,w('#5a3a22',.5));b(.06,.05,.006,.19,.09,-.037,winM);
 b(.05,.012,.05,-.1,.05,.17,w('#f1ece0'));for(const s of[-1,1])b(.025,.022,.025,-.1+s*.05,.045,.17,w('#b5552d'));
 const gt=new THREE.MeshStandardMaterial({color:'#4f7a30',roughness:1});for(const [x1,z1,r] of[[-.3,.2,.045],[-.31,.12,.036],[-.21,.215,.034],[.01,.21,.03],[-.02,.125,.024]]){const q=new THREE.Mesh(ig,tmt.clone());q.material.color.set('#6b9440');q.material.onBeforeCompile=()=>{};q.scale.setScalar(r);q.position.set(x1,.05+r*1.3,z1);q.castShadow=true;HG.add(q);b(.01,r*1.2+.03,.01,x1,.05,z1,w('#6b4c32'))}
 sc.add(HG)}''')
o+='''
{const[x,z]=N(HM.u-.05,HM.v+.062);fam.position.set(x,.0165,z);fam.rotation.y=NA;fam.scale.setScalar(.5);sc.add(fam)}
const fam2=fam.clone();fam.children.forEach((g,i)=>{fam2.children[i].rotation.set(0,g.rotation.y,0)});{const[x,z]=N(-.13,.16);fam2.position.set(x,.02,z);fam2.scale.setScalar(.62);sc.add(fam2)}
sun.shadow.normalBias=.006;
const RE='#ff3b2a',GR='#58c03a',BL='#28a8ff';
const L0=(P,w,h,d,y,m)=>{const g=new THREE.Group(),[x,z]=N(P[0],P[1]);g.position.set(x,0,z);g.rotation.y=NA;const q=box(g,w,h,d,0,y,0,m);q.receiveShadow=true;sc.add(g);return q};
const std=(c,r=.85,e={})=>new THREE.MeshStandardMaterial({color:c,roughness:r,...e});
// أرضية المجمع: بلاط، عشب، مسبح، شارع داخلي ومواقف
function pave(){const c=document.createElement('canvas');c.width=c.height=512;const g=c.getContext('2d');g.fillStyle='#b9b2a4';g.fillRect(0,0,512,512);for(let y=0;y<16;y++)for(let x=0;x<16;x++){const v=165+R()*28|0;g.fillStyle=`rgb(${v+10},${v+4},${v-8})`;g.fillRect(x*32+1,y*32+1,30,30)}const t=new THREE.CanvasTexture(c);t.wrapS=t.wrapT=THREE.RepeatWrapping;t.repeat.set(4,3);t.colorSpace=THREE.SRGBColorSpace;t.anisotropy=16;return t}
L0([-.31,-.13],1.3,.012,.98,.008,new THREE.MeshStandardMaterial({map:pave(),roughness:.9}));
L0([.62,-.13],.5,.01,.62,.007,std('#5b7f35',1));L0([-.02,.465],1.9,.01,.13,.0085,std('#4b4c4e',.95));L0([.62,.36],.46,.008,.34,.006,std('#a89a80',1));
for(let i=0;i<16;i++)L0([-.92+i*.12,.465],.05,.002,.006,.0145,std('#e9e6dc'));
L0([-.62,.12],.34,.004,.2,.0155,std('#efe9dd'));L0([-.62,.12],.29,.004,.15,.017,std('#2aa7bd',.08,{emissive:'#0d6d80',emissiveIntensity:.35}));
for(const[u,v,w,d]of[[-.62,.29,.5,.09],[.18,.2,.24,.2],[-.3,-.5,.5,.12]])L0([u,v],w,.006,d,.016,std('#64903a',1));
// ===== أبراج سكنية بطوابق وبلكونات =====
const FH=.05,mg=l=>{const P=[],Q=[];for(const[w,h,d,x,y,z]of l){const g=new THREE.BoxGeometry(w,h,d).toNonIndexed();g.translate(x,y,z);P.push(...g.attributes.position.array);Q.push(...g.attributes.normal.array)}const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute(P,3));g.setAttribute('normal',new THREE.Float32BufferAttribute(Q,3));return g};
const TWR=[{u:-.15,v:-.12,n:16,s0:-.85,dt:.17,w:0},{u:-.66,v:-.36,n:13,s0:-.5,dt:.2,w:1},{u:.34,v:-.46,n:19,s0:-1.1,dt:.19,w:2}],FL=[];TWR.forEach((q,k)=>{for(let i=0;i<q.n;i++)FL.push({q,k,i,t0:q.s0+i*q.dt})});
const WX=[-.135,-.09,-.045,.045,.09,.135],WZ=[-.075,-.02,.035],WN=[];for(const x of WX)for(const s of[-1,1])WN.push([.028,.03,.004,x,.027,s*.121]);for(const z of WZ)for(const s of[-1,1])WN.push([.004,.026,.032,s*.161,.028,z]);
const slab=[[.336,.006,.256,0,.003,0]],rail=[],acc=[[.03,.05,.008,0,.025,.123],[.03,.05,.008,0,.025,-.123]];for(const x of[-.0925,.0925])for(const s of[-1,1]){slab.push([.105,.005,.046,x,.0035,s*.145]);rail.push([.105,.017,.002,x,.0145,s*.167],[.002,.017,.044,x-.052,.0145,s*.145],[.002,.017,.044,x+.052,.0145,s*.145]);slab.push([.107,.0025,.004,x,.0235,s*.167])}
const PT=[[mg([[.32,.05,.24,0,.025,0]]),std('#e2d6c0',.9)],[mg(slab),std('#f5f2ea',.7)],[mg(acc),std('#7d5636',.7)],[mg(WN),std('#2b3d4a',.1,{metalness:.35,emissive:'#41637a',emissiveIntensity:.35})],[mg(rail),new THREE.MeshStandardMaterial({color:'#9fc3d2',roughness:.1,transparent:true,opacity:.5})]].map(([g,m],i)=>{const q=inst(g,m,FL.map(f=>({c:['#ffffff','#e9dcc6','#dfe3e4'][i==0?f.k:0]})));if(i==4)q.castShadow=false;return q});
// شبابيك مضوية
const LW=[];FL.forEach(f=>WN.forEach((w,j)=>{if(R()<.62)LW.push({f,w,dy:R()<.14,q:R(),c:new THREE.Color(R()<.8?'#ffc06a':'#ffe2b0').multiplyScalar(.75+R()*.6)})}));const lwg=new THREE.BoxGeometry(1,1,1),lwm=new THREE.InstancedMesh(lwg,new THREE.MeshBasicMaterial({}),LW.length);lwm.frustumCulled=false;LW.forEach((l,i)=>lwm.setColorAt(i,l.c));sc.add(lwm);
const H0=TWR[0],HT=H0.n*FH,qN=new THREE.Quaternion().setFromAxisAngle(UP,NA);
// سطح البرج وغرفة المصعد ومدخل
const roof=TWR.map((q,k)=>{const g=new THREE.Group(),[x,z]=N(q.u,q.v);g.position.set(x,q.n*FH+.016,z);g.rotation.y=NA;const a=(w,h,d,x1,y,z1,m)=>{const p=box(g,w,h,d,x1,y,z1,m);p.castShadow=true};a(.336,.008,.256,0,.004,0,std('#f5f2ea'));for(const s of[-1,1]){a(.336,.018,.006,0,.014,s*.125,std('#e9e2d3'));a(.006,.018,.25,s*.165,.014,0,std('#e9e2d3'))}a(.1,.045,.08,.06,.026,-.03,std('#d8c9ae'));for(const s of[-1,1]){const t=new THREE.Mesh(new THREE.CylinderGeometry(.015,.015,.03,18),std('#d9dde0',.4));t.position.set(-.08+s*.024,.024,-.05);t.castShadow=true;g.add(t)}sc.add(g);g.t0=q.s0+q.n*q.dt+.1;const e=new THREE.Group();e.position.set(x,.014,z);e.rotation.y=NA;box(e,.12,.006,.06,0,.044,.16,std('#3a4046',.4)).castShadow=true;for(const s of[-1,1])box(e,.005,.044,.005,s*.052,.022,.185,std('#d9dde0'));sc.add(e);return g});
// رافعة
const crane=(q)=>{const g=new THREE.Group(),[x,z]=N(q.u+.25,q.v-.02);g.position.set(x,0,z);const Y=std('#e8a51d',.5),H1=q.n*FH+.3;for(const a of[-1,1])for(const c of[-1,1])box(g,.004,H1,.004,a*.013,H1/2,c*.013,Y).castShadow=true;for(let y=.02;y<H1;y+=.03){const p=box(g,.034,.003,.003,0,y,.013,Y);p.rotation.z=.75;const p2=box(g,.003,.003,.034,.013,y,0,Y);p2.rotation.x=.75}const j=new THREE.Group();j.position.y=H1;box(j,.62,.012,.012,.2,.01,0,Y).castShadow=true;box(j,.6,.004,.004,.2,.036,0,Y);for(let i=0;i<20;i++){const p=box(j,.036,.003,.003,-.08+i*.03,.023,0,Y);p.rotation.z=i%2?.8:-.8}box(j,.05,.04,.03,-.12,-.012,0,std('#6e7377'));box(j,.026,.03,.026,.02,-.01,.02,std('#e9ecee',.3));box(j,.0025,.22,.0025,.36,-.1,0,std('#222'));box(j,.07,.012,.03,.36,-.215,0,std('#b5552d'));g.add(j);g.j=j;sc.add(g);return g};const CRN=[crane(TWR[2]),crane(TWR[1])];
// مصعد زجاجي
const hp=N(H0.u,H0.v),EL=new THREE.Group();EL.position.set(hp[0],.014,hp[1]);EL.rotation.y=NA;const eg=clear('#a9d8ee',.2);box(EL,.05,HT,.05,.187,HT/2,.07,eg);for(const a of[-1,1])for(const c of[-1,1])box(EL,.003,HT,.003,.187+a*.025,HT/2,.07+c*.025,std('#cfd6da',.3));for(let i=0;i<=H0.n;i++)box(EL,.052,.002,.052,.187,i*FH,.07,std('#cfd6da',.3));const cabM=glow('#ffd27a',1.5),cab=box(EL,.04,.044,.04,.187,.03,.07,cabM);sc.add(EL);
// ماء
const wg=new THREE.Group();wg.position.copy(EL.position);wg.rotation.y=NA;const wm=glow(BL,1.5),wp=new THREE.Mesh(new THREE.CylinderGeometry(.008,.008,1,16),wm);wg.add(wp);wp.position.set(-.176,.5,.136);const wh=new THREE.Mesh(new THREE.SphereGeometry(.015,20,14),wm);wg.add(wh);const wfl=[];for(let i=0;i<11;i++){const q=box(wg,.352,.006,.006,0,i*FH+.045,.131,glow(BL,1.15));wfl.push(q)}sc.add(wg);
// إبراز طابق
function flo(fl,c,k=1.5,o1=.3){const g=new THREE.Group();g.position.set(hp[0],.014+fl*FH,hp[1]);g.rotation.y=NA;box(g,.352,FH,.352,0,FH/2,0,clear(c,o1));const e=glow(c,k),t=.005;for(const y of[0,FH]){for(const s of[-1,1]){box(g,.357,t,t,0,y,s*.176,e);box(g,t,t,.357,s*.176,y,0,e)}}for(const a of[-1,1])for(const s of[-1,1])box(g,t,FH,t,a*.176,FH/2,s*.176,e);sc.add(g);return g}
const fMe=flo(8,OR,1.7,.38),fUp=flo(9,TE,1.3,.3),fDn=flo(7,TE,1.3,.3),fAp=flo(9,OR,1.7,.36);
// سجن الطابق العاشر
const JL=new THREE.Group();JL.position.set(hp[0],.014+9*FH,hp[1]);JL.rotation.y=NA;{const e=glow(RE,1.45);const h=FH+.012;for(let i=0;i<=17;i++)for(const s of[-1,1])box(JL,.0042,h,.0042,-.182+i*.364/17,FH/2,s*.182,e);for(let i=1;i<17;i++)for(const s of[-1,1])box(JL,.0042,h,.0042,s*.182,FH/2,-.182+i*.364/17,e);for(const y of[-.006,FH+.006])for(const s of[-1,1]){box(JL,.374,.009,.009,0,y,s*.182,e);box(JL,.009,.009,.374,s*.182,y,0,e)}box(JL,.36,FH,.36,0,FH/2,0,clear(RE,.16))}sc.add(JL);
// بيت الأطراف وخط السعر
let OP=[0,0];{let m=-9;for(let a=0;a<6.283;a+=.05)for(let r=11.8;r<13.4;r+=.3){const x=Math.cos(a)*r,z=Math.sin(a)*r;if(onRoad(x,z,.3))continue;const D0=Math.hypot(x-FC[0],z-FC[1]),[u,v]=inv(x,z),q=Math.min(rivD(x,z)[0]-1.2,.6)*3-Math.abs(D0-9)*.5+(u>0?1:0)+(v<0?1:0);if(q>m){m=q;OP=[x,z]}}}console.log('OUT',OP.map(v=>v.toFixed(2)).join());
const HO=HG.clone();HO.scale.setScalar(2.4);HO.position.set(OP[0],0,OP[1]);sc.add(HO);
const AT=new THREE.QuadraticBezierCurve3(new THREE.Vector3(hp[0],0,hp[1]),new THREE.Vector3((hp[0]+OP[0])/2+.8,0,(hp[1]+OP[1])/2),new THREE.Vector3(OP[0],0,OP[1])),arcY=u=>mix(.8,.25,u)+2.0*Math.sin(Math.PI*u);const arA=ribbon(AT,.13,200,0,'#000',{flat:1,yf:arcY,m:{emissive:'#ff6a24',emissiveIntensity:1.6}}),arB=ribbon(AT,.4,200,-.01,'#000',{flat:1,yf:arcY,m:{emissive:'#ff6a24',emissiveIntensity:.9,transparent:true,opacity:.22,depthWrite:false}});arA.receiveShadow=arB.receiveShadow=false;
// نص المدينة: حلقة وخطوط للشغل والمدارس
const rg0=(r)=>{const c=new THREE.Curve();c.getPoint=(t,q=new THREE.Vector3())=>q.set(FC[0]+Math.cos(t*6.2832+1)*r,0,FC[1]-Math.sin(t*6.2832+1)*r);c.arcLengthDivisions=300;return c};const RG=[1.25,2.0].map((r,i)=>ribbon(rg0(r),.035,240,.2,'#000',{flat:1,m:{emissive:'#ff6a24',emissiveIntensity:1.5}}));
const WK=N(-.33,1.02),SK=N(.5,1.02);
const way=(a,b0,c)=>ribbon(new THREE.CatmullRomCurve3([new THREE.Vector3(...[a[0],0,a[1]]),new THREE.Vector3((a[0]+b0[0])/2+.12,0,(a[1]+b0[1])/2-.1),new THREE.Vector3(b0[0],0,b0[1])]),.05,80,.0,'#000',{flat:1,yf:u=>.15+.35*Math.sin(Math.PI*u),m:{emissive:c,emissiveIntensity:1.6}});const wy1=way(hp,WK,'#ff6a24'),wy2=way(hp,SK,'#ff6a24');
'''
o+=seg("function pin(p,t0","const PN=[")
o+='''
const pO=pin(new THREE.Vector3(OP[0],.5,OP[1]),0),pW=pin(new THREE.Vector3(WK[0],.32,WK[1]),0),pS=pin(new THREE.Vector3(SK[0],.12,SK[1]),0),PNS=[pO,pW,pS];
const D=180/Math.PI*NA,k=(t,u,v,y,d,az,el)=>[t,N(u,v)[0],y,N(u,v)[1],d,D+az,el],mO=[(hp[0]+OP[0])/2,(hp[1]+OP[1])/2],dO=Math.hypot(hp[0]-OP[0],hp[1]-OP[1]),aO=180/Math.PI*Math.atan2(hp[0]-OP[0],hp[1]-OP[1]);
const near=(a,b0)=>a+360*Math.round((b0-a)/360),A0=near(aO,D);
const K=[k(0,-.12,-.1,.34,2.25,-40,9),k(1.9,-.12,-.1,.42,2.75,-20,15),k(T.B1+.2,-.15,-.1,.46,2.0,2,17),k(T.C-.35,-.1,-.05,.4,1.75,20,18),k(T.C+.9,.35,.18,.12,1.75,20,28),k(T.D+.45,HM.u,HM.v,.045,.98,12,25),k(T.E1-.35,HM.u,HM.v,.045,.84,-20,29),k(T.E1+.9,-.15,-.1,.43,1.7,-16,11),k(T.E2+.6,-.15,-.1,.45,1.5,-34,13),
[T.F+1.5,FC[0],.2,FC[1]-.6,8.5,D-20,30],[T.G1+1.0,FC[0]*.7,0,FC[1]*.7-.5,15,D-2,33],k(T.G2+.75,-.14,.06,.13,1.0,10,11),k(T.H1-.2,-.15,-.02,.2,1.15,2,12),k(T.H1+.9,-.15,-.1,.42,1.9,12,17),
[T.H2+1.1,mO[0],.3,mO[1],dO*2.0,A0+24,36],[T.H2+1.9,mO[0],.3,mO[1],dO*2.05,A0+18,37],k(T.I1+1.2,0,-.1,.25,3.4,-6,30),k(T.I1+3.0,.02,.1,.2,4.5,3,37),k(T.I2+1.4,.05,.35,.1,5.5,6,42),k(T.J+.7,-.15,-.05,.22,1.45,-6,9),k(T.J+2.6,-.13,-.1,.4,1.85,14,12),k(T.K1+.8,-.08,-.1,.42,1.7,34,11),k(T.K2+1.0,-.06,-.1,.43,1.5,40,12),k(T.L+.9,-.2,-.1,.44,1.95,-24,12),k(T.M+.6,-.15,-.1,.34,2.5,-14,17),k(T.N1+.6,-.15,-.1,.46,1.95,8,11),k(T.N2+.9,-.15,-.1,.475,1.36,-16,9),k(T.O2+.2,.24,.12,.27,2.75,-8,19),k(T.R1-.4,.24,.12,.27,3.0,2,22),[T.R1+2,FC[0],.1,FC[1],7,D+18,33],[T.R1+8,FC[0]*.8,.1,FC[1]*.8,11,D+30,38]];
'''
o+="for(const k of K)k[4]=Math.log(k[4]);\n"+seg("function key(t,j)","const ov=document")
o+=seg("const ov=document","pp('بعدك بالإيجار'").replace("""<div id="vg"></div>""","""<div id="vg"></div><svg id="ld" width="1080" height="1920" style="position:absolute;inset:0"></svg>""")
o+='''
const W0=(u,y,v)=>Nv(u,y,v),RD0='background:linear-gradient(180deg,#d8402c,#a92a1c)',TL0='background:linear-gradient(180deg,#1f97a3,#15727c)';
pp('الأبراج بالموصل','r',540,262,112,0,-1,T.B1-.25);pp('منو راح يسكنها؟','',540,445,92,0,T.A2+.02,T.B1-.2,'y');
pp('الجواب؟','g',540,262,84,0,T.B1,T.C-.25);pp('ما مثل ما تتوقع!','r',540,410,104,0,T.B2+.02,T.C-.2,'y');
pp('أهل الموصل','g',540,250,64,0,T.C+.05,T.D-.1);pp(X+'ما متعودين على الشقق','',540,370,80,0,T.C+.5,T.D-.08,'y');
pp('إحنا تربينا على…','g',540,262,72,0,T.D+.03,T.E1-.3);const at=(u,v,y)=>Nv(HM.u+u*.42,y*.42,HM.v+v*.42);
pp('البيت','r',0,0,66,0,T.D+.72,T.E1-.25,'y',{w:at(-.09,-.08,.3),dx:-60,dy:-330,ln:1});pp('الحديقة','gr',0,0,66,0,T.D+1.22,T.E1-.22,'y',{w:at(-.16,.17,.05),dx:-150,dy:300,ln:1});pp('الاستقبال','',0,0,66,0,T.D+1.78,T.E1-.2,'y',{w:at(.24,-.04,.12),dx:190,dy:-300,ln:1});
pp('تسكن فوق جيرانك…','',540,250,78,0,T.E1+.75,T.F-.35);pp('وجوّا جيرانك','',540,395,78,0,T.E1+2.0,T.F-.32);pp('غريبة علينا','r',540,550,92,0,T.E2,T.F-.3,'y');
pp('إنت','r',0,0,60,0,T.E1+1.05,T.F-.35,'y',{w:W0(-.15,.014+8.5*FH,.09),dx:330,dy:40,ln:1,mn:700});pp('جيرانك','',0,0,54,0,T.E1+1.4,T.F-.33,'y',{w:W0(-.15,.014+7.5*FH,.09),dx:-330,dy:210,ln:1,mn:700,css:TL0});pp('جيرانك','',0,0,54,0,T.E1+2.35,T.F-.31,'y',{w:W0(-.15,.014+9.5*FH,.09),dx:-330,dy:-130,ln:1,mn:700,css:TL0});
pp('بس الواقع عيتغير','r',540,262,96,0,T.F+.05,T.G1-.2);pp('الأبراج صارت حقيقة','',540,425,76,0,T.F+1.2,T.G1-.15,'y');
pp('وبالسنين الجاية تكثر','',540,262,86,0,T.G1+.02,T.G2-.15);pp('جيل ثاني','g',540,250,72,0,T.G2+.03,T.H1-.25);pp('يفكر غير','r',540,390,108,0,T.G2+1.05,T.H1-.2,'y');
pp('الشقة بالموصل','g',540,250,68,0,T.H1+.02,T.I1-.25);pp('ما رخيصة','r',540,385,104,0,T.H1+.7,T.H2-.05,'y');pp('بنفس سعرها','',540,385,78,0,T.H2+.02,T.I1-.22,'y');
pp('شقة','r',0,0,60,0,T.H2+.15,T.I1-.2,'y',{w:W0(-.15,.95,-.12),dx:0,dy:-150,ln:1,mn:560});pp('بيت بالأطراف','gr',0,0,60,0,T.H2+1.2,T.I1-.2,'y',{w:new THREE.Vector3(OP[0],.3,OP[1]),dx:0,dy:210,mn:560});
pp('اللي يشتري شقة','g',540,250,64,0,T.I1+.02,T.J-.3);pp('يشتري طريقة عيشة','r',540,385,94,0,T.I1+1.05,T.J-.28,'y');pp('بنص المدينة','',540,545,72,0,T.I1+2.3,T.J-.26,'y');
pp('الشغل','',0,0,58,0,T.I2+.3,T.J-.25,'y',{w:new THREE.Vector3(WK[0],.55,WK[1]),dx:0,dy:-150,mn:620});pp('المدارس','',0,0,58,0,T.I2+.95,T.J-.25,'y',{w:new THREE.Vector3(SK[0],.55,SK[1]),dx:0,dy:-150,mn:620});
pp('قبل لا تدفع هالمبلغ','r',540,262,88,0,T.J+.3,T.K1-.2);const num=(n,h,c)=>`<b style="display:inline-block;width:1.35em;height:1.35em;line-height:1.3em;border-radius:50%;background:${c};text-align:center;margin-left:.45em;font-size:.86em">${n}</b>${h}`;
pp(num(1,'اسأل عن الخدمات','#5f8a3a'),'',540,425,80,0,T.J+1.55,T.K1-.18,'y');pp(num(2,'وبعدين السعر','#7a848c'),'',540,585,60,0,T.J+2.4,T.K1-.16,'y');
pp('إذا طفت الكهرباء','',540,262,88,0,T.K1+.05,T.L-.2);pp('أكو مولدة للمصعد؟','r',540,425,86,0,T.K2+.02,T.L-.18,'y');pp('المصعد واقف','',0,0,50,0,T.K1+1.05,T.L-.2,'y',{w:W0(.037,.014+6.6*FH,-.02),dx:210,dy:260,ln:1,mn:700,css:RD0});
pp('الماي','',540,262,104,0,T.L+.02,T.M-.2,'x',{css:'background:linear-gradient(180deg,#1b86d1,#1263a0)'});pp('يوصل للطوابق العالية؟','',540,440,80,0,T.L+.6,T.M-.18,'y');pp('؟','r',0,0,90,0,T.L+1.5,T.M-.2,'y',{w:W0(-.32,.014+13.5*FH,.02),dx:-130,dy:-60,ln:1,mn:620});
const rw=(h,c='#22303b')=>`<div style="display:flex;justify-content:space-between;padding:13px 4px 15px;border-bottom:3px dashed rgba(28,40,50,.2);color:${c}"><span>${h}</span><span style="color:#d8482b">؟</span></div>`;
pp(`<div style="width:560px;color:#22303b;font-size:48px"><div style="font-size:62px;text-align:center">الخدمات الشهرية</div><div style="height:5px;background:#dc6233;margin:14px 0 6px"></div>${rw('المصعد')}${rw('المولدة')}${rw('الحراسة')}${rw('التنظيف')}<div style="margin-top:22px;font-size:76px;background:#dc6233;color:#fff;border-radius:16px;text-align:center;padding:4px 0 18px">شكد؟</div></div>`,'',540,330,40,0,T.M+.02,T.N1-.18,'y',{css:'background:#f6f1e4;padding:28px 40px 36px;border-radius:20px;border:3px solid #d8c9a4'});
pp('شقة غالية بلا خدمات','',540,250,78,0,T.N1+.25,T.O1-.2);pp('تصير سجن','r',540,395,116,0,T.N1+1.75,T.O1-.18,'y',{css:RD0});pp('الطابق العاشر','',0,0,62,0,T.N2+.1,T.O1-.2,'y',{w:W0(-.15,.014+9*FH,.09),dx:0,dy:330,ln:1,mn:700});
pp('قولولي: بعد 10 سنين','g',540,250,66,0,T.O1+.02,T.R1-.35);pp('المصلاوي وين راح يسكن؟','',540,380,76,0,T.O2+.8,T.R1-.33,'y');
pp('بيت؟','gr',0,0,84,0,T.O2+1.95,T.R1-.3,'y',{w:at(-.05,-.08,.32),dx:0,dy:-230,ln:1,mn:620});pp('شقة؟','r',0,0,84,0,T.O2+2.4,T.R1-.3,'y',{w:W0(-.15,.014+11*FH,.04),dx:-160,dy:-170,ln:1,mn:560});
const nt=(h,a,b)=>pp(h,'',540,1560,26,0,a,b,'f',{css:'background:rgba(10,18,26,.55);color:#e8edf0;box-shadow:none;border:0;font-weight:500;padding:6px 20px 9px;border-radius:9px'});nt('رسم توضيحي، ما مشروع حقيقي',3.4,T.D-.1);nt('رسم توضيحي، المواقع ما حقيقية',T.F+.3,T.J-.3);
'''
o+=seg("pp('عقارات داود'","window.draw=t=>{").replace("vec3(.68,.765,.86),clamp","vec3(.68,.765,.86)*fd,clamp").replace("uniform float d,t;","uniform float d,t,fd;").replace("1.-o/12.*2.1","1.-o/12.*3.0").replace("(l+1e-4)-.12","(l+1e-4)-.16").replace("fragmentShader:hd+`void main(){vec3 p=vp(v);vec2 e","fragmentShader:hd+`void main(){vec2 v=v+.5/rs;vec3 p=vp(v);vec2 e").replace("vec3(.42,.4,.44),vec3(1.),ao),.9","vec3(.26,.25,.31),vec3(1.),ao),.95").replace("t:{value:0},rs","t:{value:0},fd:{value:1},rs")
o+='''
// تباعد تلقائي بين اللوحات العلوية
await Promise.all([500,700,900].map(w=>document.fonts.load(w+' 20px A','أب')));for(const p of P)if(!p.w&&p.d!='f'){const w=p.e.offsetWidth,z=parseFloat(p.e.style.fontSize);if(w>984)p.e.style.fontSize=(z*(984-75)/(w-75)).toFixed(1)+'px'}
{const L=P.filter(p=>!p.w&&p.x==540&&p.y<1000&&p.a<T.R1-.5);for(const p of L)for(const q of L)if(q!=p&&q.y<p.y&&q.a<p.b-.3&&p.a<q.b-.3)p.y=Math.max(p.y,q.y+q.e.offsetHeight+18)}
const LD=document.getElementById('ld'),svg=(n,a)=>{const e=document.createElementNS('http://www.w3.org/2000/svg',n);for(const q in a)e.setAttribute(q,a[q]);LD.appendChild(e);return e};for(const p of P)if(p.ln){p.l=svg('path',{fill:'none',stroke:'#fff','stroke-width':4,'stroke-linecap':'round'});p.c1=svg('circle',{r:15,fill:'rgba(255,122,46,.35)'});p.c2=svg('circle',{r:8,fill:'#ff7a2e',stroke:'#fff','stroke-width':3})}
'''
d=seg("window.draw=t=>{")
o+=d[:d.index(" // موجة القطع")]
o+='''
 const pu=.5+.5*Math.sin(t*5),win=(a,b0,f0=.3)=>ss(a-f0,a,t)*(1-ss(b0,b0+f0,t));
 // طوابق الأبراج
 FL.forEach((f,i)=>{const u=cl((t-f.t0)/.34),[x,z]=N(f.q.u,f.q.v),s=u>0?1:.0001;f.on=u>=1;f.y=.014+f.i*FH+(1-out(u))*.22;f.p=[x,z];M4.compose(V.set(x,f.y,z),qN,S.set(s,s,s));for(const m of PT)m.setMatrixAt(i,M4)});for(const m of PT)m.instanceMatrix.needsUpdate=true;
 const dk=ss(T.J+1.9,T.K1+.2,t)*(1-ss(T.L-.1,T.L+.8,t)),cut=T.K1+.72,back0=T.L+.1,nl=ss(T.J+1.7,T.K1-.1,t);
 LW.forEach((l,i)=>{const f=l.f,off=t>cut+(f.q.n-f.i)*.018&&t<back0+f.i*.03,s=f.on&&!off&&(l.dy||nl>l.q&&t<T.M+.5)?1:.0001,w=l.w;V.set(w[3],w[4],w[5]).applyQuaternion(qN);M4.compose(V.set(f.p[0]+V.x,f.y+V.y,f.p[1]+V.z),qN,S.set((w[0]+(w[0]<.01?.0025:-.004))*s,(w[1]-.004)*s,(w[2]+(w[2]<.01?.0025:-.004))*s));lwm.setMatrixAt(i,M4)});lwm.instanceMatrix.needsUpdate=true;
 roof.forEach(g=>{const u=(t-g.t0)/.35;g.visible=u>0;g.scale.setScalar(1)});
 CRN.forEach((g,i)=>{g.visible=t<T.F+1.2;g.j.rotation.y=.6+i*2+Math.sin(t*.45+i)*1.1});
 // مصعد
 {const run=(Math.sin(t*.9)*.5+.5)*13.5,stop=6.1,kk=ss(cut-1.2,cut,t);const y=t<cut?mix(run,stop,kk):t<back0+.6?stop:mix(stop,run,ss(back0+.6,back0+2,t));cab.position.y=y*FH+.026;const bad=t>cut&&t<back0;cabM.color.set(bad?RE:'#ffd27a').multiplyScalar(bad?1.1+.9*pu:1.5);cab.scale.setScalar(bad?1.15:1)}
 // ماء
 {const u=ss(T.L+.05,T.L+1.45,t),e=1-ss(T.M+.1,T.M+.5,t),h=Math.max(u*11*FH,.001);wg.visible=u>0&&e>.01;wp.scale.set(e,h,e);wp.position.y=h/2;wh.position.set(-.176,h,.136);wh.scale.setScalar(e*(1+.25*pu));wfl.forEach((q,i)=>{const g=cl((h/FH-i-.9)*2)*e;q.visible=g>.01;q.scale.x=Math.max(g,.01);q.position.x=-.176*(1-g)})}
 const sh1=(g,a,b0)=>{const u=back((t-a)/.4)*(1-ss(b0,b0+.3,t));g.visible=t>a&&u>.01;g.scale.set(1,Math.max(u,.01),1)};
 sh1(fMe,T.E1+1.0,T.F-.3);sh1(fDn,T.E1+1.35,T.F-.3);sh1(fUp,T.E1+2.3,T.F-.3);sh1(fAp,T.H1+.1,T.I1+3.2);
 {const u=(t-T.N1-1.7)/.35,e=1-ss(T.O1+.1,T.O1+.6,t);JL.visible=u>0&&e>.01;JL.position.y=.014+9*FH+(1-out(u))*.5;JL.scale.set(1,Math.max(e,.01),1)}
 {const a=ss(T.H2+.2,T.H2+1.15,t),e=t<T.I1+.4;arA.reveal(a);arB.reveal(a);arA.visible=arB.visible=a>0&&e}
 RG.forEach((r,i)=>{const a=ss(T.I1+1.2+i*.3,T.I1+2.4+i*.3,t);r.reveal(a);r.visible=a>0&&t<T.J+.1});
 [[wy1,T.I2+.0],[wy2,T.I2+.65]].forEach(([r,a])=>{const u=ss(a,a+.5,t);r.reveal(u);r.visible=u>0&&t<T.J+.1});
 [[pO,T.H2+.95,T.I1+.4,.42],[pW,T.I2+.3,T.J+.1,.13],[pS,T.I2+.95,T.J+.1,.13]].forEach(([g,a,b0,z])=>{const u=(t-a)/.35;g.visible=u>0&&t<b0;g.position.set(g.p.x,g.p.y+(1-out(u))*2,g.p.z);g.sz=z});
 fam2.visible=t>T.F+.5&&t<T.K1;[fam,fam2].forEach(F=>F.children.forEach((g,i)=>{g.position.y=Math.max(0,Math.sin(t*2.1+i*1.7))*.0006;g.rotation.z=Math.sin(t*1.5+i*2)*.02}));
 HO.visible=t>T.H1+.1&&t<T.J;winM.emissiveIntensity=2*dk;eg.opacity=.2-.13*dk;
'''
dd=seg(" const tx=key(t,1)"," const gh=ss(T.H2",b).replace("PN.forEach(g=>{if(!g.visible)return;","PNS.forEach(g=>{if(!g.visible)return;").replace("cam.near=d*.12","cam.near=d*.08")
o+=dd+" const gh=ss(T.O1,T.R1+1,t);\n "+d[d.index("sun.color.set('#ffe6c4')"):d.index(" post(d,t);")].replace('mix(1.25,.85,gh)','mix(.88,.7,gh)').replace('sa=3.72+t*.008','sa=3.42+t*.005').replace('sr*.0011','sr*.0026')
o+=" sun.intensity=mix(5.5,.5,dk);hemi.intensity=mix(.98,.5,dk);U.fd.value=mix(1,.3,dk);sc.background.set('#a9bccb').multiplyScalar(mix(1,.22,dk));\n post(d,t);\n"
o+=" document.getElementById('dim').style.opacity=ss(T.R1-.4,T.R1+.3,t)*.62;\n"
e=d[d.index(" for(const p of P){const i=(t-p.a)"):]
old="V.y=hgt(V.x,V.z)+1;V.project(cam);x=(V.x*.5+.5)*W+p.dx;y=(-V.y*.5+.5)*H+p.dy;"
assert old in e
e=e.replace("p.e.style.opacity=0;continue","p.e.style.opacity=0;if(p.l)for(const q of[p.l,p.c1,p.c2])q.style.opacity=0;continue")
e=e.replace(old,"V.project(cam);const X0=(V.x*.5+.5)*W,Y0=(-V.y*.5+.5)*H;x=X0+p.dx;y=Y0+p.dy;")
e=e.replace("y>1480||y<-200","y>1800||y<-300").replace("y=Math.max(y,790)","y=cl(y,p.mn||500,1500);if(p.l){const h=p.e.offsetHeight,y1=Y0<y?y:Y0>y+h?y+h:y+h/2,x1=Y0>=y&&Y0<=y+h?(X0<x?x-hw:x+hw):cl(X0,x-hw+30,x+hw-30),g=cl((i-.15)*1.3),a0=cl(i*3)*(1-u*u);p.l.setAttribute('d',`M${X0} ${Y0}L${mix(X0,x1,g)} ${mix(Y0,y1,g)}`);for(const q of[p.c1,p.c2]){q.setAttribute('cx',X0);q.setAttribute('cy',Y0)}p.c1.setAttribute('r',14+8*pu);for(const q of[p.l,p.c1,p.c2])q.style.opacity=a0}")
o+=e
open('main.js','w').write(o)
