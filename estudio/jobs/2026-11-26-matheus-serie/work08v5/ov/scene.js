// ===== scene 08 v5 (paper world) =====
const A=/*ANCH*/null;
const S=A.S,WD=A.WD;
const F=n=>S[n-1];
const nrm=s=>s.toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g,'').replace(/[^a-z0-9$]/g,'');
function wt(f,txt,def){for(const w of WD[f-1]){if(nrm(w.w).startsWith(nrm(txt)))return w.s}return def==null?S[f-1]:def}
const T=F(13);
const SVGNS='http://www.w3.org/2000/svg';
(function(){const e=document.createElementNS(SVGNS,'ellipse');e.setAttribute('id','bh');e.setAttribute('cx','1150');e.setAttribute('cy','1690');e.setAttribute('rx','330');e.setAttribute('ry','70');e.setAttribute('fill','url(#halo)');e.setAttribute('opacity','0');$('blds').parentNode.insertBefore(e,$('blds'))})();
buildBuildings([{sx:1150,sy:1655,k0:.55,k1:1.0,crane:false}]);
const MINX=[330,760,1480,1800,2100];
$('minorsG').innerHTML=MINX.map(x=>`<circle cx="${x}" cy="1700" r="15" fill="#fff" stroke="#FF5233" stroke-width="8"/>`).join('');
$('keyWi').innerHTML=ICON.key();
(function(){let d='';for(let i=0;i<9;i++)d+=`<circle id="du${i}" cx="0" cy="0" r="10" fill="#8A8076" opacity="0"/>`;$('dust').innerHTML=d})();
['A','B','C'].forEach(k=>{$('coins'+k).innerHTML=[0,1,2,3].map(i=>`<g id="c${k}${i}" opacity="0"><g id="c${k}i${i}">${ICON.coin()}</g></g>`).join('')});
const PCX=[770,820,870,920,970];
$('pcls').innerHTML=PCX.map((x,i)=>`<g id="pc${i}"><g id="pc${i}i"><rect x="-26" y="-21" width="52" height="42" rx="8" fill="#FFF8E8" stroke="#1B1918" stroke-width="5"/><rect x="-26" y="-21" width="14" height="42" rx="6" fill="#FF5233"/><path d="M-2,2 L6,10 L20,-8" fill="none" stroke="#2A1A13" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/></g></g>`).join('');
const SK={x:570,y:1700};
const FW=[[T+.5,0,-380,1.0],[T+.95,190,-420,.85],[T+1.4,-200,-410,.9],[T+1.8,30,-470,1.0],[T+2.1,-290,-330,.75],[T+2.35,290,-330,.75]].map(f=>[f[0],f[1],f[2]+110,f[3]*.85]);
const AY=985;
add(0,860,1440,.84,8,0,540,AY);add(F(10)-.1,860,1440,.84,8,0,540,AY);add(F(10)+1.3,940,1440,.84,8,0,540,AY);add(T-.65,940,1440,.84,8,0,540,AY);add(T+.15,1040,1930,.9,0,0,540,930);add(70,1040,1930,.9,0,0,540,930);
const SKT=[[0,570],[F(10)-.1,570],[F(10)+1.25,930],[70,930]];
const LEG=A.LEG.map((l,i,a)=>{const n=a[i+1];return (n&&n[0]-l[1]<.3&&n[0]>l[1])?[l[0],n[0],l[2],l[3]]:l});
function legend2(t){let cur=null;for(const L of LEG){if(t>=L[0]-0.12&&t<L[1])cur=L}
  const lg=$('legin');
  if(cur){const st=cur[0]-0.12,p=pr(t,st,st+0.12);if(lg._k!==cur[2]){lg._k=cur[2];lg.innerHTML=legHTML(cur[2],cur[3])}
    lg.style.opacity=1;lg.style.transform=`translateY(${lerp(5,0,eo(p))}px) scale(${lerp(.96,1,eo(p))})`}
  else{lg.style.opacity=0;lg._k=null}}
