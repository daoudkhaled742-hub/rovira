import * as THREE from 'three';
const Q=new URLSearchParams(location.search),BR=Q.get('b')||'rovira',W=1080,H=1920;
let sd=11;const R=()=>{sd=(sd*1664525+1013904223)>>>0;return sd/4294967296};
const cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),ss=(a,b,x)=>{x=cl((x-a)/(b-a));return x*x*(3-2*x)},mix=(a,b,k)=>a+(b-a)*k;
const back=x=>{x=cl(x);const c=1.6;return 1+(c+1)*Math.pow(x-1,3)+c*Math.pow(x-1,2)},out=x=>1-Math.pow(1-cl(x),3);
const TJ=(await (await fetch('tl.json')).json()).daoud,T=TJ.T;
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

// ===== الموصل: دجلة من الشمال الغربي للجنوب الشرقي =====
const RIV=[[-46,44],[-28,27],[-20,20.5],[-14,16],[-10.6,11.6],[-7.4,8.8],[-5.4,5.6],[-2.6,4.2],[-.2,2.7],[1.2,.6],[2.4,-1.7],[4.7,-3.3],[5.7,-6],[8.4,-8.4],[10.4,-12],[15,-16],[18,-23],[28,-32],[42,-50]];
const mk=(a,y=0)=>new THREE.CatmullRomCurve3(a.map(p=>new THREE.Vector3(p[0],y,-p[1])),false,'centripetal');
const rivC=mk(RIV),rivP=rivC.getSpacedPoints(420);
const SC={x:-20,z:9.5,a:.32,w:13,h:9.4};// موقع قطع وطن (رسم توضيحي)
const sca=Math.cos(SC.a),ssa=Math.sin(SC.a),toS=(x,z)=>[(x-SC.x)*sca-(z-SC.z)*ssa,(x-SC.x)*ssa+(z-SC.z)*sca],frS=(u,v)=>[SC.x+u*sca+v*ssa,SC.z-u*ssa+v*sca];
const vh=(x,y)=>{let q=[Math.imul(x|0,374761393)+Math.imul(y|0,668265263)|0];let h=q[0];h=Math.imul(h^(h>>>13),1274126177);return((h^(h>>>16))>>>0)/4294967296},vn=(x,y)=>{const i=Math.floor(x),j=Math.floor(y);let f=x-i,g=y-j;f=f*f*(3-2*f);g=g*g*(3-2*g);return mix(mix(vh(i,j),vh(i+1,j),f),mix(vh(i,j+1),vh(i+1,j+1),f),g)};
const ridge=(x,z)=>{let s=0,a=.55,p=x,q=z;for(let i=0;i<5;i++){const v=1-Math.abs(vn(p,q)*2-1);s+=a*v*v;const t=p*1.7+q*1.1;q=q*1.7-p*1.1;p=t;a*=.48}return s};
function hgt(x,z){const n=-z,d=x*.62+n*.78,rr=Math.hypot(x,z);const k=ss(34,60,rr);if(!k)return 0;let m=99;for(let i=0;i<rivP.length;i+=4){const a=rivP[i].x-x,b=rivP[i].z-z;m=Math.min(m,a*a+b*b)}
 return (ss(26,70,d)*(1+ridge(x*.07+3,z*.07)*8)+vn(x*.13+9,z*.13)*.9)*k*ss(1.6,10,Math.sqrt(m))}
const rivD=(x,z)=>{let m=99,j=0;for(let i=0;i<rivP.length;i+=2){const a=rivP[i].x-x,b=rivP[i].z-z,q=a*a+b*b;if(q<m){m=q;j=i}}const p=rivP[j],q=rivP[Math.min(j+1,rivP.length-1)];return[Math.sqrt(m),Math.sign((q.x-p.x)*(z-p.z)-(q.z-p.z)*(x-p.x))]};// [مسافة، جهة]: 1 الأيمن
const gm=new THREE.MeshStandardMaterial({color:'#fff',roughness:1});gm.onBeforeCompile=s=>{s.vertexShader=s.vertexShader.replace('#include <common>','#include <common>\nvarying vec3 wp;varying vec3 wn;').replace('#include <begin_vertex>','#include <begin_vertex>\nwp=(modelMatrix*vec4(position,1.)).xyz;wn=normal;');
 s.fragmentShader=s.fragmentShader.replace('#include <common>','#include <common>\nvarying vec3 wp;varying vec3 wn;'+NOISE).replace('#include <color_fragment>',`
 vec2 p=wp.xz;float R=length(p),n1=fbm(p*.22),n2=fbm(p*1.7+7.),n3=fbm(p*9.),n4=vn(p*46.);
 vec3 c=mix(vec3(.37,.30,.215),vec3(.47,.40,.30),n1*1.3);
 // حقول
 vec2 q=mat2(.94,.34,-.34,.94)*p+vec2(fbm(p*.13)*3.);vec2 cs=vec2(2.7,1.6);vec2 id=floor(q/cs);float o=h21(id+3.);q.x+=o*1.1;id=floor(q/cs);vec2 fr=fract(q/cs);float hh=h21(id);
 vec3 fc=hh<.24?vec3(.50,.42,.25):hh<.52?vec3(.20,.28,.10):hh<.68?vec3(.37,.29,.20):hh<.88?vec3(.13,.225,.075):vec3(.53,.46,.32);
 float rows=.93+.07*sin((hh<.5?q.x:q.y)*38.);float ed=smoothstep(0.,.035,min(min(fr.x,1.-fr.x)*1.6,min(fr.y,1.-fr.y)));
 float fm=smoothstep(.36,.5,fbm(p*.07+2.))*smoothstep(12.,14.5,R)*smoothstep(.93,.985,normalize(wn).y)*(1.-smoothstep(1.4,2.6,wp.y));
 c=mix(c,fc*rows*(.82+.36*n2)*mix(.62,1.,ed),fm*.85);
 // جبال
 float sl=1.-normalize(wn).y;vec3 rk=mix(vec3(.3,.245,.19),vec3(.45,.385,.31),fbm(p*2.3+wp.y));c=mix(c,rk,smoothstep(.05,.24,sl));c=mix(c,vec3(.2,.215,.105),smoothstep(.5,.72,fbm(p*.9+11.))*smoothstep(.6,2.2,wp.y)*.65*(1.-smoothstep(.2,.4,sl)));
 // أرض المدينة
 float cy=1.-smoothstep(10.4,11.6,R+n2*1.6);c=mix(c,mix(vec3(.25,.248,.245),vec3(.40,.37,.33),smoothstep(.35,.7,n2)),cy*.92);
 vec2 sp=mat2(.9492,.3146,-.3146,.9492)*(p-vec2(-20.,9.5));vec2 sq=abs(sp)-vec2(6.9,5.1);float st=1.-smoothstep(-.1,.9,max(sq.x,sq.y)+n2*.7);c=mix(c,mix(vec3(.43,.345,.245),vec3(.52,.435,.325),n2),st);
 float n5=vn(p*170.),n6=vn(p*520.);c*=(.72+.28*n3+.16*n4+.09*n5+.07*n6);
 diffuseColor.rgb=c;`)};
const SZ=260,GN=460,tg=new THREE.PlaneGeometry(SZ,SZ,GN,GN);tg.rotateX(-Math.PI/2);{const p=tg.attributes.position;for(let i=0;i<p.count;i++)p.setY(i,hgt(p.getX(i),p.getZ(i)));tg.computeVertexNormals()}
const ter=new THREE.Mesh(tg,gm);ter.receiveShadow=ter.castShadow=true;sc.add(ter);const far=new THREE.Mesh(new THREE.PlaneGeometry(1400,1400),gm);far.rotation.x=-Math.PI/2;far.position.y=-.3;sc.add(far);
function ribbon(c,w,n,y,col,o={}){const v=[],ix=[],uv=[];const L=c.getLength();for(let i=0;i<=n;i++){const p=c.getPointAt(i/n),t=c.getTangentAt(i/n),x=-t.z,z=t.x,l=Math.hypot(x,z);for(const s of[-1,1]){const a=p.x+x/l*w/2*s,b=p.z+z/l*w/2*s;v.push(a,(o.flat?0:hgt(a,b))+y+(o.yf?o.yf(i/n):0),b);uv.push(s/2+.5,i/n*L)}if(i<n){const k=i*2;ix.push(k,k+1,k+2,k+1,k+3,k+2)}}
 const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute(v,3));g.setAttribute('uv',new THREE.Float32BufferAttribute(uv,2));g.setIndex(ix);g.computeVertexNormals();const m=new THREE.Mesh(g,new THREE.MeshStandardMaterial({color:col,roughness:.9,side:2,...o.m}));m.receiveShadow=true;m.reveal=k=>g.setDrawRange(0,Math.floor(cl(k)*n)*6);sc.add(m);return m}
