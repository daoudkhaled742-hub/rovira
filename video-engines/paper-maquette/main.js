import * as THREE from 'three';
const Q=new URLSearchParams(location.search),BR=Q.get('b')||'rovira',W=1080,H=1920;
let sd=7;const R=()=>{sd=(sd*1664525+1013904223)>>>0;return sd/4294967296};
const cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),ss=(a,b,x)=>{x=cl((x-a)/(b-a));return x*x*(3-2*x)},mix=(a,b,k)=>a+(b-a)*k;
const back=x=>{x=cl(x);const c=1.6;return 1+(c+1)*Math.pow(x-1,3)+c*Math.pow(x-1,2)},out=x=>1-Math.pow(1-cl(x),3);
// زمن المشاهد: غيّرها حتى تلحق التعليق الصوتي
export const T={a:0,b:4,c:9.2,d:15.2,e:20.8,f:25.4,g:29,h:36,end:41};
const rn=new THREE.WebGLRenderer({antialias:true,preserveDrawingBuffer:true});rn.setSize(W,H);rn.shadowMap.enabled=true;rn.shadowMap.type=THREE.PCFSoftShadowMap;
rn.toneMapping=THREE.NeutralToneMapping;rn.toneMappingExposure=1.0;document.body.prepend(rn.domElement);
const sc=new THREE.Scene();sc.background=new THREE.Color('#12463f');const cam=new THREE.PerspectiveCamera(32,W/H,.3,600);
sc.add(new THREE.HemisphereLight('#eaf3ff','#c9a883',1.55));
// ضوء شباك
function gobo(){const c=document.createElement('canvas');c.width=c.height=1024;const g=c.getContext('2d');g.fillStyle='#8f8a86';g.fillRect(0,0,1024,1024);g.filter='blur(9px)';g.fillStyle='#fff';
 for(let i=0;i<3;i++)for(let j=0;j<4;j++)g.fillRect(70+i*305,60+j*232,275,205);const t=new THREE.CanvasTexture(c);t.colorSpace=THREE.SRGBColorSpace;return t}
const sun=new THREE.SpotLight('#ffe9cc',1,0,.36,.3,0);sun.intensity=3.5;sun.map=gobo();sun.castShadow=true;sun.shadow.mapSize.set(4096,4096);sun.shadow.bias=-.0004;sun.shadow.normalBias=.04;sun.shadow.radius=2.2;sc.add(sun,sun.target);
// قماش الطاولة
function mat(){const c=document.createElement('canvas');c.width=c.height=1024;const g=c.getContext('2d');g.fillStyle='#12564c';g.fillRect(0,0,1024,1024);for(let i=0;i<=32;i++){g.strokeStyle=i%4?'rgba(230,245,225,.13)':'rgba(235,245,225,.42)';g.lineWidth=i%4?1:2.5;g.beginPath();g.moveTo(i*32,0);g.lineTo(i*32,1024);g.moveTo(0,i*32);g.lineTo(1024,i*32);g.stroke()}
 const t=new THREE.CanvasTexture(c);t.wrapS=t.wrapT=THREE.RepeatWrapping;t.repeat.set(9,9);t.anisotropy=8;t.colorSpace=THREE.SRGBColorSpace;return t}
const tb=new THREE.Mesh(new THREE.PlaneGeometry(420,420),new THREE.MeshStandardMaterial({map:mat(),roughness:.85}));tb.rotation.x=-Math.PI/2;tb.position.y=-3;tb.receiveShadow=true;sc.add(tb);
// تضاريس بطبقات كارتون
const RIV=[[17,56],[8,50],[-1,45.5],[-9,41],[-14,36.6],[-19,30],[-26,25.5],[-29,17],[-32,9],[-37,2],[-41,-4.5],[-44,-11],[-50,-20],[-56,-30]];
const mk=(a,y=0)=>new THREE.CatmullRomCurve3(a.map(p=>new THREE.Vector3(p[0],y,-p[1])),false,'centripetal');
const rivC=mk(RIV),rivP=rivC.getSpacedPoints(260);
const ns=(x,z)=>Math.sin(x*.19+1.3)*Math.cos(z*.16)+.55*Math.sin(x*.37+z*.29)+.35*Math.cos(z*.61-x*.22);
const ST=.55;function raw(x,z){const n=-z,d=x*.5+n*.866;let h=ss(13,46,d)*6.2+ns(x,z)*.75*ss(18,28,Math.hypot(x,z))+.1;
 h*=ss(16.6,23,Math.hypot(x,z));let m=99;for(let i=0;i<rivP.length;i+=3){const a=rivP[i].x-x,b=rivP[i].z-z;m=Math.min(m,a*a+b*b)}return h*ss(1.5,7,Math.sqrt(m))}