function pop(id,t0,x,y,s,dur,o0,o1,rot){const p=pr(t,t0,t0+(dur||.32));const o=$(id),i=$(id+'i');if(!o||!i)return;
  o.style.opacity=(t<t0?0:1)*(o0==null?1:1-pr(t,o0,o1));
  i.setAttribute('transform',`translate(${x},${y}) rotate(${rot||0}) scale(${(s||1)*Math.max(.001,bo(p))})`)}
const KW=[null,wt(1,'parcela'),wt(2,'muita'),wt(3,'sai'),wt(4,'cabe'),wt(5,'800'),wt(6,'parcelada'),wt(7,'chave'),wt(8,'sumir'),wt(9,'app'),wt(10,'seu'),wt(11,'jeito'),wt(12,'natal')];
const PCT=PCX.map((x,i)=>F(6)+.12+i*.34);
function tcRender(t){
  const tc=$('tc');const a1=T-.12;
  const cp=pr(t,0,.3);tc.style.opacity=1-pr(t,a1,a1+.1);
  tc.style.transform=`translateY(${lerp(-40,0,eo(cp))}px) scale(${lerp(.92,1,bo(cp))})`;
  for(let k=1;k<=12;k++){
    const a=F(k)-.05,b=k<12?F(k+1)-.05:a1;
    const el=$('s'+k);const op=(k===1?1:pr(t,a,a+.12))*(1-pr(t,b,b+.12));el.style.opacity=op;
    el.style.transform=`translateY(${k===1?0:lerp(14,0,eo(pr(t,a,a+.22)))}px)`;
    const kk=$('k'+k);if(kk){const q=pr(t,KW[k]-.05,KW[k]+.35);kk.style.transform=`scale(${1+.1*Math.sin(Math.PI*q)})`}
  }
  [...$('floors').children].forEach((c,i)=>c.classList.toggle('on',t>=PCT[i]));
  $('s8x').style.width=(pr(t,wt(8,'sumir')-.1,wt(8,'sumir')+.2)*100)+'%';
}
function ctaLetters2(t,T0){for(let i=1;i<=3;i++){const e=$('cl'+i);const t0=T0+(i-1)*.04,p=pr(t,t0,t0+.22);e.style.opacity=p;e.setAttribute('transform','translate(0,'+lerp(40,0,eo(p))+')');e.style.filter=p>=1?'none':'blur('+((1-eo(p))*8)+'px)'}}
window.render=function(tt){
  t=tt;
  applyCam(t);
  // F1: hook bubble
  pop('bub',.25,950,1330,1,.35,F(2)-.05,F(2)+.15,0);
  // F2: question balloons multiply
  [[800,1345,'duvida',.05],[920,1255,'trava',0],[1040,1345,'muita',0],[1150,1255,'gente',.05]].forEach(([x,y,w,d],i)=>pop('q'+i,wt(2,w)+d,x,y,1,.32,F(3)-.05,F(3)+.2,i%2?4:-4));
  // F3: coins leave the house, E AGORA? balloon
  for(let i=0;i<4;i++){const t0=F(3)+.35+i*.3,p=pr(t,t0,t0+1.0),el=$('cA'+i);
    const x=lerp(570,760+i*90,eo(p)),y=lerp(1580,1640,p)-Math.sin(p*Math.PI)*190;
    el.style.opacity=(t<t0?0:1)*(1-pr(t,t0+.78,t0+1.0));
    el.setAttribute('transform',`translate(${x},${y}) scale(1.3)`);$('cAi'+i).setAttribute('transform',`rotate(${p*400})`)}
  pop('eag',wt(3,'como')-.05,930,1280,1,.34,F(4)-.05,F(4)+.2,-3);
  // F4: stamp CABE + pill
  {const t0=wt(4,'cabe')-.05,p=pr(t,t0,t0+.2),sh=(t>t0+.18&&t<t0+.45)?Math.sin((t-t0-.18)*90)*4*(1-pr(t,t0+.18,t0+.45)):0;
   const po=pr(t,F(5)-.05,F(5)+.25);const s=$('stC');s.style.opacity=(t<t0?0:1)*(1-po);
   $('stCi').setAttribute('transform',`translate(${900+sh},1320) rotate(${4+(1-eo(p))*-12}) scale(${lerp(2.3,1,eo(p))})`);
   const q=pr(t,wt(4,'detalhe')-.1,wt(4,'detalhe')+.25);const pd=$('pilD');pd.style.opacity=(t<wt(4,'detalhe')-.1?0:1)*(1-po);
   $('pilDi').setAttribute('transform',`translate(${900+lerp(-300,0,eo(q))},1470)`)}
  // F5: R$ 800 coins fly to the site, tag, building appears
  for(let i=0;i<4;i++){const t0=wt(5,'800')+.05+i*.2,p=pr(t,t0,t0+.8),el=$('cB'+i);
    const x=lerp(600,1150,eio(p)),y=lerp(1560,1640,p)-Math.sin(p*Math.PI)*260;
    el.style.opacity=(t<t0?0:1)*(1-pr(t,t0+.65,t0+.8));
    el.setAttribute('transform',`translate(${x},${y}) scale(1.3)`);$('cBi'+i).setAttribute('transform',`rotate(${p*540})`)}
  pop('t800',wt(5,'800'),1150,1270,1,.34,F(6)-.05,F(6)+.2,-3);
  {const pb=pr(t,wt(5,'800')+.55,wt(5,'800')+1.15);
   let k=.55;PCT.forEach(tc=>{k+=.07*eo(pr(t,tc,tc+.25))});k+=.1*eio(pr(t,F(7)+.2,F(7)+1.0));
   const lit=pr(t,wt(7,'pronta'),wt(7,'pronta')+1.0);
   placeB(0,pb,k,lit,1);
   const g=$('gh0');g.style.opacity=pr(t,F(5)+.0,F(5)+.3)*(pb>=1?0:1)*.9;
   $('bh').style.opacity=.9*pr(t,wt(7,'pronta'),wt(7,'pronta')+.5)*(1-pr(t,T-.3,T))}
  // F6: parcel tickets in a row
  pop('tagP',F(6)-.0,880,1580,1,.32,F(7)+.0,F(7)+.3,-2);
  PCX.forEach((x,i)=>pop('pc'+i,PCT[i],x,1652,.85,.28,F(7)+.0,F(7)+.35,i%2?3:-3));
  // F7: key spins in + glow
  {const t0=wt(7,'chave')-.05,kp=pr(t,t0,t0+.85),kb=$('keyW'),spin=kp*Math.PI*6;
   kb.style.opacity=(t<t0?0:1)*(1-pr(t,F(9)-.05,F(9)+.3));
   const ks=lerp(3.4,1.7,eio(kp)),ky=lerp(1250,1610,eio(kp)),kx=lerp(1150,1090,eio(kp));
   $('keyWi').setAttribute('transform',`translate(${kx},${ky}) scale(${ks}) scale(${Math.cos(spin)},1)`);
   const gl=$('glowG');gl.style.opacity=(t<t0?0:(t<t0+.85?kp:Math.max(0,1-pr(t,t0+.85,t0+1.4))))*(0.85+0.15*Math.sin(t*12))}
  // F8: plaque ALUGUEL shakes, falls with dust (only after the key)
  {const ta=wt(8,'aluguel'),ts=wt(8,'sumir')-.1;const pa=$('plA');
   const trem=(t>ta&&t<ts+.05)?Math.sin((t-ta)*150)*6:0,fall=pr(t,ts,ts+.3);
   pa.style.opacity=1-pr(t,ts+.55,ts+.85);
   pa.setAttribute('transform',`translate(${trem-70*fall},${380*ei(fall)}) rotate(${-30*fall} 130 1305)`);
   const imp=t>ts+.3?pr(t,ts+.3,ts+.9):0;
   for(let i=0;i<9;i++){const e=document.getElementById('du'+i);const a=Math.PI+(i/8)*Math.PI;const rr=40+imp*180;
     e.setAttribute('cx',570+Math.cos(a)*rr*(i%2?1:.7));e.setAttribute('cy',1690+Math.sin(a)*rr*.4*-1);e.setAttribute('r',lerp(14,46,imp));e.style.opacity=(t<ts+.3||imp>=1)?0:.55*(1-imp)}}
  // F9: coins change house (house dims, then leaves)
  for(let i=0;i<4;i++){const t0=wt(9,'pagava')+.1+i*.3,p=pr(t,t0,t0+1.0),el=$('cC'+i);
    const x=lerp(600,1090,eio(p)),y=lerp(1600,1640,p)-Math.sin(p*Math.PI)*260;
    el.style.opacity=(t<t0?0:1)*(1-pr(t,t0+.82,t0+1.0));
    el.setAttribute('transform',`translate(${x},${y}) scale(1.3)`);$('cCi'+i).setAttribute('transform',`rotate(${p*540})`)}
  $('houseG').style.opacity=(1-.55*pr(t,F(9),F(9)+.4))*(1-pr(t,F(10)+.6,F(10)+1.2));
  // F10: stickman carries the box to the building
  {const bx=$('bx');const sx=smooth(SKT,t);const vis=t>=F(10)-.1&&t<F(10)+1.6;
   const arr=pr(t,F(10)+1.2,F(10)+1.55);
   bx.style.opacity=vis?(1-eo(arr)):0;
   const X=lerp(sx+62,1100,eo(arr)),Y=lerp(1595-Math.abs(Math.sin(t*11))*6,1635,eo(arr)),sc=lerp(1,.35,eo(arr));
   $('bxi').setAttribute('transform',`translate(${X},${Y}) scale(${sc})`)}
  // F11: frame hung on the wall
  {const t0=wt(11,'cara'),p=pr(t,t0,t0+.35),o=$('fr');o.style.opacity=(t<t0?0:1)*(1-pr(t,wt(12,'natal')-.1,wt(12,'natal')+.2));
   const sw=t>t0+.2?14*Math.exp(-(t-t0-.2)*3.2)*Math.sin((t-t0-.2)*13):0;
   const s=1.4*Math.max(.001,bo(p));
   $('fri').setAttribute('transform',`translate(1073,${1371+lerp(-90,0,eo(p))}) rotate(${sw}) scale(${s}) translate(0,98)`)}
  // F12: stamp ATÉ O NATAL + pill
  {const t0=wt(12,'natal')-.05,p=pr(t,t0,t0+.2),sh=(t>t0+.18&&t<t0+.45)?Math.sin((t-t0-.18)*90)*4*(1-pr(t,t0+.18,t0+.45)):0;
   const po=pr(t,T-.5,T-.2);$('stN').style.opacity=(t<t0?0:1)*(1-po);
   $('stNi').setAttribute('transform',`translate(${900+sh},1265) rotate(${-4+(1-eo(p))*10}) scale(${lerp(2.2,1,eo(p))})`);
   const q=pr(t,wt(12,'condicoes')-.05,wt(12,'condicoes')+.3);$('pilN').style.opacity=(t<wt(12,'condicoes')-.05?0:1)*(1-po);
   $('pilNi').setAttribute('transform',`translate(900,${1430+lerp(30,0,eo(q))})`)}
  // stickman
  {let x=smooth(SKT,t),mode='idle',y=1700;
   const v=Math.abs(smooth(SKT,t+0.05)-smooth(SKT,t-0.05));
   if(t<0.25)mode='hide';
   if(t>=.9&&t<F(3))mode='arms';
   if(t>=wt(7,'chave')&&t<F(9))mode='arms';
   if(t>=wt(11,'cara')&&t<wt(11,'cara')+.8)mode='arms';
   if(v>1)mode='walk';
   if(t>=T-.1)mode='cheer';
   setStick(x,y,mode,t,lerp(.3,1.35,bo(pr(t,0.2,0.5))));SK.x=x;SK.y=y;
   $('stick').style.opacity=mode==='hide'?0:1;
   fwFrame(t,SK,FW)}
  ctaLetters2(t,T);
  $('dark').style.opacity=1-pr(t,T-.4,T);
  tcRender(t);
  legend2(t);
};
render(0);