const river=ribbon(rivC,.95,500,.05,'#2a6b70',{flat:1,m:{roughness:.14,metalness:.15,emissive:'#124a50',emissiveIntensity:.5}});ribbon(rivC,1.5,500,.03,'#5d6338',{flat:1});ribbon(rivC,1.16,500,.04,'#9a8a68',{flat:1});
function roadTex(){const c=document.createElement('canvas');c.width=256;c.height=256;const g=c.getContext('2d');g.fillStyle='#4a4b4c';g.fillRect(0,0,256,256);for(let i=0;i<9000;i++){const v=58+R()*36|0;g.fillStyle=`rgba(${v},${v},${v},.35)`;g.fillRect(R()*256,R()*256,2,3)}g.fillStyle='#8d8a80';g.fillRect(120,0,16,256);g.fillStyle='#5f6b3a';g.fillRect(123,0,10,256);g.fillStyle='#d9d7cf';for(const x of[8,113,141,245])g.fillRect(x,0,3,256);for(const x of[42,78,176,212]){g.fillRect(x,0,3,62);g.fillRect(x,128,3,62)}const t=new THREE.CanvasTexture(c);t.wrapT=THREE.RepeatWrapping;t.colorSpace=THREE.SRGBColorSpace;t.anisotropy=16;return t}
const rt=roadTex();rt.repeat.set(1,3);

// طرق وجسور
const RD=[],roadP=[];
function road(c,w,o2={}){const m=ribbon(c,w,o2.n||160,.075,'#fff',{flat:1,m:{map:rt},yf:o2.yf});RD.push({c,w,yf:o2.yf||(()=>0),L:c.getLength()});if(!o2.free)for(const p of c.getSpacedPoints(Math.ceil(c.getLength()/.12)))roadP.push([p.x,p.z,w/2+.13]);return m}
const offR=(d,k0,k1,n=40)=>{const a=[];for(let i=0;i<=n;i++){const k=mix(k0,k1,i/n),p=rivC.getPointAt(k),t=rivC.getTangentAt(k);a.push(new THREE.Vector3(p.x-t.z*d,0,p.z+t.x*d))}return new THREE.CatmullRomCurve3(a,false,'centripetal')};
const kAt=(x,n)=>{let m=99,j=0;rivP.forEach((p,i)=>{const q=Math.hypot(p.x-x,p.z+n);if(q<m){m=q;j=i}});return j/(rivP.length-1)};
const kA=kAt(-9,10),kB=kAt(9.4,-10);road(offR(1.02,kA,kB),.24);road(offR(-1.02,kA,kB),.24);
const ring=(r,a0,a1)=>{const c=new THREE.Curve();c.getPoint=(t,q=new THREE.Vector3())=>{const a=mix(a0,a1,t);return q.set(Math.cos(a)*r,0,-Math.sin(a)*r)};c.arcLengthDivisions=300;return c};
road(ring(7,2.55,5.05),.26);road(ring(7,-.72,1.85),.26);road(ring(10.9,2.5,5.25),.34);road(ring(10.9,-.7,1.95),.34);road(ring(4.2,2.9,4.75),.2);road(ring(4.4,-.35,1.5),.2);
const BRG=[[-6.3,7.1],[-1.6,3.6],[.75,1.5],[2.2,-1.2],[5.3,-5]],bg=new THREE.Group();sc.add(bg);
for(const [bx,bn] of BRG){const k=kAt(bx,bn),p=rivC.getPointAt(k),t=rivC.getTangentAt(k),nx=-t.z,nz=t.x,L=6.4;const c=new THREE.LineCurve3(new THREE.Vector3(p.x-nx*L,0,p.z-nz*L),new THREE.Vector3(p.x+nx*L,0,p.z+nz*L));const yf=u=>.13*(1-ss(.62,1.25,Math.abs(u-.5)*2*L));road(c,.27,{yf,n:200});
 const ry=Math.atan2(-nz,nx);const M=new THREE.MeshStandardMaterial({color:'#c9c4b8',roughness:.8});const bx3=(w,h,d,x,y,z)=>{const m=new THREE.Mesh(new THREE.BoxGeometry(w,h,d),M);m.position.set(x,y,z);m.castShadow=m.receiveShadow=true;g.add(m)};const g=new THREE.Group();g.position.set(p.x,0,p.z);g.rotation.y=ry;bx3(1.3,.035,.34,0,.182,0);for(const s of[-1,1])bx3(1.5,.03,.018,0,.215,s*.165);for(let i=-2;i<=2;i++)bx3(.05,.17,.28,i*.24,.09,0);bg.add(g)}
const HW=mk([[-9.9,-4.4],[-11.6,-5.4],[-13,-6]]);road(HW,.34);
// مباني
const vg=new THREE.BoxGeometry(1,1,1);vg.translate(0,.5,0);{const p=vg.attributes.position,c=[];for(let i=0;i<p.count;i++){const k=p.getY(i)>.5?1:.72;c.push(k,k,k)}vg.setAttribute('color',new THREE.Float32BufferAttribute(c,3))}
function sh(){const c=document.createElement('canvas');c.width=c.height=64;const g=c.getContext('2d');g.filter='blur(7px)';g.fillStyle='rgba(60,38,20,.75)';g.fillRect(16,16,32,32);return new THREE.CanvasTexture(c)}
const M4=new THREE.Matrix4(),QQ=new THREE.Quaternion(),V=new THREE.Vector3(),S=new THREE.Vector3(),UP=new THREE.Vector3(0,1,0);
function inst(g,m,L){const o=new THREE.InstancedMesh(g,m,L.length);o.frustumCulled=false;o.castShadow=o.receiveShadow=true;L.forEach((b,i)=>o.setColorAt(i,new THREE.Color(b.c)));sc.add(o);return o}
const B=[],PAL=['#d6c6aa','#c4b192','#e4dccb','#b9ab98','#d5cbbb','#b3a896','#e8e3d8','#c7b08f'];
const add=(x,z,w,d,h,a,o={})=>B.push({x,z,w,d,h,a,y:hgt(x,z),c:PAL[R()*8|0],t0:-9,...o});

const roadH=new Map();for(const p of roadP){const k=Math.floor(p[0])+','+Math.floor(p[1]);(roadH.get(k)||roadH.set(k,[]).get(k)).push(p)}
const onRoad=(x,z,e=0)=>{const i=Math.floor(x),j=Math.floor(z);for(let a=-1;a<2;a++)for(let b=-1;b<2;b++)for(const p of roadH.get((i+a)+','+(j+b))||[])if(Math.hypot(p[0]-x,p[1]-z)<p[2]+e)return 1;return 0};
const WL=[[2.5,2.7],[3.7,4.1],[5.7,1.9],[6.5,-.7],[4.2,-1.5]],inW=(x,n)=>{let c=0;for(let i=0,j=WL.length-1;i<WL.length;j=i++){const[a,b]=WL[i],[d,e]=WL[j];if((b>n)!=(e>n)&&x<(d-a)*(n-b)/(e-b)+a)c=!c}return c};
const OC=[-1.15,-.1];// المدينة القديمة
const FR=(x,z)=>{const n=-z;return x>-7&&x<-2.2&&n>4.3};// الغابات: الساحل الأيسر شمالاً
for(const th of[.62,-.42]){const c=Math.cos(th),s0=Math.sin(th);for(let i=-50;i<=50;i++)for(let j=-50;j<=50;j++){const mi=((i%8)+8)%8,mj=((j%3)+3)%3;if(mi==0||mj==0)continue;const u=i*.235,v=j*.235+(mj==1?-.02:.02);const x=u*c-v*s0,z=u*s0+v*c,r=Math.hypot(x,z);if(r>11.4+vn(x*.6+20,z*.6+20)*1.6-1.2)continue;const[rd,sd2]=rivD(x,z);if((th>0)!=(sd2>0)||rd<.86)continue;if(sd2<0&&rd<1.95&&FR(x,z))continue;if(Math.hypot(x-OC[0],(-z)-OC[1])<1.32||inW(x,-z)||onRoad(x,z)||R()<.09)continue;
 const tw=Math.hypot(x+3.5,z+8)<0||(Math.hypot(x-1.6,z+6)<1.5&&R()<.3)||(Math.hypot(x+5.6,z-2.4)<1.2&&R()<.24),mid=R()<.05;add(x,z,.15+R()*.055,.15+R()*.055,tw?.45+R()*.6:mid?.24+R()*.2:.07+R()*.085,-th,{g:tw&&R()<.6||mid&&R()<.3?1:0})}}