const hgt=(x,z)=>Math.max(0,Math.floor(raw(x,z)/ST))*ST;
const SZ=122;{const n=244,g=SZ/n,F=new Float32Array((n+1)*(n+1));for(let j=0;j<=n;j++)for(let i=0;i<=n;i++)F[j*(n+1)+i]=(i%n&&j%n)?raw(i*g-SZ/2,j*g-SZ/2):-1;const f=(i,j)=>F[j*(n+1)+i];
 const base=new THREE.Mesh(new THREE.PlaneGeometry(SZ,SZ),new THREE.MeshStandardMaterial({color:'#efe6d2',roughness:1}));base.rotation.x=-Math.PI/2;base.receiveShadow=true;sc.add(base);
 for(let L=1;L<16;L++){const iso=L*ST,nx=new Map();const pt=(i,j,e)=>{let a,b,x,y,k;if(e==0){a=f(i,j);b=f(i+1,j);k=(iso-a)/(b-a);x=i+k;y=j;k='h'+i+'_'+j}else if(e==1){a=f(i+1,j);b=f(i+1,j+1);k=(iso-a)/(b-a);x=i+1;y=j+k;k='v'+(i+1)+'_'+j}else if(e==2){a=f(i,j+1);b=f(i+1,j+1);k=(iso-a)/(b-a);x=i+k;y=j+1;k='h'+i+'_'+(j+1)}else{a=f(i,j);b=f(i,j+1);k=(iso-a)/(b-a);x=i;y=j+k;k='v'+i+'_'+j}return{k,x:x*g-SZ/2,y:y*g-SZ/2}};
  const TB={1:[[3,0]],2:[[0,1]],3:[[3,1]],4:[[1,2]],5:[[3,0],[1,2]],6:[[0,2]],7:[[3,2]],8:[[2,3]],9:[[2,0]],10:[[0,1],[2,3]],11:[[2,1]],12:[[1,3]],13:[[1,0]],14:[[0,3]]};
  for(let j=0;j<n;j++)for(let i=0;i<n;i++){const c=(f(i,j)>iso)|(f(i+1,j)>iso)<<1|(f(i+1,j+1)>iso)<<2|(f(i,j+1)>iso)<<3;for(const[p,q]of TB[c]||[]){const P=pt(i,j,p);nx.set(P.k,[P,pt(i,j,q).k])}}
  const loops=[];while(nx.size){let k=nx.keys().next().value;const l=[];while(nx.has(k)){const[P,q]=nx.get(k);nx.delete(k);l.push(new THREE.Vector2(P.x,-P.y));k=q}if(l.length>14)loops.push(l)}
  if(!loops.length)break;const area=THREE.ShapeUtils.area,big=loops.reduce((a,b)=>Math.abs(area(a))>Math.abs(area(b))?a:b),sg=Math.sign(area(big));const inside=(p,l)=>{let c=0;for(let i=0,j=l.length-1;i<l.length;j=i++)if((l[i].y>p.y)!=(l[j].y>p.y)&&p.x<(l[j].x-l[i].x)*(p.y-l[i].y)/(l[j].y-l[i].y)+l[i].x)c^=1;return c};
  const shp=loops.filter(l=>Math.sign(area(l))==sg).map(l=>{const s=new THREE.Shape(l);s.l=l;return s});for(const l of loops)if(Math.sign(area(l))!=sg){const c=shp.filter(s=>inside(l[0],s.l)).sort((a,b)=>Math.abs(area(a.l))-Math.abs(area(b.l)))[0];if(c)c.holes.push(new THREE.Path(l))}
  const G=new THREE.ExtrudeGeometry(shp,{depth:ST,bevelEnabled:false});const top=new THREE.MeshStandardMaterial({color:new THREE.Color('#ece1ca').lerp(new THREE.Color('#fbf6ea'),L/11),roughness:1}),sd2=new THREE.MeshStandardMaterial({color:'#b98656',roughness:1});const m=new THREE.Mesh(G,[top,sd2]);m.rotation.x=-Math.PI/2;m.position.y=(L-1)*ST;m.castShadow=m.receiveShadow=true;sc.add(m)}}
