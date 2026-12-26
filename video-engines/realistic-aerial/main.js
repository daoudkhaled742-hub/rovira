import * as THREE from 'three';
const Q=new URLSearchParams(location.search),BR=Q.get('b')||'rovira',W=1080,H=1920;
let sd=7;const R=()=>{sd=(sd*1664525+1013904223)>>>0;return sd/4294967296};
const cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),ss=(a,b,x)=>{x=cl((x-a)/(b-a));return x*x*(3-2*x)},mix=(a,b,k)=>a+(b-a)*k;
const back=x=>{x=cl(x);const c=1.6;return 1+(c+1)*Math.pow(x-1,3)+c*Math.pow(x-1,2)},out=x=>1-Math.pow(1-cl(x),3);
// زمن المشاهد: غيّرها حتى تلحق التعليق الصوتي
export const T={a:0,b:4,c:9.2,d:15.2,e:20.8,f:25.4,g:29,h:36,end:41};
const rn=new THREE.WebGLRenderer({antialias:true,preserveDrawingBuffer:true});rn.setSize(W,H);rn.shadowMap.enabled=true;rn.shadowMap.type=THREE.PCFSoftShadowMap;
rn.toneMapping=THREE.NoToneMapping;const NOISE=`float h21(vec2 p){vec3 q=fract(vec3(p.xyx)*.1031);q+=dot(q,q.yzx+33.33);return fract((q.x+q.y)*q.z);}
float vn(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h21(i),h21(i+vec2(1,0)),f.x),mix(h21(i+vec2(0,1)),h21(i+1.),f.x),f.y);}
float fbm(vec2 p){float a=.5,s=0.;for(int i=0;i<5;i++){s+=a*vn(p);p=mat2(1.6,1.2,-1.2,1.6)*p;a*=.5;}return s;}
`;document.body.prepend(rn.domElement);
const sc=new THREE.Scene();sc.background=new THREE.Color('#a9bccb');const cam=new THREE.PerspectiveCamera(32,W/H,.3,600);
sc.add(new THREE.HemisphereLight('#b4d0f2','#9a8a74',1.55));
// ضوء شباك
const sun=new THREE.DirectionalLight('#ffe6c4',4.7);sun.castShadow=true;sun.shadow.mapSize.set(4096,4096);sun.shadow.bias=-.0005;sun.shadow.radius=1.6;sc.add(sun,sun.target);
// قماش الطاولة
// تضاريس بطبقات كارتون
const RIV=[[17,56],[8,50],[-1,45.5],[-9,41],[-14,36.6],[-19,30],[-26,25.5],[-29,17],[-32,9],[-37,2],[-41,-4.5],[-44,-11],[-50,-20],[-56,-30]];
const mk=(a,y=0)=>new THREE.CatmullRomCurve3(a.map(p=>new THREE.Vector3(p[0],y,-p[1])),false,'centripetal');
const rivC=mk(RIV),rivP=rivC.getSpacedPoints(260);
const ns=(x,z)=>Math.sin(x*.19+1.3)*Math.cos(z*.16)+.55*Math.sin(x*.37+z*.29)+.35*Math.cos(z*.61-x*.22);
const vh=(x,y)=>{let q=[Math.imul(x|0,374761393)+Math.imul(y|0,668265263)|0];let h=q[0];h=Math.imul(h^(h>>>13),1274126177);return((h^(h>>>16))>>>0)/4294967296},vn=(x,y)=>{const i=Math.floor(x),j=Math.floor(y);let f=x-i,g=y-j;f=f*f*(3-2*f);g=g*g*(3-2*g);return mix(mix(vh(i,j),vh(i+1,j),f),mix(vh(i,j+1),vh(i+1,j+1),f),g)};
const ridge=(x,z)=>{let s=0,a=.55,p=x,q=z;for(let i=0;i<5;i++){const v=1-Math.abs(vn(p,q)*2-1);s+=a*v*v;const t=p*1.7+q*1.1;q=q*1.7-p*1.1;p=t;a*=.48}return s};
function hgt(x,z){const n=-z,d=x*.5+n*.866,rr=Math.hypot(x,z);const k=ss(16.6,30,rr);if(!k)return 0;let m=99;for(let i=0;i<rivP.length;i+=3){const a=rivP[i].x-x,b=rivP[i].z-z;m=Math.min(m,a*a+b*b)}
 return (ss(15,52,d)*(1.2+ridge(x*.085+3,z*.085)*8.2)+vn(x*.16+9,z*.16)*.75)*k*ss(1.4,9,Math.sqrt(m))}
