// ===== scene 09 v5 (blueprint world) =====
const A=/*ANCH*/null;
const S=A.S,WD=A.WD;
const F=n=>S[n-1];
const nrm=s=>s.toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g,'').replace(/[^a-z0-9$]/g,'');
function wt(f,txt,def){for(const w of WD[f-1]){if(nrm(w.w).startsWith(nrm(txt)))return w.s}return def==null?S[f-1]:def}
const T=F(14);
// stickman eyes (wide-eye support)
(function(){const sk=$('sk');const eyes=[...sk.querySelectorAll('circle[r="2"]')];eyes[0].setAttribute('id','eyeL');eyes[1].setAttribute('id','eyeR');
 eyes.forEach(e=>e.style.fill='#F4F1E8');
 sk.insertAdjacentHTML('beforeend','<circle id="pupL" cx="-8" cy="-136" r="0" fill="#14110F" stroke="none"/><circle id="pupR" cx="8" cy="-136" r="0" fill="#14110F" stroke="none"/>');})();
mkStick2('stick2','B');
buildBuildings([{sx:1740,sy:1655,k0:.45,k1:.55,crane:false},{sx:1980,sy:1655,k0:.45,k1:.58,crane:false}]);
function gearSvg(r,n){let pts=[];for(let i=0;i<n*2;i++){const a0=i/(n*2)*Math.PI*2,a1=(i+1)/(n*2)*Math.PI*2,R=i%2?r:r*1.2;pts.push([Math.cos(a0)*R,Math.sin(a0)*R]);pts.push([Math.cos(a0+(a1-a0)*.5)*R,Math.sin(a0+(a1-a0)*.5)*R])}
  return `<polygon points="${pts.map(p=>p[0].toFixed(1)+','+p[1].toFixed(1)).join(' ')}" fill="rgba(255,255,255,.10)" stroke="#F4F1E8" stroke-width="9" stroke-linejoin="round"/><circle r="${r*.42}" fill="none" stroke="#F4F1E8" stroke-width="8"/><circle r="${r*.14}" fill="#FF5233"/>`}
$('gearAi').innerHTML=gearSvg(110,10);$('gearBi').innerHTML=gearSvg(80,8);
const SK={x:1830,y:1700};
const FW=[[T+.15,0,-380,1.15],[T+.5,190,-440,.95],[T+.9,-200,-430,1.0],[T+1.3,30,-520,1.15],[T+1.65,-290,-340,.8],[T+1.95,290,-340,.8]].map(f=>[f[0],f[1],f[2]+90,f[3]*.8]);
const AY=980;
function camAt(t){KF.sort((a,b)=>a.t-b.t);let i=0;while(i<KF.length-2&&t>KF[i+1].t)i++;
  const a=KF[i],b=KF[i+1],u=eio(pr(t,a.t,b.t)),o={};KEYS.forEach(k=>o[k]=lerp(a[k],b[k],u));return o}
add(0,600,1500,.9,0,0,540,AY);add(F(4)+.75,600,1500,.9,0,0,540,AY);add(F(5)+.3,1700,1500,.9,0,0,540,AY);add(T-.65,1700,1500,.9,0,0,540,AY);add(T+.15,1850,2030,.9,0,0,540,930);add(70,1850,2030,.9,0,0,540,930);
const LEG=A.LEG.map((l,i,a)=>{const n=a[i+1];return (n&&n[0]-l[1]<.3&&n[0]>l[1])?[l[0],n[0],l[2],l[3]]:l});
function legend2(t){let cur=null;for(const L of LEG){if(t>=L[0]-0.12&&t<L[1])cur=L}
  const lg=$('legin');
  if(cur){const st=cur[0]-0.12,p=pr(t,st,st+0.12);if(lg._k!==cur[2]){lg._k=cur[2];lg.innerHTML=legHTML(cur[2],cur[3])}
    lg.style.opacity=1;lg.style.transform=`translateY(${lerp(5,0,eo(p))}px) scale(${lerp(.96,1,eo(p))})`}
  else{lg.style.opacity=0;lg._k=null}}
function pop(id,t0,x,y,s,dur,o0,o1,rot){const p=pr(t,t0,t0+(dur||.32));const o=$(id),i=$(id+'i');if(!o||!i)return;
  o.style.opacity=(t<t0?0:1)*(o0==null?1:1-pr(t,o0,o1));
  i.setAttribute('transform',`translate(${x},${y}) rotate(${rot||0}) scale(${(s||1)*Math.max(.001,bo(p))})`)}
