s=open('../m/main.js').read();b=open('../p/build.py').read()
def seg(a,b=None,s=s):
    i=s.index(a);return s[i:s.index(b,i)] if b else s[i:]
o=s[:s.index("const roadH=new Map()")]
i=o.index(" vec2 sp=mat2(");j=o.index("float n5=",i);o=o[:i]+o[j:]
o+=seg("const roadH=new Map()","const FR=(x,z)")
o+='''
// ===== أرض زراعية بحافة المدينة، والمدينة وراها =====
let FA=0,fb=-1;for(let a=-1.1;a<1.1;a+=.05){let m=9;for(let v=-2;v<3;v+=.5)for(let u=-3;u<=3;u+=.5){const x=Math.sin(a)*(14.6+v)+u*Math.cos(a),z=Math.cos(a)*(14.6+v)-u*Math.sin(a);m=Math.min(m,rivD(x,z)[0]-1);for(let i=0;i<roadP.length;i+=3){const p=roadP[i];m=Math.min(m,Math.hypot(p[0]-x,p[1]-z)-p[2])}}m-=Math.abs(a)*.15;if(m>fb){fb=m;FA=a}}
console.log('NC',FA.toFixed(2),fb.toFixed(2));
const FC=[Math.sin(FA)*14.6,Math.cos(FA)*14.6],ca=Math.cos(FA),sa=Math.sin(FA),N=(u,v)=>[FC[0]+u*ca+v*sa,FC[1]-u*sa+v*ca],Nv=(u,y,v)=>{const a=N(u,v);return new THREE.Vector3(a[0],y,a[1])},NA=FA;
'''
o+=seg("const FR=(x,z)","// ===== قطع وطن =====")
o+='''
const lin=(a,b)=>new THREE.LineCurve3(a,b),PW=.86,PD=.68,GU=.98,GV=.82;
// مزارع: 0 بيتك، 1 تتحول، 2 ما تنشمل
const FM=[];for(let j=-3;j<=2;j++)for(let i=-3;i<=3;i++){const k=i==0&&j==0?0:(j<=-1&&Math.abs(i)<3&&!(i==1&&j==-1)&&!(i==-2&&j==-2))?1:2;FM.push({i,j,u:i*GU,v:j*GV,k,o:Math.abs(i)*.09+(j+3)*.1})}
function crop(t){const c=document.createElement('canvas');c.width=512;c.height=400;const g=c.getContext('2d'),A=[['#58692f','#3c4c20','#6f8040'],['#b0924c','#97793a','#c4a860'],['#6d4f35','#573d28','#80603f'],['#6f8a3c','#4f6a2a','#88a14e']][t];g.fillStyle=A[1];g.fillRect(0,0,512,400);for(let y=0;y<400;y+=t==1?6:13){for(let x=0;x<512;x+=5){g.fillStyle=A[R()<.6?0:2];const r=(t==1?2:3.4)+R()*2.4;g.beginPath();g.arc(x+R()*4,y+5+R()*2.4,r,0,7);g.fill()}}for(let i=0;i<2600;i++){g.fillStyle=`rgba(${R()<.5?'20,18,8':'225,205,150'},.14)`;g.fillRect(R()*512,R()*400,3,3)}const q=new THREE.CanvasTexture(c);q.colorSpace=THREE.SRGBColorSpace;q.anisotropy=16;return q}
const CT=[0,1,2,3].map(crop),dirt=new THREE.MeshStandardMaterial({color:'#a58a64',roughness:1});
const flat=(P,w,d,y,m)=>{const q=new THREE.Mesh(new THREE.PlaneGeometry(w,d),m);q.rotation.set(-Math.PI/2,0,0);const g=new THREE.Group();g.add(q);const[x,z]=N(P.u,P.v);g.position.set(x,y,z);g.rotation.y=NA;q.receiveShadow=true;sc.add(g);return g};
flat({u:0,v:-.4},7.05,5.05,.012,dirt);
for(const f of FM){if(f.k)flat(f,PW,PD,.02,new THREE.MeshStandardMaterial({map:CT[(f.i*3+f.j*5+40)%4],roughness:1}));if(f.k==1){const t0=T.E+1.5+f.o;f.t0=t0;f.s=flat(f,PW,PD,.026,new THREE.MeshStandardMaterial({color:'#b7a88e',roughness:1}));f.r=flat(f,PW,.1,.03,new THREE.MeshStandardMaterial({color:'#5a5a59',roughness:.95}));
 for(let a=0;a<4;a++)for(const s0 of[-1,1]){if(R()<.08)continue;const[x,z]=N(f.u-.315+a*.21,f.v+s0*.19);add(x,z,.155+R()*.02,.17+R()*.03,R()<.14?.17:.075+R()*.05,NA,{t0:t0+.35+a*.07+R()*.25})}}}
'''
o+=seg("vg.setAttribute('aS'","// أشجار")
t=seg("// أشجار","LOT.forEach((l,i)=>{if(i!=lotI&&R()<.55)")
o+=t+'''
const NT=[];
for(const f of FM){if(f.k==1){for(let a=0;a<4;a++){const[x,z]=N(f.u-.21+a*.21,f.v+(a%2?.07:-.07));tree(x,z,.02+R()*.01,f.t0+.8)}continue}for(let a=0;a<(f.k?7:4);a++){const s0=R()<.5?-1:1,[x,z]=f.k?N(f.u+(R()-.5)*PW,f.v+s0*(PD/2+.03)):N(f.u+[-.36,-.34,.36,.35][a],f.v+[-.27,.02,-.25,-.06][a]);NT.push({x,z,s:.036+R()*.03})}}
for(let i=0;i<130;i++){const a=R()*6.283,r=3.9+R()*3,x=FC[0]+Math.cos(a)*r,z=FC[1]+Math.sin(a)*r;if(Math.hypot(x,z)>12.2&&rivD(x,z)[0]>.9&&!onRoad(x,z,.05))tree(x,z,.04+R()*.05)}
'''
o+=seg("const ig=new THREE.IcosahedronGeometry","// آليات")
o+=seg("const CC=new THREE.Color();","function lot(P,c)",b)
o+='''
// أشجار قريبة بتفاصيل أكثر
{const pos=[],nor=[],col=[];const bl=[[0,.1,0,.8],[.55,-.1,.2,.55],[-.5,0,.3,.58],[.1,.05,-.6,.56],[-.15,.55,-.1,.6],[.35,.42,.3,.5],[-.3,-.25,-.4,.5]];for(const[a,c,d,s0]of bl){const g=new THREE.IcosahedronGeometry(1,2),p=g.attributes.position;for(let i=0;i<p.count;i++){V.fromBufferAttribute(p,i);const f=s0*(1+.13*Math.sin(V.x*11+a*9)*Math.sin(V.y*13+c*7)*Math.sin(V.z*12+d*5)+.07*Math.sin(V.x*27)*Math.sin(V.z*25+V.y*23));pos.push(a+V.x*f,c+V.y*f,d+V.z*f);nor.push(V.x,V.y,V.z);const k=.5+.5*cl((c+V.y*f+.8)/2);col.push(k,k,k)}}
const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute(pos,3));g.setAttribute('normal',new THREE.Float32BufferAttribute(nor,3));g.setAttribute('color',new THREE.Float32BufferAttribute(col,3));const m=inst(g,tmt,NT.map(()=>({c:GC[R()*5|0]}))),tk=new THREE.CylinderGeometry(.1,.16,1,8),m2=inst(tk,new THREE.MeshStandardMaterial({color:'#6b4c32',roughness:1}),NT.map(()=>({c:'#fff'})));NT.forEach((q,i)=>{M4.compose(V.set(q.x,q.s*1.35,q.z),QQ.setFromAxisAngle(UP,i*1.7),S.setScalar(q.s));m.setMatrixAt(i,M4);M4.compose(V.set(q.x,q.s*.4,q.z),QQ,S.setScalar(q.s));m2.setMatrixAt(i,M4)})}
sun.shadow.normalBias=.006;
const RE='#ff3b2a',GR='#58c03a';
function frame(P,c,w,d,k=1.6,h=.02){const g=new THREE.Group(),[x,z]=N(P.u,P.v);g.position.set(x,0,z);g.rotation.y=NA;const e=glow(c,k),b=.014;for(const s of[-1,1]){box(g,w+b,b,b,0,h+.02,s*d/2,e);box(g,b,b,d,s*w/2,h+.02,0,e)}sc.add(g);return g}
'''
o+=seg("function col(P,c,w","const cA=col",b)
o+='''
// البيت
const HM={u:0,v:0},HG=new THREE.Group();const winM=new THREE.MeshStandardMaterial({color:'#1d2730',roughness:.15,metalness:.2,emissive:'#ffc46a',emissiveIntensity:0});
{const[x,z]=N(0,0);HG.position.set(x,0,z);HG.rotation.y=NA;const w=(c,r=.85)=>new THREE.MeshStandardMaterial({color:c,roughness:r}),C=w('#e6d9bf'),C2=w('#cdb48b'),ST=w('#b98f5e'),WH=w('#f1ece0'),b=(a,b2,c,x1,y,z1,m)=>{const q=box(HG,a,b2,c,x1,y,z1,m);q.castShadow=q.receiveShadow=true;return q};
 b(.84,.012,.66,0,.022,0,w('#b79a6f'));b(.44,.012,.4,-.04,.03,-.04,w('#b8b2a6'));
 b(.32,.135,.24,-.05,.1,-.08,C);b(.335,.014,.255,-.05,.172,-.08,WH);b(.21,.115,.2,-.095,.234,-.09,C2);b(.226,.013,.216,-.095,.296,-.09,WH);b(.09,.115,.012,.055,.234,-.185,C2);b(.1,.01,.09,.06,.176,.08,WH);for(const s of[-1,1])b(.011,.135,.011,.06+s*.042,.1,.115,WH);
 b(.05,.085,.008,.06,.075,.042,w('#5a3a22',.5));b(.05,.27,.012,-.03,.165,.044,ST);
 for(const [x1,y,sx,sy] of[[-.155,.105,.06,.05],[-.085,.105,.045,.05]])b(sx,sy,.006,x1,y,.043,winM);for(const x1 of[-.155,-.075])b(.045,.05,.006,x1,.24,.013,winM);for(const z1 of[-.14,-.04]){b(.006,.05,.045,.112,.105,z1,winM);}for(const z1 of[-.14,-.05])b(.006,.045,.04,.012,.24,z1,winM);
 // سياج
 for(const [a,c,x1,z1] of[[.72,.012,0,-.29],[.012,.56,-.36,-.01],[.012,.56,.36,-.01],[.4,.012,-.16,.27],[.14,.012,.29,.27]])b(a,.06,c,x1,.055,z1,w('#d9cdb4'));for(const x1 of[.045,.215])b(.02,.085,.02,x1,.065,.27,ST);
 // خزان ماء وسيارة
 const tk=new THREE.Mesh(new THREE.CylinderGeometry(.02,.02,.035,20),w('#b8443a',.5));tk.position.set(.07,.2,-.15);tk.castShadow=true;HG.add(tk);
 const cr=new THREE.Group();cr.position.set(.22,.028,.09);cr.rotation.y=Math.PI/2;HG.add(cr);const p=(a,b2,c,x1,y,m)=>{const q=box(cr,a,b2,c,x1,y,0,m);q.castShadow=true};p(.13,.024,.058,0,.026,w('#eceae4',.3));p(.07,.024,.05,-.006,.05,w('#151a20',.15));for(const sx of[-1,1])for(const sz of[-1,1]){const q=new THREE.Mesh(new THREE.CylinderGeometry(.013,.013,.008,16),w('#111'));q.rotation.x=Math.PI/2;q.position.set(sx*.04,.013,sz*.028);cr.add(q)}
 sc.add(HG)}
const hf=frame(HM,OR,PW,PD,1.7),hr=frame(HM,RE,PW,PD,1.7,.024),cage=col({u:-.05,v:-.06},RE,.43,.2,1.6);
// بيوت الوعد: شفافة
const gh0=new THREE.Group();{const[x,z]=N(0,GV);gh0.position.set(x,0,z);gh0.rotation.y=NA;const m=clear(OR,.34),e=glow(OR,1.3);for(let a=0;a<3;a++)for(const s0 of[-1,1]){const h=.13+.05*((a+s0+4)%3),x1=-.27+a*.27,z1=s0*.17;box(gh0,.19,h,.2,x1,h/2+.03,z1,m);for(const p of[-1,1]){box(gh0,.196,.007,.007,x1,h+.03,z1+p*.1,e);box(gh0,.007,.007,.2,x1+p*.097,h+.03,z1,e)}}sc.add(gh0)}
// ما تنشمل: إطار أحمر وعلامة
const XS=FM.filter(f=>f.k==2&&Math.abs(f.i)<3&&f.j<2).map(f=>{const g=frame(f,RE,PW,PD,1.4);const e=glow(RE,1.25);for(const s of[-1,1]){const q=box(g,.4,.022,.05,0,.06,0,e);q.rotation.y=s*Math.PI/4}g.o=f.o;return g}),GS=FM.filter(f=>f.k==1).map(f=>{const g=frame(f,GR,PW,PD,1.2);g.t0=f.t0;return g});
// حد التصميم الأساسي
const lim=ribbon(ring(12.25,0,6.2831),.16,300,.1,'#000',{flat:1,m:{emissive:'#58d03a',emissiveIntensity:1.25}}),limF=new THREE.Mesh(new THREE.CircleGeometry(12.2,120),clear('#58d03a',.1));limF.rotation.x=-Math.PI/2;limF.position.y=.9;sc.add(limF);
'''
o+=seg("function pin(p,t0","const PN=[")
o+='''
let MP=[0,0];{let m=-1;for(let r=4;r<7.5;r+=.25)for(let a=-.5;a<.5;a+=.05){const x=Math.sin(FA+a)*r,z=Math.cos(FA+a)*r,q=Math.min(rivD(x,z)[0]-1,1)-Math.abs(a)-(onRoad(x,z,.1)?1:0);if(q>m){m=q;MP=[x,z]}}}
const mp=pin(new THREE.Vector3(MP[0],.3,MP[1]),0);
const D=180/Math.PI*FA,n=(u,v)=>N(u,v),k=(t,u,v,y,d,az,el)=>[t,n(u,v)[0],y,n(u,v)[1],d,D+az,el];
const K=[k(0,.0,.0,.12,2.0,-34,13),k(1.6,0,0,.1,2.35,-16,17),k(T.B-.1,0,-.05,.1,2.9,4,22),k(T.B+2.2,0,-.02,.13,2.35,20,24),k(T.C1+.5,-.03,0,.12,1.9,36,20),k(T.C2+.6,0,-.1,.1,2.9,28,30),k(T.E+1.2,0,-.75,.05,6.2,10,38),k(T.E+3.6,0,-1.0,.05,6.6,-14,40),[T.F+.9,MP[0],.5,MP[1],10.5,D-18,34],[T.F+2.0,MP[0],.5,MP[1],10,D-10,34],k(T.G+.9,0,-.1,.05,7.4,6,46),k(T.H1+.8,0,-.05,.1,4.2,14,34),k(T.H1+3.2,0,-.03,.1,3.1,24,28),[T.H2+.9,FC[0]*.5,0,FC[1]*.5,39,D+8,50],[T.H2+2.0,FC[0]*.5,0,FC[1]*.5,40,D+2,50],k(T.H3+.7,0,.3,.05,4.6,-8,34),k(T.J+.2,0,.35,.08,3.9,-20,30),k(T.K+.6,0,.3,.08,3.7,-6,30),k(T.R1-.1,0,-.8,.05,8,8,36),[T.R1+2,FC[0]*.6,0,FC[1]*.6,26,D+18,46],[T.R1+8,FC[0]*.55,0,FC[1]*.55,29,D+26,46]];
'''
o+="for(const k of K)k[4]=Math.log(k[4]);\n"+seg("function key(t,j)","const ov=document")
o+=seg("const ov=document","pp('بعدك بالإيجار'")
o+='''
const at=(u,v,y=0)=>Nv(u,y,v);
pp('أرخص أرض','r',540,262,150,0,-1,T.B-.3);pp('بالموصل؟','s',540,488,66,0,-1,T.B-.3);pp('أغلى غلطة بحياتك!','',540,620,92,0,1.42,T.B-.28,'y',{css:'background:rgba(13,23,33,.92);color:#ffb03a'});
pp('الأرض زراعية؟','gr',540,265,92,0,T.B+.15,T.C2-.25);const no=pp(X+'ما يجوز تمليك الدار','r',540,425,76,0,T.B+1.65,T.C2-.25,'y');pp('هذا موقف القضاء','s',540,560,48,0,T.B+2.3,T.C1-.1);pp('حتى لو ساكن بيها','',540,560,60,0,T.C1+.05,T.C2-.25,'y',{css:'color:#ffb03a'});
pp('زين، أكو حل؟','',540,300,120,0,T.C2+.02,T.E-.1,'y');
pp('قرارات حكومية','s',540,250,54,0,T.E+.15,T.F-.25);pp('<span style="color:#a9d67c">زراعي</span> <svg viewBox="0 0 60 40" width="1.1em" height=".75em" style="vertical-align:-.04em;margin:0 .18em"><path d="M56 20H8M24 5L8 20L24 35" stroke="#fff" stroke-width="7" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg> <span style="color:#ffb03a">سكني</span>','',540,385,112,0,T.E+1.4,T.F-.25,'y');pp('بعض الأراضي، مو كلها','g',540,555,48,0,T.E+1.75,T.F-.25);
pp('بلدية الموصل','g',540,265,92,0,T.F+.05,T.G-.2);pp(OK+'أعلنت فتح التقديم','gr',540,420,80,0,T.F+.85,T.G-.2,'y');
pp('مو كل أرض تنشمل!','r',540,270,86,0,T.G+.1,T.H1-.2,'y');
pp('3 أسئلة قبل الشراء','g',540,250,78,0,T.H1+.3,T.J-.25);
const q3=(n,h,t,e)=>pp(`<b style="display:inline-block;width:1.35em;height:1.35em;line-height:1.3em;border-radius:50%;background:#dc6233;text-align:center;margin-left:.45em;font-size:.86em">${n}</b>${h}`,'',540,395,62,0,t,e,'y');
const h1=T.H1+1.8;q3(1,'جنس الأرض بالسند؟',h1,T.H2-.18);q3(2,'داخل التصميم الأساسي؟',T.H2,T.H3-.15);q3(3,'معاملة التحويل كملت؟',T.H3,T.J-.25);
const ln=w=>`<div style="height:13px;width:${w}%;border-radius:7px;background:rgba(28,40,50,.24);margin-top:17px"></div>`;
pp(`<div style="width:430px;color:#22303b"><div style="font-size:46px;text-align:center">سند الملك</div><div style="height:4px;background:#b88a3e;margin:12px 0 6px"></div>${ln(92)}${ln(74)}<div style="margin:24px 0 6px;font-size:44px;border:6px solid #d8482b;border-radius:14px;padding:6px 16px 16px;text-align:center">الجنس: زراعي؟</div>${ln(84)}${ln(58)}</div>`,'',540,1010,40,0,h1+.25,T.H2-.2,'y',{css:'background:#f6f1e4;padding:24px 34px 34px;border-radius:14px;border:3px solid #d8c9a4'});
pp('داخله','gr',0,0,62,0,T.H2+.55,T.H3-.15,'y',{w:new THREE.Vector3(0,0,1),hy:()=>0,dx:0,dy:-40});pp('خارجه','r',540,1385,62,0,T.H2+1.25,T.H3-.15,'y');
pp(OK+'كملت بالسند','gr',540,560,66,0,T.H3+1.0,T.J-.25,'y');pp(X+'بس وعد','r',540,690,66,0,T.H3+1.6,T.J-.25,'y');
const bub=(who,h,x,y,a,css)=>pp(`<div style="font-size:.56em;font-weight:700;opacity:.8;margin-bottom:.1em">${who}</div>${h}`,'',x,y,84,0,a,T.R1-.35,'y',{css:'text-align:right;padding:18px 44px 32px;'+css});
bub('البايع','هسه تتحول!',640,270,T.J+.45,'background:#eef1f4;color:#17212b;border-radius:44px 44px 8px 44px');bub('إنت','من تتحول، أشتري',470,510,T.K+.05,'background:#3f7d2c;color:#fff;border-radius:44px 44px 44px 8px');
const nt=(h,a,b)=>pp(h,'',540,1530,26,0,a,b,'f',{css:'background:rgba(10,18,26,.55);color:#e8edf0;box-shadow:none;border:0;font-weight:500;padding:6px 20px 9px;border-radius:9px'});nt('معلومة عامة، مو استشارة قانونية. راجع محامي قبل الشراء',T.B+.3,T.E-.1);nt('رسم توضيحي، مو مواقع حقيقية. تأكد من الشروط بالبلدية',T.E+.4,T.J-.25);
'''
o+=seg("pp('عقارات داود'","window.draw=t=>{")
d=seg("window.draw=t=>{")
o+=d[:d.index(" // موجة القطع")]
o+='''
 const pu=.5+.5*Math.sin(t*5),bw=1-ss(T.C2-.1,T.C2+.35,t);hf.visible=t<T.B+1.6||t>T.K;hr.visible=!hf.visible&&t<T.E+1||t>T.G+.2&&t<T.K;
 cage.set(.42*Math.max(0,back((t-T.B-1.65)/.6))*bw);winM.emissiveIntensity=2.2*ss(T.C1,T.C1+.4,t)*(1-ss(T.E,T.E+.6,t));
 for(const f of FM)if(f.k==1){const g=out((t-f.t0)/.5);f.s.visible=f.r.visible=g>.01;f.s.scale.x=f.r.scale.x=Math.max(g,.01)}
 GS.forEach(g=>{const u=ss(g.t0-.25,g.t0,t)*(1-ss(T.H1-.1,T.H1+.2,t));g.visible=u>.02});
 XS.forEach(g=>{const u=back((t-T.G-.35-g.o*.8)/.4)*(1-ss(T.H1,T.H1+.4,t));g.visible=u>.02&&t>T.G+.35+g.o*.8;g.scale.setScalar(Math.max(u,.01))});
 const lu=(t-T.H2-.05)/.9,le=1-ss(T.H3-.2,T.H3+.15,t);lim.visible=limF.visible=lu>0&&le>0;lim.reveal(lu);limF.material.opacity=.13*ss(.6,1.2,lu)*le;
 const gp=ss(T.H3+1.4,T.H3+1.8,t)*(1-ss(T.K+.1,T.K+.5,t));gh0.visible=gp>.02;gh0.scale.y=Math.max(gp*(.93+.07*pu),.01);
 {const u=(t-T.F-.05)/.4,e=1-ss(T.G-.2,T.G+.1,t);mp.visible=u>0&&e>0;mp.position.set(mp.p.x,.12+(1-out(u))*4,mp.p.z);mp.sz=.5*Math.max(e,.001)}
'''
dd=seg(" const tx=key(t,1)"," const gh=ss(T.H2",b).replace("PN.forEach(g=>{if(!g.visible)return;","[mp].forEach(g=>{if(!g.visible)return;").replace("cam.near=d*.12","cam.near=d*.1")
o+=dd+" const gh=ss(T.H3,T.R1,t);\n "+d[d.index("sun.color.set('#ffe6c4')"):d.index(" setText(tc")]
o+=" document.getElementById('dim').style.opacity=ss(T.R1-.4,T.R1+.3,t)*.62;\n"
e=d[d.index(" for(const p of P){const i=(t-p.a)"):]
o+=e.replace("V.y=hgt(V.x,V.z)+1;","V.y=p.hy?.03+p.hy():hgt(V.x,V.z)+1;").replace("y=Math.max(y,790)","y=Math.max(y,560)").replace("y>1480||y<-200","y>1700||y<-300")
open('main.js','w').write(o)
