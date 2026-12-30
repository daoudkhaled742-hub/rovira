# يبني main.js لفيديو "السايدين التجاريات بالكندي" من مشهد الموصل. استعمال: python3 build.py <مجلد mosul>
import sys
R0=sys.argv[1];s=open(R0+'/main.js').read();b=open(R0+'/price/build.py').read();f=open(R0+'/farmland/build.py').read();w=open(R0+'/towers/build.py').read();st=open(R0+'/satir/build.py').read()
def seg(a,z=None,s=s):
    i=s.index(a);return s[i:s.index(z,i)] if z else s[i:]
o=s[:s.index("const roadH=new Map()")]
i=o.index(" vec2 sp=mat2(");j=o.index("float n5=",i);o=o[:i]+o[j:]
o=o.replace("sc.add(new THREE.HemisphereLight('#b4d0f2','#9a8a74',1.55));","const hemi=new THREE.HemisphereLight('#b4d0f2','#9a8a74',1.55);sc.add(hemi);")
o+=seg("const roadH=new Map()","const FR=(x,z)")
o+='''
// ===== الموقع: إطار محلي مأخوذ من خريطة التوزيع (بكسل الخريطة) =====
const PXU=130,RC=21.5;let FA=0,fb=-99;for(let a=-3.1;a<3.1;a+=.05){let m=9;for(let v=-9;v<9;v+=1)for(let u=-9;u<=6;u+=1){const x=Math.sin(a)*(RC+v)+u*Math.cos(a),z=Math.cos(a)*(RC+v)-u*Math.sin(a);if(Math.hypot(x,z)>33.5)m=Math.min(m,-1);m=Math.min(m,rivD(x,z)[0]-1);for(let i=0;i<roadP.length;i+=5){const p=roadP[i];m=Math.min(m,Math.hypot(p[0]-x,p[1]-z)-p[2])}}m=Math.min(m,.6);m-=Math.abs(a+2.6)*.02;if(m>fb){fb=m;FA=a}}
console.log('SITE',FA.toFixed(2),fb.toFixed(2));
const FC=[Math.sin(FA)*RC,Math.cos(FA)*RC],ca=Math.cos(FA),sa=Math.sin(FA),N=(u,v)=>[FC[0]+u*ca+v*sa,FC[1]-u*sa+v*ca],Nv=(u,y,v)=>{const a=N(u,v);return new THREE.Vector3(a[0],y,a[1])},NA=FA,L=(px,py)=>[(px-757)/PXU,(py-800)/PXU],PP=(px,y,py)=>Nv(...[L(px,py)[0],y,L(px,py)[1]]);
const BLK=[[[212,430],[587,345],[590,440],[212,527]],[[212,560],[330,533],[332,852],[212,898]],[[363,522],[459,504],[461,802],[363,838]],[[491,493],[588,476],[589,753],[491,788]],[[619,336],[716,316],[717,702],[619,738]],[[212,950],[368,1245],[212,1310]],[[212,1340],[446,1248],[446,1395],[212,1422]],[[212,1455],[446,1427],[446,1523],[216,1550]],[[484,1222],[580,1192],[580,1504],[484,1520]],[[619,1165],[716,1137],[716,1494],[619,1504]]];
const PARK=[[235,925],[387,866],[441,1214],[398,1233]],SRV=[[387,866],[716,737],[716,1103],[441,1214]];
const K2=[[-820,470],[118,470],[118,1540],[-820,1615]],K3=[[-560,-560],[704,-560],[704,262],[-560,540]],EA=[[880,118],[1420,118],[1420,1420],[880,1470]],SO=[[-820,1720],[704,1610],[704,2150],[-820,2150]],NE=[[812,-560],[1420,-560],[1420,-12],[812,-12]],SE=[[812,1600],[1420,1520],[1420,2150],[812,2150]];
const inP=(P,x,y)=>{let c=0;for(let i=0,j=P.length-1;i<P.length;j=i++){const[a,b]=P[i],[d,e]=P[j];if((b>y)!=(e>y)&&x<(d-a)*(y-b)/(e-b)+a)c=!c}return c};
// المحلات والمولات على السايدين
const SH=[];const shop=(x,y,th,wd,d,o={})=>{SH.push({x,y,th,w:wd,d,q:R(),i:SH.length,...o})};
{const run=(x,y0,y1,th,d)=>{let y=y0,n=0;while(y<y1-22){const m=(n+(th>0?2:4))%7==3&&y1-y>70,wd=m?62:25+R()*12;if(y+wd>y1)break;shop(x,y+wd/2,th,wd-2.5,d,{m});y+=wd;n++}};
 run(690,342,700,Math.PI/2,32);run(690,1168,1492,Math.PI/2,32);run(834,122,1474,-Math.PI/2,40);run(690,-380,-10,Math.PI/2,40);run(834,-380,-30,-Math.PI/2,40);
 const rb=(x0,y0,x1,y1)=>{const A=Math.atan2(y1-y0,x1-x0),Ln=Math.hypot(x1-x0,y1-y0);let q=0,n=0;while(q<Ln-22){const m=n%6==2&&Ln-q>70,wd=m?62:25+R()*12;if(q+wd>Ln)break;const k=(q+wd/2)/Ln;shop(mix(x0,x1,k),mix(y0,y1,k),-A,wd-2.5,30,{m,bt:1});q+=wd;n++}};rb(222,1531,440,1505);rb(486,1501,578,1489);rb(-760,1590,112,1541)}
const nearS=(x,y,r)=>SH.some(q=>Math.hypot(q.x-x,q.y-y)<r+(q.m?16:0));
// البيوت
const HO=[];function fill(P,deg,pw,pd,o={}){let cx=0,cy=0;P.forEach(p=>{cx+=p[0]/P.length;cy+=p[1]/P.length});const a=deg*Math.PI/180,c=Math.cos(a),n=Math.sin(a);for(let i=-45;i<=45;i++)for(let j=-45;j<=45;j++){if(o.st&&((j%(2*1)+2)%2==0&&0))continue;const gx=i*pw+(o.gx?Math.floor(i/2)*o.gx:0),gy=j*pd+(o.gy?Math.floor(j/9)*o.gy:0),x=cx+gx*c-gy*n+(o.ox||0),y=cy+gx*n+gy*c;let ok=1;for(const s of[-1,1])for(const t of[-1,1])if(!inP(P,x+s*pw*.42*c-t*pd*.42*n,y+s*pw*.42*n+t*pd*.42*c))ok=0;if(!ok||nearS(x,y,30)||R()<(o.sk||.04))continue;const p=N(...L(x,y)),h=o.t&&R()<o.t?.22+R()*.3:.085+R()*.075;add(p[0],p[1],pw/PXU*(.74+R()*.12),pd/PXU*(.74+R()*.1),h,NA-a,{t0:o.t0?o.t0(x,y):-9,c:['#e6dcc6','#d8c6a4','#efe9dc','#cdbb9c','#dfd2ba','#c9b18a'][R()*6|0]});HO.push([x,y])}}
[-12.8,0,0,0,0,0,-6.8,-6.8,0,0].forEach((a,i)=>i==0||i==7||i==6?fill(BLK[i],a,24,45,{sk:.1}):i==5?fill(BLK[i],62,24,42,{sk:.05}):fill(BLK[i],a,46,24,{sk:.1}));
const dn=(x,y)=>T.H+.1+Math.hypot(x-100,y-700)*.0011+R()*.5;
fill(K2,0,40,25,{gx:20,gy:22,sk:.08,t:.03,t0:(x,y)=>R()<.45?dn(x,y):-9});fill(K3,-6,40,25,{gx:20,gy:22,sk:.08,t:.03,t0:(x,y)=>R()<.45?dn(x,y):-9});for(const Q0 of[EA,SO,NE,SE])fill(Q0,0,40,25,{gx:20,gy:22,sk:.1,t:.03});
'''
o+=seg("const FR=(x,z)","// ===== قطع وطن =====")
o+=seg("vg.setAttribute('aS'","// أشجار")
o+=seg("// أشجار","LOT.forEach((l,i)=>{if(i!=lotI&&R()<.55)")
o+='''
const tp=(px,py,s0,t0)=>{const p=N(...L(px,py));tree(p[0],p[1],s0,t0)};
for(let i=0;i<70;i++){const x=235+R()*205,y=866+R()*360;if(inP(PARK,x,y)&&inP(PARK,x+9,y)&&inP(PARK,x-9,y))tp(x,y,.035+R()*.03)}
for(let i=0;i<34;i++)tp(757,-330+i*25+(i>13?80:0)+(i*25-330>-20&&i*25-330<130?1e4:0),.022+R()*.008);for(let i=0;i<46;i++)tp(757,142+i*29.4,.022+R()*.008);
HO.forEach(([x,y],i)=>{if(R()<.3)tp(x+(R()-.5)*40,y+13,.016+R()*.016)});
'''
o+=seg("const ig=new THREE.IcosahedronGeometry","// آليات")
o+=seg("const CC=new THREE.Color();","function lot(P,c)",b)
o+="sun.shadow.normalBias=.006;const RE='#ff3b2a',GR='#58c03a',BL='#28a8ff';\n"+seg("function col(P,c,w","const cA=col",b)
i=st.index("const std=(c");o+=st[i:st.index("const mg=l=>",i)]
o+='''
const shp=P=>new THREE.Shape(P.map(p=>{const[u,v]=L(p[0],p[1]);return new THREE.Vector2(u,-v)})),SG=new THREE.Group();SG.position.set(FC[0],0,FC[1]);SG.rotation.y=NA;sc.add(SG);
const lay=(P,y,m,h)=>{const g=h?new THREE.ExtrudeGeometry(shp(P),{depth:h,bevelEnabled:false}):new THREE.ShapeGeometry(shp(P)),q=new THREE.Mesh(g,m);q.rotation.x=-Math.PI/2;q.position.y=y;q.receiveShadow=true;SG.add(q);return q};
const grow=(P,k)=>{let cx=0,cy=0;P.forEach(p=>{cx+=p[0]/P.length;cy+=p[1]/P.length});return P.map(([x,y])=>{const d=Math.hypot(x-cx,y-cy);return[x+(x-cx)/d*k,y+(y-cy)/d*k]})};
function noiseT(c,a,b0,rp,n=26000){const k=document.createElement('canvas');k.width=k.height=512;const g=k.getContext('2d');g.fillStyle=c;g.fillRect(0,0,512,512);for(let i=0;i<n;i++){g.fillStyle=R()<.5?`rgba(${a},${R()*.2})`:`rgba(${b0},${R()*.16})`;const r=.6+R()*R()*4;g.fillRect(R()*512,R()*512,r,r)}const t=new THREE.CanvasTexture(k);t.wrapS=t.wrapT=THREE.RepeatWrapping;t.repeat.set(rp,rp);t.colorSpace=THREE.SRGBColorSpace;t.anisotropy=16;return t}
// أرض الحي وحواليه
{const k=document.createElement('canvas');k.width=k.height=512;const g=k.getContext('2d'),q=g.createRadialGradient(256,256,150,256,256,256);q.addColorStop(0,'#fff');q.addColorStop(1,'#000');g.fillStyle=q;g.fillRect(0,0,512,512);const m=new THREE.MeshStandardMaterial({map:noiseT('#a99a80','70,58,40','235,220,190',14),alphaMap:new THREE.CanvasTexture(k),transparent:true,roughness:1,depthWrite:false}),q2=new THREE.Mesh(new THREE.PlaneGeometry(34,34),m);q2.rotation.x=-Math.PI/2;q2.position.set(-2.5,.006,1);q2.receiveShadow=true;SG.add(q2)}
const asp=new THREE.MeshStandardMaterial({map:noiseT('#4b4c4f','20,20,22','150,150,150',1.6),roughness:.95});
lay([[-820,1615],[130,1555],[130,447],[-560,604],[-560,560],[0,437],[716,273],[716,-560],[797,-560],[797,0],[1420,0],[1420,107],[797,107],[797,1483],[1420,1432],[1420,1506],[797,1562],[797,2200],[716,2200],[716,1567],[0,1642],[-820,1700]],.012,asp);
const crb=std('#d8cfae',.9),MT=new THREE.TextureLoader();const mt=await MT.loadAsync('map.jpg');mt.colorSpace=THREE.SRGBColorSpace;mt.anisotropy=16;mt.repeat.set(PXU/944,PXU/1600);mt.offset.set(757/944,1-800/1600);const lotM=new THREE.MeshStandardMaterial({map:mt,roughness:1});
BLK.forEach(P=>{lay(grow(P,2.6),.012,crb,.012);lay(P,.0255,lotM)});
lay(grow(PARK,2),.012,crb,.012);lay(PARK,.0255,std('#6d9a3e',1));lay(grow(SRV,2.6),.0118,crb,.012);lay(SRV,.0252,new THREE.MeshStandardMaterial({map:noiseT('#c9bfa8','120,105,80','250,240,220',2.2),roughness:1}));
const pave=new THREE.MeshStandardMaterial({map:noiseT('#c4bcab','110,100,84','245,240,228',2.6),roughness:.95});for(const P of[[[799,110],[872,110],[872,1478],[799,1482]],[[799,-560],[872,-560],[872,-4],[799,-4]],[[642,-560],[714,-560],[714,270],[642,287]],[[-820,1560],[128,1506],[128,1552],[-820,1612]]]){lay(P,.012,crb,.01);lay(grow(P,-2),.0225,pave)}
// ممشى الحديقة ومبنى خدمات
lay([[300,905],[312,900],[412,1222],[400,1226]],.027,std('#d9cfb6'));{const g=new THREE.Group(),[u,v]=L(505,980);g.position.set(u,.02,v);SG.add(g);SB(g,.62,.2,.42,0,.1,0,std('#e6dfcf'));SB(g,.66,.018,.46,0,.21,0,std('#f6f2e8'));for(let i=0;i<9;i++)for(const y of[.06,.145])box(g,.04,.05,.005,-.26+i*.065,y,.212,std('#33444f',.2))}
// خطوط الشارع والجزرة الوسطية
const dash=[];for(let y=-540;y<2190;y+=17){if(y>-20&&y<128||y>1470&&y<1585)continue;for(const x of[737,777])dash.push([x,y,0])}for(let x=-800;x<700;x+=17)for(const k of[-20,20])dash.push([x,1628-(x+100)*.0745+k*.93+(x<-100?(x+100)*.0:0)-(x>0?0:0),1]);
const dm=inst(new THREE.BoxGeometry(1,1,1),std('#efeee6',.8),dash.map(()=>({c:'#fff'})));dm.castShadow=false;dash.forEach((d,i)=>{const p=N(...L(d[0],d[1]));M4.compose(V.set(p[0],.0135,p[1]),QQ.setFromAxisAngle(UP,NA+(d[2]?.0745:0)),d[2]?S.set(.065,.002,.007):S.set(.007,.002,.065));dm.setMatrixAt(i,M4)});
for(const[y0,y1]of[[-560,-20],[122,1478],[1590,2200]]){lay([[752,y0],[762,y0],[762,y1],[752,y1]],.012,std('#e3c34a',.8),.012);lay([[753.4,y0+1],[760.6,y0+1],[760.6,y1-1],[753.4,y1-1]],.0245,std('#5f8a38',1))}
{const g=new THREE.Group(),[u,v]=L(757,50);g.position.set(u,.012,v);SG.add(g);const c=(r,h,y,m)=>{const q=new THREE.Mesh(new THREE.CylinderGeometry(r,r,h,48),m);q.position.y=y;q.castShadow=q.receiveShadow=true;g.add(q)};c(.15,.014,.007,std('#e3c34a'));c(.142,.018,.009,std('#5f8a38',1));c(.06,.04,.02,std('#d9d2c2'));c(.05,.006,.043,std('#4fb4cf',.1));c(.014,.09,.06,std('#d9d2c2'))}
// أعمدة إنارة
const LP=[];for(let y=150;y<1470;y+=62)LP.push([757,y]);{const P=[[.004,.2,.004,0,.1,0],[.13,.004,.004,0,.2,0],[.028,.005,.012,-.06,.198,0],[.028,.005,.012,.06,.198,0]],g0=[];const Pp=[],Nn=[];for(const[a,b2,c,x,y,z]of P){const g=new THREE.BoxGeometry(a,b2,c).toNonIndexed();g.translate(x,y,z);Pp.push(...g.attributes.position.array);Nn.push(...g.attributes.normal.array)}const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute(Pp,3));g.setAttribute('normal',new THREE.Float32BufferAttribute(Nn,3));const m=inst(g,std('#59626a',.5),LP.map(()=>({c:'#fff'})));LP.forEach((q,i)=>{const p=N(...L(...q));M4.compose(V.set(p[0],.024,p[1]),qN,S.set(1,1,1));m.setMatrixAt(i,M4)})}
// ===== محلات ومولات وكفتريات =====
const WD=['كافيه','ملابس','صيدلية','مطعم','موبايلات','حلويات','سوبرماركت','أثاث','مخبز','عطور'],SC0=['#b8322a','#1f6f8b','#2f7d4a','#d2691e','#243a5e','#8a3b6b','#c99a1a','#5a4636','#a8481f','#37474f'];
await document.fonts.load('900 60px A','أب');const at=(()=>{const c=document.createElement('canvas');c.width=1024;c.height=1536;const g=c.getContext('2d');g.textAlign='center';g.textBaseline='middle';g.direction='rtl';for(let i=0;i<12;i++){g.fillStyle=i>9?(i==10?'#15303f':'#7a1f1a'):SC0[i];g.fillRect(0,i*128,1024,128);g.fillStyle='#fff';g.font='900 92px A';g.fillText(i>9?'مــــول':WD[i],512,i*128+60)}const t=new THREE.CanvasTexture(c);t.colorSpace=THREE.SRGBColorSpace;t.anisotropy=16;return t})(),sgM=new THREE.MeshBasicMaterial({map:at}),vcM=new THREE.MeshStandardMaterial({vertexColors:true,roughness:.8}),glM=new THREE.MeshStandardMaterial({color:'#23465a',roughness:.08,metalness:.4,emissive:'#4d8aa6',emissiveIntensity:.28}),shM=new THREE.MeshStandardMaterial({color:'#3a3324',roughness:.2,emissive:'#ffcf87',emissiveIntensity:.55});
const mrg=l=>{const P=[],Q=[],C0=[],c=new THREE.Color();for(const[wd,h,d,x,y,z,k]of l){const g=new THREE.BoxGeometry(wd,h,d).toNonIndexed();g.translate(x,y,z);P.push(...g.attributes.position.array);Q.push(...g.attributes.normal.array);c.set(k||'#fff');for(let i=0;i<36;i++)C0.push(c.r,c.g,c.b)}const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute(P,3));g.setAttribute('normal',new THREE.Float32BufferAttribute(Q,3));g.setAttribute('color',new THREE.Float32BufferAttribute(C0,3));return g};
const PC=['#efe8da','#e2d3b6','#d9dcdc','#cbb392','#f3efe6','#c8cdd0'];
SH.forEach((q,n)=>{const g=new THREE.Group(),W0=q.w/PXU,D0=q.d/PXU,F=q.m?3+(n%2):2+(q.q<.45?1:0),fh=.066,H0=F*fh,k=n%10,cf=!q.m&&(k==0||k==3),cl0=PC[n%6],A=[],G0=[],S0=[],z=D0/2;q.cf=cf;
 A.push([W0,H0,D0-.02,0,H0/2,-.01,q.m?'#dfe3e4':cl0],[W0+.006,.012,D0,0,H0+.006,-.006,'#f7f4ec'],[W0*.24,.03,D0*.3,W0*.2,H0+.02,-D0*.2,'#cfc6b4'],[.03,.018,.022,-W0*.25,H0+.02,-D0*.1,'#aeb4b8'],[.03,.018,.022,-W0*.25,H0+.02,D0*.1,'#aeb4b8']);
 for(const s0 of[-1,1])A.push([.014,H0,.026,s0*(W0/2-.007),H0/2,z-.008,q.m?'#f4f4f0':cl0]);
 S0.push([W0-.03,fh*.74,.006,0,fh*.38,z-.018]);const nd=Math.max(2,Math.round(W0/.075));for(let i=1;i<nd;i++)A.push([.005,fh*.76,.012,-W0/2+i*W0/nd,fh*.38,z-.014,'#e8e6df']);
 if(q.m){G0.push([W0-.04,H0-fh*1.35,.01,0,fh*1.25+(H0-fh*1.35)/2,z-.016]);for(let i=1;i<7;i++)A.push([.004,H0-fh*1.3,.012,-W0/2+i*W0/7,fh*1.2+(H0-fh*1.3)/2,z-.012,'#eef1f2']);for(let i=2;i<F;i++)A.push([W0-.03,.007,.014,0,i*fh,z-.011,'#eef1f2'])}
 else for(let j=1;j<F;j++){for(let i=0;i<nd;i++)G0.push([W0/nd*.62,fh*.52,.008,-W0/2+(i+.5)*W0/nd,j*fh+fh*.52,z-.018]);A.push([W0,.006,.012,0,j*fh+.012,z-.012,'#f7f4ec'])}
 A.push([W0*.96,.006,.075,0,fh*.8,z+.026,q.m?'#f4f4f0':SC0[k]],[W0*.96,.014,.004,0,fh*.77,z+.063,q.m?'#c9cfd2':'#fbf7ee']);
 if(cf)for(let i=0;i<3;i++){const x=-W0*.32+i*W0*.32;A.push([.004,.05,.004,x,.025,z+.085,'#666'],[.055,.006,.055,x,.05,z+.085,i%2?'#fbf7ee':SC0[k]],[.022,.003,.022,x,.02,z+.085,'#8a5a32'],[.01,.012,.01,x-.02,.006,z+.085,'#3c3c3c'],[.01,.012,.01,x+.02,.006,z+.085,'#3c3c3c'])}
 const m1=new THREE.Mesh(mrg(A),vcM),m2=new THREE.Mesh(mrg(G0.length?G0:[[.001,.001,.001,0,.01,0]]),glM),m3=new THREE.Mesh(mrg(S0),shM);m1.castShadow=m1.receiveShadow=true;m2.receiveShadow=true;g.add(m1,m2,m3);
 const sw=q.m?W0*.5:W0*.86,shh=q.m?.05:.036,pg=new THREE.PlaneGeometry(sw,shh),id=q.m?10+n%2:k,uv=pg.attributes.uv,rt0=Math.min(.5,sw/shh/16);for(let i=0;i<4;i++)uv.setXY(i,.5+(uv.getX(i)-.5)*rt0*2*1.0,1-(id+1-uv.getY(i))/12);const sg=new THREE.Mesh(pg,sgM);sg.position.set(0,q.m?H0-.045:fh*1.12,z+.004);g.add(sg);
 const p=N(...L(q.x,q.y));g.position.set(p[0],.022,p[1]);g.rotation.y=NA+q.th;sc.add(g);q.g=g;q.o=Math.hypot(q.x-757,(q.y-1000))/900});
// ===== سيارات بمسارات =====
const RT=[],rt1=(P,ln,wt)=>{const p=[];for(let i=0;i<P.length;i++){const a=P[i-1],c=P[i],d=P[i+1];const nx=(a,b0)=>{const x=b0[0]-a[0],y=b0[1]-a[1],l=Math.hypot(x,y);return[-y/l,x/l]};let n=a&&d?(()=>{const q=nx(a,c),r=nx(c,d);const s0=[q[0]+r[0],q[1]+r[1]],l=s0[0]*q[0]+s0[1]*q[1];return[s0[0]/l,s0[1]/l]})():nx(a||c,a?c:d);const e=[c[0]+n[0]*ln,c[1]+n[1]*ln];p.push(e)}const pts=[];for(let i=0;i<p.length-1;i++){const l=Math.hypot(p[i+1][0]-p[i][0],p[i+1][1]-p[i][1]),m=Math.max(2,Math.round(l/70));for(let k=i?1:0;k<(i<p.length-2?m:m+1);k++){const u=k/m;if(i<p.length-2&&k==m)continue;pts.push([mix(p[i][0],p[i+1][0],u),mix(p[i][1],p[i+1][1],u)])}}const c=new THREE.CatmullRomCurve3(pts.map(q=>{const a=N(...L(...q));return new THREE.Vector3(a[0],0,a[1])}),false,'centripetal');c.arcLengthDivisions=400;RT.push({c,L:c.getLength(),wt})};
for(const l of[13,28]){rt1([[757,2190],[757,-550]],l,3);rt1([[757,-550],[757,2190]],l,3)}
rt1([[757,2190],[757,1000],[757,270],[430,340],[0,456],[-550,582]],12,1.6);rt1([[-550,582],[0,456],[430,340],[757,270],[757,1000],[757,2190]],12,1.6);
for(const l of[12,28]){rt1([[-810,1655],[0,1598],[757,1524],[757,900],[757,-550]],l,2);rt1([[757,-550],[757,900],[757,1524],[0,1598],[-810,1655]],l,2)}rt1([[1400,1470],[757,1524],[0,1598],[-810,1655]],12,1);rt1([[1400,54],[757,54],[757,700],[757,2190]],14,1);
rt1([[171,1560],[171,460]],10,.6);rt1([[171,460],[171,1560]],10,.6);
const CV=[];RT.forEach(r=>{const n=Math.round(r.L*r.wt*.95);for(let i=0;i<n;i++)CV.push({r,k:(i+R()*.55)/n,q:R(),v:.44,c:['#f1f1ee','#e2e2df','#1c1d20','#8b9096','#b3281f','#2c3f5c','#d6cfbf','#e0a823','#f1f1ee'][R()*9|0]})});
{const rm=new Set(),pp0=CV.map(()=>[]);for(let t=0;t<56;t+=.4)CV.forEach((c,i)=>{const k=(c.k+t*c.v/c.r.L)%1;c.r.c.getPointAt(k,V);const x=V.x,z=V.z;c.r.c.getTangentAt(k,V);pp0[i].push([x,z,V.x,V.z,Math.min(k,1-k)<.01])});
for(let i=0;i<CV.length;i++)for(let j=0;j<i&&!rm.has(i);j++){if(rm.has(j))continue;for(let n=0;n<pp0[i].length;n++){const a=pp0[i][n],b=pp0[j][n];if(a[4]||b[4])continue;const dx=a[0]-b[0],dz=a[1]-b[1];if(a[2]*b[2]+a[3]*b[3]>.6&&Math.abs(dx*a[2]+dz*a[3])<.135&&Math.abs(dz*a[2]-dx*a[3])<.06){rm.add(i);break}}}
const kp=CV.filter((c,i)=>!rm.has(i));console.log('CARS',CV.length,kp.length);CV.length=0;CV.push(...kp)}
const cgb=mrg([[.088,.02,.04,0,.019,0],[.05,.004,.036,-.004,.0475,0]]),cgk=mrg([[.052,.018,.036,-.004,.037,0]]),cgw=mrg([[.017,.016,.005,.026,.008,.019],[.017,.016,.005,-.026,.008,.019],[.017,.016,.005,.026,.008,-.019],[.017,.016,.005,-.026,.008,-.019]]),cgl=mrg([[.002,.006,.03,.0445,.021,0]]),cgr=mrg([[.002,.006,.032,-.0445,.022,0]]);
const CM=[inst(cgb,std('#fff',.28,{metalness:.2}),CV),inst(cgk,std('#141a20',.12),CV.map(()=>({c:'#fff'}))),inst(cgw,std('#141414',.9),CV.map(()=>({c:'#fff'}))),inst(cgl,new THREE.MeshBasicMaterial({color:'#fff3cf'}),CV.map(()=>({c:'#fff'}))),inst(cgr,new THREE.MeshBasicMaterial({color:'#e2281c'}),CV.map(()=>({c:'#fff'})))];CM[3].castShadow=CM[4].castShadow=false;
// ===== مشاة =====
const pdg=(()=>{const P=[],Q=[];for(const g0 of[new THREE.CapsuleGeometry(.0075,.02,4,10).translate(0,.0175,0)]){const g=g0.toNonIndexed();P.push(...g.attributes.position.array);Q.push(...g.attributes.normal.array)}const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute(P,3));g.setAttribute('normal',new THREE.Float32BufferAttribute(Q,3));return g})(),PD0=[];for(let i=0;i<330;i++){const e=R()<.55;PD0.push({x:e?803+R()*8:706+R()*7,y0:e?125+R()*1340:(R()<.5?345+R()*350:1170+R()*320),a:e?125:0,q:R(),s:(R()<.5?-1:1)*(4+R()*5),c:['#2f5d8a','#8a2f3a','#3a3f46','#c9a23a','#4f7a4a','#e8e2d6','#6b4a7a','#1f2a33'][R()*8|0]})}
const pm=inst(pdg,std('#fff',.9),PD0),phd=inst(new THREE.SphereGeometry(.0068,12,10).translate(0,.0425,0),std('#fff',.8),PD0.map(()=>({c:'#c99b76'})));
// خطوط مضوية على السايدين
const line=(P,w0,y,c,k=1.5)=>{const a=L(...P[0]),e=L(...P[1]),q=ribbon(new THREE.LineCurve3(Nv(a[0],0,a[1]),Nv(e[0],0,e[1])),w0,120,y,'#000',{flat:1,m:{emissive:c,emissiveIntensity:k}});q.receiveShadow=false;return q};
const GL0=[[[716,1492],[716,-380]],[[798,1480],[798,-380]],[[120,1558],[-760,1606]],[[578,1519],[222,1552]]].map((P,i)=>{const r=line(P,.026,.032,'#ff6a24',1.6);r.i=i;return r});
const GLB=[[[716,1492],[716,-380]],[[798,1480],[798,-380]],[[120,1558],[-760,1606]],[[578,1519],[222,1552]]].map((P,i)=>{const a=L(...P[0]),e=L(...P[1]),r=ribbon(new THREE.LineCurve3(Nv(a[0],0,a[1]),Nv(e[0],0,e[1])),.13,60,.031,'#000',{flat:1,m:{emissive:'#ff6a24',emissiveIntensity:1,transparent:true,opacity:.26,depthWrite:false}});r.i=i;return r});
// مناطق الكندي
const zone=(P,c)=>{const g=new THREE.Group();g.position.copy(SG.position);g.rotation.y=NA;const q=new THREE.Mesh(new THREE.ShapeGeometry(shp(P)),clear(c,.3));q.rotation.x=-Math.PI/2;q.position.y=.34;g.add(q);const e=glow(c,1.4);P.forEach((p,i)=>{const n=P[(i+1)%P.length],a=L(...p),d=L(...n),l=Math.hypot(a[0]-d[0],a[1]-d[1]),b0=box(g,l+.03,.03,.03,(a[0]+d[0])/2,.34,(a[1]+d[1])/2,e);b0.rotation.y=-Math.atan2(d[1]-a[1],d[0]-a[0]);const po=box(g,.02,.34,.02,a[0],.17,a[1],e)});g.m=q.material;sc.add(g);return g};
const Z2=zone([[-700,500],[110,480],[110,1520],[-700,1570]],TE),Z3=zone([[-430,-480],[690,-480],[690,245],[-430,480]],BL),ZH=BLK.slice(0,4).concat([BLK[5],BLK[6],BLK[8]]).map(P=>zone(P,BL));
// أسهم الدخول
const ar=(P,c,w0=.1)=>{const cv=new THREE.CatmullRomCurve3(P.map(p=>{const a=L(...p);return Nv(a[0],0,a[1])}),false,'centripetal'),r=ribbon(cv,w0,160,0,'#000',{flat:1,yf:u=>.42,m:{emissive:c,emissiveIntensity:1.5}});r.receiveShadow=false;const h=new THREE.Mesh(new THREE.ConeGeometry(.15,.32,4),glow(c,1.5));sc.add(h);r.cv=cv;r.h=h;return r};
const A2=ar([[757,1900],[757,1660],[700,1545],[400,1562],[60,1580],[-180,1400],[-260,1180]],OR),A3=ar([[757,1900],[757,1400],[757,700],[757,360],[690,285],[480,330],[380,180],[330,0]],OR);
// دبابيس الناس
const PG=(()=>{const a=new THREE.ConeGeometry(.045,.12,18).toNonIndexed();a.rotateX(Math.PI);a.translate(0,.06,0);const c=new THREE.SphereGeometry(.058,18,12).toNonIndexed();c.translate(0,.15,0);const g=new THREE.BufferGeometry();for(const k of['position','normal'])g.setAttribute(k,new THREE.Float32BufferAttribute([...a.attributes[k].array,...c.attributes[k].array],3));return g})(),PQ=HO.filter(([x,y])=>(inP(K2,x,y)&&x>-600||inP(K3,x,y)&&y>-420)&&R()<.13),PNI=inst(PG,std('#e2541f',.35,{emissive:'#c2401a',emissiveIntensity:.4}),PQ.map(()=>({c:'#fff'})));
// أعمدة السعر
const bp=(px,py)=>{const[u,v]=L(px,py);return{u,v}},c1=col(bp(598,1010),TE,.36,.42,1.4),c2=col(bp(690,1010),OR,.36,.5,1.6),bx0=bp(690,1010),bx1=bp(598,1010);
'''
o+=seg("function pin(p,t0","const PN=[")
o+='''
const QP=[[-5.6,2.4],[1.6,6],[3.4,3.4],[-3,-5.5],[6.5,-5.5],[-8,7.5]].map(([x,z],i)=>{const g=pin(new THREE.Vector3(x,.6,z),0);g.i=i;return g}),PNS=[...QP];
const D=180/Math.PI*FA,k=(t,px,py,y,d,az,el)=>{const p=N(...L(px,py));return[t,p[0],y,p[1],d,D+az,el]},near=(a,b0)=>a+360*Math.round((b0-a)/360);
const K=[k(0,757,1180,.16,2.9,-9,10),k(1.6,757,1040,.14,3.2,-3,13),k(T.A2+.4,757,960,.12,3.3,3,14),k(T.B1-.05,757,820,.1,3.8,8,18),k(T.B1+1.2,560,900,.0,13.5,-4,50),k(T.B2-.1,560,900,.0,14,2,52),k(T.B2+1.0,740,1060,.05,8.6,-4,36),k(T.C-.2,757,1120,.05,6.0,-10,29),k(T.C+.75,770,1100,.05,4.2,-20,25),k(T.C+1.5,770,1060,.1,3.7,-16,19),k(T.C+3.1,775,960,.12,3.1,-26,15),k(T.D1+.7,640,1010,.32,3.9,-2,19),k(T.D2+.6,642,1010,.42,4.1,7,17),k(T.D2+1.6,646,1010,.42,4.2,10,18),k(T.E2+.5,700,900,.0,14,2,38),k(T.E3+.3,757,1000,.1,5.2,4,17),k(T.E3+1.0,757,860,.1,4.4,-3,14),k(T.F+.7,690,1350,.05,3.1,-18,34),k(T.F+1.25,690,1330,.05,3.3,-15,36),k(T.F+2.3,300,820,.0,16,-6,45),k(T.G+.9,560,1250,.0,12,-2,38),k(T.G+2.2,120,1150,.0,14,-9,44),k(T.G+3.4,330,700,.0,15,5,46),k(T.H+1.0,-150,950,.05,8.5,14,34),k(T.H+2.2,60,450,.05,9.5,6,34),k(T.I+.7,757,1150,.12,3.4,8,14),k(T.I+2.3,757,800,.12,3.0,-4,12),k(T.J1-.2,757,640,.12,3.2,-12,13),k(T.J1+1.0,800,900,.14,2.5,-34,14),k(T.J3+.6,805,880,.14,2.3,-38,15),k(T.K+.4,800,800,.08,1.55,-30,13),k(T.K+1.6,800,690,.08,1.5,-24,13),k(T.L1+.3,757,900,.1,4.4,-4,26),k(T.L2+1.1,757,1000,.05,7.6,-3,35),k(T.L3+.7,500,960,.05,8.4,4,42),k(T.L3+1.4,500,960,.05,8.6,6,42),[T.M+1.1,FC[0]*.12,0,FC[1]*.12,34,D+10,43],[T.N+.2,FC[0]*.1,0,FC[1]*.1,34.5,D+17,42],k(T.N+1.6,700,900,.05,9.5,8,33),k(T.R1+.3,757,900,.1,6.4,2,26),k(T.R1+6,757,700,.1,8.5,-8,31)];
'''
o+="for(const k of K)k[4]=Math.log(k[4]);\n"+seg("function key(t,j)","const ov=document")
o+=seg("const ov=document","pp('بعدك بالإيجار'").replace("""<div id="vg"></div>""","""<div id="vg"></div><svg id="ld" width="1080" height="1920" style="position:absolute;inset:0"></svg>""")
o+='''
const RD0='background:linear-gradient(180deg,#d8402c,#a92a1c)',TL0='background:linear-gradient(180deg,#1f97a3,#15727c)',BL0='background:linear-gradient(180deg,#1b86d1,#1263a0)',UNT='<span style="font-size:.5em;font-weight:700;opacity:.85"> دينار/م²</span>';
pp('السوق واقف؟','',540,250,104,0,-1,T.A2-.1);pp('هذا الشارع','g',540,250,78,0,T.A2+.12,T.B1-.2);pp('ما سامع بالركود!','r',540,390,108,0,T.A2+.85,T.B1-.18,'y');
pp('الموصل','g',540,250,70,0,T.B1+.02,T.C-.3);pp('توزيع الكندي · قسم A','r',540,380,88,0,T.B1+.6,T.C-.28,'y');pp('السايدين التجاريات','',540,535,82,0,T.B2+.02,T.C-.26,'y',{css:'color:#ffb03a'});
pp('كانت أراضي فارغة','',540,262,92,0,T.C+.02,T.C+1.25);pp('وهسه','g',540,250,70,0,T.C+1.2,T.D1-.25);
pp('محلات','r',862,378,62,0,T.C+1.45,T.D1-.22,'y');pp('مولات','gr',572,378,62,0,T.C+2.0,T.D1-.2,'y');pp('كفتريات','',240,378,62,0,T.C+2.5,T.D1-.18,'y',{css:TL0});
pp('سعر المتر','g',540,250,78,0,T.D1+.1,T.E1-.1);pp('قبل سنتين','',0,0,50,0,T.D1+.15,T.E1-.1,'y',{w:Nv(bx1.u,.0,bx1.v+.2),dx:-90,dy:-30,mn:900});pp('اليوم','r',0,0,56,0,T.D2+.02,T.E1-.1,'y',{w:Nv(bx0.u,.0,bx0.v+.2),dx:90,dy:-30,mn:900});
const p1=pp('<span id="n1">0</span>','',0,0,74,0,T.D1+.75,T.E1-.1,'y',{w:Nv(bx1.u,.60,bx1.v),dx:-130,dy:-150,mn:400,css:TL0}),p2=pp('<span id="n2">0</span>','r',0,0,92,0,T.D2+.3,T.E1-.1,'y',{w:Nv(bx0.u,1.0,bx0.v),dx:90,dy:-170,mn:400});
pp('السوق كله واقف','',540,250,92,0,T.E2+.02,T.F-.3);pp('ليش هنا يركض؟','r',540,410,112,0,T.E3+.02,T.F-.28,'y');
pp(X+'السر ما بالأرض','',540,262,92,0,T.F+.05,T.F+1.35);pp('السر باللي وراها','r',540,262,108,0,T.F+1.3,T.G-.15,'y');
pp('المدخل الرئيسي','r',540,250,104,0,T.G+1.0,T.H-.25,'y');const kn=(h,z,a,css,b0)=>pp(h,'',0,0,76,0,a,b0,'y',{w:z,dx:0,dy:-60,mn:600,css});kn('الكندي الثانية',PP(-250,.34,1050),T.G+1.95,TL0,T.H-.1);kn('الكندي الثالثة',PP(170,.34,-60),T.G+2.75,BL0,T.H-.1);
pp('مناطق جديدة','g',540,250,78,0,T.H+.05,T.I-.25);pp('كثافة سكانية عالية','r',540,390,96,0,T.H+.95,T.I-.22,'y');
pp('آلاف الناس كل يوم','r',540,250,98,0,T.I+.4,T.J1-.25,'y');pp('رايحين راجعين','',540,410,80,0,T.I+1.25,T.J1-.22,'y');pp('من قدام المحلات','',540,545,64,0,T.I+2.3,T.J1-.2,'y');
pp('قاعدة احفظها','g',540,250,78,0,T.J1+.1,T.L1-.25);pp(X+'المتر بيش؟','',540,390,92,0,T.J3+.02,T.L1-.24,'y');pp(OK+'منو راح يمر من قدامها؟','gr',540,550,82,0,T.K+.3,T.L1-.22,'y');
pp('بس انتبه!','r',540,250,104,0,T.L1+.02,T.L2+.05,'y');pp('2,000,000'+UNT,'r',540,250,104,0,T.L2+.05,T.M-.3,'y');pp('سعر السايد التجاري','',540,415,78,0,T.L2+.75,T.M-.28,'y');pp(X+'ما سعر البيوت جوّا','',540,555,78,0,T.L3+.05,T.M-.26,'y',{css:BL0});
pp('برأيك','g',540,250,72,0,T.M+.05,T.R1-.35);pp('يا منطقة تتحرك بعدها؟','r',540,380,88,0,T.M+.65,T.R1-.33,'y');pp('اكتبها بالتعليقات','',540,535,76,0,T.N+.02,T.R1-.31,'y');pp('ويمكن تصير الحلقة الجاية','gr',540,670,62,0,T.N+.75,T.R1-.3,'y');
const nt=(h,a,b)=>pp(h,'',540,1580,26,0,a,b,'f',{css:'background:rgba(10,18,26,.55);color:#e8edf0;box-shadow:none;border:0;font-weight:500;padding:6px 20px 9px;border-radius:9px'});nt('رسم توضيحي مستوحى من خريطة التوزيع، المحلات ما حقيقية',3.0,T.D1-.1);nt('الأسعار تقريبية وتختلف من قطعة لقطعة',T.D1+.1,T.F-.2);nt('رسم توضيحي، حدود المناطق تقريبية',T.F+1.3,T.M-.2);
'''
fx=w.index('''o+=seg("pp('عقارات داود'"''');exec(w[fx:w.index("o+='''",fx)].strip())
o+=seg("// تباعد تلقائي","'''\nd=seg",w)
d=seg("window.draw=t=>{")
o+="const TN=new THREE.Vector3();"+d[:d.index(" // موجة القطع")]
o+='''
 const pu=.5+.5*Math.sin(t*5);
 // المحلات: تختفي عند "كانت فارغة" وترتفع عند "وهسه"
 SH.forEach(q=>{const a=T.C-.25+q.o*.25,b0=T.C+1.25+q.o*.75+(q.m?.35:0)+(q.cf?.6:0)*0+q.q*.25;let u=t<a?1:t<T.C+1?1-ss(a,a+.35,t):Math.max(0,back((t-b0)/.55));q.g.visible=u>.01;q.g.scale.y=Math.max(u,.001)});
 const emp=ss(T.C-.2,T.C+.2,t)*(1-ss(T.C+1.4,T.C+2.6,t)),den=(t<T.A2?mix(.5,.95,ss(1,T.A2,t)):t>T.E2-.2&&t<T.E3?.7:t>T.I-.6&&t<T.M?1:.8)*(1-emp*.88);
 CV.forEach((c,i)=>{let kk=(c.k+t*c.v/c.r.L)%1;const s0=c.q<den?1:.0001;c.r.c.getPointAt(kk,V);c.r.c.getTangentAt(kk,TN);const e=Math.min(1,Math.min(kk,1-kk)*40)*s0*1.12+.0001;M4.compose(V.setY(.0135),QQ.setFromAxisAngle(UP,Math.atan2(-TN.z,TN.x)),S.set(e,e,e));for(const m of CM)m.setMatrixAt(i,M4)});for(const m of CM)m.instanceMatrix.needsUpdate=true;
 PD0.forEach((p,i)=>{const on=p.q<(t>T.I-.5?1:.6)&&emp<.3,y=p.y0+Math.sin(p.q*50+t*.16*Math.sign(p.s))*26+p.s*0,a=N(...L(p.x,y)),e=on?.93:.0001;M4.compose(V.set(a[0],.023+Math.abs(Math.sin(t*7+p.q*40))*.0022,a[1]),QQ.setFromAxisAngle(UP,p.q*6),S.set(e,e,e));pm.setMatrixAt(i,M4);phd.setMatrixAt(i,M4)});pm.instanceMatrix.needsUpdate=phd.instanceMatrix.needsUpdate=true;
 {const f1=ss(T.B2-.1,T.B2+.9,t)*(t<T.C+.1?1:0),f2=ss(T.E3-.05,T.E3+.6,t)*(t<T.H?1:0),f3=ss(T.L2-.1,T.L2+.7,t)*(t<T.M+.4?1:0),f4=ss(T.R1-1.2,T.R1-.2,t),u=Math.max(f1,f2,f3,f4);for(const r of[...GL0,...GLB]){r.reveal(u);r.visible=u>.01}GL0.forEach(r=>r.material.emissiveIntensity=1.25+.6*pu)}
 {const u=t-T.D1;c1.set(t<T.E1+.6?.6*Math.max(0,back((u-.65)/.7))*(1-ss(T.E1-.1,T.E1+.4,t)):0);const v=t-T.D2;c2.set(t<T.E1+.6?1.0*Math.max(0,out((v-.15)/.95))*(1-ss(T.E1-.1,T.E1+.4,t)):0);document.getElementById('n1').textContent=(Math.round(1200*out((u-.65)/.7))*1000).toLocaleString('en-US');document.getElementById('n2').textContent=(Math.round(mix(1200,2000,out((v-.15)/.95)))*1000).toLocaleString('en-US')}
 [[Z2,T.F+1.35,T.G+2.0,T.H+.5],[Z3,T.F+1.6,T.G+2.75,T.H+.5]].forEach(([z,a,h,b0])=>{const u=Math.max(0,back((t-a)/.5))*(1-ss(b0,b0+.5,t));z.visible=t>a&&u>.01;z.scale.y=Math.max(u,.01);z.m.opacity=.2+.25*Math.max(0,1-Math.abs(t-h-.4)*1.2)});
 ZH.forEach((z,i)=>{const a=T.L3+.05+i*.06,u=Math.max(0,back((t-a)/.45))*(1-ss(T.M,T.M+.4,t));z.visible=t>a&&u>.01;z.scale.y=Math.max(u,.01)});
 [[A2,T.G+.9],[A3,T.G+1.7]].forEach(([r,a])=>{const u=ss(a,a+1.15,t),e=t<T.H+.25;r.reveal(u);r.visible=r.h.visible=u>.02&&e;if(u>.02){r.cv.getPointAt(Math.min(u,.999),V);r.cv.getTangentAt(Math.min(u,.999),TN);r.h.position.set(V.x,.42,V.z);r.h.quaternion.setFromUnitVectors(UP,TN.setY(0).normalize());r.h.scale.set(1,1,1)}});
 PQ.forEach(([x,y],i)=>{const a=T.H+.5+(i%17)*.07,u=back((t-a)/.4)*(t>a?1:0)*(1-ss(T.I+.1,T.I+.5,t)),p=N(...L(x,y));M4.compose(V.set(p[0],.19+Math.abs(Math.sin(t*2.4+i))*.03,p[1]),qN,S.setScalar(Math.max(u*1.25,.0001)));PNI.setMatrixAt(i,M4)});PNI.instanceMatrix.needsUpdate=true;PNI.visible=t>T.H&&t<T.I+.6;
 QP.forEach((g,i)=>{const a=T.M+.75+i*.16,u=(t-a)/.4;g.visible=u>0&&t<T.N+1.3;g.position.set(g.p.x,g.p.y+(1-out(u))*4+Math.abs(Math.sin(t*2.6+i))*.25,g.p.z);g.sz=.62});
'''
dd=seg(" const tx=key(t,1)"," const gh=ss(T.H2",b).replace("PN.forEach(g=>{if(!g.visible)return;","PNS.forEach(g=>{if(!g.visible)return;").replace("cam.near=d*.12","cam.near=d*.05")
o+=dd+" const gh=ss(T.N,T.R1+1,t);\n "+d[d.index("sun.color.set('#ffe6c4')"):d.index(" post(d,t);")].replace('mix(1.25,.85,gh)','mix(.88,.7,gh)').replace('sa=3.72+t*.008','sa=FA+SA+t*.005').replace('sr*.0011','sr*.0026')
o=o.replace("const TN=new","const SA=+(Q.get('sa')||3.47);const TN=new",1)
o+=" sun.intensity=5.5;hemi.intensity=.98;U.fd.value=1;\n post(d,t);\n document.getElementById('dim').style.opacity=ss(T.R1-.4,T.R1+.3,t)*.62;\n"
e=d[d.index(" for(const p of P){const i=(t-p.a)"):]
i=w.index('old="V.y=hgt');exec(w[i:w.index("o+=e",i)])
o+=e;open('main.js','w').write(o)