const gm=new THREE.MeshStandardMaterial({color:'#fff',roughness:1});gm.onBeforeCompile=s=>{s.vertexShader=s.vertexShader.replace('#include <common>','#include <common>\nvarying vec3 wp;varying vec3 wn;').replace('#include <begin_vertex>','#include <begin_vertex>\nwp=(modelMatrix*vec4(position,1.)).xyz;wn=normal;');
 s.fragmentShader=s.fragmentShader.replace('#include <common>','#include <common>\nvarying vec3 wp;varying vec3 wn;'+NOISE).replace('#include <color_fragment>',`
 vec2 p=wp.xz;float R=length(p),n1=fbm(p*.22),n2=fbm(p*1.7+7.),n3=fbm(p*9.),n4=vn(p*46.);
 vec3 c=mix(vec3(.37,.30,.215),vec3(.47,.40,.30),n1*1.3);
 // حقول
 vec2 q=mat2(.94,.34,-.34,.94)*p+vec2(fbm(p*.13)*3.);vec2 cs=vec2(2.7,1.6);vec2 id=floor(q/cs);float o=h21(id+3.);q.x+=o*1.1;id=floor(q/cs);vec2 fr=fract(q/cs);float hh=h21(id);
 vec3 fc=hh<.24?vec3(.50,.42,.25):hh<.52?vec3(.20,.28,.10):hh<.68?vec3(.37,.29,.20):hh<.88?vec3(.13,.225,.075):vec3(.53,.46,.32);
 float rows=.93+.07*sin((hh<.5?q.x:q.y)*38.);float ed=smoothstep(0.,.035,min(min(fr.x,1.-fr.x)*1.6,min(fr.y,1.-fr.y)));
 float fm=smoothstep(.36,.5,fbm(p*.07+2.))*smoothstep(15.,19.,R)*smoothstep(.93,.985,normalize(wn).y)*(1.-smoothstep(1.4,2.6,wp.y));
 c=mix(c,fc*rows*(.82+.36*n2)*mix(.62,1.,ed),fm*.85);
 // جبال
 float sl=1.-normalize(wn).y;vec3 rk=mix(vec3(.3,.245,.19),vec3(.45,.385,.31),fbm(p*2.3+wp.y));c=mix(c,rk,smoothstep(.05,.24,sl));c=mix(c,vec3(.2,.215,.105),smoothstep(.5,.72,fbm(p*.9+11.))*smoothstep(.6,2.2,wp.y)*.65*(1.-smoothstep(.2,.4,sl)));
 // أرض المدينة
 float cy=1.-smoothstep(8.6,9.5,R+n2*.8);c=mix(c,mix(vec3(.25,.248,.245),vec3(.40,.37,.33),smoothstep(.35,.7,n2)),cy*.92);
 c*=(.8+.28*n3+.16*n4);
 diffuseColor.rgb=c;`)};
const SZ=230,GN=460,tg=new THREE.PlaneGeometry(SZ,SZ,GN,GN);tg.rotateX(-Math.PI/2);{const p=tg.attributes.position;for(let i=0;i<p.count;i++)p.setY(i,hgt(p.getX(i),p.getZ(i)));tg.computeVertexNormals()}
const ter=new THREE.Mesh(tg,gm);ter.receiveShadow=ter.castShadow=true;sc.add(ter);const far=new THREE.Mesh(new THREE.PlaneGeometry(1400,1400),gm);far.rotation.x=-Math.PI/2;far.position.y=-.3;sc.add(far);
// شريط على منحنى
function ribbon(c,w,n,y,col,o={}){const v=[],ix=[],uv=[];const L=c.getLength();for(let i=0;i<=n;i++){const p=c.getPointAt(i/n),t=c.getTangentAt(i/n),x=-t.z,z=t.x,l=Math.hypot(x,z);for(const s of[-1,1]){const a=p.x+x/l*w/2*s,b=p.z+z/l*w/2*s;v.push(a,(o.flat?0:hgt(a,b))+y,b);uv.push(s/2+.5,i/n*L)}if(i<n){const k=i*2;ix.push(k,k+1,k+2,k+1,k+3,k+2)}}
 const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute(v,3));g.setAttribute('uv',new THREE.Float32BufferAttribute(uv,2));g.setIndex(ix);g.computeVertexNormals();const m=new THREE.Mesh(g,new THREE.MeshStandardMaterial({color:col,roughness:.9,side:2,...o.m}));m.receiveShadow=true;m.reveal=k=>g.setDrawRange(0,Math.floor(cl(k)*n)*6);sc.add(m);return m}
const river=ribbon(rivC,1.7,300,.09,'#2a6b70',{flat:1,m:{roughness:.16,metalness:.15,emissive:'#124a50',emissiveIntensity:.5}});const bank=ribbon(rivC,3.1,300,.05,'#4c5a2a',{flat:1});
const circ=(r,a0=Math.PI*.5)=>{const c=new THREE.Curve();c.getPoint=(t,o=new THREE.Vector3())=>o.set(Math.cos(a0+t*6.28318)*r,0,-Math.sin(a0+t*6.28318)*r);c.arcLengthDivisions=400;return c};
function roadTex(){const c=document.createElement('canvas');c.width=256;c.height=256;const g=c.getContext('2d');g.fillStyle='#4a4b4c';g.fillRect(0,0,256,256);for(let i=0;i<9000;i++){const v=58+R()*36|0;g.fillStyle=`rgba(${v},${v},${v},.35)`;g.fillRect(R()*256,R()*256,2,3)}g.fillStyle='#8d8a80';g.fillRect(120,0,16,256);g.fillStyle='#5f6b3a';g.fillRect(123,0,10,256);g.fillStyle='#d9d7cf';for(const x of[8,113,141,245])g.fillRect(x,0,3,256);for(const x of[42,78,176,212]){g.fillRect(x,0,3,62);g.fillRect(x,128,3,62)}const t=new THREE.CanvasTexture(c);t.wrapT=THREE.RepeatWrapping;t.colorSpace=THREE.SRGBColorSpace;t.anisotropy=16;return t}
const rt=roadTex();const r150=ribbon(circ(10.3),.78,360,.12,'#fff',{flat:1,m:{map:rt}}),r200=ribbon(circ(14.9),1.0,360,.12,'#fff',{m:{map:rt}});
for(const r of[1.25,2.3,4,6,8.05])ribbon(circ(r),.17,220,.02,'#48494b',{flat:1});for(let i=0;i<12;i++){const a=i/12*6.283;ribbon(new THREE.LineCurve3(new THREE.Vector3(Math.cos(a)*.95,0,Math.sin(a)*.95),new THREE.Vector3(Math.cos(a)*8.7,0,Math.sin(a)*8.7)),.13,4,.015,'#4b4c4e',{flat:1})}
const belt=ribbon(circ(12.55),2.35,360,.03,'#4d5a2b',{flat:1});
// مباني
const vg=new THREE.BoxGeometry(1,1,1);vg.translate(0,.5,0);{const p=vg.attributes.position,c=[];for(let i=0;i<p.count;i++){const k=p.getY(i)>.5?1:.72;c.push(k,k,k)}vg.setAttribute('color',new THREE.Float32BufferAttribute(c,3))}
function sh(){const c=document.createElement('canvas');c.width=c.height=64;const g=c.getContext('2d');g.filter='blur(7px)';g.fillStyle='rgba(60,38,20,.75)';g.fillRect(16,16,32,32);return new THREE.CanvasTexture(c)}
const M4=new THREE.Matrix4(),QQ=new THREE.Quaternion(),V=new THREE.Vector3(),S=new THREE.Vector3(),UP=new THREE.Vector3(0,1,0);
function inst(g,m,L){const o=new THREE.InstancedMesh(g,m,L.length);o.frustumCulled=false;o.castShadow=o.receiveShadow=true;L.forEach((b,i)=>o.setColorAt(i,new THREE.Color(b.c)));sc.add(o);return o}
const B=[],PAL=['#d6c6aa','#c4b192','#e4dccb','#b9ab98','#d5cbbb','#b3a896','#e8e3d8','#c7b08f'];
const add=(x,z,w,d,h,a,o={})=>B.push({x,z,w,d,h,a,y:hgt(x,z),c:PAL[R()*8|0],t0:-9,...o});
const RR=[1.25,2.3,4,6,8.05];
for(let r=.95;r<9.3;r+=.245){if(RR.some(q=>Math.abs(q-r)<.17))continue;const n=Math.round(6.283*r/.262);for(let i=0;i<n;i++){const a=i/n*6.283+r*.13;const rad=Math.abs(((a/6.283*12)%1+1)%1-.5)*6.283/12*r;if(rad<.15||R()<.1)continue;const x=Math.cos(a)*r,z=Math.sin(a)*r;
 if(Math.hypot(x+3,z+1.6)<.75)continue;const tw=Math.hypot(x+4.6,z+2.2)<1.5&&R()<.42,mid=R()<.07;const g=r>6.1;add(x,z,.16+R()*.06,.16+R()*.06,tw?.7+R()*1.0:mid?.34+R()*.3:.075+R()*.11,-a,{t0:g?T.b+1.1+(r-6)*.55+R()*.5:-9,g:tw&&R()<.75||mid&&R()<.3?1:0})}}