// المدينة القديمة: بيوت متلاصقة وأزقة
for(let i=-16;i<=16;i++)for(let j=-16;j<=16;j++){const x=OC[0]+i*.098+(vn(i*.4,j*.4)-.5)*.12,z=-OC[1]+j*.098+(vn(i*.4+9,j*.4)-.5)*.12,q=Math.hypot(i*.098,j*.098);if(q>1.36||R()<.08||rivD(x,z)[0]<.86||onRoad(x,z,-.04)||Math.hypot(i*.098+.18,j*.098-.1)<.27)continue;add(x,z,.075+R()*.03,.075+R()*.03,.05+R()*.05,.5+(vn(i*.3,j*.3)-.5)*1.2,{c:['#c9b28c','#bfa47c','#d2bd9a','#b59b75'][R()*4|0]})}
// الحدباء وجامع النوري
const HB=new THREE.Vector3(OC[0]-.18,0,-OC[1]+.1);{const g=new THREE.Group(),st=(c,r=.9)=>new THREE.MeshStandardMaterial({color:c,roughness:r}),ad=(ge,m,x,y,z)=>{const q=new THREE.Mesh(ge,m);q.position.set(x,y,z);q.castShadow=q.receiveShadow=true;return q};
 const c=document.createElement('canvas');c.width=256;c.height=512;const k=c.getContext('2d');k.fillStyle='#c39a68';k.fillRect(0,0,256,512);for(let y=0;y<512;y+=6)for(let x=0;x<256;x+=10){k.fillStyle=`rgba(${R()<.5?'70,40,20':'240,210,160'},${R()*.18})`;k.fillRect(x+(y/6%2)*5,y,9,5)}for(let b=0;b<7;b++){k.strokeStyle='#7d5630';k.lineWidth=4;const y=30+b*68;k.strokeRect(-5,y,266,44);for(let x=0;x<256;x+=32){k.beginPath();k.moveTo(x,y+22);k.lineTo(x+16,y+4);k.lineTo(x+32,y+22);k.lineTo(x+16,y+40);k.closePath();k.stroke()}}const t=new THREE.CanvasTexture(c);t.colorSpace=THREE.SRGBColorSpace;t.anisotropy=8;
 const mn=new THREE.Group();mn.add(ad(new THREE.BoxGeometry(.13,.14,.13),st('#b98f5e'),0,.07,0),ad(new THREE.CylinderGeometry(.036,.052,.5,28),new THREE.MeshStandardMaterial({map:t,roughness:.95}),0,.39,0),ad(new THREE.CylinderGeometry(.052,.04,.03,24),st('#c9a878'),0,.645,0),ad(new THREE.CylinderGeometry(.026,.028,.06,20),st('#d8c4a0'),0,.69,0),ad(new THREE.SphereGeometry(.03,20,14),st('#d8d0bc'),0,.725,0));mn.rotation.z=.055;mn.position.set(-.13,0,.08);g.add(mn);
 g.add(ad(new THREE.BoxGeometry(.3,.09,.17),st('#d9c8a4'),.06,.045,-.06),ad(new THREE.CylinderGeometry(.068,.068,.05,28),st('#d9c8a4'),.06,.115,-.06),ad(new THREE.SphereGeometry(.07,28,18,0,7,0,1.57),st('#7f9a8a',.6),.06,.14,-.06),ad(new THREE.BoxGeometry(.46,.012,.4),st('#cdbf9f'),0,.006,0));g.position.copy(HB);g.rotation.y=.3;sc.add(g)}
// سور نينوى
{const p=WL.map(q=>new THREE.Vector3(q[0],0,-q[1]));p.push(p[0]);for(let i=0;i<5;i++){const a=p[i],b=p[i+1],L=a.distanceTo(b),m=new THREE.Mesh(new THREE.CylinderGeometry(.05,.13,1,4,1),new THREE.MeshStandardMaterial({color:'#a88a5e',roughness:1}));const h=new THREE.Mesh(new THREE.BoxGeometry(L,.09,.13),m.material);h.position.set((a.x+b.x)/2,.045,(a.z+b.z)/2);h.rotation.y=Math.atan2(-(b.z-a.z),b.x-a.x);h.castShadow=h.receiveShadow=true;sc.add(h)}
 const sh2=new THREE.Shape(WL.map(q=>new THREE.Vector2(q[0],q[1])));const m=new THREE.Mesh(new THREE.ShapeGeometry(sh2),new THREE.MeshStandardMaterial({color:'#7c7848',roughness:1}));m.rotation.x=-Math.PI/2;m.position.y=.012;m.receiveShadow=true;sc.add(m)}
