# يبني main.js لفيديو "أرضك وراء الساتر" من مشهد الموصل. استعمال: python3 build.py <مجلد mosul>
import sys
R0=sys.argv[1];s=open(R0+'/main.js').read();b=open(R0+'/price/build.py').read();f=open(R0+'/farmland/build.py').read();w=open(R0+'/towers/build.py').read()
def seg(a,z=None,s=s):
    i=s.index(a);return s[i:s.index(z,i)] if z else s[i:]
o=s[:s.index("const roadH=new Map()")]
i=o.index(" vec2 sp=mat2(");j=o.index("float n5=",i);o=o[:i]+o[j:]
o=o.replace("sc.add(new THREE.HemisphereLight('#b4d0f2','#9a8a74',1.55));","const hemi=new THREE.HemisphereLight('#b4d0f2','#9a8a74',1.55);sc.add(hemi);")
o+=seg("const roadH=new Map()","const FR=(x,z)")+seg("// ===== أرض زراعية","'''\no+=seg(\"const FR",f)+seg("const FR=(x,z)","// ===== قطع وطن =====")
o+='''
// ===== قطع سكنية وراء الساتر =====
const GU=.5,GV=.58,PW=.44,PD=.42,BV=-1.95,HV=[.35,-2.75],MU=[-1.35,-2.85];
for(let i=B.length;i--;){const x=B[i].x-FC[0],z=B[i].z-FC[1],u=x*ca-z*sa,v=x*sa+z*ca;if(v>-2.45||Math.hypot(u-HV[0],v-HV[1])<.55||Math.hypot(u-MU[0],v-MU[1])<.62)B.splice(i,1)}
const LT=[];for(let j=-2;j<=3;j++)for(let i=-6;i<=6;i++)LT.push({i,j,u:i*GU,v:j*GV,me:i==0&&j==0,o:Math.hypot(i*GU,j*GV)/3.4,q:R()});
for(const l of LT)if(!l.me&&l.q<.62){const n=N(l.u+(R()-.5)*.05,l.v-.03);l.b=1;add(n[0],n[1],.25+R()*.07,.24+R()*.05,.085+R()*.09,NA,{t0:T.K2+1.7+l.o*1.7+R()*.3,c:['#e6dcc6','#d8c6a4','#efe9dc','#cdbb9c'][R()*4|0]})}
'''
o+=seg("vg.setAttribute('aS'","// أشجار")
o+=seg("// أشجار","LOT.forEach((l,i)=>{if(i!=lotI&&R()<.55)")
o+='''
for(let i=0;i<90;i++){const a=R()*6.283,r=4.4+R()*3,x=FC[0]+Math.cos(a)*r,z=FC[1]+Math.sin(a)*r;if(Math.hypot(x,z)>12.2&&rivD(x,z)[0]>.9&&!onRoad(x,z,.05))tree(x,z,.03+R()*.035)}
for(let i=0;i<9;i++){const[x,z]=N(HV[0]-.42+R()*.1,HV[1]-.3+i*.08);tree(x,z,.03+R()*.015)}
'''
o+=seg("const ig=new THREE.IcosahedronGeometry","// آليات")+seg("// العائلة","{const[x,z]=frS(HL.u")
o+=seg("const CC=new THREE.Color();","function lot(P,c)",b)
o+="sun.shadow.normalBias=.006;const RE='#ff3b2a',GR='#58c03a';\n"+seg("function frame(P,c","'''\no+=seg(\"function col",f)+seg("function col(P,c,w","const cA=col",b)
o+="const HM={u:0,v:0};\n"+seg("HG=new THREE.Group()","const hf=frame(HM",f).replace("HG=new THREE.Group()","const HG=new THREE.Group()",1).replace("const[x,z]=N(0,0);HG.position","const[x,z]=N(...HV);HG.scale.setScalar(.8);HG.position")
o+='''
const std=(c,r=.85,e={})=>new THREE.MeshStandardMaterial({color:c,roughness:r,...e}),grp=(u,v,y=0)=>{const g=new THREE.Group(),[x,z]=N(u,v);g.position.set(x,y,z);g.rotation.y=NA;sc.add(g);return g},SB=(g,...a)=>{const q=box(g,...a);q.castShadow=q.receiveShadow=true;return q};
const qN=new THREE.Quaternion().setFromAxisAngle(UP,NA);
const mg=l=>{const P=[],Q=[];for(const[w,h,d,x,y,z]of l){const g=new THREE.BoxGeometry(w,h,d).toNonIndexed();g.translate(x,y,z);P.push(...g.attributes.position.array);Q.push(...g.attributes.normal.array)}const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute(P,3));g.setAttribute('normal',new THREE.Float32BufferAttribute(Q,3));return g};
const rim=(w,d,h,t,y)=>[[w+t,h,t,0,y,-d/2],[w+t,h,t,0,y,d/2],[t,h,d,-w/2,y,0],[t,h,d,w/2,y,0]];
// أرضية ترابية وشوارع مسوّاة
function soil(){const c=document.createElement('canvas');c.width=c.height=1024;const g=c.getContext('2d');g.fillStyle='#a98e68';g.fillRect(0,0,1024,1024);for(let i=0;i<26000;i++){const k=R();g.fillStyle=k<.5?`rgba(84,64,40,${R()*.22})`:`rgba(226,204,164,${R()*.2})`;const r=1+R()*R()*9;g.beginPath();g.ellipse(R()*1024,R()*1024,r*1.6,r,R()*3,0,7);g.fill()}for(let i=0;i<260;i++){g.fillStyle=R()<.5?'#6e7a3c':'#8a8150';g.beginPath();g.arc(R()*1024,R()*1024,1.5+R()*4,0,7);g.fill()}const t=new THREE.CanvasTexture(c);t.wrapS=t.wrapT=THREE.RepeatWrapping;t.repeat.set(3,2);t.colorSpace=THREE.SRGBColorSpace;t.anisotropy=16;return t}
const slab0=(u,v,w,d,y,m)=>{const g=grp(u,v),q=box(g,w,.008,d,0,y,0,m);q.receiveShadow=true;return q};
slab0(0,.29,7.1,4.0,.008,new THREE.MeshStandardMaterial({map:soil(),roughness:1}));
for(let j=-2;j<=3;j++)slab0(0,j*GV+.29,6.7,.12,.0105,std('#8e8472',1));for(const u of[-1.75,1.75])slab0(u,.29,.05,3.6,.011,std('#8e8472',1));
// حدود القطع: كربستون وأعمدة زاوية، وخط مضوي يتبدل لونه
const setL=(m,L,y=0,s=()=>1)=>{L.forEach((l,i)=>{const[x,z]=N(l.u,l.v),k=s(l,i);M4.compose(V.set(x,y,z),qN,S.set(1,k,1));m.setMatrixAt(i,M4)});m.instanceMatrix.needsUpdate=true};
const cb=inst(mg([...rim(PW,PD,.014,.008,.018),...[-1,1].flatMap(a=>[-1,1].map(c=>[.014,.05,.014,a*PW/2,.035,c*PD/2]))]),std('#d9d2c2'),LT.map(()=>({c:'#fff'})));setL(cb,LT);
const gl=new THREE.InstancedMesh(mg(rim(PW-.012,PD-.012,.011,.013,.032)),new THREE.MeshBasicMaterial({}),LT.length);gl.frustumCulled=false;sc.add(gl);setL(gl,LT);LT.forEach((l,i)=>gl.setColorAt(i,new THREE.Color(1,1,1)));
// الساتر الترابي
const bmP=[];{const n=1300,m=44,v=[],ix=[],cl0=[],c0=new THREE.Color('#7d6444'),c1=new THREE.Color('#bfa277'),q=new THREE.Color();const r0=14.6+BV;for(let i=0;i<=n;i++){const a=FA+mix(-.62,.62,i/n),e=Math.min(1,Math.min(i,n-i)/70);for(let k=0;k<=m;k++){const p=k/m*2-1,r=r0+p*.42+(vn2(i*.018,3)-.5)*.12,x=Math.sin(a)*r,z=Math.cos(a)*r,prof=Math.pow(Math.max(0,1-Math.abs(p)),.8),rg=vn2(i*.055,k*.17),fi=vn2(i*.21,k*.62),f2=vn2(i*.8,k*1.7),h=(prof*(.235+.09*vn2(i*.032,9))+Math.min(1,prof*3)*((rg-.5)*.07+(fi-.5)*.028+(f2-.5)*.009))*e;v.push(x,Math.max(h,-.005)+.004,z);q.copy(c0).lerp(c1,cl(fi*.55+f2*.3+prof*.25-.05));cl0.push(q.r,q.g,q.b);if(i<n&&k<m){const A=i*(m+1)+k;ix.push(A,A+1,A+m+1,A+1,A+m+2,A+m+1)}}if(i%9==0&&e==1)bmP.push([Math.sin(a)*r0,Math.cos(a)*r0,a])}
const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute(v,3));g.setAttribute('color',new THREE.Float32BufferAttribute(cl0,3));g.setIndex(ix);g.computeVertexNormals();const q2=new THREE.Mesh(g,new THREE.MeshStandardMaterial({vertexColors:true,roughness:1,side:2}));q2.castShadow=q2.receiveShadow=true;sc.add(q2)}
function vn2(x,y){return vn(x+31.7,y+11.3)}
// صخور على الساتر وحواليه
{const L=[];for(let i=0;i<420;i++){const a=FA+(R()-.5)*1.1,p=(R()-.5)*1.15,r=14.6+BV+p*.45;L.push({x:Math.sin(a)*r,z:Math.cos(a)*r,s:.008+R()*R()*.032,y:Math.max(0,.27*Math.pow(Math.max(0,1-Math.abs(p)*1.12),.8)),c:['#a08460','#c2a67a','#7d6546','#b9b0a0'][R()*4|0]})}const m=inst(new THREE.DodecahedronGeometry(1,0),std('#fff',1),L);L.forEach((l,i)=>{M4.compose(V.set(l.x,l.y+l.s*.3,l.z),QQ.setFromAxisAngle(S.set(R(),R(),R()).normalize(),R()*6),S.set(l.s*1.3,l.s,l.s));m.setMatrixAt(i,M4)})}
// عائلتك على أرضك
{const[x,z]=N(-.08,.06);fam.position.set(x,.013,z);fam.rotation.y=NA;fam.scale.setScalar(.62);sc.add(fam)}
const hf=frame(HM,OR,PW+.02,PD+.02,1.8,.03),hr=frame(HM,RE,PW+.02,PD+.02,1.8,.031),cage=col({u:0,v:0},RE,PW,.13,1.5),drop=col({u:0,v:0},RE,.3,.32,1.6);
const rent=(()=>{const g=grp(...HV),e=glow(RE,1.5);for(const s of[-1,1]){SB(g,.74,.012,.012,0,.02,s*.29,e).castShadow=false;SB(g,.012,.012,.58,s*.37,.02,0,e).castShadow=false}return g})();
// بلوكة وحدة
const blk=grp(.1,-.08);{const m=std('#b9b6ae',.95);SB(blk,.13,.06,.06,0,0,0,m);for(const s of[-1,1])box(blk,.036,.004,.034,s*.03,.0305,0,std('#5b5954'))}
// دبابيس العوائل
const PL=LT.filter(l=>!l.me&&l.q<.8),pG=(()=>{const a=new THREE.ConeGeometry(.028,.075,20).toNonIndexed();a.rotateX(Math.PI);a.translate(0,.0375,0);const c=new THREE.SphereGeometry(.036,20,14).toNonIndexed();c.translate(0,.092,0);const g=new THREE.BufferGeometry();for(const k of['position','normal'])g.setAttribute(k,new THREE.Float32BufferAttribute([...a.attributes[k].array,...c.attributes[k].array],3));return g})(),PNI=inst(pG,std('#e2541f',.35,{emissive:'#c2401a',emissiveIntensity:.4}),PL.map(()=>({c:'#fff'})));
// بيوت شفافة
const GHL=LT.filter(l=>l.me||l.b),bg1=new THREE.BoxGeometry(.3,1,.29);bg1.translate(0,.5,0);const GH1=new THREE.InstancedMesh(bg1,clear(TE,.3),GHL.length),GH2=new THREE.InstancedMesh(mg([...rim(.3,.29,.03,.007,1),...[-1,1].flatMap(a=>[-1,1].map(c=>[.007,1,.007,a*.15,.5,c*.145]))]),glow(TE,1.4),GHL.length);for(const m of[GH1,GH2]){m.frustumCulled=false;sc.add(m)}
// مطرقة القاضي
const GV0=grp(.02,.12),GVP=new THREE.Group();{const W1=std('#6b3a1e',.35),W2=std('#8a4f2a',.35),GD=std('#d8a445',.3,{metalness:.5});const cy=(g,r1,r2,h,x,y,z,m,ax)=>{const q=new THREE.Mesh(new THREE.CylinderGeometry(r1,r2,h,48),m);if(ax=='z')q.rotation.x=Math.PI/2;if(ax=='x')q.rotation.z=Math.PI/2;q.position.set(x,y,z);q.castShadow=q.receiveShadow=true;g.add(q)};cy(GV0,.34,.37,.07,0,.035,0,W1);cy(GV0,.3,.3,.03,0,.08,0,W2);cy(GV0,.345,.345,.012,0,.062,0,GD);
 GVP.position.set(1.05,.3,0);GV0.add(GVP);cy(GVP,.028,.038,.95,-.5,0,0,W2,'x');cy(GVP,.045,.045,.05,-.02,0,0,W1,'x');cy(GVP,.15,.15,.34,-1.05,0,0,W1);for(const y of[-.185,.185])cy(GVP,.175,.175,.06,-1.05,y,0,W2);for(const y of[-.12,.12])cy(GVP,.158,.158,.02,-1.05,y,0,GD)}
const DR=[0,1].map(()=>{const g=grp(.02,.12,.05),m=new THREE.MeshBasicMaterial({color:new THREE.Color('#ffd9a0').multiplyScalar(1.3),transparent:true,depthWrite:false,side:2}),q=new THREE.Mesh(new THREE.RingGeometry(.93,1,96),m);q.rotation.x=-Math.PI/2;g.add(q);g.m=m;return g});
// حاجز يمنع الدخول
const BR0=grp(0,.35),ARM=new THREE.Group();{const RW=std('#d8362a',.5),WW=std('#f3f1ea',.5);SB(BR0,.045,.13,.045,-.3,.07,0,std('#3a4046',.6));SB(BR0,.02,.1,.02,.29,.055,0,std('#3a4046',.6));ARM.position.set(-.3,.115,.03);BR0.add(ARM);for(let i=0;i<10;i++)SB(ARM,.0605,.022,.014,.03+i*.06,0,0,i%2?WW:RW);SB(ARM,.07,.04,.03,-.045,0,0,std('#3a4046',.6))}
// خطوط الإجازات من البلدية للقطع
const mun=grp(...MU);{SB(mun,.62,.26,.3,0,.13,0,std('#e9e2d2'));SB(mun,.66,.02,.34,0,.27,0,std('#f6f2e8'));SB(mun,.24,.34,.33,0,.17,.01,std('#d8c39a'));SB(mun,.27,.02,.36,0,.35,.01,std('#f6f2e8'));for(let y=0;y<3;y++)for(let i=0;i<9;i++){const x=-.27+i*.0675;if(Math.abs(x)<.13)continue;box(mun,.034,.045,.006,x,.055+y*.075,.151,std('#2b3d4a',.15))}SB(mun,.07,.1,.01,0,.05,.178,std('#3b2a1e'));for(let i=-1;i<=1;i++)box(mun,.04,.12,.006,i*.07,.22,.177,std('#2b3d4a',.15));slab0(MU[0],MU[1]+.27,.9,.24,.012,std('#b8b2a6'))}
const TG=[LT.find(l=>l.me),...GHL.filter(l=>!l.me&&Math.abs(l.i)<5&&l.j<3).filter((l,i)=>i%4==0).slice(0,7)],WY=TG.map((l,i)=>{const a=N(...MU),c=N(l.u,l.v),r=ribbon(new THREE.LineCurve3(new THREE.Vector3(a[0],0,a[1]),new THREE.Vector3(c[0],0,c[1])),i?.022:.035,80,0,'#000',{flat:1,yf:u=>mix(.36,.16,u)+(.55+.07*i)*Math.sin(Math.PI*u),m:{emissive:'#58c03a',emissiveIntensity:1.3}});r.receiveShadow=false;r.a=T.K2+1.25+i*.13;const p=grp(0,0),q=SB(p,.085,.11,.004,0,0,0,std('#fbf8ee',.6,{emissive:'#fbf8ee',emissiveIntensity:.25}));box(p,.055,.007,.006,0,.03,0,std('#58a03a'));box(p,.055,.005,.006,0,.008,0,std('#777'));box(p,.055,.005,.006,0,-.012,0,std('#777'));r.p=p;r.A=a;r.C=c;r.i=i;return r});
// بيتك
const MH=HG.clone();MH.scale.setScalar(.5);sc.add(MH);
'''
o+=seg("function pin(p,t0","const PN=[")
o+='''
const pL=pin(Nv(0,.17,0),0),pR=pin(Nv(HV[0],.34,HV[1]),0),pM=pin(Nv(MU[0],.42,MU[1]),0),PNS=[pL,pR,pM];
const D=180/Math.PI*FA,k=(t,u,v,y,d,az,el)=>[t,N(u,v)[0],y,N(u,v)[1],d,D+az,el];
const K=[k(0,.16,-.62,.2,3.1,-30,10),k(1.5,0,-.6,.16,3.5,-16,15),k(T.A2+.3,0,-.5,.14,3.2,0,19),k(T.B1+.7,0,0,.1,2.0,12,24),k(T.B2-.25,0,-.05,.12,2.2,16,25),k(T.B2+.75,HV[0],HV[1],.2,2.7,-6,31),k(T.C1+.65,HV[0],HV[1],.2,2.45,-16,30),k(T.C2+.55,0,-.05,.08,2.3,6,28),k(T.C3+.9,0,0,.17,1.75,22,21),k(T.D-.25,0,0,.17,1.8,28,22),k(T.D+1.0,0,-.1,.0,7.6,8,36),k(T.E,0,-.1,0,8.4,-10,38),k(T.E+1.2,0,.05,.05,6.6,-14,33),k(T.F+.35,.1,.1,.42,4.1,-6,17),k(T.F+2.0,.1,.1,.36,3.8,8,15),k(T.G+1.0,0,.0,.1,5.8,6,31),k(T.G+3.2,0,.05,.1,5.2,-10,29),k(T.G+4.4,0,.1,.1,4.4,-16,26),k(T.H1+.5,-.03,.12,.1,2.3,-20,15),k(T.H2+1.1,-.09,.12,.13,2.6,2,17),k(T.I+.7,0,0,.22,2.6,14,19),k(T.I+2.3,0,0,.14,2.35,26,22),k(T.J+.5,0,-.2,.08,4.6,16,30),k(T.J+2.5,0,-.2,.08,4.9,4,32),k(T.K1+.6,0,.1,.05,3.0,-4,27),k(T.K1+2.0,0,.1,.05,2.8,-10,27),k(T.K2+.95,MU[0]*.92,-2.1,.18,4.7,-6,25),k(T.K2+2.2,MU[0]*.5,-1.15,.12,6.0,-8,31),k(T.K2+4.2,0,-.1,.08,3.9,4,25),k(T.L1+.6,0,-.7,.14,3.7,-18,15),k(T.R1-.35,0,-.6,.12,4.1,-8,19),k(T.R1+2,0,-.8,.05,7.5,8,31),k(T.R1+8,0,-1.4,.05,11.5,20,36)];
'''
o+="for(const k of K)k[4]=Math.log(k[4]);\n"+seg("function key(t,j)","const ov=document")
o+=seg("const ov=document","pp('بعدك بالإيجار'").replace("""<div id="vg"></div>""","""<div id="vg"></div><svg id="ld" width="1080" height="1920" style="position:absolute;inset:0"></svg>""")
o+='''
const RD0='background:linear-gradient(180deg,#d8402c,#a92a1c)',PPR='background:#f6f1e4;padding:26px 38px 34px;border-radius:20px;border:3px solid #d8c9a4',ln=w=>`<div style="height:13px;width:${w}%;border-radius:7px;background:rgba(28,40,50,.24);margin-top:17px"></div>`;
pp('عندك أرض','',540,250,84,0,-1,T.A2-.15);pp('وراء الساتر؟','r',540,400,124,0,-1,T.A2-.12);pp('لا تبيعها اليوم!','',540,600,84,0,T.A1+1.45,T.A2-.1,'y',{css:'color:#ffb03a'});
pp('الساتر','',0,0,54,0,.35,T.A2+.9,'y',{w:new THREE.Vector3(Math.sin(FA+.03)*(14.6+BV),.26,Math.cos(FA+.03)*(14.6+BV)),dx:300,dy:-190,ln:1,mn:760});
pp('اسمع هذا أول','r',540,300,112,0,T.A2+.02,T.B1-.2,'y');
pp('أرض باسمك','r',540,250,104,0,T.B1+.4,T.B2-.15,'y');pp(OK+'وطابو رسمي','gr',540,415,82,0,T.B1+1.15,T.B2-.12,'y');
pp('وانت ساكن بالإيجار','',540,262,88,0,T.B2+.02,T.C2-.2);pp('كل شهر تدفع','r',540,415,96,0,T.C1+.02,T.C2-.18,'y');const mon=pp('<div id="mn" style="width:300px;text-align:center">شهر 1</div>','',0,0,58,0,T.C1+.05,T.C2-.18,'y',{w:Nv(HV[0],.3,HV[1]),dx:-210,dy:300,ln:1,mn:700});
pp('وأرضك واقفة','',540,262,96,0,T.C2+.02,T.D-.25);pp('ممنوع تبني','r',540,415,108,0,T.C3+.02,T.D-.22,'y',{css:RD0});pp(X+'ولا حجارة وحدة','',540,590,74,0,T.C3+1.0,T.D-.2,'y');
pp('آلاف العوائل','r',540,250,112,0,T.D+.4,T.E-.15,'y');pp('نفس القصة','g',540,425,60,0,T.D+.75,T.E-.12);
pp('قزة فخرة','',0,0,70,0,T.D+1.4,T.E+.2,'y',{w:Nv(-1.0,.05,.62),dx:-40,dy:-190,ln:1,mn:640});pp('جليوخان','',0,0,70,0,T.D+2.0,T.E+.2,'y',{w:Nv(1.0,.05,.62),dx:40,dy:130,ln:1,mn:640});
pp('بس هسه','g',540,250,74,0,T.E+.02,T.F-.2);pp('تغيّر كل شي!','gr',540,385,122,0,T.E+.4,T.F-.18,'y');
pp('المحكمة','',540,250,104,0,T.F+.02,T.G-.2);pp('ردّت دعوى المعترضين','r',540,420,84,0,T.F+.55,T.G-.18,'y');
pp('القضاء الإداري · 8/12/2026','g',540,600,50,0,T.F+1.25,T.G-.16,'y');
// صورة الكتاب (doc.jpg و line.jpg ما محفوظة بالمستودع)
const hl=(id,x,y,w,h)=>`<i id="${id}" style="position:absolute;right:${x}%;top:${y}%;width:${w}%;height:${h}%;background:rgba(255,196,0,.5);mix-blend-mode:multiply;border-radius:8px;transform-origin:right;display:block"></i>`;
pp('مجلس نينوى','r',540,250,92,0,T.G+.05,T.H1-.25,'y');
pp(`<div style="position:relative;width:660px;height:903px"><img src="doc.jpg" style="width:100%;height:100%;display:block;border-radius:8px">${hl('h1',29,41.7,43,3.2)}</div>`,'',540,440,40,0,T.G+.72,T.G+2.3,'y',{css:'background:#fff;padding:14px;border-radius:16px'});
pp('نفّذوا السماح بالبناء','gr',540,440,88,0,T.G+2.25,T.H1-.22,'y');
pp(`<div style="position:relative;width:930px;height:104px"><img src="line.jpg" style="width:100%;height:100%;display:block;border-radius:6px">${hl('h2',11,57,22.8,40)}</div>`,'',540,610,40,0,T.G+2.6,T.H1-.21,'y',{css:'background:#fff;padding:14px 12px;border-radius:14px'});
pp('خلال <b style="font-size:1.55em;color:#ffb03a;line-height:.8">10</b> أيام','',540,770,92,0,T.G+3.35,T.H1-.2,'y');
pp('اللي يمنعك من أرضك','',540,262,86,0,T.H1+.02,T.I-.3);pp('ينحال للقضاء','r',540,420,116,0,T.H2+.02,T.I-.28,'y');
pp('عندك أرض هناك؟','g',540,250,72,0,T.I+.05,T.J-.2);pp('لا تبيعها بسعر الخوف','r',540,390,90,0,T.I+1.05,T.J-.18,'y');pp('سعر الخوف','',0,0,58,0,T.I+1.35,T.J-.2,'y',{w:Nv(.0,.3,.0),dx:310,dy:40,ln:1,mn:700,css:RD0});
pp('اللي صبر سنين','',540,262,96,0,T.J+.02,T.K1-.3);pp('يقدر يصبر 10 أيام','r',540,420,92,0,T.J+.95,T.K1-.28,'y');
pp(`<div id="dy" style="display:flex;gap:14px;direction:rtl">${[...Array(10)].map((_,i)=>`<span style="width:66px;height:78px;border-radius:14px;display:flex;align-items:center;justify-content:center;font-size:40px;background:rgba(255,255,255,.12)">${i+1}</span>`).join('')}</div>`,'',540,610,40,0,T.J+1.0,T.K1-.26,'y',{css:'padding:22px 26px'});
pp('تريد تشتري؟','g',540,250,78,0,T.K1+.05,T.K2-.2);const rw=(h,i)=>`<div class="rk" style="display:flex;justify-content:space-between;align-items:center;padding:12px 6px 14px;border-bottom:3px dashed rgba(28,40,50,.2)"><span>${h}</span><span class="ck" style="color:#4f8a2c;opacity:0">✔</span></div>`;
pp(`<div style="width:580px;color:#22303b;font-size:52px"><div style="font-size:66px;text-align:center">اقرا السند زين</div><div style="height:5px;background:#dc6233;margin:12px 0 6px"></div>${rw('اسم المالك')}${rw('رقم القطعة')}${rw('جنس الأرض')}</div>`,'',540,395,40,0,T.K1+.85,T.K2-.18,'y',{css:PPR});
pp(X+'لا تدفع قبل ما تشوف','r',540,250,80,0,T.K2+.05,T.L1-.25,'x',{css:RD0});pp('إجازات البناء','gr',540,410,116,0,T.K2+1.4,T.L1-.22,'y');pp('عتطلع من البلدية','',540,590,72,0,T.K2+2.45,T.L1-.2,'y');
pp('البلدية','',0,0,60,0,T.K2+.6,T.K2+1.45,'y',{w:Nv(MU[0],.55,MU[1]),dx:250,dy:-60,mn:480});
pp('أرضك وراء الساتر؟','r',540,262,98,0,T.L1+.02,T.R1-.35);pp('اكتبلي منطقتك بالتعليقات','',540,425,76,0,T.L2+.02,T.R1-.33,'y');
pp('<div style="width:620px;display:flex;align-items:center;gap:22px;direction:rtl;color:#7a848c;font-size:46px;font-weight:700"><span style="width:74px;height:74px;border-radius:50%;background:#dc6233;flex:none"></span><span id="cm">…</span></div>','',540,585,46,0,T.L2+.35,T.R1-.31,'y',{css:'background:#fff;border-radius:60px;padding:16px 26px 18px'});
const nt=(h,a,b)=>pp(h,'',540,1580,26,0,a,b,'f',{css:'background:rgba(10,18,26,.55);color:#e8edf0;box-shadow:none;border:0;font-weight:500;padding:6px 20px 9px;border-radius:9px'});nt('رسم توضيحي، المواقع ما حقيقية',3.0,T.F-.2);nt('معلومة عامة. تأكد من القرار والإجازات بالبلدية',T.F+.2,T.L1-.2);
'''
fx=w.index('''o+=seg("pp('عقارات داود'"''');exec(w[fx:w.index("o+='''",fx)].strip())
o+=seg("// تباعد تلقائي","'''\nd=seg",w)
d=seg("window.draw=t=>{")
o+=d[:d.index(" // موجة القطع")]
o+='''
 const pu=.5+.5*Math.sin(t*5);
 // لون حدود القطع: محايد، أحمر بالمنع، أخضر بعد القرار
 LT.forEach((l,i)=>{const rd=ss(T.D+.1+l.o*.8,T.D+.5+l.o*.8,t),gr=ss(T.E+.35+l.o*.8,T.E+.7+l.o*.8,t),fl=Math.max(0,1-Math.abs(t-T.E-.6-l.o*.8)*2.2);C1.set('#d8cfb8').multiplyScalar(.75);C1.lerp(C2.set(RE).multiplyScalar(1.15),rd);C1.lerp(C2.set(l.me?OR:GR).multiplyScalar(1.05+fl*1.6),gr);gl.setColorAt(i,C1)});gl.instanceColor.needsUpdate=true;
 const no=t>T.C2+.1&&t<T.E+.5;hr.visible=no;hf.visible=!no;
 cage.set(.13*Math.max(0,back((t-T.C3-.1)/.5))*(1-ss(T.D-.1,T.D+.3,t)));
 {const u=t-T.C3-.75;blk.visible=u>0&&t<T.D+.1;const hit=.42,y=u<hit?mix(.8,.175,(u/hit)**2):.175+Math.abs(Math.sin((u-hit)*5.2))*.16*Math.exp(-(u-hit)*2.2);blk.position.y=y;blk.rotation.z=u>hit?Math.sin((u-hit)*7)*.22*Math.exp(-(u-hit)*1.8):0;blk.scale.setScalar(1.25*(1-ss(T.D-.25,T.D+.05,t))+.001)}
 fam.visible=t>T.B1-.4&&t<T.B2+.3||t>T.C2-.2&&t<T.D+.6||t>T.H1-.4&&t<T.K1||t>T.K2+3;fam.children.forEach((g,i)=>{g.position.y=Math.max(0,Math.sin(t*2.1+i*1.7))*.0006;g.rotation.z=Math.sin(t*1.5+i*2)*.02});{const[x,z]=t>T.K2?N(.12,.25):t>T.H1-.5&&t<T.I-.2?N(-.02,.5):N(-.08,.06);fam.position.x=x;fam.position.z=z}
 rent.visible=t>T.B2-.1&&t<T.C2+.5;winM.emissiveIntensity=.9*ss(T.B2,T.B2+.4,t)*(1-ss(T.C2,T.C2+.5,t));
 PL.forEach((l,i)=>{const u=back((t-T.D-.25-l.o*.9)/.4)*(1-ss(T.F-.5+l.o*.3,T.F-.2+l.o*.3,t))*(t>T.D+.25+l.o*.9?1:0),[x,z]=N(l.u,l.v);M4.compose(V.set(x,.02+Math.abs(Math.sin(t*2.4+l.q*9))*.02,z),qN,S.setScalar(Math.max(u*1.5,.0001)));PNI.setMatrixAt(i,M4)});PNI.instanceMatrix.needsUpdate=true;
 // المطرقة
 {const in0=out((t-T.F+.35)/.4)*(1-ss(T.G-.35,T.G+.05,t));GV0.visible=in0>.01;GV0.scale.setScalar(Math.max(in0,.001));const hits=[T.F+.62,T.F+1.42];let a=-.75;for(const h of hits){if(t>h-.2&&t<=h)a=mix(a,0,((t-h+.2)/.2)**2);else if(t>h&&t<h+.5)a=-.75*ss(.12,.5,t-h)*(h==hits[1]?.6:1);else if(h==hits[1]&&t>=h+.5)a=-.45}GVP.rotation.z=a;DR.forEach((g,i)=>{const u=(t-hits[i])/.8;g.visible=u>0&&u<1;g.scale.set(.35+out(u)*2.3,1,.35+out(u)*2.3);g.m.opacity=.85*(1-cl(u))})}
 // بيوت شفافة ترتفع
 {const e=1-ss(T.H1-.35,T.H1+.05,t);GH1.visible=GH2.visible=t>T.G+1.9&&e>.01;GHL.forEach((l,i)=>{const u=Math.max(0,back((t-T.G-1.95-l.o*1.1)/.5)),h=(.13+.1*l.q)*u*e+.0001,[x,z]=N(l.u,l.v-.02);M4.compose(V.set(x,.02,z),qN,S.set(1,h,1));GH1.setMatrixAt(i,M4);GH2.setMatrixAt(i,M4)});GH1.instanceMatrix.needsUpdate=GH2.instanceMatrix.needsUpdate=true}
 {const u=back((t-T.H1+.1)/.4)*(1-ss(T.I-.25,T.I+.1,t));BR0.visible=t>T.H1-.1&&u>.01;BR0.scale.setScalar(Math.max(u,.001)*1.05);ARM.rotation.z=1.3*back((t-T.H2-.35)/.7)*(t>T.H2+.35?1:0)}
 // سعر الخوف ينزل
 {const u=t-T.I;drop.set(t>T.I+.25&&t<T.J+.3?mix(mix(0,.62,out((u-.25)/.5)),.14,ss(1.15,1.9,u))*(1-ss(T.J-.1,T.J+.25,t)):0)}
 WY.forEach(r=>{const u=ss(r.a,r.a+.75,t),e=t<T.L1-.1;r.reveal(u);r.visible=u>0&&e;const v=mix(0,1,u);r.p.visible=u>0&&e;r.p.position.set(mix(r.A[0],r.C[0],v),mix(.36,.16,v)+(.55+.07*r.i)*Math.sin(Math.PI*v)+.1,mix(r.A[1],r.C[1],v));r.p.scale.setScalar(r.i?1:1.35);r.p.rotation.y=NA+(1-u)*5+Math.sin(t*2+r.i)*.25});
 {const u=back((t-T.K2-2.3)/.55);MH.visible=t>T.K2+2.3;const[x,z]=N(0,-.01);MH.position.set(x,0,z);MH.scale.set(.5,Math.max(.5*u,.001),.5)}
 [[pL,-1,T.B2-.1,.085,1],[pR,T.B2+.25,T.C2+.2,.1],[pM,T.K2+.55,T.K2+1.5,.17]].forEach(([g,a,b0,z])=>{const u=(t-a)/.35;g.visible=u>0&&t<b0;g.position.set(g.p.x,g.p.y+(1-out(u))*2+Math.sin(t*3)*.012,g.p.z);g.sz=z});
 for(const[q,a]of[['h1',T.G+1.25],['h2',T.G+3.2]])document.getElementById(q).style.transform=`scaleX(${out((t-a)/.45)})`;
 document.getElementById('mn').textContent='شهر '+Math.min(12,1+Math.floor(Math.max(0,t-T.C1-.1)*12));
 [...document.getElementById('dy').children].forEach((q,i)=>{const on=t>T.J+1.25+i*.11;q.style.background=on?'#5f8a3a':'rgba(255,255,255,.12)'});document.querySelectorAll('.ck').forEach((q,i)=>{q.style.opacity=cl((t-T.K1-1.2-i*.24)/.15)});{const s='منطقتي بالموصل…';document.getElementById('cm').textContent=s.slice(0,Math.max(1,Math.floor((t-T.L2-.55)*17)))}
'''
o=o.replace("window.draw=t=>{","const C1=new THREE.Color(),C2=new THREE.Color();window.draw=t=>{",1)
dd=seg(" const tx=key(t,1)"," const gh=ss(T.H2",b).replace("PN.forEach(g=>{if(!g.visible)return;","PNS.forEach(g=>{if(!g.visible)return;").replace("cam.near=d*.12","cam.near=d*.08")
o+=dd+" const gh=ss(T.L1,T.R1+1,t);\n "+d[d.index("sun.color.set('#ffe6c4')"):d.index(" post(d,t);")].replace('mix(1.25,.85,gh)','mix(.88,.7,gh)').replace('sa=3.72+t*.008','sa=SA+t*.005+6.28319*ss(T.J-.1,T.J+1.5,t)').replace('sr*.0011','sr*.0026')
o=o.replace("const C1=new","const SA=+(Q.get('sa')||3.42);const C1=new",1)
o+=" sun.intensity=5.5;hemi.intensity=.98;U.fd.value=1;\n post(d,t);\n document.getElementById('dim').style.opacity=ss(T.R1-.4,T.R1+.3,t)*.62;\n"
e=d[d.index(" for(const p of P){const i=(t-p.a)"):]
i=w.index('old="V.y=hgt');exec(w[i:w.index("o+=e",i)])
o+=e;open('main.js','w').write(o)
