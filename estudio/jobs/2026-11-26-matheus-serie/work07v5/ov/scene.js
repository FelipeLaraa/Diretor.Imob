// ===== scene 07 v5 (paper world) =====
const A=/*ANCH*/null;
const S=A.S,WD=A.WD;
const F=n=>S[n-1];
const nrm=s=>s.toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g,'').replace(/[^a-z0-9$]/g,'');
function wt(f,txt,def){for(const w of WD[f-1]){if(nrm(w.w).startsWith(nrm(txt)))return w.s}return def==null?S[f-1]:def}
const T14=F(14);
const INK='#1B1918';
// halo under the building
(function(){const e=document.createElementNS('http://www.w3.org/2000/svg','ellipse');e.setAttribute('id','bh');e.setAttribute('cx','1500');e.setAttribute('cy','1690');e.setAttribute('rx','330');e.setAttribute('ry','70');e.setAttribute('fill','url(#halo)');e.setAttribute('opacity','0');$('blds').parentNode.insertBefore(e,$('blds'))})();
buildBuildings([{sx:1500,sy:1655,k0:.55,k1:1.0,crane:false}]);
const MINX=[250,500,1100,1700,2000,2300];
$('minorsG').innerHTML=MINX.map(x=>`<circle cx="${x}" cy="1700" r="15" fill="#fff" stroke="#FF5233" stroke-width="8"/>`).join('');
const NOTE=`<rect class="nr" x="-150" y="-70" width="300" height="140" rx="10" fill="#F1E4C0" stroke="#1B1918" stroke-width="6"/><rect x="-132" y="-52" width="264" height="104" rx="6" fill="none" stroke="#2A1A13" stroke-opacity=".45" stroke-width="3"/><circle cx="0" cy="0" r="42" fill="#FF5233"/><text x="0" y="14" font-size="42" fill="#FFF1DC" text-anchor="middle">100</text><text x="-120" y="-24" font-size="30" fill="#2A1A13">100</text>`;
$('noteBi').innerHTML=NOTE;$('noteFi').innerHTML=NOTE;
$('bagIn').innerHTML=`<g transform="scale(1.3)">${ICON.bag()}</g>`;
const SK_='stroke="#1B1918" stroke-width="6" stroke-linejoin="round"';
const SACK=`<path d="M-36,-46 Q-40,-10 -38,44 H38 Q40,-10 36,-46 Z" fill="#F1E4C0" ${SK_}/><path d="M-36,-46 L-26,-62 H26 L36,-46 Z" fill="#E6CDA8" ${SK_}/><rect x="-26" y="-14" width="52" height="30" fill="#FF5233"/>`;
const MILK=`<path d="M-28,-40 H28 V46 H-28 Z" fill="#FFF8E8" ${SK_}/><path d="M-28,-40 L-14,-64 H14 L28,-40 Z" fill="#FFF8E8" ${SK_}/><rect x="-28" y="-6" width="56" height="30" fill="#FF5233"/>`;
const GAS=`<rect x="-32" y="-44" width="64" height="92" rx="22" fill="#FF5233" ${SK_}/><rect x="-16" y="-66" width="32" height="24" rx="6" fill="#2A1A13" ${SK_}/><rect x="-32" y="-12" width="64" height="14" fill="#FFF1DC" opacity=".85"/>`;
const CAN=`<rect x="-26" y="-34" width="52" height="76" rx="8" fill="#2A1A13" ${SK_}/><rect x="-26" y="-8" width="52" height="22" fill="#FF5233"/>`;
const ITEMS=[SACK,MILK,GAS,CAN];
$('carti').innerHTML=`<path d="M-70,-50 L70,-50 L52,30 L-52,30 Z" fill="#E6CDA8" ${SK_}/><line x1="-26" y1="-50" x2="-20" y2="30" stroke="#1B1918" stroke-width="3" opacity=".5"/><line x1="0" y1="-50" x2="0" y2="30" stroke="#1B1918" stroke-width="3" opacity=".5"/><line x1="26" y1="-50" x2="20" y2="30" stroke="#1B1918" stroke-width="3" opacity=".5"/><path d="M70,-50 L84,-86 H110" fill="none" stroke="#1B1918" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/><circle cx="-34" cy="46" r="13" fill="#2A1A13" stroke="#1B1918" stroke-width="5"/><circle cx="34" cy="46" r="13" fill="#2A1A13" stroke="#1B1918" stroke-width="5"/>`;
$('items').innerHTML=[0,1,2,3].map(i=>`<g id="ci${i}" opacity="0"><g id="cii${i}">${ITEMS[i]}</g></g>`).join('')+[0,1,2].map(i=>`<g id="pp${i}" opacity="0"><g id="ppi${i}">${ITEMS[i]}</g></g>`).join('');
const ARRUP=`<rect x="-14" y="-6" width="28" height="64" rx="4" fill="#FF5233"/><polygon points="-36,-4 36,-4 0,-52" fill="#FF5233"/>`;
$('arrIt').innerHTML=[0,1,2].map(i=>`<g id="ar${i}" opacity="0"><g id="ari${i}">${ARRUP}</g></g>`).join('');
$('brki').innerHTML=ICON.brick();$('keyWi').innerHTML=ICON.key();
// ruler ticks
(function(){let h='';const L=210;for(let i=1;i<14;i++){const x=i*L/14;h+=`<line x1="${x}" y1="-26" x2="${x}" y2="${i%2?-14:-6}" stroke="#1B1918" stroke-width="3"/>`}$('rtk').innerHTML=h;$('ruleri').firstElementChild.setAttribute('width',L)})();
$('ruleri').querySelector('text').setAttribute('x',105);
const SK={x:350,y:1700};
const FW=[[T14+.5,0,-380,1.0],[T14+.95,190,-420,.85],[T14+1.4,-200,-410,.9],[T14+1.8,30,-470,1.0],[T14+2.1,-290,-330,.75],[T14+2.35,290,-330,.75]].map(f=>[f[0],f[1],f[2]+110,f[3]*.85]);
// camera (ay 930)
const AY=930;
add(0,950,1440,.84,8,0,540,AY);add(F(8)-.3,950,1440,.84,8,0,540,AY);add(F(8)+.7,1150,1440,.84,8,0,540,AY);add(F(9)+.1,1300,1440,.84,8,0,540,AY);add(F(10)+.4,1250,1440,.84,8,0,540,AY);add(T14-.65,1250,1440,.84,8,0,540,AY);add(T14+.15,1300,1930,.9,0,0,540,AY);add(70,1300,1930,.9,0,0,540,AY);
const SKT=[[0,420],[F(8)+.2,420],[F(9)+.3,1150],[70,1150]];
const LEG=A.LEG;
function legend2(t){let cur=null;for(const L of LEG){if(t>=L[0]-0.12&&t<L[1])cur=L}
  const lg=$('legin');
  if(cur){const st=cur[0]-0.12,p=pr(t,st,st+0.12);if(lg._k!==cur[2]){lg._k=cur[2];lg.innerHTML=legHTML(cur[2],cur[3])}
    lg.style.opacity=1;lg.style.transform=`translateY(${lerp(5,0,eo(p))}px) scale(${lerp(.96,1,eo(p))})`}
  else{lg.style.opacity=0;lg._k=null}}