const bs=new THREE.Mesh(new THREE.BoxGeometry(SZ,2.9,SZ),new THREE.MeshStandardMaterial({color:'#a8794c',roughness:1}));bs.position.y=-1.48;bs.castShadow=bs.receiveShadow=true;sc.add(bs);
// شريط على منحنى
function ribbon(c,w,n,y,col,o={}){const v=[],ix=[],uv=[];const L=c.getLength();for(let i=0;i<=n;i++){const p=c.getPointAt(i/n),t=c.getTangentAt(i/n),x=-t.z,z=t.x,l=Math.hypot(x,z);for(const s of[-1,1]){const a=p.x+x/l*w/2*s,b=p.z+z/l*w/2*s;v.push(a,(o.flat?0:hgt(p.x,p.z))+y,b);uv.push(s/2+.5,i/n*L)}if(i<n){const k=i*2;ix.push(k,k+1,k+2,k+1,k+3,k+2)}}
 const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute(v,3));g.setAttribute('uv',new THREE.Float32BufferAttribute(uv,2));g.setIndex(ix);g.computeVertexNormals();const m=new THREE.Mesh(g,new THREE.MeshStandardMaterial({color:col,roughness:.9,side:2,...o.m}));m.receiveShadow=true;m.reveal=k=>g.setDrawRange(0,Math.floor(cl(k)*n)*6);sc.add(m);return m}
const river=ribbon(rivC,1.9,300,.07,'#2f9fb8',{flat:1,m:{roughness:.18,metalness:.05,emissive:'#0b5c72',emissiveIntensity:.35}});
const circ=(r,a0=Math.PI*.5)=>{const c=new THREE.Curve();c.getPoint=(t,o=new THREE.Vector3())=>o.set(Math.cos(a0+t*6.28318)*r,0,-Math.sin(a0+t*6.28318)*r);c.arcLengthDivisions=400;return c};
function roadTex(){const c=document.createElement('canvas');c.width=128;c.height=128;const g=c.getContext('2d');g.fillStyle='#34393a';g.fillRect(0,0,128,128);g.fillStyle='#f3ead6';g.fillRect(5,0,5,128);g.fillRect(118,0,5,128);g.fillStyle='#e8a64a';g.fillRect(60,0,8,128);g.fillStyle='#f3ead6';g.fillRect(33,0,4,64);g.fillRect(91,0,4,64);const t=new THREE.CanvasTexture(c);t.wrapT=THREE.RepeatWrapping;t.colorSpace=THREE.SRGBColorSpace;t.anisotropy=8;return t}
const rt=roadTex();const r150=ribbon(circ(10.3),.95,360,.12,'#fff',{flat:1,m:{map:rt}}),r200=ribbon(circ(14.9),1.25,360,.12,'#fff',{m:{map:rt}});
for(const r of[1.25,2.3,4,6,8.05])ribbon(circ(r),.13,200,.02,'#b98f5f',{flat:1});
const belt=ribbon(circ(12.55),2.35,360,.07,'#7d9a55',{flat:1});
// مباني
const vg=new THREE.BoxGeometry(1,1,1);vg.translate(0,.5,0);{const p=vg.attributes.position,c=[];for(let i=0;i<p.count;i++){const k=p.getY(i)>.5?1:.66;c.push(k,k*.97,k*.93)}vg.setAttribute('color',new THREE.Float32BufferAttribute(c,3))}
function sh(){const c=document.createElement('canvas');c.width=c.height=64;const g=c.getContext('2d');g.filter='blur(7px)';g.fillStyle='rgba(60,38,20,.75)';g.fillRect(16,16,32,32);return new THREE.CanvasTexture(c)}
const M4=new THREE.Matrix4(),QQ=new THREE.Quaternion(),V=new THREE.Vector3(),S=new THREE.Vector3(),UP=new THREE.Vector3(0,1,0);
function inst(g,m,L){const o=new THREE.InstancedMesh(g,m,L.length);o.frustumCulled=false;o.castShadow=o.receiveShadow=true;L.forEach((b,i)=>o.setColorAt(i,new THREE.Color(b.c)));sc.add(o);return o}
const B=[],PAL=['#f7f2e8','#f1eadc','#fbf8f1','#e9dfcc','#f4eee2'];
const add=(x,z,w,d,h,a,o={})=>B.push({x,z,w,d,h,a,y:hgt(x,z),c:PAL[R()*5|0],t0:-9,...o});
const RR=[1.25,2.3,4,6,8.05];
for(let r=.95;r<9.3;r+=.335){if(RR.some(q=>Math.abs(q-r)<.16))continue;const n=Math.round(6.283*r/.37);for(let i=0;i<n;i++){const a=i/n*6.283+r*.13;const rad=Math.abs(((a/6.283*12)%1+1)%1-.5)*6.283/12*r;if(rad<.12||R()<.07)continue;const x=Math.cos(a)*r,z=Math.sin(a)*r;
 if(Math.hypot(x+3,z+1.6)<.75)continue;const tw=Math.hypot(x+4.6,z+2.2)<1.5&&R()<.42,mid=R()<.07;const g=r>6.1;add(x,z,.2+R()*.1,.2+R()*.09,tw?.8+R()*1.1:mid?.5+R()*.4:.13+R()*.2,-a,{t0:g?T.b+1.1+(r-6)*.55+R()*.5:-9,c:tw&&R()<.3?'#d9b98c':PAL[R()*5|0]})}}