// ===== قطع وطن =====
const LOT=[],lw=.27,ld=.4,SR=[];for(let j=0;j<10;j++){const v0=-SC.h/2+j*.98;for(const s of[0,1])for(let i=0;i<46;i++){if(i%12==11)continue;const u=-SC.w/2+.2+i*lw+.1,v=v0+.12+(s+.5)*ld;const[x,z]=frS(u,v);LOT.push({x,z,u,v,i,j,s,c:'#fff'})}SR.push(v0-.045)}
const lotI=LOT.findIndex(l=>l.j==5&&l.s==1&&l.i==26),HL=LOT[lotI];
const srd=SR.map(v=>{const a=frS(-SC.w/2-.1,v),b=frS(SC.w/2-.35,v);return ribbon(new THREE.LineCurve3(new THREE.Vector3(a[0],0,a[1]),new THREE.Vector3(b[0],0,b[1])),.15,60,.02,'#56575a',{flat:1})});
for(let i=0;i<5;i++){const u=-SC.w/2+.2+(i*12-.5)*lw+.1;if(i>3)break;const a=frS(u,-SC.h/2-.1),b=frS(u,SC.h/2+.4);srd.push(ribbon(new THREE.LineCurve3(new THREE.Vector3(a[0],0,a[1]),new THREE.Vector3(b[0],0,b[1])),.2,60,.022,'#4e4f52',{flat:1}))}
{const a=frS(SC.w/2-.5,-1);const c=new THREE.CatmullRomCurve3([new THREE.Vector3(-13,0,6),new THREE.Vector3(-13.9,0,6.5),new THREE.Vector3(a[0],0,a[1])]);ribbon(c,.3,40,.07,'#fff',{flat:1,m:{map:rt}})}
const lt=(()=>{const c=document.createElement('canvas');c.width=108;c.height=160;const g=c.getContext('2d');g.fillStyle='rgba(255,255,255,.27)';g.fillRect(4,4,100,152);g.strokeStyle='#fff';g.lineWidth=5;g.strokeRect(5,5,98,150);const t=new THREE.CanvasTexture(c);t.anisotropy=16;return t})();
const lg=new THREE.PlaneGeometry(lw*.95,ld*.96);lg.rotateX(-Math.PI/2);const lm=new THREE.InstancedMesh(lg,new THREE.MeshBasicMaterial({map:lt,transparent:true,depthWrite:false}),LOT.length);lm.frustumCulled=false;const CC=new THREE.Color(),C1=new THREE.Color('#ff7a2e');LOT.forEach((l,i)=>lm.setColorAt(i,C1));sc.add(lm);
// أوتاد
const stk=inst(new THREE.CylinderGeometry(.004,.004,.05,6),new THREE.MeshStandardMaterial({roughness:.5}),LOT.map(()=>({c:'#f3f1ea'})));LOT.forEach((l,i)=>{const[x,z]=frS(l.u-lw/2,l.v-ld/2);M4.makeTranslation(x,.025,z);stk.setMatrixAt(i,M4)});
// بيوت تنبني بالنهاية
LOT.forEach((l,i)=>{if(i==lotI||R()<.12)return;const[x,z]=frS(l.u,l.v+(l.s?-.03:.03));add(x,z,.18+R()*.03,.2+R()*.05,.068+R()*.05,SC.a,{t0:T.M+.1+Math.hypot(l.u-HL.u,l.v-HL.v)*.17+R()*.25})});
vg.setAttribute('aS',new THREE.InstancedBufferAttribute(new Float32Array(B.flatMap(b=>[b.w,b.h,b.d,(b.g?1:0)+R()*.98])),4));
const bmat=new THREE.MeshStandardMaterial({vertexColors:true,roughness:.85});bmat.onBeforeCompile=s=>{s.vertexShader=s.vertexShader.replace('#include <common>','#include <common>\nattribute vec4 aS;varying vec4 vS;varying vec3 vP;varying vec3 vN2;').replace('#include <begin_vertex>','#include <begin_vertex>\nvS=aS;vP=position;vN2=normal;');
 s.fragmentShader=s.fragmentShader.replace('#include <common>','#include <common>\nvarying vec4 vS;varying vec3 vP;varying vec3 vN2;float gls;'+NOISE).replace('#include <color_fragment>',`#include <color_fragment>
 float gl=floor(vS.w),rn=fract(vS.w);gls=0.;
 if(vN2.y>.5){vec2 u=(vP.xz+.5)*vS.xz;float e=min(min(u.x,vS.x-u.x),min(u.y,vS.z-u.y));vec3 rf=mix(vec3(.36,.335,.3),vec3(.5,.47,.42),rn);rf*=.86+.24*vn(u*70.+rn*50.);rf=mix(diffuseColor.rgb*1.12,rf,smoothstep(.009,.012,e));
  vec2 t=abs(u-vS.xz*vec2(.3+.4*rn,.62-.25*rn));float bx=step(max(t.x,t.y),min(.017,vS.x*.09));rf=mix(rf,vec3(.62,.62,.6),bx);vec2 t2=abs(u-vS.xz*vec2(.7-.4*rn,.3));rf=mix(rf,vec3(.16,.2,.27),step(t2.x,min(.022,vS.x*.12))*step(t2.y,min(.012,vS.z*.07)));diffuseColor.rgb=rf;}
 else{float U=(abs(vN2.x)>.5?(vP.z+.5)*vS.z:(vP.x+.5)*vS.x),V2=vP.y*vS.y;float W0=abs(vN2.x)>.5?vS.z:vS.x;float fh=.034,ww=W0/max(2.,floor(W0/.036));vec2 g=vec2(U/ww,V2/fh),f=fract(g),fw=fwidth(g);float far=clamp(max(fw.x,fw.y)*1.5-.35,0.,1.);
  vec2 lo=gl>.5?vec2(.05,.1):vec2(.27,.26),hi=gl>.5?vec2(.95,.93):vec2(.73,.8);vec2 a=smoothstep(lo-fw*.6,lo+fw*.6,f)*(1.-smoothstep(hi-fw*.6,hi+fw*.6,f));float wi=a.x*a.y;float av=gl>.5?.74:.25;wi=mix(wi,av,far);
  float top=step(V2,vS.y-.012);wi*=top;float wr=h21(floor(g)+rn*91.);vec3 gc=gl>.5?mix(vec3(.10,.155,.2),vec3(.22,.32,.39),wr*.5+vP.y*.5):mix(vec3(.055,.065,.08),vec3(.17,.19,.21),wr);
  vec3 wl=diffuseColor.rgb*(.9+.16*vn(vec2(U,V2)*60.));if(gl>.5)wl=mix(wl,vec3(.42,.43,.44),.7);wl*=mix(1.,.86,step(fract(g.y),.07)*(1.-far));diffuseColor.rgb=mix(wl,gc,wi);gls=wi;}`).replace('#include <roughnessmap_fragment>','float roughnessFactor=mix(.88,.18,gls);')};
const bm=inst(vg,bmat,B);
// أشجار
const TR=[],GC=['#5a7034','#6a8040','#4b6230','#74874c','#526a38'],tree=(x,z,s,t0=-9)=>TR.push({x,z,s,t0,c:GC[R()*5|0]});
for(let i=0,k=0;i<26000&&k<2700;i++){const x=-7.6+R()*5.6,z=-(4.2+R()*5);const[d,s]=rivD(x,z);if(s>0||d<.62||d>1.9||onRoad(x,z)||!FR(x,z))continue;tree(x,z,.04+R()*R()*.07);k++}
const bh=new Set(B.map(b=>Math.round(b.x*7)+','+Math.round(b.z*7)));
for(let i=0;i<5200;i++){const a=R()*6.283,r=Math.sqrt(R())*11,x=Math.cos(a)*r,z=Math.sin(a)*r;if(rivD(x,z)[0]<.6||onRoad(x,z,-.04)||bh.has(Math.round(x*7)+','+Math.round(z*7))||inW(x,-z)&&R()<.85||Math.hypot(x-HB.x,z-HB.z)<.3)continue;tree(x,z,.024+R()*.03)}
for(let i=0;i<420;i++){const k=R(),p=rivC.getPointAt(k),t=rivC.getTangentAt(k),s=(R()<.5?-1:1)*(.6+R()*.16);if(Math.hypot(p.x,p.z)<40)tree(p.x-t.z*s,p.z+t.x*s,.03+R()*.05)}
LOT.forEach((l,i)=>{if(i!=lotI&&R()<.55){const[x,z]=frS(l.u+lw*.36,l.v+(l.s?.16:-.16));tree(x,z,.022+R()*.02,T.M+.5+Math.hypot(l.u-HL.u,l.v-HL.v)*.17)}});
const ig=new THREE.IcosahedronGeometry(1,1);{const p=ig.attributes.position;for(let i=0;i<p.count;i++){const f=1+.14*Math.sin(p.getX(i)*9+p.getY(i)*7+p.getZ(i)*11);p.setXYZ(i,p.getX(i)*f,p.getY(i)*f,p.getZ(i)*f)}const q=ig.attributes.normal;for(let i=0;i<p.count;i++){V.set(p.getX(i),p.getY(i),p.getZ(i)).normalize();q.setXYZ(i,V.x,V.y,V.z)}const c=[];for(let i=0;i<p.count;i++){const k=.42+.58*(p.getY(i)*.5+.5);c.push(k,k,k)}ig.setAttribute('color',new THREE.Float32BufferAttribute(c,3))}
const tmt=new THREE.MeshStandardMaterial({roughness:1,vertexColors:true});tmt.onBeforeCompile=s=>{s.vertexShader=s.vertexShader.replace('#include <common>','#include <common>\nvarying vec3 lp;').replace('#include <begin_vertex>','#include <begin_vertex>\nlp=position*2.6+vec3(float(gl_InstanceID)*.37);');s.fragmentShader=s.fragmentShader.replace('#include <common>','#include <common>\nvarying vec3 lp;float lf;'+NOISE).replace('#include <color_fragment>','#include <color_fragment>\nlf=vn(lp.xy*2.3+lp.z)*.55+vn(lp.zx*5.1+lp.y*3.)*.45;diffuseColor.rgb*=mix(.34,1.55,smoothstep(.2,.8,lf));').replace('#include <normal_fragment_begin>','#include <normal_fragment_begin>\nnormal=normalize(normal+(vec3(vn(lp.xy*5.),vn(lp.yz*5.),vn(lp.zx*5.))-.5)*1.3);')};
const tm=inst(ig,tmt,TR);