for(let i=0;i<70;i++){const a=R()*6.28,r=Math.sqrt(R())*.5;add(Math.cos(a)*r*1.15,Math.sin(a)*r,.1,.1,.09+R()*.07,R()*3,{y:.36,c:'#a9825e'})}
const cit=new THREE.Mesh(new THREE.CylinderGeometry(.6,.86,.36,60),new THREE.MeshStandardMaterial({color:'#96734f',roughness:1}));cit.scale.x=1.15;cit.position.y=.18;cit.castShadow=cit.receiveShadow=true;sc.add(cit);
const pk=new THREE.Mesh(new THREE.BoxGeometry(1.15,.03,1),new THREE.MeshStandardMaterial({color:'#58692f',roughness:1}));pk.position.set(-3,.03,-1.6);sc.add(pk);
const DU=mk([[-5.8,3.6],[-10,7.5],[-14.5,10.5],[-20,13.5],[-26,17],[-34,21]]),PI=mk([[4,5.6],[7,10],[10,13.6],[13,16.6],[17.5,21],[21,26],[27,31]]);
const PLOT=new THREE.Vector3(-17.2,0,-8.6);
function along(c,n,t0,du,spr){for(let i=0;i<n;i++){const k=R()*.93+.03,p=c.getPointAt(k),t=c.getTangentAt(k),s=(R()<.5?-1:1)*(.7+Math.pow(R(),1.5)*spr);const x=p.x-t.z*s,z=p.z+t.x*s,r=Math.hypot(x,z);if(r<15.8||Math.hypot(x-PLOT.x,z-PLOT.z)<2||rivP.some(q=>Math.hypot(q.x-x,q.z-z)<1.7))continue;add(x,z,.2+R()*.12,.2+R()*.1,R()<.1?.5+R()*.5:.1+R()*.2,Math.atan2(-t.z,t.x),{t0:t0+k*du+Math.abs(s)*.12+.1})}}
along(DU,1300,T.c+.5,2.2,2.4);along(PI,620,T.c+3.6,1.8,1.8);
vg.setAttribute('aS',new THREE.InstancedBufferAttribute(new Float32Array(B.flatMap(b=>[b.w,b.h,b.d,(b.g?1:0)+R()*.98])),4));
const bmat=new THREE.MeshStandardMaterial({vertexColors:true,roughness:.85});bmat.onBeforeCompile=s=>{s.vertexShader=s.vertexShader.replace('#include <common>','#include <common>\nattribute vec4 aS;varying vec4 vS;varying vec3 vP;varying vec3 vN2;').replace('#include <begin_vertex>','#include <begin_vertex>\nvS=aS;vP=position;vN2=normal;');
 s.fragmentShader=s.fragmentShader.replace('#include <common>','#include <common>\nvarying vec4 vS;varying vec3 vP;varying vec3 vN2;float gls;'+NOISE).replace('#include <color_fragment>',`#include <color_fragment>
 float gl=floor(vS.w),rn=fract(vS.w);gls=0.;
 if(vN2.y>.5){vec2 u=(vP.xz+.5)*vS.xz;float e=min(min(u.x,vS.x-u.x),min(u.y,vS.z-u.y));vec3 rf=mix(vec3(.36,.335,.3),vec3(.5,.47,.42),rn);rf*=.86+.24*vn(u*70.+rn*50.);rf=mix(diffuseColor.rgb*1.12,rf,smoothstep(.009,.012,e));
  vec2 t=abs(u-vS.xz*vec2(.3+.4*rn,.62-.25*rn));float bx=step(max(t.x,t.y),.017);rf=mix(rf,vec3(.62,.62,.6),bx);vec2 t2=abs(u-vS.xz*vec2(.7-.4*rn,.3));rf=mix(rf,vec3(.16,.2,.27),step(t2.x,.022)*step(t2.y,.012));diffuseColor.rgb=rf;}
 else{float U=(abs(vN2.x)>.5?(vP.z+.5)*vS.z:(vP.x+.5)*vS.x),V2=vP.y*vS.y;float W0=abs(vN2.x)>.5?vS.z:vS.x;float fh=.034,ww=W0/max(2.,floor(W0/.036));vec2 g=vec2(U/ww,V2/fh),f=fract(g),fw=fwidth(g);float far=clamp(max(fw.x,fw.y)*1.5-.35,0.,1.);
  vec2 lo=gl>.5?vec2(.05,.1):vec2(.27,.26),hi=gl>.5?vec2(.95,.93):vec2(.73,.8);vec2 a=smoothstep(lo-fw*.6,lo+fw*.6,f)*(1.-smoothstep(hi-fw*.6,hi+fw*.6,f));float wi=a.x*a.y;float av=gl>.5?.74:.25;wi=mix(wi,av,far);
  float top=step(V2,vS.y-.012);wi*=top;float wr=h21(floor(g)+rn*91.);vec3 gc=gl>.5?mix(vec3(.10,.155,.2),vec3(.22,.32,.39),wr*.5+vP.y*.5):mix(vec3(.055,.065,.08),vec3(.17,.19,.21),wr);
  vec3 wl=diffuseColor.rgb*(.9+.16*vn(vec2(U,V2)*60.));if(gl>.5)wl=mix(wl,vec3(.42,.43,.44),.7);wl*=mix(1.,.86,step(fract(g.y),.07)*(1.-far));diffuseColor.rgb=mix(wl,gc,wi);gls=wi;}`).replace('#include <roughnessmap_fragment>','float roughnessFactor=mix(.88,.18,gls);')};
