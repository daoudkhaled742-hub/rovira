import base64,json
b=lambda p:base64.b64encode(open(p,'rb').read()).decode()
F=''.join("@font-face{font-family:%s;font-weight:%s;src:url(data:font/woff2;base64,%s)}"%(f,w,b(p)) for f,w,p in(('A',900,'a900.woff2'),('A',700,'a700.woff2'),('L',900,'l900.woff2')))
open('ov3.html','w').write('''<meta charset=utf-8><style>'''+F+'''
html,body{margin:0;background:transparent}body{width:1080px;height:1920px;position:relative;overflow:hidden;font-family:A,L;direction:rtl}
.c{position:absolute;left:60px;right:60px;text-align:center;font-weight:900;font-size:104px;line-height:1.36;color:#fff;transform:translateY(-50%);text-shadow:0 4px 26px rgba(0,0,0,.85),0 2px 5px rgba(0,0,0,.7)}
.c i{font-style:normal;display:inline-block;margin:0 13px;white-space:nowrap}.c i.k{background:linear-gradient(180deg,#f01218,#b4060c);border-radius:20px;padding:0 30px 6px;box-shadow:0 14px 44px rgba(220,0,10,.5),inset 0 2px 0 rgba(255,255,255,.35);text-shadow:0 2px 6px rgba(70,0,0,.5)}
.e{position:absolute;left:0;right:0;text-align:center;font-weight:900;color:#fff;text-shadow:0 4px 26px rgba(0,0,0,.8)}
#n{top:1352px;font-family:L;font-size:122px;line-height:1.3;direction:ltr}#p{top:1520px;font-size:58px;font-weight:700;line-height:1.4}#t{top:1625px}#t b{direction:ltr;unicode-bidi:isolate;display:inline-block;font-family:L;font-size:80px;line-height:1;letter-spacing:1px;padding:24px 50px;border-radius:26px;background:linear-gradient(180deg,#f01218,#b4060c);box-shadow:0 16px 54px rgba(220,0,10,.5),inset 0 2px 0 rgba(255,255,255,.35)}
svg{vertical-align:-8px;margin-left:12px}</style>
<div id=C></div><div class=e id=n>SMART CARE</div><div class=e id=p><svg width=46 height=56 viewBox="0 0 24 30"><path fill="#f01218" d="M12 0C5.4 0 0 5.2 0 11.8 0 20 12 30 12 30s12-10 12-18.200C24 5.200 18.600 0 12 0z"/><circle cx=12 cy=11.500 r=4.500 fill="#fff"/></svg>الوزيرية</div><div class=e id=t><b>0774 444 5902</b></div>
<script>const P='''+open('caps_3.json').read()+''';const cl=(x)=>Math.max(0,Math.min(1,x)),eo=x=>1-Math.pow(1-cl(x),3);
P.forEach(p=>{const d=document.createElement('div');d.className='c';d.style.top=(p.top?330:1480)+'px';p.w=[];p.l.forEach((l,i)=>{if(i)d.append(document.createElement('br'));let g=[];l.forEach(w=>{const q=g[g.length-1];if(w[2]&&q&&q[2])q[0]+=' '+w[0];else g.push(w.slice())});g.forEach(w=>{const s=document.createElement('i');s.textContent=w[0];if(w[2])s.className='k';d.append(s);p.w.push([s,w[1]])})});p.d=d;C.append(d)});
function pop(el,k,y=46,extra=''){el.style.opacity=k<=0?0:eo(k*1.6);el.style.filter=k<1?`blur(${(1-eo(k))*14}px)`:'none';el.style.transform=`translateY(${(1-eo(k))*y}px) scale(${1.16-.16*eo(k)})`}
window.R=t=>{let any=false;P.forEach(p=>{const on=t>=p.a-.03&&t<p.e;p.d.style.display=on?'':'none';if(!on)return;any=true;const o=cl((p.e-t)/.10);p.d.style.opacity=o;p.w.forEach(([s,a])=>pop(s,(t-a+.03)/.24))});
const E=[[n,43.5],[p,44.35],[window.t,45.12]];const out=1-cl((t-47.55)/.3);E.forEach(([e,a],i)=>{e.style.display=t>=a-.03&&(i==2||out>0)?'':'none';pop(e,(t-a+.03)/.32);if(i<2)e.style.opacity*=out;any=any||t>=a-.03});return any}
</script>''')
open('ov3.cjs','w').write('''const{chromium}=require('playwright');const fs=require('fs');(async()=>{const[,,a,b,o]=process.argv;fs.mkdirSync(o,{recursive:true});const br=await chromium.launch();const p=await br.newPage({viewport:{width:1080,height:1920}});await p.goto('file://'+process.cwd()+'/ov3.html');await p.evaluate(()=>document.fonts.ready);
const L=a.includes(',')?a.split(',').map(Number):Array.from({length:b-a},(_,i)=>+a+i);for(const i of L){const any=await p.evaluate(t=>R(t),i/30);if(any)await p.screenshot({path:`${o}/${String(i).padStart(4,'0')}.png`,omitBackground:true})}await br.close()})()''')