// سيارات
const CR=[];for(let i=0;i<620;i++){const q=RD[R()*RD.length|0];if(R()>q.L/16)continue;CR.push({q,k:R(),s:R()<.5?-1:1,o:q.w*(.12+R()*.24),v:(.16+R()*.14)/q.L,c:['#e9e9e6','#d9d9d6','#1c1d20','#7d8186','#a3281f','#2c3f5c','#c9c3b4','#d8a23a'][R()*8|0]})}
const cg=new THREE.BoxGeometry(.062,.017,.028);cg.translate(0,.018,0);const cg2=new THREE.BoxGeometry(.034,.014,.024);cg2.translate(-.003,.033,0);const cm=inst(cg,new THREE.MeshStandardMaterial({roughness:.3,metalness:.2}),CR),cm2=inst(cg2,new THREE.MeshStandardMaterial({roughness:.15}),CR.map(()=>({c:'#15191e'})));
// آليات
const mc=[];{const st=(c,r=.55)=>new THREE.MeshStandardMaterial({color:c,roughness:r}),Y=st('#e0a11c'),Dk=st('#1b1d20',.8),Gl=st('#18232c',.15);const bx=(g,w,h,d,x,y,z,m,rz=0)=>{const q=new THREE.Mesh(new THREE.BoxGeometry(w,h,d),m);q.position.set(x,y,z);q.rotation.z=rz;q.castShadow=true;g.add(q)},wh=(g,r,x,z,w=.022)=>{const q=new THREE.Mesh(new THREE.CylinderGeometry(r,r,w,18),Dk);q.rotation.x=Math.PI/2;q.position.set(x,r,z);q.castShadow=true;g.add(q)};
 const T1=()=>{const g=new THREE.Group();bx(g,.15,.03,.05,0,.05,0,Y);bx(g,.045,.05,.05,-.02,.09,0,Gl);bx(g,.052,.008,.056,-.02,.118,0,Y);bx(g,.05,.03,.045,-.065,.07,0,Y);bx(g,.012,.035,.13,.035,.022,0,st('#8a8d90'));for(const s of[-1,1]){wh(g,.026,-.055,s*.032);wh(g,.026,-.02,s*.032);wh(g,.024,.085,s*.03)}return g};
 const T2=()=>{const g=new THREE.Group();bx(g,.1,.022,.024,0,.014,.034,Dk);bx(g,.1,.022,.024,0,.014,-.034,Dk);bx(g,.09,.04,.07,-.008,.05,0,Y);bx(g,.034,.045,.03,.018,.085,.018,Gl);bx(g,.1,.014,.014,.07,.1,-.012,Y,.62);bx(g,.075,.012,.012,.125,.095,-.012,Y,-1.15);bx(g,.03,.028,.036,.135,.05,-.012,st('#55585c'));return g};
 const T3=()=>{const g=new THREE.Group();bx(g,.04,.05,.05,.06,.055,0,Y);bx(g,.02,.025,.046,.076,.066,0,Gl);bx(g,.1,.05,.056,-.02,.062,0,st('#c9871a'));bx(g,.085,.012,.044,-.02,.092,0,st('#9b7a50',1));for(const s of[-1,1]){wh(g,.02,.055,s*.026);wh(g,.02,-.03,s*.026);wh(g,.02,-.055,s*.026)}return g};
 [[T1,4,3,.5,1],[T2,5,30,.0,1],[T3,4,14,.55,-1],[T1,6,33,.45,-1],[T3,5,22,.5,1],[T2,6,16,0,-1],[T3,7,28,.6,1],[T1,3,24,.4,1]].forEach(([f,j,i,v,d])=>{const g=f();g.u0=-SC.w/2+i*lw;g.vv=SR[j]+(v?0:.3);g.sp=v;g.d=d;sc.add(g);mc.push(g)})}
// العائلة
const fam=new THREE.Group();{const st=c=>new THREE.MeshStandardMaterial({color:c,roughness:.85}),sk=st('#c99b76'),P1=(h,sh2,pt,hr,ds,x,z,ry)=>{const g=new THREE.Group(),ad=(ge,m,X,Y,Z,rz=0)=>{const q=new THREE.Mesh(ge,m);q.position.set(X,Y,Z);q.rotation.z=rz;q.castShadow=true;g.add(q)};
  if(ds)ad(new THREE.CylinderGeometry(.075,.17,.52,18),st(pt),0,.26,0);else for(const s of[-1,1])ad(new THREE.CapsuleGeometry(.055,.4,5,10),st(pt),s*.065,.25,0);
  const to=new THREE.CapsuleGeometry(.115,.24,6,14);to.scale(1,1,.68);ad(to,st(sh2),0,.65,0);for(const s of[-1,1]){ad(new THREE.CapsuleGeometry(.036,.32,5,10),st(sh2),s*.155,.62,.01,s*.13);ad(new THREE.SphereGeometry(.036,10,8),sk,s*.185,.42,.01)}
  ad(new THREE.CylinderGeometry(.036,.04,.08,10),sk,0,.85,0);const hd=new THREE.SphereGeometry(.082,20,16);hd.scale(.92,1.12,1);ad(hd,sk,0,.945,0);const ha=new THREE.SphereGeometry(ds?.1:.09,20,14,0,6.3,0,ds?2:1.55);ha.scale(.95,1.12,1.03);ha.rotateX(-.35);ad(ha,st(hr),0,.95,-.008);g.scale.setScalar(h);g.position.set(x,0,z);g.rotation.y=ry;fam.add(g)};
 P1(.066,'#2f4a6b','#2a2c31','#17120e',0,-.045,0,2.9);P1(.061,'#7d4a57','#5b3541','#a9927c',1,.012,.006,-2.95);P1(.045,'#c65a2e','#39424d','#1c1511',0,.052,.022,-2.8);P1(.036,'#d8b13c','#6d4f7e','#20160f',1,-.012,.036,3.1)}
{const[x,z]=frS(HL.u,HL.v+.1);fam.position.set(x,.0165,z);fam.rotation.y=SC.a;fam.scale.setScalar(1.05);sc.add(fam)}
// بيت الحلم: خطوط مضيئة
const hol=new THREE.Group();{const e=new THREE.MeshBasicMaterial({color:new THREE.Color('#ff8a3c').multiplyScalar(1.9)}),bx=(w,h,d,x,y,z)=>{const q=new THREE.Mesh(new THREE.BoxGeometry(w,h,d),e);q.position.set(x,y,z);hol.add(q)},t=.0019;const box=(w,h,d,x,y,z)=>{for(const a of[-1,1])for(const b of[-1,1]){bx(w,t,t,x,y+(a+1)*h/2,z+b*d/2);bx(t,t,d,x+a*w/2,y+(b+1)*h/2,z);bx(t,h,t,x+a*w/2,y+h/2,z+b*d/2)}};box(.19,.062,.17,0,0,0);box(.12,.05,.13,-.035,.062,-.01);box(.028,.042,.001,.02,0,.086);box(.035,.022,.001,-.05,.026,.086);box(.035,.022,.001,-.05,.08,.056);const f=new THREE.Mesh(new THREE.BoxGeometry(.19,.062,.17),new THREE.MeshBasicMaterial({color:'#ff8a3c',transparent:true,opacity:.13,depthWrite:false}));f.position.y=.031;hol.add(f);const f2=new THREE.Mesh(new THREE.BoxGeometry(.12,.05,.13),f.material);f2.position.set(-.035,.087,-.01);hol.add(f2);const[x,z]=frS(HL.u,HL.v-.075);hol.position.set(x,.008,z);hol.rotation.y=SC.a;sc.add(hol)}
// خمس عقارات: حدود مضيئة
const es=[[[-6.7,-5],[-1.6,-5],[-1.3,-.6],[-6.7,-.9]],[[-1.4,-5],[3,-5],[2.6,-1.6],[-1.1,-1.4]],[[3.2,-5],[6.5,-5],[6.5,.6],[2.9,.3]],[[-6.7,-.7],[-1.3,-.4],[-1.5,5.1],[-6.7,5.1]],[[-1.1,-1.2],[2.7,-1.4],[2.8,.5],[6.5,.8],[6.5,5.1],[-1.3,5.1]]].map((q,n)=>{const g=new THREE.Group(),m=new THREE.MeshBasicMaterial({color:new THREE.Color('#ff7a2e').multiplyScalar(1.7)}),wm=new THREE.MeshBasicMaterial({color:'#ff8a3c',transparent:true,opacity:.2,side:2,depthWrite:false});let cx=0,cz=0;q.forEach((a,i)=>{const b=q[(i+1)%q.length],A=frS(...a),Bb=frS(...b),L=Math.hypot(A[0]-Bb[0],A[1]-Bb[1]),ry=Math.atan2(-(Bb[1]-A[1]),Bb[0]-A[0]);const e=new THREE.Mesh(new THREE.BoxGeometry(L+.07,.05,.09),m);e.position.set((A[0]+Bb[0])/2,.09,(A[1]+Bb[1])/2);e.rotation.y=ry;const w=new THREE.Mesh(new THREE.PlaneGeometry(L,.5),wm);w.position.set(e.position.x,.33,e.position.z);w.rotation.y=ry;g.add(e,w);cx+=A[0]/q.length;cz+=A[1]/q.length});g.t0=T.G+.05+n*.22;sc.add(g);return g});
// خط نقل الملكية للبلدية
const MUN=new THREE.Vector3(-5.6,0,3.2),[ax,az]=frS(5.2,-1.5);const TH=new THREE.QuadraticBezierCurve3(new THREE.Vector3(ax,0,az),new THREE.Vector3(-11,0,3.4),MUN);
const arcY=u=>.25+2.1*Math.sin(Math.PI*u);const tha=ribbon(TH,.2,200,0,'#000',{flat:1,yf:arcY,m:{emissive:'#ff6a24',emissiveIntensity:1.55}}),thg=ribbon(TH,.6,200,-.01,'#000',{flat:1,yf:arcY,m:{emissive:'#ff6a24',emissiveIntensity:.9,transparent:true,opacity:.22,depthWrite:false}});tha.receiveShadow=thg.receiveShadow=false;
function pin(p,t0,col='#cf3f22',s=1){const g=new THREE.Group();const M=new THREE.MeshStandardMaterial({color:'#e2541f',roughness:.3,emissive:'#c2401a',emissiveIntensity:.35});const n=new THREE.Mesh(new THREE.ConeGeometry(.6,1.5,40),M);n.rotation.x=Math.PI;n.position.y=.75;const h=new THREE.Mesh(new THREE.SphereGeometry(.76,40,28),M);h.position.y=1.85;const i=new THREE.Mesh(new THREE.CircleGeometry(.36,40),new THREE.MeshStandardMaterial({color:'#fff',emissive:'#fff',emissiveIntensity:.4}));i.castShadow=false;g.dot=i;g.add(i);[n,h].forEach(m=>{m.castShadow=true;g.add(m)});g.p=p;g.t0=t0;g.s=s;sc.add(g);return g}
const PN=[pin(MUN,T.G+1.75)];