const bm=inst(vg,bmat,B);
const sg=new THREE.PlaneGeometry(2.6,2.6);sg.rotateX(-Math.PI/2);const sm=new THREE.InstancedMesh(sg,new THREE.MeshBasicMaterial({map:sh(),transparent:true,depthWrite:false,polygonOffset:true,polygonOffsetFactor:-2}),B.length);sm.frustumCulled=false;sc.add(sm);
// أشجار إسفنج
const TR=[];for(let i=0;i<8200;i++){const k=R(),a=Math.PI/2+k*6.28318,r=11.46+R()*2.18;TR.push({x:Math.cos(a)*r,z:-Math.sin(a)*r,s:.06+Math.pow(R(),2)*.085,k,c:['#5a7034','#6a8040','#4b6230','#74874c','#526a38'][R()*5|0]})}
for(let i=0;i<130;i++)TR.push({x:-3+(R()-.5),z:-1.6+(R()-.5)*.85,s:.035+R()*.035,k:-9,c:['#4d5f2c','#5e6f38'][R()*2|0]});for(let i=0;i<2600;i++){const a=R()*6.283,r=1+Math.sqrt(R())*7.9,X=Math.cos(a)*r,Z=Math.sin(a)*r;if(RR.some(q=>Math.abs(q-r)<.14)||Math.abs(((a/6.283*12)%1+1.5)%1-.5)*.5236*r<.1||Math.hypot(X-3.75,Z-3.3)<.5||B.some(b=>Math.abs(b.x-X)<.13&&Math.abs(b.z-Z)<.13))continue;TR.push({x:Math.cos(a)*r,z:Math.sin(a)*r,s:.028+R()*.035,k:-9,c:['#4d5f2c','#5e6f38','#43542a'][R()*3|0]})}
const ig=new THREE.IcosahedronGeometry(1,1);{const p=ig.attributes.position;for(let i=0;i<p.count;i++){const f=1+.14*Math.sin(p.getX(i)*9+p.getY(i)*7+p.getZ(i)*11);p.setXYZ(i,p.getX(i)*f,p.getY(i)*f,p.getZ(i)*f)}const q=ig.attributes.normal;for(let i=0;i<p.count;i++){V.set(p.getX(i),p.getY(i),p.getZ(i)).normalize();q.setXYZ(i,V.x,V.y,V.z)}const c=[];for(let i=0;i<p.count;i++){const k=.42+.58*(p.getY(i)*.5+.5);c.push(k,k,k)}ig.setAttribute('color',new THREE.Float32BufferAttribute(c,3))}
const tmt=new THREE.MeshStandardMaterial({roughness:1,vertexColors:true});tmt.onBeforeCompile=s=>{s.vertexShader=s.vertexShader.replace('#include <common>','#include <common>\nvarying vec3 lp;').replace('#include <begin_vertex>','#include <begin_vertex>\nlp=position*2.6+vec3(float(gl_InstanceID)*.37);');s.fragmentShader=s.fragmentShader.replace('#include <common>','#include <common>\nvarying vec3 lp;float lf;'+NOISE).replace('#include <color_fragment>','#include <color_fragment>\nlf=vn(lp.xy*2.3+lp.z)*.55+vn(lp.zx*5.1+lp.y*3.)*.45;diffuseColor.rgb*=mix(.34,1.55,smoothstep(.2,.8,lf));').replace('#include <normal_fragment_begin>','#include <normal_fragment_begin>\nnormal=normalize(normal+(vec3(vn(lp.xy*5.),vn(lp.yz*5.),vn(lp.zx*5.))-.5)*1.3);')};
const tm=inst(ig,tmt,TR);
// سيارات
const CR=[];for(let i=0;i<260;i++)CR.push({r:(i%2?10.3:14.9)+(R()<.5?-1:1)*(i%2?.1+.16*R():.13+.22*R()),k:R(),v:(.011+R()*.006),c:['#e9e9e6','#d9d9d6','#1c1d20','#7d8186','#a3281f','#2c3f5c','#c9c3b4'][R()*7|0]});
const cg=new THREE.BoxGeometry(.13,.035,.056);cg.translate(0,.145,0);const cg2=new THREE.BoxGeometry(.07,.028,.048);cg2.translate(-.006,.176,0);const cm=inst(cg,new THREE.MeshStandardMaterial({roughness:.3,metalness:.2}),CR),cm2=inst(cg2,new THREE.MeshStandardMaterial({roughness:.15}),CR.map(()=>({c:'#15191e'})));
// سكة وقطار
const RT=9.45,rail=new THREE.Group();sc.add(rail);const rl=[-.13,.13].map(o=>ribbon(circ(RT+o),.03,360,.115,'#9a9a98',{flat:1,m:{metalness:.6,roughness:.35}}));rl.push(ribbon(circ(RT),.62,360,.045,'#8b8479',{flat:1}));
const SL=[];for(let i=0;i<520;i++)SL.push({k:i/520,c:'#6a645c'});const slm=inst(new THREE.BoxGeometry(.42,.04,.05),new THREE.MeshStandardMaterial({roughness:1}),SL);
const tr=[];for(let i=0;i<6;i++){const g=new THREE.Group();const b=new THREE.Mesh(new THREE.BoxGeometry(.95,.27,.3),new THREE.MeshStandardMaterial({color:'#e6e8ea',roughness:.25,metalness:.25}));b.position.y=.3;const w=new THREE.Mesh(new THREE.BoxGeometry(.88,.09,.305),new THREE.MeshStandardMaterial({color:'#121a22',roughness:.1}));w.position.y=.35;const rf=new THREE.Mesh(new THREE.BoxGeometry(.953,.035,.306),new THREE.MeshStandardMaterial({color:'#c2532d'}));rf.position.y=.235;[b,w,rf].forEach(m=>{m.castShadow=true;g.add(m)});sc.add(g);tr.push(g)}
// خيط ودبابيس
function thread(c){const a=ribbon(c,.3,300,.2,'#000',{m:{emissive:'#ff6a24',emissiveIntensity:1.55,side:2}}),g=ribbon(c,1.05,300,.17,'#000',{m:{emissive:'#ff6a24',emissiveIntensity:.9,transparent:true,opacity:.26,depthWrite:false}});ribbon(c,.5,300,.1,'#55565a');a.receiveShadow=g.receiveShadow=false;return{reveal:k=>{a.reveal(k);g.reveal(k)},set visible(v){a.visible=g.visible=v}}}
const th1=thread(DU),th2=thread(PI);
function pin(p,t0,col='#cf3f22',s=1){const g=new THREE.Group();const M=new THREE.MeshStandardMaterial({color:'#e2541f',roughness:.3,emissive:'#c2401a',emissiveIntensity:.35});const n=new THREE.Mesh(new THREE.ConeGeometry(.6,1.5,40),M);n.rotation.x=Math.PI;n.position.y=.75;const h=new THREE.Mesh(new THREE.SphereGeometry(.76,40,28),M);h.position.y=1.85;const i=new THREE.Mesh(new THREE.CircleGeometry(.36,40),new THREE.MeshStandardMaterial({color:'#fff',emissive:'#fff',emissiveIntensity:.4}));i.castShadow=false;g.dot=i;g.add(i);[n,h].forEach(m=>{m.castShadow=true;g.add(m)});g.p=p;g.t0=t0;g.s=s;sc.add(g);return g}
const e1=DU.getPointAt(.97),e2=PI.getPointAt(.75),PN=[pin(DU.getPointAt(.0),T.c+.1),pin(e1,T.c+2.6),pin(PI.getPointAt(0),T.c+3.3),pin(e2,T.c+5)];
// قطعة الأرض
const plot=new THREE.Group();{const c=document.createElement('canvas');c.width=512;c.height=384;const g=c.getContext('2d');g.fillStyle='#a98560';g.fillRect(0,0,512,384);for(let i=0;i<26000;i++){const v=R();g.fillStyle=v<.5?'rgba(80,55,32,.16)':'rgba(225,195,150,.16)';g.fillRect(R()*512,R()*384,1+R()*4,1+R()*3)}const t=new THREE.CanvasTexture(c);t.colorSpace=THREE.SRGBColorSpace;const s=new THREE.Mesh(new THREE.BoxGeometry(2,.05,1.5),new THREE.MeshStandardMaterial({map:t,roughness:1}));s.receiveShadow=true;plot.add(s);
 const e=new THREE.MeshBasicMaterial({color:new THREE.Color('#ff7a2e').multiplyScalar(2.1)});for(const f of[[0,.75,2.04,.035],[0,-.75,2.04,.035],[1,0,.035,1.5],[-1,0,.035,1.5]]){const m=new THREE.Mesh(new THREE.BoxGeometry(f[2],.03,f[3]),e);m.position.set(f[0],.045,f[1]);plot.add(m)}
 const w=document.createElement('canvas');w.width=4;w.height=128;const q=w.getContext('2d'),G=q.createLinearGradient(0,0,0,128);G.addColorStop(0,'rgba(255,130,60,0)');G.addColorStop(1,'rgba(255,130,60,.62)');q.fillStyle=G;q.fillRect(0,0,4,128);const wt=new THREE.CanvasTexture(w);wt.colorSpace=THREE.SRGBColorSpace;const wm=new THREE.MeshBasicMaterial({map:wt,transparent:true,side:2,depthWrite:false});for(const f of[[0,.75,2,0],[0,-.75,2,0],[1,0,1.5,1],[-1,0,1.5,1]]){const m=new THREE.Mesh(new THREE.PlaneGeometry(f[2],.42),wm);m.position.set(f[0],.25,f[1]);m.rotation.y=f[3]*Math.PI/2;plot.add(m)}
 for(const f of[[1,.75],[1,-.75],[-1,.75],[-1,-.75]]){const m=new THREE.Mesh(new THREE.CylinderGeometry(.022,.022,.46,10),new THREE.MeshStandardMaterial({color:'#f2f2f0',roughness:.4}));m.position.set(f[0],.23,f[1]);m.castShadow=true;plot.add(m)}}