const popS=(el,t0,dur=.3)=>{const p=pr(t,t0,t0+dur);el.style.opacity=t<t0?0:1;el.style.transform=`scale(${Math.max(.001,bo(p))})`};
const grow=(el,t0,dur=.3)=>{if(el._h==null){el._h=el.offsetHeight}const p=pr(t,t0,t0+dur);el.style.opacity=t<t0?0:1;el.style.height=(el._h*eo(Math.min(1,p*1.0)))+'px';el.style.transform=`scale(${Math.max(.001,bo(p))})`};
// outer g (opacity) + inner g (transform): pop at t0, fade out between o0..o1
function pop(id,t0,x,y,s,dur,o0,o1,rot){const p=pr(t,t0,t0+(dur||.32));const o=$(id),i=$(id+'i');if(!o||!i)return;
  o.style.opacity=(t<t0?0:1)*(o0==null?1:1-pr(t,o0,o1));
  i.setAttribute('transform',`translate(${x},${y}) rotate(${rot||0}) scale(${(s||1)*Math.max(.001,bo(p))})`)}
// ---- top card
function tcRender(t){
  const tc=$('tc');const a1=T14-.12;
  const cp=pr(t,0,.3);tc.style.opacity=1-pr(t,a1,a1+.1);
  tc.style.transform=`translateY(${lerp(-40,0,eo(cp))}px) scale(${lerp(.92,1,bo(cp))})`;
  for(let k=1;k<=13;k++){
    const a=F(k)-.05,b=k<13?F(k+1)-.05:a1;
    const el=$('s'+k);const op=(k===1?1:pr(t,a+.08,a+.2))*(1-pr(t,b,b+.08));el.style.opacity=op;
    el.style.transform=`translateY(${k===1?0:lerp(18,0,eo(pr(t,a,a+.25)))}px)`;
  }
  grow($('s2n'),wt(2,'inflacao')-.05,.3);
  grow($('s3n'),wt(3,'cem')-.05,.3);
  grow($('s4n'),wt(4,'mesma')-.1,.3);
  grow($('s5n'),wt(5,'menos')-.05,.3);
  grow($('c6a'),wt(6,'arroz'),.28);grow($('c6b'),wt(6,'leite'),.28);grow($('c6c'),wt(6,'gas'),.28);
  popS($('s7a'),wt(7,'encolheu'),.3);
  popS($('s8a'),wt(8,'contrario'),.3);
  grow($('c9a'),wt(9,'tijolo')-.05,.28);grow($('c9b'),wt(9,'endereco')-.05,.28);grow($('c9c'),wt(9,'nao')-.05,.28);
  grow($('s10n'),wt(10,'oitocentos')-.05,.3);
  {const L=pr(t,F(11)+.5,F(11)+1.4);[...$('floors').children].forEach((c,i)=>c.classList.toggle('on',L>i/5+.04));grow($('s11n'),wt(11,'valorizar')-.05,.3)}
  {const sx=$('s12x');sx.style.width=(pr(t,wt(12,'encolher')-.1,wt(12,'encolher')+.2)*100)+'%';grow($('s12b'),wt(12,'constroi')-.1,.3)}
  grow($('s13n'),wt(13,'bolso')-.1,.3);
}
function ctaLetters2(t,T0){for(let i=1;i<=3;i++){const e=$('cl'+i);const t0=T0+(i-1)*.04,p=pr(t,t0,t0+.22);e.style.opacity=p;e.setAttribute('transform','translate(0,'+lerp(40,0,eo(p))+')');e.style.filter=p>=1?'none':'blur('+((1-eo(p))*8)+'px)'}}
window.render=function(tt){
  t=tt;
  applyCam(t);
  // ---- F1: bag out of the drawer, floats; F2: flies away
  {const p=pr(t,0.2,0.75),fly=eio(pr(t,F(2)+.35,F(2)+1.2));const g=$('bagG');
   const x=lerp(810,1750,fly),y=lerp(1470,1210,eo(p))-fly*180+Math.sin(t*3.2)*8*(1-fly);
   g.style.opacity=(t<0.2?0:1)*(1-pr(t,F(2)+1.0,F(2)+1.25));
   $('bagIn').setAttribute('transform',`translate(${x},${y}) scale(${lerp(.4,1,bo(p))*lerp(1,.6,fly)})`)}
  // ---- F2: "?" over the stickman + INFLAÇÃO tag
  pop('qm',wt(2,'estranho'),420,1355,1,.32,F(3)-.1,F(3)+.2);
  pop('tagInf',wt(2,'inflacao'),575,1215,1,.32,F(3)-.1,F(3)+.2,-4);
  // ---- F3: note falls into the drawer (behind the dresser)
  {const p=pr(t,F(3)+.2,F(3)+1.05),n=$('noteB');n.style.opacity=(t<F(3)+.2||t>F(3)+1.15)?0:1;
   $('noteBi').setAttribute('transform',`translate(810,${lerp(1190,1580,ei(p))}) scale(${lerp(.6,1,eo(pr(t,F(3)+.2,F(3)+.5)))})`)}
  // ---- F4: calendar, drawer opens, the same note rises out
  {const to=wt(4,'abre')-.05,op=eo(pr(t,to,to+.35));
   const close=pr(t,wt(12,'encolher')+.05,wt(12,'encolher')+.4);const o=op*(1-eo(close));
   $('drwIn').style.opacity=o>0?1:0;
   $('drw').setAttribute('transform',`translate(0,${50*o}) translate(810,1540) scale(${1+.05*o}) translate(-810,-1540)`);
   // note
   const rise=eo(pr(t,to+.25,to+.8)),back=ei(pr(t,wt(12,'encolher')-.15,wt(12,'encolher')+.1));
   const ny=lerp(1640,1330,rise)+(back*320),nf=$('noteF');
   nf.style.opacity=(t<to+.25||t>wt(12,'encolher')+.12)?0:1;
   const f7=eo(pr(t,wt(7,'ele'),wt(7,'ele')+.7)),sc=1-.45*f7;
   const fy=ny+ (1-sc)*70*(rise>=1?1:0);
   $('noteFi').setAttribute('transform',`translate(810,${fy}) scale(${sc})`);
   const col=mix('#F1E4C0','#9C9484',f7);document.querySelectorAll('#map .nr').forEach(r=>r.setAttribute('fill',col));
   pop('cal',F(4)+.0,1230,1360,1,.35,F(5)-.1,F(5)+.2,3);
  }
  // arrow down over the note (F7), leaves when drawer closes
  {const q=pr(t,wt(7,'ele')+.1,wt(7,'ele')+.45);const a=$('arrD');a.style.opacity=(t<wt(7,'ele')+.1?0:1)*(1-pr(t,F(8)+.1,F(8)+.4));
   a.setAttribute('transform',`translate(1090,1290) scale(.55) translate(-810,-1250) translate(0,${lerp(-40,0,eo(q))+10*Math.sin(t*5)*q})`)}
  // ---- F5/F6: cart with groceries
  {const x0=F(5)-.05,enter=eo(pr(t,x0,x0+.8)),leave=ei(pr(t,F(6)+.05,F(6)+.55));const cx=lerp(2250,1350,enter)+leave*900;
   $('cart').style.opacity=t<x0?0:(t>F(6)+.6?0:1);
   $('carti').setAttribute('transform',`translate(${cx},1610) scale(1.5)`);
   // MERCADO tag above
   pop('tagMer',F(5)+.45,1285,1330,1,.32,F(6)+.0,F(6)+.3,-3);
   // items
   for(let i=0;i<4;i++){const el=$('ci'+i),inner=$('cii'+i);const lx=-45+30*i,ly=-58;let X=cx+lx*1.5,Y=1610+ly*1.5,s=.75,op=t<x0?0:1;
     if(i>=2){const th=wt(5,'compra')+.15+(i-2)*.35,u=pr(t,th,th+.5);if(t>=th){const dx=1170-(i-2)*95;X=lerp(cx+lx*1.5,dx,eo(u));Y=lerp(1610+ly*1.5,1655,u)-Math.sin(u*Math.PI)*150;s=lerp(.75,.95,u);op=1-pr(t,th+.55,th+.85)}}
     if(t>F(6)+.6&&i<2)op=0;
     el.style.opacity=op;inner.setAttribute('transform',`translate(${X},${Y}) scale(${s})`)}}
  // ---- F6: three props with up arrows; PARADA tag
  [['arroz',1110],['leite',1290],['gas',1470]].forEach(([w,x],i)=>{const t0=wt(6,w),p=pr(t,t0,t0+.32);const el=$('pp'+i);
    el.style.opacity=(t<t0?0:1)*(1-pr(t,F(7)-.05,F(7)+.3));$('ppi'+i).setAttribute('transform',`translate(${x},1625) scale(${1.4*Math.max(.001,bo(p))})`);
    const ta=wt(6,'tudo')+.1+i*.16,pa=pr(t,ta,ta+.3),ar=$('ar'+i);ar.style.opacity=(t<ta?0:1)*(1-pr(t,F(7)-.05,F(7)+.3));
    $('ari'+i).setAttribute('transform',`translate(${x},${1490-Math.max(0,bo(pa))*20-Math.sin(t*5+i)*8*pa}) scale(${.85*Math.max(.001,bo(pa))})`)});
  pop('tagPar',wt(6,'parada'),810,1215,1,.32,F(7)-.1,F(7)+.2,3);
  // ---- F8: arrow x + building appears, arrow up
  {const pb=pr(t,F(8)+.15,F(8)+.9),k0=eio(pr(t,F(9)+.1,F(10)-.1)),k1=eio(pr(t,F(11)+.3,F(11)+1.2));
   const k=lerp(.5,.8,k0)+.2*k1;
   const pulse=1+.035*Math.sin(pr(t,wt(12,'constroi'),wt(12,'constroi')+.7)*Math.PI)*1;
   const lit=pr(t,F(11)+.5,F(11)+1.4);
   placeB(0,pb,k*pulse,lit,1);
   
   const g=$('gh0');g.style.opacity=pr(t,F(8)-.1,F(8)+.15)*(pb>=1?0:1)*.9;
   const a=$('arrU');const q=pr(t,wt(8,'contrario')+.05,wt(8,'contrario')+.4);a.style.opacity=(t<wt(8,'contrario')+.05?0:1)*(1-pr(t,F(13)+.3,F(13)+.6));
   a.setAttribute('transform',`translate(1700,1350) scale(.6) translate(-1506,-830) translate(0,${lerp(40,0,eo(q))-10*Math.sin(t*5)*q})`);
   const x=$('times');const px=pr(t,F(8)+.1,F(8)+.45);x.style.opacity=px*(1-pr(t,F(9)+.1,F(9)+.5));x.setAttribute('transform',`translate(1250,1600) scale(${lerp(.4,1,bo(px))}) translate(-1250,-1600)`);
   const bh=$('bh');bh.style.opacity=.9*pr(t,wt(12,'constroi'),wt(12,'constroi')+.3)*(1-pr(t,T14-.3,T14))}
  // ---- F9: brick, address sign, key
  pop('brk',wt(9,'tijolo'),1020,1420,1.5,.34,F(10)-.05,F(10)+.3,-6);
  pop('plc',wt(9,'endereco'),1650,1700,.8,.34,F(10)-.05,F(10)+.3);
  pop('keyW',wt(9,'nao')-.1,1260,1380,2.2,.34,F(10)-.05,F(10)+.3);
  // ---- F10: R$ 800 + ENTRADA
  pop('tag800',wt(10,'oitocentos'),1150,1305,1,.34,F(11)+.1,F(11)+.4,-3);
  pop('tagE',wt(10,'oitocentos')+.5,1150,1400,1,.34,F(11)+.1,F(11)+.4,2);
  // ---- F13: ruler out of the pocket
  {const t0=wt(13,'cabe')-.25,p=pr(t,t0,t0+.45),r=$('ruler');r.style.opacity=(t<t0?0:1)*(1-pr(t,T14-.5,T14-.2));
   $('ruleri').setAttribute('transform',`translate(${1150+8},1608) rotate(${lerp(-60,-6,eo(p))}) scale(${Math.max(.02,eo(p))*1.25},${1.25*Math.max(.02,eo(p))})`)}
  // ---- stickman
  {let x=smooth(SKT,t),mode='idle',y=1700;
   const v=Math.abs(smooth(SKT,t+0.05)-smooth(SKT,t-0.05));
   if(t<0.25)mode='hide';
   if(t>=F(2)&&t<F(3))mode='arms';
   if(v>1)mode='walk';
   if(t>=T14-.1)mode='cheer';
   setStick(x,y,mode,t,lerp(.3,1.35,bo(pr(t,0.2,0.5))));SK.x=x;SK.y=y;
   $('stick').style.opacity=mode==='hide'?0:1;
   fwFrame(t,SK,FW)}
  ctaLetters2(t,T14);
  $('dark').style.opacity=1-pr(t,T14-.4,T14);
  tcRender(t);
  legend2(t);
};
render(0);