// كاميرا: زمن، هدف، مسافة، دوران، ارتفاع
const hx=HL.x,hz=HL.z;
const K=[[0,HB.x-.02,.42,HB.z,3.0,-34,20],[1.5,HB.x+.1,.5,HB.z-.1,4.4,-20,26],[3.0,-1.5,0,-.6,27,-2,42],[4.0,SC.x+3,0,SC.z-1.6,29,20,46],[5.8,SC.x+.8,0,SC.z,20,30,45],[6.9,hx+.3,0,hz,7.5,22,34],[8.1,hx,.05,hz,1.75,10,25],[10.9,hx,.05,hz-.02,1.4,32,22],[11.7,hx-.6,0,hz-.4,3.0,44,27],[12.7,SC.x+.6,0,SC.z+.4,6.8,36,33],[14.0,SC.x+.8,0,SC.z-2.2,29,-6,50],[15.7,-10.2,0,3.6,41,-58,46],[17.5,-4.2,0,2,18,-46,34],[19.9,-1.4,0,.2,12.5,-36,28],[22.2,2,0,-1.4,14,-58,31],[24.7,.8,0,-1.2,12.5,-80,33],[26.4,0,0,-1.8,17,-62,40],[28.4,-13,0,5.6,24,-6,40],[29.8,hx,0,hz,4.0,20,30],[32.1,hx+.2,0,hz-.4,8.5,44,36],[33.9,-2,0,.5,33,18,52],[39,-1,0,.2,36,28,54]];
for(const k of K)k[4]=Math.log(k[4]);
function key(t,j){let i=0;while(i<K.length-2&&t>K[i+1][0])i++;const a=K[i],b=K[i+1],h=b[0]-a[0],u=cl((t-a[0])/h);const sl=n=>n<=0||n>=K.length-1?0:(()=>{const d0=(K[n][j]-K[n-1][j])/(K[n][0]-K[n-1][0]),d1=(K[n+1][j]-K[n][j])/(K[n+1][0]-K[n][0]);return d0*d1<=0?0:2*d0*d1/(d0+d1)})();const m0=sl(i)*h,m1=sl(i+1)*h,u2=u*u,u3=u2*u;return(2*u3-3*u2+1)*a[j]+(u3-2*u2+u)*m0+(-2*u3+3*u2)*b[j]+(u3-u2)*m1}
const ov=document.getElementById('ov');ov.innerHTML='<div class="ts" id="t1"></div><div class="ts" id="t2"></div><div id="vg"></div><div id="dim"></div>';const P=[];
// txt, class, x(مركز), y, حجم, دوران, دخول, خروج, اتجاه
function pp(h,c,x,y,s,r,a,b,d='x',o={}){const e=document.createElement('div');e.className='p '+c;e.innerHTML=h;e.style.fontSize=s+'px';ov.appendChild(e);const q={e,x,y,r,a,b,d,...o};P.push(q);return q}