plot.rotation.y=.55;sc.add(plot);
const hp=plot.clone();hp.rotation.y=.1;hp.scale.setScalar(.36);sc.add(hp);const HP=new THREE.Vector3(3.75,0,3.3);
for(let i=B.length;i--;)if(Math.hypot(B[i].x-HP.x,B[i].z-HP.z)<.52)B[i].h=0;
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
pp('محور دهوك','r',0,0,62,-2,T.c+1.1,T.c+3.3,'y',{w:DU.getPointAt(.42),dy:0,dx:250});pp('محور بيرمام','r',0,0,62,2,T.c+4.2,T.d-.3,'y',{w:PI.getPointAt(.25),dy:0,dx:-260});pp('الزاب الكبير','s',0,0,38,-3,T.c+2,T.c+3.7,'x',{w:new THREE.Vector3(-29.6,0,-16.5),dy:20,dx:-190,css:'background:rgba(20,92,112,.86)'});

const tc=pp('<span class="n">0</span>','',540,270,128,-1.2,T.d+.1,T.e-.3,'y');pp('شجرة بالحزام الأخضر','gr',540,462,60,1.2,T.d+.6,T.e-.25);pp('عرضه يوصل 2 كيلومتر','s',540,1400,48,-1.4,T.d+2.6,T.e-.3);
pp('طريقين حلقيين جداد','g',540,270,70,-1.2,T.e+.1,T.f-.3);pp('شارع <span class="n">150</span>','r',760,440,74,2,T.e+1,T.f-.3,'y');pp('شارع <span class="n">200</span>','',330,440,74,-2,T.e+2,T.f-.25,'y');
pp('ومسار قطار','r',540,270,88,-1.6,T.f+.1,T.g-.3);pp('يلف المدينة كلها','',540,440,64,1.2,T.f+.9,T.g-.25);
pp('بس انتبه لأرضك','g',540,250,70,-1.2,T.g+.1,T.h-.2);pp('أقل من <span class="n">200</span> متر مربع','r',540,385,72,1.2,T.g+1,T.h-.2);pp('ممنوع تبني عليها بيت','s',540,545,50,-1,T.g+1.8,T.h-.2);
pp('السند باسم منو؟','s',540,1160,50,-1.6,T.g+3.3,T.h-.2);pp('جنسها سكني لو زراعي؟','s k',540,1272,50,1.2,T.g+4,T.h-.2);pp('داخل المخطط لو خارجه؟','s',540,1384,50,-1,T.g+4.7,T.h-.2);
let NC;const note=pp('المواقع والمسارات رسم توضيحي','',540,1530,25,0,T.b+.6,T.g-.3,'f',{css:NC='background:rgba(10,18,26,.5);color:#e8edf0;box-shadow:none;border:0;font-weight:500;padding:6px 20px 9px;border-radius:9px'});
pp('المصدر: مديرية التخطيط العمراني بأربيل','',540,1530,27,0,T.g+1,T.h-.3,'f',{css:NC});if(BR=='rovira'){pp('<img src="logo0.png" style="width:640px;display:block">','',540,520,10,-1,T.h+.5,99,'y',{css:'padding:44px 60px;background:#fff'});pp('تابع روڤيرا','r',540,1090,88,-1.4,T.h+1.3,99);pp('لأن التفاصيل تصنع الفرق','',540,1262,56,1,T.h+1.9,99)}
else{pp('عقارات داود','',540,640,128,-1,T.h+.5,99,'y',{css:'padding:50px 60px 66px'});pp('تابعنا','r',540,935,78,-1.4,T.h+1.3,99);pp('العقار رؤية، والاختيار حكاية','g',540,1090,54,1,T.h+1.9,99)}
for(const p of P)if(p.css)p.e.style.cssText+=p.css;
function setText(q,s){if(q.s!==s){q.s=s;q.e.firstChild.textContent=s}}
const TL=(await (await fetch('tl.json')).json())[BR].A;export function warp(t){const n=TL.length;let i=0;while(i<n-2&&t>TL[i+1][0])i++;const h=k=>TL[k+1][0]-TL[k][0],d=k=>(TL[k+1][1]-TL[k][1])/h(k),sl=k=>k<=0?d(0):k>=n-1?d(n-2):2*d(k-1)*d(k)/(d(k-1)+d(k));const H=h(i),u=cl((t-TL[i][0])/H),u2=u*u,u3=u2*u;return(2*u3-3*u2+1)*TL[i][1]+(u3-2*u2+u)*H*sl(i)+(3*u2-2*u3)*TL[i+1][1]+(u3-u2)*H*sl(i+1)}
// معالجة الصورة: ظل التلامس، ضباب، غيوم، وتلوين
const RTm=new THREE.WebGLRenderTarget(W,H,{type:THREE.HalfFloatType,samples:4});RTm.depthTexture=new THREE.DepthTexture(W,H,THREE.UnsignedIntType);const RTa=new THREE.WebGLRenderTarget(W/2,H/2);
const qs=new THREE.Scene(),qc=new THREE.OrthographicCamera(-1,1,1,-1,0,1),qm=new THREE.Mesh(new THREE.PlaneGeometry(2,2));qm.frustumCulled=false;qs.add(qm);const U={tC:{value:RTm.texture},tD:{value:RTm.depthTexture},tA:{value:RTa.texture},iP:{value:new THREE.Matrix4()},P:{value:new THREE.Matrix4()},iV:{value:new THREE.Matrix4()},d:{value:1},t:{value:0},rs:{value:new THREE.Vector2(W,H)}};
const vsq='varying vec2 v;void main(){v=uv;gl_Position=vec4(position.xy,0.,1.);}',hd='varying vec2 v;uniform sampler2D tC,tD,tA;uniform mat4 iP,P,iV;uniform float d,t;uniform vec2 rs;vec3 vp(vec2 u){vec4 q=iP*vec4(u*2.-1.,texture2D(tD,u).r*2.-1.,1.);return q.xyz/q.w;}'+NOISE;
const mA=new THREE.ShaderMaterial({uniforms:U,vertexShader:vsq,fragmentShader:hd+`void main(){vec3 p=vp(v);vec2 e=1./rs;vec3 a=vp(v+vec2(e.x,0.)),b=vp(v-vec2(e.x,0.)),c=vp(v+vec2(0.,e.y)),f=vp(v-vec2(0.,e.y));vec3 dx=abs(a.z-p.z)<abs(b.z-p.z)?a-p:p-b,dy=abs(c.z-p.z)<abs(f.z-p.z)?c-p:p-f;vec3 n=normalize(cross(dx,dy));vec2 g=mod(gl_FragCoord.xy,4.);float r0=(g.x*4.+g.y)/16.*6.283,o=0.;float R=clamp(d*.018,.1,.55);for(int i=0;i<12;i++){float k=(float(i)+.5)/12.,an=r0+float(i)*2.4;vec2 s=vec2(cos(an),sin(an))*k*R;vec2 u=v+s*vec2(P[0][0],P[1][1])/(-p.z)*.5;vec3 q=vp(u)-p;float l=length(q);o+=max(0.,dot(n,q)/(l+1e-4)-.12)*smoothstep(R*2.2,R*.5,l);}gl_FragColor=vec4(vec3(clamp(1.-o/12.*2.1,0.,1.)),1.);}`});
const mC=new THREE.ShaderMaterial({uniforms:U,vertexShader:vsq,fragmentShader:hd+`vec3 aces(vec3 x){return clamp((x*(2.51*x+.03))/(x*(2.43*x+.59)+.14),0.,1.);}
void main(){vec3 c=texture2D(tC,v).rgb;float ao=0.;vec2 e=2./rs;for(int i=0;i<4;i++)for(int j=0;j<4;j++)ao+=texture2D(tA,v+(vec2(float(i),float(j))-1.5)*e).r;ao/=16.;vec3 p=vp(v);vec3 w=(iV*vec4(p,1.)).xyz;float D=length(p);
 float lum=dot(c,vec3(.3,.59,.11));c*=mix(vec3(1.),mix(vec3(.42,.4,.44),vec3(1.),ao),.9*(1.-smoothstep(1.2,2.,lum)));
 float cl=smoothstep(.42,.68,fbm(w.xz*.045+vec2(t*.05,t*.02)));c*=mix(1.,.8,cl*smoothstep(20.,45.,d));
 vec3 bl=vec3(0.);for(int i=0;i<16;i++){float a=float(i)*2.4,r=sqrt(float(i)+.5)*5.5;bl+=max(texture2D(tC,v+vec2(cos(a),sin(a))*r/rs).rgb-1.05,0.);}c+=bl/16.*.55;
 float f=1.-exp(-max(0.,D-d*1.15)/(d*2.9));c=mix(c,vec3(.68,.765,.86),clamp(f,0.,.86));
 c=aces(c*.98);c=pow(c,vec3(1./2.2));float L=dot(c,vec3(.3,.59,.11));c=mix(vec3(L),c,1.13);c+=(vec3(.012,.006,-.004))*smoothstep(.35,.95,L)+vec3(-.012,.0,.016)*(1.-smoothstep(0.,.4,L));c=mix(c,c*c*(3.-2.*c),.22);
 vec2 q=v-.5;c*=1.-dot(q,q)*.42;c+=(h21(gl_FragCoord.xy+fract(t)*91.)-.5)*.014;gl_FragColor=vec4(c,1.);}`});