function pth(t,pts){if(t<=pts[0][0])return[pts[0][1],pts[0][2]];for(let i=1;i<pts.length;i++){if(t<=pts[i][0]){const p=eio(pr(t,pts[i-1][0],pts[i][0]));return[lerp(pts[i-1][1],pts[i][1],p),lerp(pts[i-1][2],pts[i][2],p)]}}const L=pts[pts.length-1];return[L[1],L[2]]}
// stickman with oath / yawn / wide eyes
function setSt(x,y,mode,t,sc,sfx,gid,wide,yawn){
  const st=$(gid);if(mode==='hide'){st.style.opacity=0;return}
  st.style.opacity=1;
  const L1=$('legL'+sfx),R1=$('legR'+sfx),AL=$('armL'+sfx),AR=$('armR'+sfx);
  let jump=0;
  if(mode==='cheer'){jump=Math.abs(Math.sin(t*5.5))*46;const ang=0.45+0.22*Math.sin(t*11);AL.setAttribute('x2',-Math.sin(ang)*60-2);AL.setAttribute('y2',-92-Math.cos(ang)*50);AR.setAttribute('x2',Math.sin(ang)*60+2);AR.setAttribute('y2',-92-Math.cos(ang)*50);const s2=jump>8?16:24;L1.setAttribute('x2',-s2);R1.setAttribute('x2',s2)}
  else if(mode==='arms'){jump=Math.abs(Math.sin(t*3))*8;AL.setAttribute('x2',-34);AL.setAttribute('y2',-140);AR.setAttribute('x2',34);AR.setAttribute('y2',-140);L1.setAttribute('x2',-18);R1.setAttribute('x2',18)}
  else if(mode==='oath'){AR.setAttribute('x2',30+3*Math.sin(t*6));AR.setAttribute('y2',-158);AL.setAttribute('x2',-18);AL.setAttribute('y2',-80);L1.setAttribute('x2',-16);R1.setAttribute('x2',16)}
  else if(mode==='walk'){const s=Math.sin(t*11);L1.setAttribute('x2',-26*s);R1.setAttribute('x2',26*s);AL.setAttribute('x2',34*s);AL.setAttribute('y2',-70);AR.setAttribute('x2',-34*s);AR.setAttribute('y2',-70)}
  else{jump=Math.abs(Math.sin(t*3))*6;L1.setAttribute('x2',-18);R1.setAttribute('x2',18);AL.setAttribute('x2',-36);AL.setAttribute('y2',-62);AR.setAttribute('x2',36);AR.setAttribute('y2',-62)}
  $('eyeL'+sfx).setAttribute('r',wide?7:2);$('eyeR'+sfx).setAttribute('r',wide?7:2);$('pupL'+sfx).setAttribute('r',wide?2.8:0);$('pupR'+sfx).setAttribute('r',wide?2.8:0);
  const sm=$('smile'+sfx);if(sm){const o=yawn||wide;sm.setAttribute('d',yawn?'M-9,-124 Q0,-96 9,-124 Z':(wide?'M-7,-120 Q0,-114 7,-120 Z':'M-11,-124 Q0,-112 11,-124'));sm.setAttribute('fill',o?'#14110F':'none')}
  st.setAttribute('transform',`translate(${x},${y-jump}) scale(${sc})`);
}
const KWS=[null,'segundos','prometo','chato','atencao','impostos','mercado','novo','mudar','voce','decide','conta','pressa','sozinho'];
const KW=KWS.map((w,k)=>w?wt(k,w,F(k)+.5):0);
let fitted=false;
function fit(){document.querySelectorAll('#tc .tx').forEach(el=>{let fs=parseFloat(el.style.fontSize),n=0;while(el.offsetWidth>770&&fs>30&&n++<80){fs-=4;el.style.fontSize=fs+'px'}});fitted=true}
function tcRender(t){
  const tc=$('tc');const a1=T-.12;
  const cp=pr(t,0,.3);tc.style.opacity=1-pr(t,a1,a1+.1);
  tc.style.transform=`translateY(${lerp(-40,0,eo(cp))}px) scale(${lerp(.92,1,bo(cp))})`;
  for(let k=1;k<=13;k++){
    const a=F(k)-.05,b=k<13?F(k+1)-.05:1e9;
    const el=$('s'+k);const op=(k===1?1:pr(t,a+.02,a+.14))*(k<13?1-pr(t,b-.1,b):1);el.style.opacity=op;
    el.style.transform=`translateY(${k===1?0:lerp(14,0,eo(pr(t,a+.02,a+.24)))}px)`;
    const kk=$('k'+k);if(kk){const q=pr(t,KW[k]-.05,KW[k]+.35);kk.style.transform=`scale(${1+.1*Math.sin(Math.PI*q)})`}
  }
  $('k1').textContent='00:'+String(Math.max(0,30-Math.floor(Math.max(0,t-.2)))).padStart(2,'0');
}
function ctaLetters2(t,T0){for(let i=1;i<=3;i++){const e=$('cl'+i);const t0=T0+(i-1)*.04,p=pr(t,t0,t0+.22);e.style.opacity=p;e.setAttribute('transform','translate(0,'+lerp(40,0,eo(p))+')');e.style.filter=p>=1?'none':'blur('+((1-eo(p))*8)+'px)'}}
const X1=[[F(4)+.75,194],[F(5)+.3,1294],[F(13)+.8,1294],[T-.1,1520]];
const X2=[[F(13),2400],[F(13)+1.25,2100]];
const sx1=t=>{let x=X1[0][1];for(let i=1;i<X1.length;i++){if(t>X1[i][0])x=X1[i][1];else{x=lerp(X1[i-1][1],X1[i][1],eio(pr(t,X1[i-1][0],X1[i][0])));break}}return x};
const sx2=t=>pth(t,[[X2[0][0],X2[0][1],0],[X2[1][0],X2[1][1],0]])[0];
window.render=function(tt){
  t=tt;if(!fitted)fit();
  applyCam(t);
  // F1: stopwatch + newspaper falls
  {const p=pr(t,.2,.55),o=(t<.2?0:1)*(1-pr(t,F(3)-.05,F(3)+.2));$('sw').style.opacity=o;
   $('swi').setAttribute('transform',`translate(330,${1340+Math.sin(t*5)*5}) scale(${Math.max(.001,bo(p))})`);$('swh').setAttribute('transform','rotate('+(t*200)+')')}
  {const f=pr(t,.15,.55);const y=lerp(900,1700,ei(f));const sq=(t>.55&&t<.8)?1-0.06*Math.sin((t-.55)/0.25*Math.PI):1;
   const tc_=wt(3,'chato'),fl=pr(t,tc_-.05,tc_+.55),sx=fl>0&&fl<1?Math.max(.08,Math.abs(1-2*fl)):1;
   $('newsT').textContent=t<tc_+.25?'REFORMA':'CHATO';
   $('news').style.opacity=(t<.15?0:1)*(1-pr(t,F(4)-.05,F(4)+.3));
   $('newsIn').setAttribute('transform',`translate(778,${y}) rotate(${-4+(1-f)*14}) scale(${sx},${sq})`)}
  // F3: yawn zzz
  {const z=$('zzz'),t0=F(3)+.1,t1=wt(3,'chato');z.style.opacity=(t<t0?0:1)*(1-pr(t,t1-.1,t1+.2));
   z.setAttribute('transform',`translate(${(t-t0)*10},${-(t-t0)*30})`)}
  // F4: "!" pops
  {const sc=1+.06*Math.sin((t-F(4))*12);pop('excl',F(4)+.3,778,1330,sc,.34,F(4)+.75,F(4)+1.05,0)}
  // F5: city rises + gears
  {const pa=pr(t,F(5),F(5)+.5),pb=pr(t,F(5)+.15,F(5)+.65);
   const kB=.58+.035*Math.sin(pr(t,F(8)+.1,F(8)+.9)*Math.PI);
   placeB(0,pa,.55,pr(t,F(5)+.5,F(5)+3),1);placeB(1,pb,kB,pr(t,F(7)+.8,F(7)+1.8),1);
   const gp=pr(t,F(5)+.1,F(5)+.5),gp2=pr(t,F(5)+.25,F(5)+.65);
   const go=(t<F(5)+.1?0:1)*(1-pr(t,F(8)-.1,F(8)+.2));
   const ga=pth(t,[[F(6),1740,1260],[wt(6,'mercado'),1444,1500],[wt(6,'servico'),1583,1500],[wt(6,'tudo'),1740,1270],[F(7)+.7,1980,1306]]);
   $('gearA').style.opacity=go;$('gearB').style.opacity=(t<F(5)+.25?0:1)*(1-pr(t,F(8)-.1,F(8)+.2));
   $('gearAi').setAttribute('transform',`translate(${ga[0]},${ga[1]}) rotate(${t*70}) scale(${lerp(.2,.6,bo(gp))})`);
   $('gearBi').setAttribute('transform',`translate(1850,1290) rotate(${-t*70*1.25+15}) scale(${lerp(.2,.45,bo(gp2))})`)}
  // F6: cart + tool
  pop('cart',wt(6,'mercado')-.1,1444,1640,1,.3,F(7)+.3,F(7)+.6,0);
  pop('wr',wt(6,'servico')-.1,1583,1640,1,.3,F(7)+.3,F(7)+.6,0);
  // F7: NOVO seal
  pop('seal',F(7)+.75,1980,1560,.85,.3,null,null,0);
  // F8: arrow over NOVO building
  pop('arr',F(8)+.12,1980,1350+12*Math.sin(t*9),.9,.34,F(9)-.05,F(9)+.2,0);
  // F10: magnifier over the NOVO building
  {const m=pr(t,F(10),F(10)+1.2),mg=$('mag');mg.style.opacity=(t<F(10)?0:1)*(1-pr(t,F(11)-.05,F(11)+.2));
   $('magi').setAttribute('transform',`translate(${lerp(1560,1980,eio(m))},${lerp(1480,1500,eio(m))+Math.sin(t*4)*6*(m>=1?1:0)}) scale(${lerp(.4,1.2,bo(pr(t,F(10),F(10)+.4)))})`);
   $('magR').style.opacity=pr(t,F(10)+1.2,F(10)+1.4)}
  // F11: plan + ticks
  pop('plan',F(11),1790,1250,2.0,.4,F(12),F(12)+.25,-3);
  pop('ck1',wt(11,'compar')+.05,1560,1250,1,.3,F(12)+.2,F(12)+.4,0);
  pop('ck2',wt(11,'conta')+.1,2020,1250,1,.3,F(12)+.2,F(12)+.4,0);
  // F12: big tick
  pop('bck',F(12),1790,1290,1,.4,F(13)+.1,F(13)+.35,0);
  // F13: second stickman with the plan
  const x2=sx2(t),mv2=Math.abs(sx2(t+.05)-sx2(t-.05))>1;
  {const o=t<F(13)?0:1;$('plan2').style.opacity=o*(1-pr(t,T-.35,T-.05));
   $('plan2i').setAttribute('transform',`translate(${x2-75},1668) rotate(8) scale(${lerp(.4,.85,pr(t,F(13),F(13)+.4))})`);
   let m2=t<F(13)?'hide':(mv2?'walk':'idle');if(t>=T-.1)m2='cheer';
   setSt(x2,1700,m2,t,1.35,'B','stick2',false,false)}
  // stickman 1
  {let x=sx1(t),mode='idle',sc=lerp(.3,1.35,bo(pr(t,0.2,0.5)));
   const v=Math.abs(sx1(t+.05)-sx1(t-.05));
   if(t<0.25)mode='hide';
   if(t>=.9&&t<F(2)+.15)mode='arms';
   if(t>=F(2)+.15&&t<F(3))mode='oath';
   if(t>=F(12)&&t<F(13)-.05)mode='arms';
   const yawn=t>=F(3)+.05&&t<wt(3,'chato')+.05;
   const wide=t>=F(9)+.1&&t<F(10)+.3;
   if(wide)sc=1.35+.35*bo(pr(t,F(9)+.1,F(9)+.4))*(1-pr(t,F(10),F(10)+.3));
   if(v>1)mode='walk';
   if(t>=T-.1)mode='cheer';
   setSt(x,1700,mode,t,sc,'','stick',wide,yawn);SK.x=1830;SK.y=1700;
   $('stick').style.opacity=mode==='hide'?0:1;
   fwFrame(t,SK,FW)}
  ctaLetters2(t,T);
  $('dark').style.opacity=1-pr(t,T-.4,T);
  tcRender(t);
  legend2(t);
};
render(0);