const X='<svg viewBox="0 0 40 40" width="1em" height="1em" style="vertical-align:-.16em;margin-left:.35em"><circle cx="20" cy="20" r="19" fill="#d8482b"/><path d="M12 12L28 28M28 12L12 28" stroke="#fff" stroke-width="5" stroke-linecap="round"/></svg>',OK='<svg viewBox="0 0 40 40" width="1em" height="1em" style="vertical-align:-.16em;margin-left:.35em"><circle cx="20" cy="20" r="19" fill="#5f8a3a"/><path d="M11 21L18 28L30 13" stroke="#fff" stroke-width="5" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg>';
pp('بعدك بالإيجار','r',540,250,124,0,-1,T.B-.3);pp('بالموصل؟','r',540,460,124,0,-1,T.B-.3);pp('هذا الفيديو إلك','',540,680,66,0,1.8,T.B-.25);
pp('مبادرة وطن','r',540,270,88,0,T.B+.15,T.D-.3);const tc=pp('<span class="n">0</span>','',540,425,150,0,T.B+.75,T.D-.25,'y');pp('قطعة أرض سكنية للموصل','s',540,665,52,0,T.B+1,T.D-.25);pp('مجانية بالكامل','gr',540,1330,72,0,T.C+1.0,T.D-.2,'y');
pp('لمنو؟','r',540,270,96,0,T.D-.02,T.F-.3,'y');pp('عائلة ما بيها ولا فرد عنده:','',540,445,56,0,T.E+.15,T.F-.3);pp(X+'بيت','',735,575,64,0,T.E+1.95,T.F-.25,'y');pp(X+'عقار','',375,575,64,0,T.E+2.4,T.F-.25,'y');
pp('الأراضي بدت تتجهز','g',540,270,72,0,T.F+.1,T.I-.35);const td=pp('+<span class="n">6,000</span> دونم','r',540,410,104,0,T.G+.45,T.I-.3,'y');pp('صارت ملكيتها لبلدية الموصل','',540,595,54,0,T.G+1.75,T.I-.3);
pp('بس انتبه!','r',540,270,96,0,T.I+.05,T.K1-.3,'y');
const row=(w,h)=>`<div style="display:flex;align-items:center;gap:20px;padding:17px 20px;border-radius:18px;background:${h?'rgba(220,98,51,.95)':'rgba(255,255,255,.09)'};margin-top:15px"><div style="width:54px;height:54px;border-radius:50%;background:rgba(255,255,255,${h?.95:.28})"></div><div style="flex:1"><div style="height:15px;width:${w}%;border-radius:8px;background:rgba(255,255,255,${h?.95:.5})"></div><div style="height:11px;width:${w*.6}%;border-radius:6px;background:rgba(255,255,255,${h?.6:.24});margin-top:12px"></div></div>${h?OK.replace('margin-left:.35em',''):''}</div>`;
pp(`<div style="width:640px;font-size:44px"><div style="width:130px;height:12px;border-radius:9px;background:rgba(255,255,255,.3);margin:0 auto 22px"></div><div style="font-size:58px;text-align:center">المنصة الإلكترونية</div><div style="font-size:38px;font-weight:500;opacity:.85;text-align:center">الأسماء تطلع من هنا</div>${row(74)}${row(58)}${row(80,1)}${row(64)}</div>`,'',540,520,40,0,T.I+.75,T.J1-.12,'y',{css:'padding:26px 34px 36px;border-radius:52px;border-width:3px;background:rgba(13,23,33,.92)'});
pp(X+'مو من مكتب','',540,560,78,0,T.J1,T.K1-.3,'y');pp(X+'ولا من معقب','',540,725,78,0,T.J2,T.K1-.25,'y');
pp('إذا واحد كلك:','g',540,270,62,0,T.K1+.05,T.L1-.35);const bub=pp('«ادفع وأضمنلك قطعة»<i style="position:absolute;left:5%;top:52%;height:12px;border-radius:6px;background:#e2492a;width:0"></i>','',540,410,68,0,T.K1+1.15,T.L1-.3,'y',{css:'background:#e9ecee;color:#17212b;border-radius:44px 44px 10px 44px;padding:22px 46px 34px'});pp('لا تدفع ولا دينار','r',540,630,96,0,T.K2+.1,T.L1-.25,'y');
pp(OK+'جهز أوراقك','',540,290,76,0,T.L1,T.M-.35,'y');pp(OK+'انتظر الإعلان الرسمي','',540,455,70,0,T.L2+.05,T.M-.3,'y');
const ic=(p)=>`<svg viewBox="0 0 40 40" width="1.1em" height="1.1em" style="vertical-align:-.2em;margin-left:.4em">${p}</svg>`;
pp(ic('<path d="M10 4H30V36L20 28L10 36Z" fill="#fff"/>')+'احفظ الفيديو','r',540,280,84,0,T.M,T.R1-.35,'y');pp(ic('<path d="M36 5L4 18L15 23L19 35Z" fill="#fff"/>')+'دزه لواحد بعده بالإيجار','',540,460,66,0,T.M+.95,T.R1-.3,'y');
let NC;pp('المواقع والمساحات رسم توضيحي','',540,1530,25,0,T.B+.6,T.D-.3,'f',{css:NC='background:rgba(10,18,26,.5);color:#e8edf0;box-shadow:none;border:0;font-weight:500;padding:6px 20px 9px;border-radius:9px'});pp('المواقع والمساحات رسم توضيحي','',540,1530,25,0,T.F+.3,T.I-.3,'f',{css:NC});pp('شكل توضيحي للمنصة','',540,1530,25,0,T.I+.8,T.J1-.1,'f',{css:NC});
pp('بلدية الموصل','r s',0,0,44,0,T.G+2,T.I-.35,'y',{w:MUN,dy:-190,dx:0});
pp('عقارات داود','',540,640,128,0,T.R1-.2,99,'y',{css:'padding:50px 60px 66px'});pp('تابعنا','r',540,935,78,0,T.R1+.45,99);pp('العقار رؤية، والاختيار حكاية','g',540,1090,54,0,T.R2,99);
for(const p of P)if(p.css)p.e.style.cssText+=p.css;
function setText(q,s){if(q.s!==s){q.s=s;q.e.firstChild.textContent=s}}
// معالجة الصورة: ظل التلامس، ضباب، غيوم، وتلوين
const RTm=new THREE.WebGLRenderTarget(W,H,{type:THREE.HalfFloatType,samples:4});RTm.depthTexture=new THREE.DepthTexture(W,H,THREE.UnsignedIntType);const RTa=new THREE.WebGLRenderTarget(W/2,H/2);
const qs=new THREE.Scene(),qc=new THREE.OrthographicCamera(-1,1,1,-1,0,1),qm=new THREE.Mesh(new THREE.PlaneGeometry(2,2));qm.frustumCulled=false;qs.add(qm);const U={tC:{value:RTm.texture},tD:{value:RTm.depthTexture},tA:{value:RTa.texture},iP:{value:new THREE.Matrix4()},P:{value:new THREE.Matrix4()},iV:{value:new THREE.Matrix4()},d:{value:1},t:{value:0},rs:{value:new THREE.Vector2(W,H)}};
const vsq='varying vec2 v;void main(){v=uv;gl_Position=vec4(position.xy,0.,1.);}',hd='varying vec2 v;uniform sampler2D tC,tD,tA;uniform mat4 iP,P,iV;uniform float d,t;uniform vec2 rs;vec3 vp(vec2 u){vec4 q=iP*vec4(u*2.-1.,texture2D(tD,u).r*2.-1.,1.);return q.xyz/q.w;}'+NOISE;
const mA=new THREE.ShaderMaterial({uniforms:U,vertexShader:vsq,fragmentShader:hd+`void main(){vec3 p=vp(v);vec2 e=1./rs;vec3 a=vp(v+vec2(e.x,0.)),b=vp(v-vec2(e.x,0.)),c=vp(v+vec2(0.,e.y)),f=vp(v-vec2(0.,e.y));vec3 dx=abs(a.z-p.z)<abs(b.z-p.z)?a-p:p-b,dy=abs(c.z-p.z)<abs(f.z-p.z)?c-p:p-f;vec3 n=normalize(cross(dx,dy));vec2 g=mod(gl_FragCoord.xy,4.);float r0=(g.x*4.+g.y)/16.*6.283,o=0.;float R=clamp(d*.018,.018,.55);for(int i=0;i<12;i++){float k=(float(i)+.5)/12.,an=r0+float(i)*2.4;vec2 s=vec2(cos(an),sin(an))*k*R;vec2 u=v+s*vec2(P[0][0],P[1][1])/(-p.z)*.5;vec3 q=vp(u)-p;float l=length(q);o+=max(0.,dot(n,q)/(l+1e-4)-.12)*smoothstep(R*2.2,R*.5,l);}gl_FragColor=vec4(vec3(clamp(1.-o/12.*2.1,0.,1.)),1.);}`});
const mC=new THREE.ShaderMaterial({uniforms:U,vertexShader:vsq,fragmentShader:hd+`vec3 aces(vec3 x){return clamp((x*(2.51*x+.03))/(x*(2.43*x+.59)+.14),0.,1.);}
void main(){vec3 c=texture2D(tC,v).rgb;float ao=0.;vec2 e=2./rs;for(int i=0;i<4;i++)for(int j=0;j<4;j++)ao+=texture2D(tA,v+(vec2(float(i),float(j))-1.5)*e).r;ao/=16.;vec3 p=vp(v);vec3 w=(iV*vec4(p,1.)).xyz;float D=length(p);
 float lum=dot(c,vec3(.3,.59,.11));c*=mix(vec3(1.),mix(vec3(.42,.4,.44),vec3(1.),ao),.9*(1.-smoothstep(1.2,2.,lum)));
 float cl=smoothstep(.42,.68,fbm(w.xz*.045+vec2(t*.05,t*.02)));c*=mix(1.,.8,cl*smoothstep(20.,45.,d));
 vec3 bl=vec3(0.);for(int i=0;i<16;i++){float a=float(i)*2.4,r=sqrt(float(i)+.5)*5.5;bl+=max(texture2D(tC,v+vec2(cos(a),sin(a))*r/rs).rgb-1.05,0.);}c+=bl/16.*.55;
 float f=1.-exp(-max(0.,D-d*1.15)/(d*2.9));c=mix(c,vec3(.68,.765,.86),clamp(f,0.,.86));
 c=aces(c*.98);c=pow(c,vec3(1./2.2));float L=dot(c,vec3(.3,.59,.11));c=mix(vec3(L),c,1.13);c+=(vec3(.012,.006,-.004))*smoothstep(.35,.95,L)+vec3(-.012,.0,.016)*(1.-smoothstep(0.,.4,L));c=mix(c,c*c*(3.-2.*c),.22);
 vec2 q=v-.5;c*=1.-dot(q,q)*.42;c+=(h21(gl_FragCoord.xy+fract(t)*91.)-.5)*.014;gl_FragColor=vec4(c,1.);}`});