function post(d,t){rn.setRenderTarget(RTm);rn.render(sc,cam);U.iP.value.copy(cam.projectionMatrixInverse);U.P.value.copy(cam.projectionMatrix);U.iV.value.copy(cam.matrixWorld);U.d.value=d;U.t.value=t;const s=rn.shadowMap.autoUpdate;rn.shadowMap.autoUpdate=false;qm.material=mA;rn.setRenderTarget(RTa);rn.render(qs,qc);qm.material=mC;rn.setRenderTarget(null);rn.render(qs,qc);rn.shadowMap.autoUpdate=s}
window.draw=rt=>{const t=warp(rt);
 B.forEach((b,i)=>{const k=b.t0<0?1:back((t-b.t0)/.55),g=Math.max(k,0)*(b.h?1:0);QQ.setFromAxisAngle(UP,b.a);M4.compose(V.set(b.x,b.y,b.z),QQ,S.set(b.w*Math.min(g*1.6,1),Math.max(b.h*g,.0001),b.d*Math.min(g*1.6,1)));bm.setMatrixAt(i,M4);M4.compose(V.set(b.x,b.y+.03,b.z),QQ,S.set(b.w*cl(g),1,b.d*cl(g)));sm.setMatrixAt(i,M4)});sm.visible=false;bm.instanceMatrix.needsUpdate=sm.instanceMatrix.needsUpdate=true;
 const bk=ss(T.d+.2,T.d+3.4,t)*1.06;belt.reveal(bk);TR.forEach((q,i)=>{const g=q.k<0?1:Math.max(0,back((bk-q.k)/.09));M4.compose(V.set(q.x,q.k<0?q.s*.72:q.s*.8*g+.02,q.z),QQ.setFromAxisAngle(UP,i),S.setScalar(Math.max(q.s*g,.0001)));tm.setMatrixAt(i,M4)});tm.instanceMatrix.needsUpdate=true;
 const k1=ss(T.e+.1,T.e+2,t),k2=ss(T.e+1.1,T.e+3.2,t);r150.reveal(k1);r200.reveal(k2);
 CR.forEach((q,i)=>{const k=(q.k+q.v*(q.r%1>.5||q.r<10.3?1:-1)*(t-T.e)*.55+10)%1,a=Math.PI/2+k*6.28318,on=(i%2?k1:k2)>k+.01?1:.0001;M4.compose(V.set(Math.cos(a)*q.r,(i%2?0:hgt(Math.cos(a)*q.r,-Math.sin(a)*q.r)),-Math.sin(a)*q.r),QQ.setFromAxisAngle(UP,a+Math.PI/2),S.setScalar(on));cm.setMatrixAt(i,M4);cm2.setMatrixAt(i,M4)});cm.instanceMatrix.needsUpdate=cm2.instanceMatrix.needsUpdate=true;
 const rk=ss(T.f-1.6,T.f+1,t);rl.forEach(r=>r.reveal(rk));SL.forEach((q,i)=>{const a=Math.PI/2+q.k*6.28318;M4.compose(V.set(Math.cos(a)*RT,.07,-Math.sin(a)*RT),QQ.setFromAxisAngle(UP,a),S.setScalar(rk>q.k?1:.0001));slm.setMatrixAt(i,M4)});slm.instanceMatrix.needsUpdate=true;
 // القطار يمشي قدام الكاميرا
 const hd=mix(5.05,3.62,(t-T.f)/(T.g-T.f));tr.forEach((g,i)=>{const a=hd+i*.104;g.visible=t>T.f-.8&&rk>.75;g.position.set(Math.cos(a)*RT,.0,-Math.sin(a)*RT);g.rotation.y=a+Math.PI/2});
 th1.reveal(ss(T.c+.4,T.c+2.7,t));th2.reveal(ss(T.c+3.5,T.c+5.1,t));th1.visible=th2.visible=t>T.c;
 PN.forEach(g=>{const u=(t-g.t0)/.35;g.visible=u>0&&t<T.d+1;const w=u>1?Math.sin((u-1)*7)*Math.exp(-(u-1)*1.6)*.12:0;g.position.set(g.p.x,hgt(g.p.x,g.p.z)+(1-out(u))*9,g.p.z);g.rotation.z=w;g.rotation.x=.1});
 const pu=t<T.g?.0001:back((t-T.g-.5)/.6);plot.visible=t>T.g+.5;plot.position.set(PLOT.x,.12+hgt(PLOT.x,PLOT.z)-.02,PLOT.z);plot.scale.setScalar(Math.max(pu,.001)*1.15);
 hp.visible=t<T.b;hp.position.set(HP.x,.035,HP.z);
 const tx=key(t,1),ty=key(t,2),tz=key(t,3),d=key(t,4),az=(key(t,5)+Math.sin(t*.7)*.6)*Math.PI/180,el=key(t,6)*Math.PI/180;cam.position.set(tx+Math.sin(az)*Math.cos(el)*d,ty+Math.sin(el)*d,tz+Math.cos(az)*Math.cos(el)*d);cam.lookAt(tx,ty,tz);cam.near=d*.12;cam.updateProjectionMatrix();cam.updateMatrixWorld();PN.forEach(g=>{g.scale.setScalar(.82*(1-ss(T.d+.3,T.d+1,t))+.001);g.rotation.set(0,0,0);g.updateMatrixWorld();V.copy(cam.position);g.worldToLocal(V);V.y-=1.85;V.normalize();g.dot.position.set(V.x*.775,1.85+V.y*.775,V.z*.775);g.dot.lookAt(cam.position)});
 // الشمس تتبع الهدف وتدور ببطء
 const sr=d*.72,sa=3.72+t*.008;sun.target.position.set(tx,0,tz);sun.position.set(tx+Math.cos(sa)*sr*2,sr*1.25,tz-Math.sin(sa)*sr*2);const sh=sun.shadow.camera;sh.left=sh.bottom=-sr;sh.right=sh.top=sr;sh.near=.1;sh.far=sr*5;sh.updateProjectionMatrix();sun.shadow.normalBias=sr*.0011;sun.target.updateMatrixWorld();cam.far=d*7;cam.updateProjectionMatrix();
 post(d,t);
 setText(yr,String(Math.round(mix(2026,2050,ss(T.b+1,T.b+3.4,t)))));setText(tc,Math.round(7e6*out((t-T.d-.3)/2.9)).toLocaleString('en-US'));
 document.getElementById('dim').style.opacity=ss(T.h,T.h+.7,t)*.66;
 for(const p of P){const i=(t-p.a)/.42,o=(t-p.b)/.25;if(i<=0||o>=1){p.e.style.opacity=0;continue}const k=out(i),u=cl(o);let x=p.x,y=p.y;if(p.w){V.copy(p.w);V.y=hgt(V.x,V.z)+1;V.project(cam);x=(V.x*.5+.5)*W+p.dx;y=(-V.y*.5+.5)*H+p.dy;const hw=p.e.offsetWidth/2;p.off=y>1480||y<300;x=cl(x,hw+50,W-hw-50);y=Math.max(y,430)}
  const w=p.e.offsetWidth;let tr='';if(p.d=='x'){const sgn=p.r<0?1:-1;tr=`translate(${x-w/2+sgn*(1-k)*260-sgn*u*u*220}px,${y+0}px) rotate(0deg)`}else if(p.d=='y')tr=`translate(${x-w/2}px,${y+0-u*u*90}px) scale(${mix(1.18,1,out(i))})`;else tr=`translate(${x-w/2}px,${y}px)`;
  p.e.style.left=p.e.style.top=0;p.e.style.transform=tr;p.e.style.opacity=cl(i*3)*(1-u*u)*(p.w?(p.off?0:1):1)}
};
await Promise.all([500,700,900].flatMap(w=>[document.fonts.load(w+' 20px A','أب'),document.fonts.load(w+' 20px A','12')]));await Promise.all([...document.images].map(i=>i.decode()));window.draw(0);window.ready=1;
