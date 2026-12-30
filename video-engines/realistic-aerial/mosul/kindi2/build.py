# يبني main.js لفيديو "الكندي الثانية لو الثالثة" من مشهد الموصل. استعمال: python3 build.py <مجلد mosul>
import sys
R0=sys.argv[1];rd=lambda p:open(R0+'/'+p).read()
s=rd('main.js');b=rd('price/build.py');f=rd('farmland/build.py');w=rd('towers/build.py');st=rd('satir/build.py');kd=rd('kindi/build.py');wt=rd('watan2/build.py')
def seg(a,z=None,s=s):
    i=s.index(a);return s[i:s.index(z,i)] if z else s[i:]
o=s[:s.index("const roadH=new Map()")]
i=o.index(" vec2 sp=mat2(");j=o.index("float n5=",i);o=o[:i]+o[j:]
o=o.replace("sc.add(new THREE.HemisphereLight('#b4d0f2','#9a8a74',1.55));","const hemi=new THREE.HemisphereLight('#b4d0f2','#9a8a74',1.55);sc.add(hemi);")
o+=seg("const roadH=new Map()","const FR=(x,z)")
o+=seg("// ===== الموقع","const BLK=",kd).replace("(px-757)/PXU,(py-800)/PXU","(px-450)/PXU,(py-950)/PXU")
o+='''
const inP=(P,x,y)=>{let c=0;for(let i=0,j=P.length-1;i<P.length;j=i++){const[a,b]=P[i],[d,e]=P[j];if((b>y)!=(e>y)&&x<(d-a)*(y-b)/(e-b)+a)c=!c}return c};
// حدود الثانية والثالثة والشوارع الرئيسية منقولة بالتقريب من خريطة صاحب الصفحة
const K2=[[270,934],[180,936],[125,950],[90,980],[90,1058],[140,1110],[187,1195],[245,1240],[303,1298],[320,1350],[352,1395],[425,1440],[505,1535],[610,1635],[642,1598],[738,1545],[800,1440],[796,1388],[750,1342],[680,1285],[520,1142],[440,1072],[375,1002],[310,962]];
const K3=[[125,28],[90,35],[65,75],[45,215],[15,290],[8,470],[0,560],[0,788],[70,800],[125,793],[200,806],[265,885],[320,905],[440,968],[540,1105],[640,1198],[745,1258],[820,1300],[858,1306],[862,1200],[897,1060],[895,1000],[860,960],[842,900],[835,790],[730,755],[640,760],[570,765],[545,690],[560,497],[640,522],[740,525],[778,470],[782,402],[750,370],[695,345],[727,280],[732,100],[660,0],[600,-60],[330,-70]];
const MR=[[[-90,560],[175,566],[430,574],[530,566],[650,492],[790,480],[880,432],[1050,382],[1180,340]],[[-90,812],[80,818],[180,842],[292,880],[370,965],[510,1132],[640,1240],[790,1372],[960,1300],[1180,1215]],[[516,1142],[325,1330],[430,1440],[612,1660],[790,1850]],[[430,1440],[320,1545],[190,1655],[95,1850]],[[320,1540],[505,1775],[560,1850]],[[442,575],[458,690],[425,800],[300,885]],[[560,500],[600,395],[545,200],[440,90],[330,-60]]],MW=[24,30,30,30,24,17,17];
const segD=(x,y,a,b)=>{const dx=b[0]-a[0],dy=b[1]-a[1],k=cl(((x-a[0])*dx+(y-a[1])*dy)/(dx*dx+dy*dy));return Math.hypot(x-a[0]-k*dx,y-a[1]-k*dy)},rdD=(x,y)=>{let m=1e4;MR.forEach((P,i)=>{for(let j=1;j<P.length;j++)m=Math.min(m,segD(x,y,P[j-1],P[j])-MW[i]/2)});return m};
const M1=[590,1395],M2=[330,455],M3=[680,1010],M4p=[250,700],LT0=[412,1255],STG=[45,1450],CLR=[[...M1,42],[...M2,42],[...M3,42],[...M4p,42],[...LT0,34],[...STG,150]],SBK=[[[150,130],[330,130],[330,330],[150,330]],[[90,610],[270,610],[270,770],[90,770]],[[540,830],[700,830],[700,950],[540,950]]];
// اتجاه الشوارع يتغير حسب المنطقة
const ang=(x,y)=>inP(K2,x,y)?(y<1330-(x-325)*.98+12||y>1500||x>690&&y>1330?45:-9):inP(K3,x,y)?(y<200?32:y<345?-38:y<800?3:x<470?48:14):x<560&&y>1500?48:-26;
const HO=[],ST0=[];for(const A0 of[45,-9,32,-38,3,48,14,-26]){const a=A0*Math.PI/180,c=Math.cos(a),n=Math.sin(a);for(let i=-40;i<=40;i++)for(let j=-80;j<=80;j++){const gx=i*26+Math.floor(i/10)*13,gy=j*17+Math.floor(j/2)*11,x=550+gx*c-gy*n,y=850+gx*n+gy*c;if(x<-70||x>1130||y<-90||y>1800||ang(x,y)!=A0)continue;const z2=inP(K2,x,y),z3=!z2&&inP(K3,x,y);if(CLR.some(q=>Math.hypot(x-q[0],y-q[1])<q[2])||[M1,M2,M3,M4p].some(m=>Math.abs(x-m[0])<44&&y>m[1]&&y<m[1]+82))continue;
 let sk=.06;if(z3)sk=y<120?.72:y<330?.42:.1;else if(!z2){sk=x>560&&y>1330?.1:x>880&&y>930?.3:x>800&&y>290&&y<545?.18:x<540&&y>1560&&x>120?.12:1.1;if(y>1790||x>1080)sk=1.1}
 if(rdD(x,y)<11)continue;if((j%2+2)%2==0){const cx=x-n*15,cy=y+c*15,q2=inP(K2,cx,cy)||inP(K3,cx,cy);ST0.push([x,y,a,(z2||z3)?q2&&ang(cx,cy)==A0:sk<.9&&!q2])};if(R()<sk)continue;const p=N(...L(x,y)),h=(R()<.14?.19:.085)+R()*.06;add(p[0],p[1],26/PXU*(.76+R()*.14),17/PXU*(.76+R()*.12),h,NA-a,{c:['#e6dcc6','#d8c6a4','#efe9dc','#cdbb9c','#dfd2ba','#c9b18a'][R()*6|0]});HO.push([x,y,z2?2:z3?3:0])}}
'''
o+=seg("const FR=(x,z)","// ===== قطع وطن =====")
o+=seg("vg.setAttribute('aS'","// أشجار")
o+=seg("// أشجار","LOT.forEach((l,i)=>{if(i!=lotI&&R()<.55)")
o+='''
const tp=(px,py,s0,t0)=>{const p=N(...L(px,py));tree(p[0],p[1],s0,t0)};
HO.forEach(([x,y],i)=>{if(R()<.14)tp(x+(R()-.5)*20,y+11,.015+R()*.014)});
for(const m of[M1,M2,M3,M4p])for(let i=0;i<7;i++)tp(m[0]-34+i*11.4,m[1]+31,.02+R()*.01);
for(let i=0;i<120;i++){const x=930+R()*170,y=560+R()*330;if(rdD(x,y)>8)tp(x,y,.025+R()*.03)}for(let i=0;i<46;i++)tp(-40+R()*130,1190+R()*120,.03+R()*.03);
'''
o+=seg("const ig=new THREE.IcosahedronGeometry","// آليات")+seg("// العائلة","{const[x,z]=frS(HL.u")+"sc.add(fam);\n"
o+=seg("const CC=new THREE.Color();","function lot(P,c)",b)
o+="sun.shadow.normalBias=.006;const RE='#ff3b2a',GR='#58c03a',BL='#28a8ff';\n"+seg("function frame(P,c","'''\no+=seg(\"function col",f)+seg("function col(P,c,w","const cA=col",b)
o+=seg("const std=(c","const mg=l=>",st)
o+=seg("await Promise.all([500,700,900]","function screen(t)",wt)
o+='''
// ===== أرض الحي: لوحة وحدة مرسومة من الخريطة (رمل، بلوكات، شوارع) =====
{const Q0=2.6,X0=-170,Y0=-190,CW0=1380,CH0=2130,c=document.createElement('canvas');c.width=CW0*Q0;c.height=CH0*Q0;const g=c.getContext('2d');g.scale(Q0,Q0);g.translate(-X0,-Y0);g.fillStyle='#b6a180';g.fillRect(X0,Y0,CW0,CH0);
 const bl=(x,y,r,k)=>{const q=g.createRadialGradient(x,y,0,x,y,r);q.addColorStop(0,k);q.addColorStop(1,'rgba(0,0,0,0)');g.fillStyle=q;g.fillRect(x-r,y-r,2*r,2*r)};for(let i=0;i<150;i++)bl(X0+R()*CW0,Y0+R()*CH0,40+R()*130,R()<.5?'rgba(120,96,66,.17)':'rgba(222,204,168,.2)');for(let i=0;i<9;i++)bl(940+R()*200,570+R()*300,50+R()*60,'rgba(92,110,52,.5)');for(let i=0;i<5;i++)bl(R()*90,1190+R()*120,40+R()*50,'rgba(92,110,52,.45)');
 const path=(P,cl0)=>{g.beginPath();P.forEach((p,i)=>i?g.lineTo(...p):g.moveTo(...p));if(cl0)g.closePath()};
 g.fillStyle='#aa9a80';path(K2,1);g.fill();path(K3,1);g.fill();
 // شوارع فرعية بين صفوف البيوت
 g.fillStyle='#6a675f';for(const[x,y,a,on]of ST0){if(!on)continue;g.save();g.translate(x,y);g.rotate(a);g.fillRect(-19,11,38.5,8);g.restore()}
 g.lineJoin=g.lineCap='round';MR.forEach((P,i)=>{path(P);g.strokeStyle='#cfc4a8';g.lineWidth=MW[i]+4;g.stroke()});MR.forEach((P,i)=>{path(P);g.strokeStyle='#4a4b4e';g.lineWidth=MW[i];g.stroke()});MR.forEach((P,i)=>{if(MW[i]>20){path(P);g.strokeStyle='#d8cfae';g.lineWidth=4;g.stroke();g.strokeStyle='#5f8a38';g.lineWidth=2.6;g.stroke()}g.lineCap='butt';for(const s0 of MW[i]>20?[-.27,.27]:[0]){g.setLineDash([7,8]);g.strokeStyle='rgba(240,238,228,.85)';g.lineWidth=.9;g.save();g.beginPath();for(let j=1;j<P.length;j++){const a=P[j-1],e=P[j],l=Math.hypot(e[0]-a[0],e[1]-a[1]),nx=-(e[1]-a[1])/l*MW[i]*s0,ny=(e[0]-a[0])/l*MW[i]*s0;g.moveTo(a[0]+nx,a[1]+ny);g.lineTo(e[0]+nx,e[1]+ny)}g.stroke();g.restore();g.setLineDash([])}g.lineCap='round'});
 // قطعة الاختيار وساحات الجوامع
 for(const m of[M1,M2,M3,M4p]){g.fillStyle='#d6cbb2';g.fillRect(m[0]-39,m[1]-33,78,66)}g.fillStyle='#c0a67c';g.fillRect(LT0[0]-26,LT0[1]-22,52,44);
 for(let i=0;i<70000;i++){g.fillStyle=R()<.5?'rgba(60,48,32,.13)':'rgba(250,240,215,.11)';const r=.5+R()*1.5;g.fillRect(X0+R()*CW0,Y0+R()*CH0,r,r)}
 const al=document.createElement('canvas');al.width=al.height=512;const ag=al.getContext('2d');ag.fillStyle='#000';ag.fillRect(0,0,512,512);ag.filter='blur(16px)';ag.fillStyle='#fff';ag.fillRect(36,28,440,456);
 const t=new THREE.CanvasTexture(c);t.colorSpace=THREE.SRGBColorSpace;t.anisotropy=16;const q=new THREE.Mesh(new THREE.PlaneGeometry(CW0/PXU,CH0/PXU),new THREE.MeshStandardMaterial({map:t,alphaMap:new THREE.CanvasTexture(al),transparent:true,roughness:1,depthWrite:false}));q.rotation.x=-Math.PI/2;const G=new THREE.Group();G.position.set(FC[0],0,FC[1]);G.rotation.y=NA;const e=L(X0+CW0/2,Y0+CH0/2);q.position.set(e[0],.006,e[1]);q.receiveShadow=true;G.add(q);sc.add(G)}
// ===== جوامع =====
const mosque=([px,py],dc,ry)=>{const[u,v]=L(px,py),g=grp(u,v,.008);const W1=std('#f0e8d6'),W2=std('#d9c9a6'),DM=std(dc,.35),GO=std('#d9a93a',.3,{metalness:.6}),DK=std('#2a3b46',.2);SB(g,.4,.13,.26,0,.065,-.05,W1);SB(g,.415,.014,.275,0,.135,-.05,W2);SB(g,.14,.15,.03,0,.075,.09,W2);
 const cy=(r1,r2,h,x,y,z,m,k=32)=>{const q=new THREE.Mesh(new THREE.CylinderGeometry(r1,r2,h,k),m);q.position.set(x,y,z);q.castShadow=q.receiveShadow=true;g.add(q);return q},sp=(r,x,y,z,m,sy=1)=>{const q=new THREE.Mesh(new THREE.SphereGeometry(r,36,24),m);q.scale.y=sy;q.position.set(x,y,z);q.castShadow=true;g.add(q)};
 cy(.098,.1,.045,0,.162,-.05,W1);sp(.1,0,.19,-.05,DM,1.12);cy(.004,.006,.05,0,.325,-.05,GO);sp(.009,0,.35,-.05,GO);for(const s0 of[-1,1]){cy(.036,.037,.02,s0*.145,.15,-.05,W1);sp(.036,s0*.145,.16,-.05,DM,1.1)}
 const mx=.215,mz=.06;SB(g,.062,.14,.062,mx,.07,mz,W2);cy(.022,.026,.3,mx,.29,mz,W1);cy(.04,.026,.02,mx,.39,mz,W2);cy(.017,.02,.09,mx,.445,mz,W1);cy(.029,.02,.012,mx,.47,mz,W2);sp(.021,mx,.495,mz,DM,1.5);cy(.002,.003,.04,mx,.54,mz,GO);
 const ah=(x,y,z,r0,w0=.03,h=.062)=>{const q=new THREE.Mesh(new THREE.ShapeGeometry((()=>{const s1=new THREE.Shape();s1.moveTo(-w0/2,0);s1.lineTo(w0/2,0);s1.lineTo(w0/2,h*.62);s1.quadraticCurveTo(w0/2,h*.9,0,h);s1.quadraticCurveTo(-w0/2,h*.9,-w0/2,h*.62);return s1})(),10),DK);q.position.set(x,y,z);q.rotation.y=r0;g.add(q)};for(const x of[-.165,-.12,.12])ah(x,.035,.0812,0);ah(0,.012,.1062,0,.052,.105);for(const s0 of[-1,1])for(const z of[-.13,-.07,-.01])ah(s0*.2012,.035,z,s0*Math.PI/2);
 for(const s0 of[-1,1])SB(g,.012,.04,.44,s0*.285,.02,0,W2);SB(g,.57,.04,.012,0,.02,-.22,W2);for(const s0 of[-1,1])SB(g,.22,.04,.012,s0*.175,.02,.22,W2);g.rotation.y=NA+(ry||0);g.scale.setScalar(1.02);return g};
mosque(M1,'#2f8f86',0);mosque(M2,'#3a7fb0',0);mosque(M3,'#c9a04a',0);mosque(M4p,'#4f8f4a',0);
// ===== موبايل وسند وعربون =====
'''
o=o.replace("PHB=grp(0,.1)","PHB=grp(...L(...STG))")
o+='''
const poly=(g,P,k,ox,oy,c,fl)=>{g.beginPath();P.forEach((p,i)=>i?g.lineTo(ox+p[0]*k,oy+p[1]*k):g.moveTo(ox+p[0]*k,oy+p[1]*k));g.closePath();g.fillStyle=fl;g.fill();g.strokeStyle=c;g.lineWidth=9;g.stroke()},mapD=(g,k,ox,oy)=>{g.save();g.beginPath();g.rect(0,190,660,1110);g.clip();g.fillStyle='#e6dfcc';g.fillRect(0,190,660,1110);g.lineJoin='round';MR.forEach((P,i)=>{g.beginPath();P.forEach((p,j)=>j?g.lineTo(ox+p[0]*k,oy+p[1]*k):g.moveTo(ox+p[0]*k,oy+p[1]*k));g.strokeStyle='#fff';g.lineWidth=MW[i]*.62;g.stroke()});poly(g,K3,k,ox,oy,'#3f8a28','rgba(88,192,58,.32)');poly(g,K2,k,ox,oy,'#d8402c','rgba(255,90,60,.32)');g.restore()},pinD=(g,x,y,r)=>{g.fillStyle='#c9371f';g.beginPath();g.arc(x,y-r*2,r,Math.PI*.85,Math.PI*2.15);g.lineTo(x,y);g.fill();g.fillStyle='#fff';g.beginPath();g.arc(x,y-r*2,r*.42,0,7);g.fill()};
function screen(t){const g=SCN.g,W0=660;g.fillStyle='#eef1f0';g.fillRect(0,0,W0,1300);const hd=(s,c)=>{RR(g,0,0,W0,190,0,c);RR(g,250,22,160,30,15,'#1a2027');TX(g,s,330,122,64,'#fff')};
 if(t<T.F3+1.75){ // منشور بيع
  const q=t-T.F2,hi=q>.1;hd('منشور بيع','#2b6f86');RR(g,40,225,580,430,28,'#cdb68c');g.fillStyle='#b89d70';for(let i=0;i<5;i++)g.fillRect(40,300+i*78,580,6);g.save();g.translate(330,455);g.rotate(-.12);g.strokeStyle='#fff';g.lineWidth=12;g.setLineDash([34,20]);g.strokeRect(-170,-110,340,220);g.setLineDash([]);g.restore();RR(g,60,250,190,80,18,'#d8402c');TX(g,'للبيع',155,290,54,'#fff');
  TX(g,'أرض بالكندي',330,735,86);const p=hi?1+.035*Math.sin(q*9):1;RR(g,330-285*p,900-85*p,570*p,170*p,30,hi?'#ffd76a':'#fff');TX(g,'قرب جامع: ؟',330,902,78*p,hi?'#8a3a12':'#5a6a75');if(t>T.F3+.1){TX(g,'الثانية؟',480,1110,76,'#d8402c');TX(g,'الثالثة؟',180,1110,76,'#3f8a28')}else for(let i=0;i<3;i++)RR(g,90+i*40,1050+i*62,480-i*80,28,14,'#d3dadc')}
 else if(t<T.I1-.1){hd('موقع القطعة','#3f6d2a');mapD(g,.62,62,255);const u=out((t-T.G3-.55)/.4);if(u>0){const x=62+LT0[0]*.62,y=255+LT0[1]*.62;g.strokeStyle='rgba(201,55,31,'+(.7*(1-(t*1.3)%1))+')';g.lineWidth=8;g.beginPath();g.arc(x,y,20+70*((t*1.3)%1),0,7);g.stroke();pinD(g,x,y-(1-u)*300,46)}}
 else{hd('دزها لصاحبك','#1b86d1');['صاحبي','أخويا','ابن عمي','جيراننا'].forEach((n,i)=>{const y=240+i*225,on=t>T.I1+.3+i*.27;RR(g,40,y,580,195,30,'#fff');g.fillStyle=['#c9552b','#2b6f86','#5f8a3a','#7a4f86'][i];g.beginPath();g.arc(535,y+97,58,0,7);g.fill();g.fillStyle='#fff';g.beginPath();g.arc(535,y+80,20,0,7);g.fill();g.beginPath();g.ellipse(535,y+132,34,26,0,Math.PI,0);g.fill();TX(g,n,320,y+99,60);if(on)MK(g,120,y+97,46*back((t-T.I1-.3-i*.27)/.3),1);else{g.strokeStyle='#b9c2c7';g.lineWidth=6;g.beginPath();g.arc(120,y+97,42,0,7);g.stroke()}})}
 SCN.t.needsUpdate=true}
const mkS=(ti,l1,l2,c)=>{const k=CV2(1000,720),g=k.g;g.fillStyle='#f8f2e0';g.fillRect(0,0,1000,720);g.strokeStyle=c;g.lineWidth=14;g.strokeRect(26,26,948,668);g.lineWidth=4;g.strokeRect(48,48,904,624);TX(g,ti,500,128,76,c);g.fillStyle=c;g.fillRect(330,185,340,6);TX(g,l1,500,290,l1.length>11?96:124);if(l2)TX(g,l2,560,420,l2.length>9?84:104,'#3f6d2a');for(let i=l2?0:-2;i<2;i++)RR(g,470-(i&1)*70,l2?540+i*54:545+i*54,430+(i&1)*70,22,11,'#ddd3b8');TX(g,'نموذج توضيحي',780,655,34,'#9a8f78',500);k.t.needsUpdate=true;const G=new THREE.Group(),q=new THREE.Mesh(slabG(1.36,.98,.03,.02),std('#e4dabf'));q.castShadow=true;G.add(q);const fc=face(1.35,.97,.025,k.t);fc.position.z=.0175;G.add(fc);
 const sm=CV2(300,300),h=sm.g;h.strokeStyle=c;h.lineWidth=12;h.beginPath();h.arc(150,150,130,0,7);h.stroke();h.lineWidth=5;h.beginPath();h.arc(150,150,108,0,7);h.stroke();TX(h,'طابو',150,155,92,c);sm.t.needsUpdate=true;const sq=new THREE.Mesh(new THREE.PlaneGeometry(.29,.29),new THREE.MeshBasicMaterial({map:sm.t,transparent:true}));sq.position.set(-.46,-.29,.022);sq.rotation.z=.25;G.add(sq);G.st=sq;sc.add(G);return G};
const DC2=mkS('سند الكندي الثانية','طابو زهور','ملك صرف','#b8371f'),DC3=mkS('سند الكندي الثالثة','طابو تلكيف','','#3f6d2a'),DC=mkS('اقرأ السند','شوف نوع السند','وشوف أي طابو','#22506b');
// رزمة العربون
const MNY=grp(...L(...STG));{const k=CV2(600,280),g=k.g;g.fillStyle='#7f9a6a';g.fillRect(0,0,600,280);g.strokeStyle='#e9efdc';g.lineWidth=10;g.strokeRect(18,18,564,244);TX(g,'عربون',300,146,110,'#f6f7ec');k.t.needsUpdate=true;for(const[x,y,z,r]of[[-.42,.06,0,.05],[.42,.06,.03,-.06],[0,.06,.3,.02],[-.2,.18,.08,-.08],[.25,.18,.1,.09],[.02,.3,.1,.03]]){const G=new THREE.Group();G.position.set(x,y,z);G.rotation.y=r;MNY.add(G);SB(G,.7,.11,.33,0,0,0,std('#8aa574'));for(let i=-2;i<3;i++)SB(G,.704,.004,.334,0,i*.02,0,std('#6d8759'));SB(G,.12,.114,.336,0,0,0,std('#f3ead0'));const q=new THREE.Mesh(new THREE.PlaneGeometry(.68,.31),new THREE.MeshStandardMaterial({map:k.t,roughness:.9}));q.rotation.x=-Math.PI/2;q.position.y=.058;q.receiveShadow=true;G.add(q)}}
// لوحة إعلان البيع
const BRD=grp(...L(...STG));let BPN;{const mk=(a,b2)=>{const k=CV2(1000,620),g=k.g;g.fillStyle='#fbf7ec';g.fillRect(0,0,1000,620);RR(g,0,0,1000,200,0,'#c9371f');TX(g,'للبيع',500,104,140,'#fff');TX(g,a,500,315,104);TX(g,b2,500,480,140,'#c9371f');k.t.needsUpdate=true;return k.t};BPN=new THREE.Group();BPN.position.y=.86;BRD.add(BPN);const q=new THREE.Mesh(slabG(1.5,.94,.03,.05),std('#8a5a32'));q.castShadow=q.receiveShadow=true;BPN.add(q);const fc=face(1.44,.88,.02,mk('أرض بالكندي','الثانية'));fc.position.z=.0325;BPN.add(fc);for(const s0 of[-1,1])SB(BRD,.05,.5,.05,s0*.5,.25,-.02,std('#6b4526'))}
// ===== الناس =====
'''
o+=seg("const pdg=(()=>","PD0=[]",kd).rstrip().rstrip(',')+';'
o+='''
const CW=[];for(let i=0;i<420;i++){const a=-1.25+R()*2.5,r=.62+R()*1.5,u=Math.sin(a)*r*1.05,v=.12+Math.cos(a)*r*.62;if(CW.some(q=>Math.hypot(q.u-u,q.v-v)<.05))continue;CW.push({u,v,r,q:R(),c:['#2f5d8a','#8a2f3a','#3a3f46','#c9a23a','#4f7a4a','#e8e2d6','#6b4a7a','#c65a2e'][R()*8|0]})}
const cwm=inst(pdg,std('#fff',.9),CW),cwh=inst(new THREE.SphereGeometry(.0068,10,8).translate(0,.0425,0),std('#fff',.8),CW.map(()=>({c:'#c99b76'})));
// ===== سياج مضوي حول الثانية والثالثة =====
const shp=P=>new THREE.Shape(P.map(p=>{const[u,v]=L(p[0],p[1]);return new THREE.Vector2(u,-v)}));
const smooth=P=>new THREE.CatmullRomCurve3(P.map(p=>{const[u,v]=L(...p);return new THREE.Vector3(u,0,v)}),true,'centripetal').getSpacedPoints(300);
const zone=(P,c,H0)=>{const g=new THREE.Group();g.position.set(FC[0],0,FC[1]);g.rotation.y=NA;const Q0=smooth(P),n=Q0.length,v=[],ix=[];Q0.forEach((p,i)=>{v.push(p.x,.01,p.z,p.x,H0,p.z);if(i<n-1){const k=i*2;ix.push(k,k+1,k+2,k+1,k+3,k+2)}});const e=new THREE.BufferGeometry();e.setAttribute('position',new THREE.Float32BufferAttribute(v,3));e.setIndex(ix);const wl=new THREE.Mesh(e,clear(c,.3));g.add(wl);const tb=(y,r)=>g.add(new THREE.Mesh(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(Q0.slice(0,-1).map(p=>new THREE.Vector3(p.x,y,p.z)),true),500,r,8,true),glow(c,1.45)));tb(H0,.022);tb(.02,.016);const q=new THREE.Mesh(new THREE.ShapeGeometry(shp(P)),clear(c,.3));q.rotation.x=-Math.PI/2;q.position.y=.02;const q2=q.clone();q2.position.y=H0;q2.material=clear(c,.24);g.add(q2);g.m=q2.material;g.w=wl.material;sc.add(g);return g};
const Z2=zone(K2,'#ff3b22',.34),Z3=zone(K3,'#4fc22f',.34),SB3=SBK.map((P,i)=>zone(P,[OR,BL,'#ffc247'][i],.4));
// أعمدة السعر والأسهم
const uv=(p)=>{const[u,v]=L(...p);return{u,v}},c2=col(uv([455,1250]),'#ff5a3a',.5,.45,1.5),c3=col(uv([400,640]),GR,.5,.45,1.4);
const ar=(P,c,w0,h0,yb=.42)=>{const cv=new THREE.CatmullRomCurve3(P.map(p=>{const a=L(...p);return Nv(a[0],0,a[1])}),false,'centripetal'),yf=u=>yb+h0*Math.sin(Math.PI*u),r=ribbon(cv,w0,160,0,'#000',{flat:1,yf,m:{emissive:c,emissiveIntensity:1.5}});r.receiveShadow=false;const h=new THREE.Mesh(new THREE.ConeGeometry(.17,.36,4),glow(c,1.5));sc.add(h);r.cv=cv;r.h=h;r.yf=yf;return r};
const A1a=ar([[470,1230],[250,820],[300,120]],'#ffb030',.11,1.3),A2a=ar([[560,1720],[470,1300],[420,900],[330,300]],BL,.12,0,.46);
const flA=[[470,1250],[330,350],[900,1050],[700,1650]].map((p,i)=>ar([[STG[0]+20,STG[1]-20],[(STG[0]+p[0])/2+30,(STG[1]+p[1])/2],p],[OR,GR,BL,'#ffc247'][i],.06,1.0,.5));
const hl=frame(uv(LT0),OR,.42,.35,1.9,.03);
'''
o+=seg("function pin(p,t0","const PN=[")
o+='''
const pinL=pin(PP(LT0[0],.05,LT0[1]),0),pinF=pin(PP(470,.4,1230),0),PNM=[M1,M2,M3,M4p].map(m=>{const g=pin(Nv(L(...m)[0],.41,L(...m)[1]-.05),0);return g}),PNS=[pinL,pinF,...PNM];
const D=180/Math.PI*FA,k=(t,px,py,y,d,az,el)=>{const p=N(...L(px,py));return[t,p[0],y,p[1],d,D+az,el]};
const SX=STG[0],SY=STG[1],K=[k(0,430,1130,0,18.5,-7,50),k(1.9,430,1110,0,19.5,2,53),k(T.A2+.5,430,1040,0,17,7,47),k(T.A3+1.1,430,960,.35,12.6,10,34),k(T.A3+2.9,430,960,.4,12.2,3,31),k(T.B1+.35,SX,SY-10,.72,6.4,-12,11),k(T.B1+2.1,SX,SY-10,.7,5.7,-4,12),k(T.B2+.75,420,820,.2,14.5,2,40),k(T.B3+1.3,330,110,.2,13.5,8,38),k(T.C1+.1,440,1240,.05,8.4,4,39),k(T.C1+2.2,440,1250,.05,7.4,-6,36),k(T.C2+.3,440,1210,.75,5.4,-9,12),k(T.C2+1.5,440,1210,.75,5.0,-2,12),k(T.C3+.75,M1[0],M1[1],.34,3.0,-20,18),k(T.C3+2.2,M1[0],M1[1],.36,2.6,6,17),k(T.D1+.8,430,880,.1,15,3,46),k(T.D1+1.8,410,760,.1,14.5,8,45),k(T.D2+.75,400,520,.1,11,4,42),k(T.D2+2.0,440,1100,.8,4.9,8,13),k(T.D2+3.0,440,1100,.8,4.6,2,13),k(T.D3+.6,370,560,.1,13.4,-4,49),k(T.D3+2.1,370,550,.1,13,4,48),k(T.E1+.95,360,520,.2,5.2,8,24),k(T.E2+1.0,M2[0],M2[1],.35,2.8,-12,18),k(T.E3+.95,M3[0],M3[1],.35,2.8,10,18),k(T.E3+2.5,M4p[0],M4p[1],.35,2.7,-6,17),k(T.F1+.5,SX,SY,.8,4.7,-12,9),k(T.F2+.7,SX,SY,.8,3.9,2,9),k(T.F3+1.2,SX,SY,.8,4.0,10,9),k(T.G1+.5,SX,SY,.42,3.9,-8,15),k(T.G2+.45,SX,SY,.75,5.3,4,11),k(T.G3+.55,SX,SY,.8,4.3,8,10),k(T.G3+1.35,SX,SY,.8,3.9,2,10),k(T.G3+2.35,LT0[0],LT0[1],.08,1.7,-22,19),k(T.H1+.35,SX,SY-10,.7,6,-8,11),k(T.H1+.9,SX,SY-10,.7,5.7,-4,11),k(T.H2+.75,LT0[0],LT0[1],.14,2.6,10,24),k(T.I1+.5,SX,SY,.8,4.3,-6,10),k(T.I1+1.9,SX+26,SY-14,.66,6.0,-3,14),k(T.R1+.5,430,1000,.1,13,6,37),k(T.R1+6,430,850,.1,16,15,43)];
'''
o+="for(const k of K)k[4]=Math.log(k[4]);\n"+seg("function key(t,j)","const ov=document")
o+=seg("const ov=document","pp('بعدك بالإيجار'").replace("""<div id="vg"></div>""","""<div id="vg"></div><svg id="ld" width="1080" height="1920" style="position:absolute;inset:0"></svg>""")
o+='''
const RD0='background:linear-gradient(180deg,#d8402c,#a92a1c)',GN0='background:linear-gradient(180deg,#4f9a35,#356e22)',BL0='background:linear-gradient(180deg,#1b86d1,#1263a0)';
const zl=(a,b0,z=70)=>{pp('الكندي الثانية','r',0,0,z,0,a[0],b0,'y',{w:PP(450,.34,1250),dx:0,dy:-50,mn:520,css:RD0});pp('الكندي الثالثة','gr',0,0,z,0,a[1],b0,'y',{w:PP(400,.34,560),dx:0,dy:-50,mn:480,css:GN0})};
pp('الكندي','',540,240,110,0,-1,T.A2-.12);zl([T.A1+.5,T.A1+1.3],T.A3+.55,72);pp('نفس الاسم','r',540,240,104,0,T.A2+.02,T.A3+.75,'y');
pp('بس الفرق بالسعر','',540,240,88,0,T.A3+.85,T.B1-.25);pp('ممكن يطلع ملايين!','r',540,385,104,0,T.A3+1.95,T.B1-.24,'y');
pp('الثانية','r',0,0,66,0,T.A3+1.0,T.B1-.24,'y',{w:PP(455,1.55,1250),dx:0,dy:-110,mn:560,css:RD0});pp('الثالثة','gr',0,0,66,0,T.A3+1.25,T.B1-.24,'y',{w:PP(400,.9,640),dx:0,dy:-110,mn:540,css:GN0});
pp('كثير ناس تشتري','',540,240,88,0,T.B1+.05,T.B2-.12);pp('على الاسم بس!','r',540,385,104,0,T.B1+1.05,T.B2-.1,'y');
pp('وتطلع الأرض','',540,240,84,0,T.B2+.02,T.C1-.25);pp('بنهايات الكندي الثالثة','gr',540,380,92,0,T.B3+.05,T.C1-.24,'y',{css:GN0});
pp('الكندي الثانية','r',540,240,104,0,T.C1+.02,T.D1-.25,'x',{css:RD0});pp('أراضي موظفي منشأة الكندي','',540,395,74,0,T.C1+.85,T.C2-.12,'y');pp('طابو زهور · ملك صرف','',540,395,80,0,T.C2+.1,T.C3-.1,'y');pp('جامع الدكتور مقبل','',540,395,88,0,T.C3+.75,T.D1-.24,'y');
pp('الكندي الثالثة','gr',540,240,104,0,T.D1+.02,T.F1-.25,'x',{css:GN0});pp('أعمق من الثانية','',540,395,86,0,T.D1+.85,T.D2-.12,'y');pp('أراضي الجمعيات','',540,395,86,0,T.D2+.3,T.D2+1.4,'y');pp('وأراضي طابو تلكيف','',540,395,82,0,T.D2+1.5,T.D3-.12,'y');
[['الشبكات',.15,0,'background:#d2602c'],['الإسكان',.72,1,'background:#1b78bb'],['المعلمين',1.35,2,'background:#b9831a']].forEach(([h,a,i,css])=>{const q=SBK[i];pp(h,'',0,0,70,0,T.D3+a,T.E1-.2,'y',{w:PP((q[0][0]+q[1][0])/2,.4,(q[0][1]+q[2][1])/2),dx:0,dy:-60,mn:440,css})});
pp('النقاط الدالة','',540,395,84,0,T.E1+.02,T.E2+.05,'y');pp('جامع شاهين الرجبو','',540,395,86,0,T.E2+.1,T.E3+.12,'y');pp('جامع الصفوة','',540,395,90,0,T.E3+.2,T.E3+1.3,'y');pp('جامع الباقيات الصالحات','',540,395,78,0,T.E3+1.42,T.F1-.24,'y');
pp('شفت منشور بيع؟','',540,240,92,0,T.F1+.05,T.G1-.2);pp('شوف النقطة الدالة','r',540,390,96,0,T.F2+.05,T.F3-.02,'y');pp('وتعرف أي كندي يقصد','gr',540,390,84,0,T.F3+.03,T.G1-.18,'y');
pp('وقبل العربون','r',540,240,104,0,T.G1+.02,T.H1-.2);pp(OK+'اقرأ السند','',540,395,86,0,T.G2+.02,T.G3-.02,'y');pp(OK+'اطلب الموقع على الخريطة','',540,395,70,0,T.G3+.05,T.G3+1.65,'y');pp(OK+'وروح شوفها بعينك','gr',540,395,86,0,T.G3+1.72,T.H1-.19,'y');
pp(X+'لا تشتري الاسم','',540,240,96,0,T.H1+.02,T.I1-.2,'y');pp(OK+'اشتري الموقع','gr',540,400,112,0,T.H2+.02,T.I1-.19,'y');
pp('دزها للي يدور','',540,240,92,0,T.I1+.02,T.R1-.35);pp('أرض بالكندي','r',540,390,108,0,T.I1+.95,T.R1-.33,'y');
const nt=(h,a,b)=>pp(h,'',540,1665,26,0,a,b,'f',{css:'background:rgba(10,18,26,.55);color:#e8edf0;box-shadow:none;border:0;font-weight:500;padding:6px 20px 9px;border-radius:9px'});nt('رسم توضيحي، الحدود تقريبية من الخريطة',3.0,T.A3+.8);nt('ارتفاع الأعمدة توضيحي، ما سعر حقيقي',T.A3+.95,T.B1-.2);nt('رسم توضيحي، الحدود تقريبية من الخريطة',T.B2,T.C2-.15);nt('رسم توضيحي، مكان الجامع وشكله تقريبي',T.C3+.3,T.D1-.2);nt('رسم توضيحي، حدود الأراضي تقريبية',T.D1+.1,T.E1-.2);nt('رسم توضيحي، أماكن الجوامع وأشكالها تقريبية',T.E1,T.F1-.2);nt('رسم توضيحي، المنشور والسند ما حقيقيين',T.F1+.2,T.I1-.2);
'''
fx=w.index('''o+=seg("pp('عقارات داود'"''');exec(w[fx:w.index("o+='''",fx)].strip())
o+=seg("// تباعد تلقائي","'''\nd=seg",w)
d=seg("window.draw=t=>{")
o+="const TN=new THREE.Vector3(),SA=+(Q.get('sa')||3.47);"+d[:d.index(" // موجة القطع")]
o+='''
 const pu=.5+.5*Math.sin(t*5),wn=(a,b0,f0=.35)=>back((t-a)/f0)*(t>a?1:0)*(1-ss(b0-.3,b0,t)),pop=(g,p)=>{g.visible=p>.01;g.scale.setScalar(Math.max(p,.001))};
 // المناطق
 [[Z2,[[T.A1+.45,T.B1+.1],[T.B2-.1,T.C2+.25],[T.D1-.1,T.D2+.5],[T.R1-1.2,99]],T.A1+.5],[Z3,[[T.A1+1.25,T.B1+.1],[T.B2-.05,T.C1+.2],[T.D1+.1,T.E1+.6],[T.R1-1.0,99]],T.A1+1.3]].forEach(([z,L0,h],i)=>{let u=0;for(const[a,b0]of L0)u=Math.max(u,wn(a,b0,.5));z.visible=u>.01;z.scale.y=Math.max(u,.01);const f1=Math.max(0,1-Math.abs(t-h-.3)*1.6),f2=i?Math.max(0,1-Math.abs(t-T.B3-.6)*.8)+Math.max(0,1-Math.abs(t-T.D1-1)*.8):Math.max(0,1-Math.abs(t-T.C1-.5)*.6);z.m.opacity=(.17+.3*Math.min(1,f1+f2))*Math.min(1,u)});
 SB3.forEach((z,i)=>{const u=wn(T.D3+[.05,.62,1.25][i],T.E1+.1,.45);z.visible=u>.01;z.scale.y=Math.max(u,.01);z.m.opacity=.42});
 // السعر
 c2.set(1.45*wn(T.A3+.8,T.B1+.05,.7));c3.set(.8*wn(T.A3+1.05,T.B1+.05,.7));
 // الأسهم
 const arw=(r,a,b0,l=1.1)=>{const u=ss(a,a+l,t);r.reveal(u);r.visible=r.h.visible=u>.02&&t<b0;if(u>.02){const q=Math.min(u,.999);r.cv.getPointAt(q,V);r.h.position.set(V.x,r.yf(q),V.z);r.cv.getTangentAt(q,TN);TN.y=(r.yf(Math.min(q+.01,1))-r.yf(q-.01))/(r.cv.getLength()*.02);r.h.quaternion.setFromUnitVectors(UP,TN.normalize())}r.material.emissiveIntensity=1.3+.5*pu};
 arw(A1a,T.B2+.05,T.C1-.1,1.5);arw(A2a,T.D1+.25,T.D2+.3,1.2);flA.forEach((r,i)=>arw(r,T.I1+.65+i*.16,T.R1+.1,.8));
 // العناصر الكبيرة على الساحة
 pop(BRD,Math.max(wn(T.B1-.15,T.B2+.35),wn(T.H1-.1,T.H2+.45)));{const h=t>T.H1-.5&&t<T.H2+1;BPN.rotation.set(h?ss(T.H1+.55,T.H1+1.1,t)*-1.35:-.05,Math.sin(t*1.1)*.05,h?ss(T.H1+.5,T.H1+.8,t)*.12:0);BPN.position.y=.86-(h?ss(T.H1+.55,T.H1+1.1,t)*.4:0)}
 {const p=Math.max(wn(T.F1-.1,T.G1+.2),wn(T.G3-.05,T.G3+2.0),wn(T.I1-.15,T.R1-.1));pop(PHB,p*1.05);PHN.rotation.y=Math.sin(t*.9)*.07+(1-Math.min(p,1))*2.4;PHN.position.y=.7+Math.sin(t*1.7)*.008;if(p>.01)screen(t)}
 pop(MNY,wn(T.G1-.05,T.G2+.3)*1.05);
 [[DC2,[440,1210],T.C2-.05,T.C3+.3],[DC3,[440,1100],T.D2+1.35,T.D3+.15],[DC,STG,T.G2-.05,T.G3+.2]].forEach(([g,p,a,b0],i)=>{const u=wn(a,b0,.45),[x,z]=N(...L(...p));pop(g,u);g.position.set(x,.78+Math.sin(t*1.8)*.015,z);g.rotation.set(-.08,NA+Math.sin(t*.9)*.09+(1-Math.min(u,1))*2.2,0);const q=(t-a-.6)/.2;g.st.visible=q>0;g.st.scale.setScalar(mix(2.2,1,out(q)))});
 {const u=wn(T.B1-.1,T.B2+.4,.6),on=u>.01;cwm.visible=cwh.visible=on;const[su,sv]=L(...STG);if(on){CW.forEach((p,i)=>{const e=Math.max(.0001,back((t-T.B1+.1-p.r*.35)/.35)*(t-T.B1+.1>p.r*.35?1:0)*(1-ss(T.B2+.1,T.B2+.4,t)))*3.3,[x,z]=N(su+p.u,sv+p.v+.25);M4.compose(V.set(x,.008+Math.abs(Math.sin(t*4+p.q*30))*.008,z),QQ.setFromAxisAngle(UP,p.q*6),S.set(e,e,e));cwm.setMatrixAt(i,M4);cwh.setMatrixAt(i,M4)});cwm.instanceMatrix.needsUpdate=cwh.instanceMatrix.needsUpdate=true}}
 // القطعة والعائلة
 {const on=t>T.G3+1.5&&t<T.H1+.1||t>T.H2-.2&&t<T.I1+.2;hl.visible=on;fam.visible=on;const[x,z]=N(...L(LT0[0]+5,LT0[1]+8));fam.position.set(x,.012,z);fam.rotation.y=NA;fam.scale.setScalar(1.5)}fam.children.forEach((g,i)=>{g.position.y=Math.max(0,Math.sin(t*2.1+i*1.7))*.0006;g.rotation.z=Math.sin(t*1.5+i*2)*.02});
 {const u=(t-T.H2-.1)/.35;pinL.visible=u>0&&t<T.I1+.2;pinL.position.set(pinL.p.x,pinL.p.y+(1-out(u))*2+Math.sin(t*3)*.012,pinL.p.z);pinL.sz=.13}
 {const u=ss(T.B2+.05,T.B2+1.55,t);pinF.visible=t>T.B2-.15&&t<T.C1-.05;A1a.cv.getPointAt(Math.min(u,.999),V);pinF.position.set(V.x,A1a.yf(u)+.12,V.z);pinF.sz=.34;if(t>T.B2-.1&&t<T.C1)A1a.h.visible=false}
 [[0,T.C3+.7,T.D1+.1],[1,T.E2+.05,T.E3+.45],[2,T.E3+.15,T.E3+1.75],[3,T.E3+1.4,T.F1+.1]].forEach(([i,a,b0])=>{const g=PNM[i],u=(t-a)/.4;g.visible=u>0&&t<b0;g.position.set(g.p.x,g.p.y+(1-out(u))*2+Math.sin(t*3)*.012,g.p.z);g.sz=.07});
'''
dd=seg(" const tx=key(t,1)"," const gh=ss(T.H2",b).replace("PN.forEach(g=>{if(!g.visible)return;","PNS.forEach(g=>{if(!g.visible)return;").replace("cam.near=d*.12","cam.near=d*.05")
o+=dd+" const gh=ss(T.I1,T.R1+1,t);\n "+d[d.index("sun.color.set('#ffe6c4')"):d.index(" post(d,t);")].replace('mix(1.25,.85,gh)','mix(.88,.7,gh)').replace('sa=3.72+t*.008','sa=FA+SA+t*.005').replace('sr*.0011','sr*.0026')
o+=" sun.intensity=5.5;hemi.intensity=.98;U.fd.value=1;\n post(d,t);\n document.getElementById('dim').style.opacity=ss(T.R1-.4,T.R1+.3,t)*.62;\n"
e=d[d.index(" for(const p of P){const i=(t-p.a)"):]
i=w.index('old="V.y=hgt');exec(w[i:w.index("o+=e",i)])
o+=e;open('main.js','w').write(o)