function post(d,t){rn.setRenderTarget(RTm);rn.render(sc,cam);U.iP.value.copy(cam.projectionMatrixInverse);U.P.value.copy(cam.projectionMatrix);U.iV.value.copy(cam.matrixWorld);U.d.value=d;U.t.value=t;const s=rn.shadowMap.autoUpdate;rn.shadowMap.autoUpdate=false;qm.material=mA;rn.setRenderTarget(RTa);rn.render(qs,qc);qm.material=mC;rn.setRenderTarget(null);rn.render(qs,qc);rn.shadowMap.autoUpdate=s}
window.draw=t=>{
 B.forEach((b,i)=>{if(b.t0<0&&b.ok)return;const k=b.t0<0?1:back((t-b.t0)/.5),g=Math.max(k,0);b.ok=1;QQ.setFromAxisAngle(UP,b.a);M4.compose(V.set(b.x,b.y,b.z),QQ,S.set(b.w*Math.min(g*1.6,1),Math.max(b.h*g,.0001),b.d*Math.min(g*1.6,1)));bm.setMatrixAt(i,M4)});bm.instanceMatrix.needsUpdate=true;
 TR.forEach((q,i)=>{if(q.t0<0&&q.ok)return;q.ok=1;const g=q.t0<0?1:Math.max(0,back((t-q.t0)/.4));M4.compose(V.set(q.x,q.s*.72*g,q.z),QQ.setFromAxisAngle(UP,i),S.setScalar(Math.max(q.s*g,.0001)));tm.setMatrixAt(i,M4)});tm.instanceMatrix.needsUpdate=true;
 CR.forEach((q,i)=>{const k=((q.k+q.v*q.s*t)%1+1)%1,p=q.q.c.getPointAt(k),n=q.q.c.getTangentAt(k),f=Math.min(1,Math.min(k,1-k)*30)+.0001;M4.compose(V.set(p.x-n.z*q.o*q.s,.075+q.q.yf(k),p.z+n.x*q.o*q.s),QQ.setFromAxisAngle(UP,Math.atan2(-n.z*q.s,n.x*q.s)),S.setScalar(f));cm.setMatrixAt(i,M4);cm2.setMatrixAt(i,M4)});cm.instanceMatrix.needsUpdate=cm2.instanceMatrix.needsUpdate=true;
 // موجة القطع
 const dimL=ss(T.E,T.E+.8,t)*(1-ss(T.F-.2,T.F+.3,t)),off=ss(T.G-.1,T.G+.6,t)*(1-ss(T.L2,T.L2+.8,t))*.8,fin=ss(T.M,T.M+2,t);
 LOT.forEach((l,i)=>{const t0=T.B-.05+((l.u+SC.w/2)*.085+(l.v+SC.h/2)*.06),k=cl((t-t0)/.35),fl=Math.exp(-Math.max(0,t-t0)*2.2)*1.6,h=i==lotI;const pw=(1.35+fl+(h?1.1*ss(T.D-.3,T.D+.4,t)*(1-off):0))*(h?1:mix(1,.3,dimL))*(1-off)*(h?1:1-fin*.75);const s=out(k);CC.copy(C1).multiplyScalar(Math.max(pw,.001)*k);lm.setColorAt(i,CC);M4.compose(V.set(l.x,.013+(h?.002:0),l.z),QQ.setFromAxisAngle(UP,SC.a),S.setScalar(Math.max(s,.0001)));lm.setMatrixAt(i,M4)});lm.instanceMatrix.needsUpdate=lm.instanceColor.needsUpdate=true;lm.material.opacity=1-off*.9;
 srd.forEach((r,i)=>r.reveal(ss(T.B-.5+i*.05,T.B+.9+i*.05,t)));
 mc.forEach((g,i)=>{g.visible=t>T.D&&t<T.L2;const u=g.u0+g.d*g.sp*(t-T.F)*1.1,[x,z]=frS(u,g.vv);g.position.set(x,.02,z);g.rotation.y=SC.a+(g.d<0?Math.PI:0)+(g.sp?0:Math.sin(t*1.3+i)*.5);g.scale.setScalar(1.5)});
 fam.visible=t>T.B+2&&t<T.R1+1;fam.children.forEach((g,i)=>{g.position.y=Math.max(0,Math.sin(t*2.1+i*1.7))*.0006;g.rotation.z=Math.sin(t*1.5+i*2)*.02});
 const hk=ss(T.E+.7,T.E+1.7,t),hf=1-.75*ss(T.E+1.95,T.E+2.3,t)+.75*ss(T.M,T.M+.8,t);hol.visible=hk>0&&(t<T.F+.4||t>T.M-.6);hol.scale.set(1.12,Math.max(hk,.001)*1.12,1.12);hol.children.forEach(m=>{if(m.material.transparent)m.material.opacity=.13*hf;else m.material.color.set('#ff8a3c').multiplyScalar(.45+1.45*hf)});
 es.forEach(g=>{const k=back((t-g.t0)/.5),o2=1-ss(T.I+.2,T.I+.9,t);g.visible=t>g.t0&&o2>0;g.scale.y=Math.max(k*o2,.001)});
 const a=ss(T.G+1.1,T.G+2.1,t);tha.reveal(a);thg.reveal(a);tha.visible=thg.visible=t<T.I+.9&&a>0;
 PN.forEach(g=>{const u=(t-g.t0)/.35;g.visible=u>0&&t<T.I+.9;g.position.set(g.p.x,(1-out(u))*7,g.p.z)});
 const tx=key(t,1),ty=key(t,2),tz=key(t,3),d=Math.exp(key(t,4)),az=(key(t,5)+Math.sin(t*.7)*.5)*Math.PI/180,el=key(t,6)*Math.PI/180;cam.position.set(tx+Math.sin(az)*Math.cos(el)*d,ty+Math.sin(el)*d,tz+Math.cos(az)*Math.cos(el)*d);cam.lookAt(tx,ty,tz);cam.near=d*.12;cam.updateProjectionMatrix();cam.updateMatrixWorld();PN.forEach(g=>{g.scale.setScalar(.6*(1-ss(T.I+.2,T.I+.9,t))+.001);g.rotation.set(0,0,0);g.updateMatrixWorld();V.copy(cam.position);g.worldToLocal(V);V.y-=1.85;V.normalize();g.dot.position.set(V.x*.775,1.85+V.y*.775,V.z*.775);g.dot.lookAt(cam.position)});
 // الشمس: نهار، وتميل للعصر بالنهاية
 const gh=ss(T.L2,T.M+1,t);sun.color.set('#ffe6c4').lerp(CC.set('#ffc58a'),gh*.8);
 const sr=d*.72,sa=3.72+t*.008-gh*.35;sun.target.position.set(tx,0,tz);sun.position.set(tx+Math.cos(sa)*sr*2,sr*mix(1.25,.85,gh),tz-Math.sin(sa)*sr*2);const sh=sun.shadow.camera;sh.left=sh.bottom=-sr;sh.right=sh.top=sr;sh.near=.01;sh.far=sr*5;sh.updateProjectionMatrix();sun.shadow.normalBias=sr*.0011;sun.target.updateMatrixWorld();cam.far=Math.max(d*7,40);cam.updateProjectionMatrix();
 post(d,t);
 setText(tc,Math.round(110000*out((t-T.B-.75)/1.9)).toLocaleString('en-US'));bub.e.lastChild.style.width=cl((t-T.K2-.05)/.3)*90+'%';
 document.getElementById('dim').style.opacity=ss(T.R1-.4,T.R1+.3,t)*.62;
 for(const p of P){const i=(t-p.a)/.42,o=(t-p.b)/.25;if(i<=0||o>=1){p.e.style.opacity=0;continue}const k=out(i),u=cl(o);let x=p.x,y=p.y;if(p.w){V.copy(p.w);V.y=hgt(V.x,V.z)+1;V.project(cam);x=(V.x*.5+.5)*W+p.dx;y=(-V.y*.5+.5)*H+p.dy;const hw=p.e.offsetWidth/2;p.off=y>1480||y<-200;x=cl(x,hw+50,W-hw-50);y=Math.max(y,790)}
  const w=p.e.offsetWidth;let tr='';if(p.d=='x'){const sgn=p.r<0?1:-1;tr=`translate(${x-w/2+sgn*(1-k)*260-sgn*u*u*220}px,${y+0}px) rotate(0deg)`}else if(p.d=='y')tr=`translate(${x-w/2}px,${y+0-u*u*90}px) scale(${mix(1.18,1,out(i))})`;else tr=`translate(${x-w/2}px,${y}px)`;
  p.e.style.left=p.e.style.top=0;p.e.style.transform=tr;p.e.style.opacity=cl(i*3)*(1-u*u)*(p.w?(p.off?0:1):1)}
};
await Promise.all([500,700,900].flatMap(w=>[document.fonts.load(w+' 20px A','أب'),document.fonts.load(w+' 20px A','12')]));await Promise.all([...document.images].map(i=>i.decode()));window.draw(0);window.ready=1;