for(let i=0;i<70;i++){const a=R()*6.28,r=Math.sqrt(R())*.5;add(Math.cos(a)*r*1.15,Math.sin(a)*r,.1,.1,.09+R()*.07,R()*3,{y:.42,c:'#e39a6c'})}
const cit=new THREE.Mesh(new THREE.CylinderGeometry(.62,.86,.42,40),new THREE.MeshStandardMaterial({color:'#c2532d',roughness:1}));cit.scale.x=1.15;cit.position.y=.21;cit.castShadow=cit.receiveShadow=true;sc.add(cit);
const pk=new THREE.Mesh(new THREE.BoxGeometry(1.15,.05,1),new THREE.MeshStandardMaterial({color:'#7d9a55',roughness:1}));pk.position.set(-3,.03,-1.6);sc.add(pk);
const DU=mk([[-5.8,3.6],[-10,7.5],[-14.5,10.5],[-20,13.5],[-26,17],[-34,21]]),PI=mk([[4,5.6],[7,10],[10,13.6],[13,16.6],[17.5,21],[21,26],[27,31]]);
const PLOT=new THREE.Vector3(-17.2,0,-8.6);
function along(c,n,t0,du,spr){for(let i=0;i<n;i++){const k=R()*.93+.03,p=c.getPointAt(k),t=c.getTangentAt(k),s=(R()<.5?-1:1)*(.7+Math.pow(R(),1.5)*spr);const x=p.x-t.z*s,z=p.z+t.x*s,r=Math.hypot(x,z);if(r<15.8||Math.hypot(x-PLOT.x,z-PLOT.z)<2||rivP.some(q=>Math.hypot(q.x-x,q.z-z)<1.7))continue;add(x,z,.26+R()*.14,.26+R()*.12,R()<.1?.8+R()*.6:.2+R()*.32,Math.atan2(-t.z,t.x),{t0:t0+k*du+Math.abs(s)*.12+.1})}}
along(DU,620,T.c+.5,2.2,2.6);along(PI,360,T.c+3.6,1.8,2.1);
const bm=inst(vg,new THREE.MeshStandardMaterial({vertexColors:true,roughness:.95}),B);
const sg=new THREE.PlaneGeometry(2.6,2.6);sg.rotateX(-Math.PI/2);const sm=new THREE.InstancedMesh(sg,new THREE.MeshBasicMaterial({map:sh(),transparent:true,depthWrite:false,polygonOffset:true,polygonOffsetFactor:-2}),B.length);sm.frustumCulled=false;sc.add(sm);
// أشجار إسفنج
const TR=[];for(let i=0;i<2300;i++){const k=R(),a=Math.PI/2+k*6.28318,r=11.5+R()*2.1;TR.push({x:Math.cos(a)*r,z:-Math.sin(a)*r,s:.17+R()*.16,k,c:['#6f8f4e','#87a65a','#5b7c44','#9db56a'][R()*4|0]})}
for(let i=0;i<34;i++)TR.push({x:-3+(R()-.5),z:-1.6+(R()-.5)*.85,s:.09+R()*.05,k:-9,c:'#6f8f4e'});
const ig=new THREE.IcosahedronGeometry(1,1);{const p=ig.attributes.position;for(let i=0;i<p.count;i++){const f=1+.14*Math.sin(p.getX(i)*9+p.getY(i)*7+p.getZ(i)*11);p.setXYZ(i,p.getX(i)*f,p.getY(i)*f,p.getZ(i)*f)}ig.computeVertexNormals()}
const tm=inst(ig,new THREE.MeshStandardMaterial({roughness:1}),TR);
// سيارات
const CR=[];for(let i=0;i<96;i++)CR.push({r:(i%2?10.3:14.9)+(R()<.5?-1:1)*(i%2?.25:.33),k:R(),v:(.011+R()*.006),c:['#c2532d','#fbf7ee','#2f9fb8','#e8a64a','#12463f'][R()*5|0]});
const cg=new THREE.BoxGeometry(.3,.13,.15);cg.translate(0,.2,0);const cm=inst(cg,new THREE.MeshStandardMaterial({roughness:.5}),CR);
// سكة وقطار
const RT=9.45,rail=new THREE.Group();sc.add(rail);const rl=[-.13,.13].map(o=>ribbon(circ(RT+o),.045,360,.13,'#5d5148',{flat:1}));
const SL=[];for(let i=0;i<300;i++)SL.push({k:i/300,c:'#8a5a34'});const slm=inst(new THREE.BoxGeometry(.46,.05,.08),new THREE.MeshStandardMaterial({roughness:1}),SL);
const tr=[];for(let i=0;i<6;i++){const g=new THREE.Group();const b=new THREE.Mesh(new THREE.BoxGeometry(.92,.36,.34),new THREE.MeshStandardMaterial({color:'#c2532d',roughness:.45}));b.position.y=.36;const w=new THREE.Mesh(new THREE.BoxGeometry(.8,.12,.35),new THREE.MeshStandardMaterial({color:'#17302d',roughness:.2}));w.position.y=.42;const rf=new THREE.Mesh(new THREE.BoxGeometry(.9,.05,.3),new THREE.MeshStandardMaterial({color:'#fbf7ee'}));rf.position.y=.56;[b,w,rf].forEach(m=>{m.castShadow=true;g.add(m)});sc.add(g);tr.push(g)}
// خيط ودبابيس
function thread(c){const pts=c.getSpacedPoints(90).map((p,i)=>new THREE.Vector3(p.x,hgt(p.x,p.z)+.95-.3*Math.sin(i/90*Math.PI*3)**2,p.z));for(let k=0;k<8;k++)for(let i=1;i<90;i++)pts[i].y=(pts[i-1].y+pts[i].y*2+pts[i+1].y)/4;const cc=new THREE.CatmullRomCurve3(pts),g=new THREE.TubeGeometry(cc,360,.17,8);const m=new THREE.Mesh(g,new THREE.MeshStandardMaterial({color:'#cf3f22',roughness:.7}));m.castShadow=true;sc.add(m);m.reveal=k=>g.setDrawRange(0,Math.floor(cl(k)*360)*48);m.c=cc;return m}
const th1=thread(DU),th2=thread(PI);
function pin(p,t0,col='#cf3f22',s=1){const g=new THREE.Group();const n=new THREE.Mesh(new THREE.CylinderGeometry(.06,.03,2.4,8),new THREE.MeshStandardMaterial({color:'#d8d8d4',metalness:.4,roughness:.3}));n.position.y=1.2;const h=new THREE.Mesh(new THREE.SphereGeometry(.62,24,16),new THREE.MeshStandardMaterial({color:col,roughness:.22}));h.position.y=2.6;[n,h].forEach(m=>{m.castShadow=true;g.add(m)});g.p=p;g.t0=t0;g.s=s;sc.add(g);return g}
const e1=DU.getPointAt(.97),e2=PI.getPointAt(.75),PN=[pin(DU.getPointAt(0),T.c+.1),pin(e1,T.c+2.6),pin(PI.getPointAt(0),T.c+3.3),pin(e2,T.c+5)];
// قطعة الأرض
const plot=new THREE.Group();const ps=new THREE.Mesh(new THREE.BoxGeometry(2,.22,1.5),new THREE.MeshStandardMaterial({color:'#e08a5c',roughness:1}));ps.castShadow=ps.receiveShadow=true;plot.add(ps);const fr=[[0,.77,2.2,.1],[0,-.77,2.2,.1],[1.05,0,.1,1.6],[-1.05,0,.1,1.6]].map(f=>{const m=new THREE.Mesh(new THREE.BoxGeometry(f[2],.34,f[3]),new THREE.MeshStandardMaterial({color:'#c2532d'}));m.position.set(f[0],.08,f[1]);m.castShadow=true;plot.add(m)});plot.rotation.y=.55;sc.add(plot);
const hp=plot.clone();hp.rotation.y=.1;hp.scale.setScalar(.36);sc.add(hp);const HP=new THREE.Vector3(3.75,0,3.3);
for(let i=B.length;i--;)if(Math.hypot(B[i].x-HP.x,B[i].z-HP.z)<.56)B[i].h=0;
// كاميرا: زمن، هدف، مسافة، دوران، ارتفاع
const K=[[0,3.75,.25,3.1,4.6,42,27],[1.7,3.7,.2,3,6,28,31],[4,1,0,.5,30,14,46],[6.8,0,0,0,47,2,54],[9.2,-5,0,-2,54,26,52],[11.9,-15.5,0,-10.5,64,54,44],[14.4,8.5,0,-12,62,-30,46],[16.4,3,0,-6,54,-8,46],[18.6,0,0,1.5,46,18,38],[21.2,0,0,1.5,50,58,42],[22.8,5,0,8,24,64,27],[26.6,7.4,0,5.8,20,40,25],[28.2,2,.3,8,13,22,24],[31.2,-6.6,.3,4.6,12.5,-28,26],[33.4,-17.2,.2,-8.2,13,-14,38],[38.4,-17.2,.2,-8.0,11.5,10,44],[40.6,-3,0,-3,60,8,54],[45,-3,0,-3,66,14,56]];
const KM=[[0,0],[14.4,14.4],[16.4,15.2],[22,20.8],[27.4,25.4],[32,29],[39,36],[45,42]];for(const k of K){const i=Math.max(1,KM.findIndex(q=>q[0]>=k[0])),a=KM[i-1],b=KM[i];k[0]=a[1]+(k[0]-a[0])*(b[1]-a[1])/(b[0]-a[0])}
function key(t,j){let i=0;while(i<K.length-2&&t>K[i+1][0])i++;const a=K[i],b=K[i+1],h=b[0]-a[0],u=cl((t-a[0])/h);const sl=n=>n<=0||n>=K.length-1?0:(()=>{const d0=(K[n][j]-K[n-1][j])/(K[n][0]-K[n-1][0]),d1=(K[n+1][j]-K[n][j])/(K[n+1][0]-K[n][0]);return d0*d1<=0?0:2*d0*d1/(d0+d1)})();const m0=sl(i)*h,m1=sl(i+1)*h,u2=u*u,u3=u2*u;return(2*u3-3*u2+1)*a[j]+(u3-2*u2+u)*m0+(-2*u3+3*u2)*b[j]+(u3-u2)*m1}
// ===== طبقة الورق =====
const ov=document.getElementById('ov');ov.innerHTML='<div class="ts" id="t1"></div><div class="ts" id="t2"></div><div id="vg"></div><div id="dim"></div>';const P=[];
// txt, class, x(مركز), y, حجم, دوران, دخول, خروج, اتجاه
function pp(h,c,x,y,s,r,a,b,d='x',o={}){const e=document.createElement('div');e.className='p '+c;e.innerHTML=h;e.style.fontSize=s+'px';ov.appendChild(e);const q={e,x,y,r,a,b,d,...o};P.push(q);return q}
pp('عندك أرض بأربيل؟','r',540,330,92,-2,-1,T.b-.35,'x');pp('شوف المدينة وين رايحة','',540,500,62,1.2,1.5,T.b-.25,'x');
pp('المخطط الجديد لأربيل','g',540,270,60,-1.2,T.b+.1,T.c-.3);const yr=pp('<span class="n">2026</span>','',540,385,190,1,T.b+.4,T.c-.2,'y');pp('تصادق عليه بأيلول 2026','r s',540,1400,46,-1.5,T.b+2.2,T.c-.25);
pp('التوسع الرئيسي على محورين','g',540,270,58,-1,T.c+.1,T.d-.3);
pp('محور دهوك','r',0,0,62,-2,T.c+1.1,T.c+3.3,'y',{w:DU.getPointAt(.42),dy:0,dx:250});pp('محور بيرمام','r',0,0,62,2,T.c+4.2,T.d-.3,'y',{w:PI.getPointAt(.25),dy:0,dx:-260});pp('الزاب الكبير','s',0,0,38,-3,T.c+2,T.c+3.7,'x',{w:new THREE.Vector3(-29.6,0,-16.5),dy:20,dx:-190,css:'background:#1f8299;color:#f4fbf8'});

const tc=pp('<span class="n">0</span>','',540,270,128,-1.2,T.d+.1,T.e-.3,'y');pp('شجرة بالحزام الأخضر','gr',540,462,60,1.2,T.d+.6,T.e-.25);pp('عرضه يوصل 2 كيلومتر','s',540,1400,48,-1.4,T.d+2.6,T.e-.3);
pp('طريقين حلقيين جداد','g',540,270,70,-1.2,T.e+.1,T.f-.3);pp('شارع <span class="n">150</span>','r',760,440,74,2,T.e+1,T.f-.3);pp('شارع <span class="n">200</span>','',330,440,74,-2,T.e+2,T.f-.25);
pp('ومسار قطار','r',540,270,88,-1.6,T.f+.1,T.g-.3);pp('يلف المدينة كلها','',540,440,64,1.2,T.f+.9,T.g-.25);
pp('بس انتبه لأرضك','g',540,250,70,-1.2,T.g+.1,T.h-.2);pp('أقل من <span class="n">200</span> متر مربع','r',540,385,72,1.2,T.g+1,T.h-.2);pp('ممنوع تبني عليها بيت','s',540,545,50,-1,T.g+1.8,T.h-.2);
pp('السند باسم منو؟','s',540,1160,50,-1.6,T.g+3.3,T.h-.2);pp('جنسها سكني لو زراعي؟','s k',540,1272,50,1.2,T.g+4,T.h-.2);pp('داخل المخطط لو خارجه؟','s',540,1384,50,-1,T.g+4.7,T.h-.2);
let NC;const note=pp('المواقع والمسارات رسم توضيحي','',540,1530,25,0,T.b+.6,T.g-.3,'f',{css:NC='background:rgba(18,70,63,.72);color:#f6efdf;box-shadow:none;font-weight:500;padding:6px 20px 9px'});
pp('المصدر: مديرية التخطيط العمراني بأربيل','',540,1530,27,0,T.g+1,T.h-.3,'f',{css:NC});if(BR=='rovira'){pp('<img src="logo0.png" style="width:640px;display:block">','',540,520,10,-1,T.h+.5,99,'y',{css:'padding:44px 60px;background:#fff'});pp('تابع روڤيرا','r',540,1090,88,-1.4,T.h+1.3,99);pp('لأن التفاصيل تصنع الفرق','',540,1262,56,1,T.h+1.9,99)}
else{pp('عقارات داود','',540,640,128,-1,T.h+.5,99,'y',{css:'padding:50px 60px 66px'});pp('تابعنا','r',540,935,78,-1.4,T.h+1.3,99);pp('العقار رؤية، والاختيار حكاية','g',540,1090,54,1,T.h+1.9,99)}
for(const p of P)if(p.css)p.e.style.cssText+=p.css;
function setText(q,s){if(q.s!==s){q.s=s;q.e.firstChild.textContent=s}}
const TL=(await (await fetch('tl.json')).json())[BR].A;export function warp(t){const n=TL.length;let i=0;while(i<n-2&&t>TL[i+1][0])i++;const h=k=>TL[k+1][0]-TL[k][0],d=k=>(TL[k+1][1]-TL[k][1])/h(k),sl=k=>k<=0?d(0):k>=n-1?d(n-2):2*d(k-1)*d(k)/(d(k-1)+d(k));const H=h(i),u=cl((t-TL[i][0])/H),u2=u*u,u3=u2*u;return(2*u3-3*u2+1)*TL[i][1]+(u3-2*u2+u)*H*sl(i)+(3*u2-2*u3)*TL[i+1][1]+(u3-u2)*H*sl(i+1)}
window.draw=rt=>{const t=warp(rt);
 B.forEach((b,i)=>{const k=b.t0<0?1:back((t-b.t0)/.55),g=Math.max(k,0)*(b.h?1:0);QQ.setFromAxisAngle(UP,b.a);M4.compose(V.set(b.x,b.y,b.z),QQ,S.set(b.w*Math.min(g*1.6,1),Math.max(b.h*g,.0001),b.d*Math.min(g*1.6,1)));bm.setMatrixAt(i,M4);M4.compose(V.set(b.x,b.y+.03,b.z),QQ,S.set(b.w*cl(g),1,b.d*cl(g)));sm.setMatrixAt(i,M4)});bm.instanceMatrix.needsUpdate=sm.instanceMatrix.needsUpdate=true;
 const bk=ss(T.d+.2,T.d+3.4,t)*1.06;belt.reveal(bk);TR.forEach((q,i)=>{const g=q.k<0?1:Math.max(0,back((bk-q.k)/.09));M4.compose(V.set(q.x,q.s*.8*g+.05,q.z),QQ.setFromAxisAngle(UP,i),S.setScalar(Math.max(q.s*g,.0001)));tm.setMatrixAt(i,M4)});tm.instanceMatrix.needsUpdate=true;
 const k1=ss(T.e+.1,T.e+2,t),k2=ss(T.e+1.1,T.e+3.2,t);r150.reveal(k1);r200.reveal(k2);
 CR.forEach((q,i)=>{const k=(q.k+q.v*(q.r%1>.5||q.r<10.3?1:-1)*(t-T.e)*.55+10)%1,a=Math.PI/2+k*6.28318,on=(i%2?k1:k2)>k+.01?1:.0001;M4.compose(V.set(Math.cos(a)*q.r,(i%2?0:hgt(Math.cos(a)*q.r,-Math.sin(a)*q.r)),-Math.sin(a)*q.r),QQ.setFromAxisAngle(UP,a+Math.PI/2),S.setScalar(on));cm.setMatrixAt(i,M4)});cm.instanceMatrix.needsUpdate=true;
 const rk=ss(T.f-1.6,T.f+1,t);rl.forEach(r=>r.reveal(rk));SL.forEach((q,i)=>{const a=Math.PI/2+q.k*6.28318;M4.compose(V.set(Math.cos(a)*RT,.07,-Math.sin(a)*RT),QQ.setFromAxisAngle(UP,a),S.setScalar(rk>q.k?1:.0001));slm.setMatrixAt(i,M4)});slm.instanceMatrix.needsUpdate=true;
 // القطار يمشي قدام الكاميرا
 const hd=mix(5.05,3.62,(t-T.f)/(T.g-T.f));tr.forEach((g,i)=>{const a=hd+i*.104;g.visible=t>T.f-.8&&rk>.75;g.position.set(Math.cos(a)*RT,.0,-Math.sin(a)*RT);g.rotation.y=a+Math.PI/2});
 river.reveal(ss(T.c+.7,T.c+2.4,t));th1.reveal(ss(T.c+.4,T.c+2.7,t));th2.reveal(ss(T.c+3.5,T.c+5.1,t));th1.visible=th2.visible=t>T.c;
 PN.forEach(g=>{const u=(t-g.t0)/.35;g.visible=u>0;const w=u>1?Math.sin((u-1)*7)*Math.exp(-(u-1)*1.6)*.12:0;g.position.set(g.p.x,hgt(g.p.x,g.p.z)+(1-out(u))*9,g.p.z);g.rotation.z=w;g.rotation.x=.1});
 const pu=t<T.g?.0001:back((t-T.g-.5)/.6);plot.visible=t>T.g+.5;plot.position.set(PLOT.x,.12+(1-cl((t-T.g-.5)/.45))*3+hgt(PLOT.x,PLOT.z)+.25*(1+Math.sin(t*2.6))*ss(T.g+2,T.g+3,t),PLOT.z);plot.scale.setScalar(Math.max(pu,.001)*1.15);
 hp.visible=t<T.b;hp.position.set(HP.x,.1+.13*(1+Math.sin(t*4.5)),HP.z);
 const tx=key(t,1),ty=key(t,2),tz=key(t,3),d=key(t,4),az=(key(t,5)+Math.sin(t*.7)*.6)*Math.PI/180,el=key(t,6)*Math.PI/180;cam.position.set(tx+Math.sin(az)*Math.cos(el)*d,ty+Math.sin(el)*d,tz+Math.cos(az)*Math.cos(el)*d);cam.lookAt(tx,ty,tz);cam.near=d*.12;cam.updateProjectionMatrix();cam.updateMatrixWorld();
 // الشمس تتبع الهدف وتدور ببطء
 const sr=cl(d*.62,6,42),sa=3.62+t*.012;sun.target.position.set(tx,0,tz);sun.position.set(tx+Math.cos(sa)*sr*2.5,sr*2.35,tz-Math.sin(sa)*sr*2.5);sun.shadow.camera.near=sr*1;sun.shadow.camera.far=sr*6.5;sun.shadow.normalBias=sr*.0012;sun.target.updateMatrixWorld();
 rn.render(sc,cam);
 setText(yr,String(Math.round(mix(2026,2050,ss(T.b+1,T.b+3.4,t)))));setText(tc,Math.round(7e6*out((t-T.d-.3)/2.9)).toLocaleString('en-US'));
 document.getElementById('dim').style.opacity=ss(T.h,T.h+.7,t)*.62;
 for(const p of P){const i=(t-p.a)/.42,o=(t-p.b)/.25;if(i<=0||o>=1){p.e.style.opacity=0;continue}const k=back(i),u=cl(o);let x=p.x,y=p.y;if(p.w){V.copy(p.w);V.y=hgt(V.x,V.z)+1;V.project(cam);x=(V.x*.5+.5)*W+p.dx;y=(-V.y*.5+.5)*H+p.dy;const hw=p.e.offsetWidth/2;p.off=y>1480||y<300;x=cl(x,hw+50,W-hw-50);y=Math.max(y,430)}
  const w=p.e.offsetWidth;let tr='';if(p.d=='x'){const sgn=p.r<0?1:-1;tr=`translate(${x-w/2+sgn*(1-k)*900-sgn*u*u*1000}px,${y+Math.sin(t*1.3+p.x)*3}px) rotate(${p.r+sgn*(1-cl(i))*9}deg)`}else if(p.d=='y')tr=`translate(${x-w/2}px,${y+Math.sin(t*1.2)*3-u*u*300}px) rotate(${p.r}deg) scale(${mix(1.55,1,out(i))})`;else tr=`translate(${x-w/2}px,${y}px)`;
  p.e.style.left=p.e.style.top=0;p.e.style.transform=tr;p.e.style.opacity=cl(i*3)*(1-u*u)*(p.w?(p.off?0:1):1)}
};
await Promise.all([500,700,900].flatMap(w=>[document.fonts.load(w+' 20px A','أب'),document.fonts.load(w+' 20px A','12')]));await Promise.all([...document.images].map(i=>i.decode()));window.draw(0);window.ready=1;
