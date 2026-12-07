const S=[null].concat(A.S);
const PTS=[[150,1700],[3500,1700]];
$('pt0').setAttribute('d',rpath(PTS,100));$('pt').setAttribute('d',rpath(PTS,100));
const pt=$('pt'),LT=pt.getTotalLength();
document.querySelector('#house0 .ii').innerHTML=ICON.house();
const STOPX=[800,1300,1800,2300],STOPN=['SEXTA','SÁBADO','DOMINGO','SEGUNDA'];
const STOPT=[A.arr1-1.5,A.arr3-1.5,A.arr4-1.5,A.arr5-1.5];
$('stops').innerHTML=STOPX.map((x,i)=>`<g id="st${i}"><circle cx="${x}" cy="1700" r="38" fill="#fff" stroke="#FF5233" stroke-width="16"/><text x="${x}" y="1618" font-size="104" fill="#2A1A13" stroke="#2A1A13" stroke-width="5" stroke-linejoin="round" text-anchor="middle" font-family="Barlow Condensed" font-weight="700" letter-spacing="5">${STOPN[i]}</text></g>`).join('');
const MINX=[550,1050,1550,2050,2550,2800];
$('minorsG').innerHTML=MINX.map(x=>`<circle cx="${x}" cy="1700" r="15" fill="#fff" stroke="#FF5233" stroke-width="8"/>`).join('');
// loop arcs (the "laço")
$('loop').setAttribute('d','M2300,1630 C2300,1120 800,1120 800,1630');
(function(){const l=$('loop').cloneNode(true);l.id='loop2';l.setAttribute('d','M2380,1630 C2380,1000 720,1000 720,1630');l.setAttribute('stroke-width','14');$('loop').parentNode.insertBefore(l,$('loop').nextSibling)})();
buildBuildings([{sx:3000,sy:1655,k0:.55,k1:1.0,crane:true}]);
const PLATE=`<ellipse cx="0" cy="14" rx="84" ry="26" fill="#FFFDF6" stroke="#1B1918" stroke-width="6"/><ellipse cx="0" cy="8" rx="54" ry="16" fill="none" stroke="#1B1918" stroke-width="3" opacity=".5"/><circle cx="-8" cy="-6" r="22" fill="#FF5233" stroke="#1B1918" stroke-width="5"/><line x1="52" y1="-30" x2="52" y2="12" stroke="#1B1918" stroke-width="8" stroke-linecap="round"/>`;
const IT=[
 {h:ICON.cup(),x:800,y:1420,t:A.cup1,s:1.5},
 {h:ICON.cup(),x:1230,y:1420,t:A.cup2,s:1.5},
 {h:ICON.bag(),x:1380,y:1430,t:A.bag,s:1.4},
 {h:PLATE,x:1800,y:1420,t:A.plate,s:1.6}];
$('items').innerHTML=IT.map((o,i)=>`<g id="it${i}"><g id="iti${i}"><g class="ii">${o.h}</g></g></g>`).join('');
$('coins').innerHTML=[0,1,2,3].map(i=>`<g id="cn${i}" opacity="0"><g id="cni${i}">${ICON.coin()}</g></g>`).join('');
const COINX=[2180,2260,2340,2420];
const SK={x:3250,y:1700};
const FW=[0,.45,.9,1.25,1.55,1.8].map((d,i)=>[A.chave+0.05+d,[0,190,-200,30,-290,290][i],[-380,-440,-430,-520,-340,-340][i],[1.15,.95,1.0,1.15,.8,.8][i]]);
// extrato paper
(function(){let d='M-260,-280 H260 V270';for(let i=0;i<12;i++){d+=` l-22,26 l-22,-26`}d+=' V-280 Z';$('extP').setAttribute('d',d)})();
// props
$('cup9i').querySelector('.ii').innerHTML=ICON.cup();
$('brk9i').querySelector('.ii').innerHTML=ICON.brick();
$('door').querySelector('.ii').innerHTML=`<rect x="-62" y="-100" width="124" height="200" rx="10" fill="#FFF1DC" stroke="#1B1918" stroke-width="7"/><rect x="-42" y="-80" width="84" height="70" rx="6" fill="none" stroke="#2A1A13" stroke-width="5" opacity=".6"/><rect x="-42" y="0" width="84" height="80" rx="6" fill="none" stroke="#2A1A13" stroke-width="5" opacity=".6"/><circle cx="36" cy="12" r="9" fill="#FF5233" stroke="#1B1918" stroke-width="4"/>`;
$('keyp').querySelector('.ii').innerHTML=ICON.key();
(function(){let h='';const rows=[[-60,[-55,55]],[0,[-110,0,110]],[60,[-55,55]]];let n=0;rows.forEach(r=>r[1].forEach(x=>{h+=`<g id="wb${n}"><g class="ii" transform="translate(${x},${r[0]})">${ICON.brick()}</g></g>`;n++}));$('wall').innerHTML=h})();
const PX=[2680,3000,3330],PY=1040;
const EX=2160;
// ---- camera
KF=[];
const Z=.6;
add(0,500,1560,1.1,8,0,540,800);add(A.dep1,500,1560,1.1,8,0,540,800);
add(A.arr1,990,1560,1.1,8,0,540,800);add(A.dep3,990,1560,1.1,8,0,540,800);
add(A.arr3,1490,1560,1.1,8,0,540,800);add(A.dep4,1490,1560,1.1,8,0,540,800);
add(A.arr4,1850,1560,1.0,8,0,540,800);add(S[5],1850,1560,1.0,8,0,540,800);
add(S[5]+1.1,1590,1450,.46,8,0,540,800);add(S[8]-0.2,1590,1450,.46,8,0,540,800);
add(S[8]+0.9,2750,1560,.95,8,0,540,800);add(S[8]+1.8,2950,1600,1.0,8,0,540,800);
add(A.cta-0.4,3000,1620,1.0,8,0,540,800);add(A.cta+0.5,3000,2030,1.0,0,0,540,950);add(60,3000,2030,1.0,0,0,540,950);
const LEG=A.LEG;
// stickman path
const SKT=[[A.dep1,300],[A.arr1,1060],[A.dep3,1060],[A.arr3,1560],[A.dep4,1560],[A.arr4,2060],[A.dep5,2060],[A.arr5,2460],[S[8]+0.3,2460],[S[8]+1.9,3250],[60,3250]];
const tagF=(id,t0,t1,cx,cy)=>{const g=$(id);popG(g,t0,cx,cy,.35);g.style.opacity=(t<t0+0.04?0:1)*(1-pr(t,t1,t1+0.3))};
window.render=function(tt){
  t=tt;
  $('tag800').style.display='none';
  applyCam(t);
  {const p=pr(t,0.15,0.5);const c=$('clk');c.style.opacity=(t<0.15?0:1)*(1-pr(t,2.6,3.0));
   c.setAttribute('transform',`translate(300,1290) scale(${lerp(.4,1,bo(p))}) translate(-300,-1290)`);
   $('clkH').setAttribute('transform',`rotate(${t*260} 300 1290)`);$('clkM').setAttribute('transform',`rotate(${t*60} 300 1290)`)}
  STOPX.forEach((x,i)=>{$('st'+i).style.opacity=pr(t,STOPT[i],STOPT[i]+0.4)*(1-pr(t,S[8]-0.1,S[8]+0.4))});
  // banner FIM DE SEMANA over Sexta..Domingo
  {const p=pr(t,S[3],S[3]+0.4);const stx=smooth(SKT,t);const end=Math.min(1930,Math.max(1700,stx-260+130));const x0=700;
   $('banP').setAttribute('d',`M${x0},1268 V1238 H${end} V1268`);
   const c0=camAt(t).fx;const fs=lerp(72,150,pr(t,S[5],S[5]+1.0));const hw=fs*3.3;const lcx=t<S[5]?Math.max(x0+hw,Math.min(end-hw,c0)):(x0+end)/2;$('banT').setAttribute('x',lcx);$('banT').setAttribute('font-size',fs);$('banT').style.opacity=1;
   const b=$('ban');b.style.opacity=(t<S[3]?0:1)*(1-pr(t,S[8]-0.1,S[8]+0.3));
   const cx=lcx;b.setAttribute('transform',`translate(${cx},1238) scale(${lerp(.6,1,bo(p))}) translate(${-cx},-1238)`)}
  // spendings
  IT.forEach((o,i)=>{
    const g=$('it'+i),ic=$('iti'+i);
    const pa=pr(t,o.t,o.t+0.4);
    const fl=pr(t,A.conta+i*0.12,A.conta+0.8+i*0.12);
    const bob=Math.sin(t*2.6+i*1.7)*10;
    let vis=(t<o.t?0:1)*(fl>=1?0:1);
    let x=lerp(o.x,2300+(i-1.5)*60,eio(fl)),y=lerp(o.y,1430,eio(fl));
    let s=o.s*lerp(.3,1,bo(pa))*(1-0.7*fl);
    let op=1;
    if(t>A.ghost-0.01){const q=pr(t,A.ghost+i*0.12,A.ghost+0.45+i*0.12);vis=(t<A.ghost+i*0.12?0:1)*(1-pr(t,S[8]-0.1,S[8]+0.3));x=o.x;y=o.y;
      const q2=pr(t,A.outro+i*0.08,A.outro+0.4+i*0.08);s=o.s*lerp(.5,1,bo(q))*(1+0.18*Math.sin(Math.PI*q2));op=.8}
    g.style.opacity=vis*op;
    ic.setAttribute('transform',`translate(${x},${y+bob*((fl<=0||t>A.ghost)?1:0)}) scale(${s})`);
  });
  // extrato falls from the top over SEGUNDA
  {const p=pr(t,A.extrato,A.extrato+0.55);const ex=pr(t,S[6]-0.2,S[6]+0.3);
   const y=lerp(-300,880,bo(p))-ex*1300;
   const e=$('ext');e.style.opacity=(t<A.extrato?0:1)*(1-ex);
   e.setAttribute('transform',`translate(${EX},${y}) rotate(${lerp(-6,0,eo(p))})`);
   [0,1,2].forEach(i=>{const q=pr(t,A.extrato+0.4+i*0.14,A.extrato+0.6+i*0.14);$('er'+i).style.opacity=q});
   const q3=pr(t,A.tag800-0.05,A.tag800+0.3);$('er3').style.opacity=q3;
   $('er3').setAttribute('transform',`translate(0,0) scale(${lerp(.8,1,bo(q3))})`);}
  {const tc=S[5]+0.9,p=pr(t,tc,tc+0.4),fo=1-pr(t,S[8]-0.1,S[8]+0.3);const el=$('cnt');
   const r1=A.extrato+0.4,r2=r1+0.14,r3=r2+0.14;
   let v=150*eo(pr(t,r1,r1+.25))+400*eo(pr(t,r2,r2+.25))+250*eo(pr(t,r3,r3+.25));
   $('cntV').textContent='R$ '+Math.round(v);
   const pu=Math.sin(Math.PI*pr(t,A.tag800,A.tag800+0.45));
   el.style.opacity=(t<tc?0:1)*fo;el.style.transform=`scale(${lerp(.8,1,bo(p))*(1+0.1*pu)})`;
   el.style.background=t>=A.tag800?'#FF5233':'#2A1A13';$('cntV').style.color=t>=A.tag800?'#fff':'#FF5233'}
  // coins
  [0,1,2,3].forEach(i=>{
    const t0=A.conta+0.85+i*0.1,el=$('cn'+i);
    const roll=pr(t,A.roll+i*0.12,A.roll+1.3+i*0.12);
    const x=lerp(COINX[i],2960+i*20,eio(roll));
    const y=lerp(1380-Math.abs(Math.sin(t*3+i))*18,1660,eio(roll));
    el.style.opacity=(t<t0?0:1)*(1-pr(t,A.roll+1.1+i*0.12,A.roll+1.4+i*0.12));
    el.setAttribute('transform',`translate(${x},${y})`);
    $('cni'+i).setAttribute('transform',`scale(${1.4*lerp(.5,1,bo(pr(t,t0,t0+0.3)))}) rotate(${(x-COINX[i])/40*57})`);
  });
  // tags (bigger, bolder)
  tagF('tag150',A.tag150,A.dep3+0.9,800,1860);tagF('tag400',A.tag400,A.dep4+0.9,1300,1860);tagF('tag250',A.tag250,A.dep5+0.9,1800,1860);
  
  tagF('tagB',A.parcela,S[9]-0.1,3000,1810);tagF('tagE',A.entrada,S[9]-0.1,3000,1965);
  // calendars + return loops
  {const p=pr(t,A.cal,A.cal+0.4);const c=$('cal');const fade=1-pr(t,A.lupa-0.5,A.lupa-0.1);
   c.style.opacity=(t<A.cal?0:1)*fade;
   $('calT').textContent=t<A.flip+0.2?'SEG':'SEX';
   const fl=pr(t,A.flip,A.flip+0.4);
   $('calIn').setAttribute('transform',`scale(1,${fl>0&&fl<1?Math.max(.05,Math.abs(1-2*fl)):1})`);
   c.setAttribute('transform',`translate(2050,${lerp(1200,880,eo(p))}) scale(${lerp(.4,1,bo(p))})`);
   const p2=pr(t,A.outro,A.outro+0.4);const c2=$('cal2');c2.style.opacity=(t<A.outro?0:1)*fade;
   c2.setAttribute('transform',`translate(${lerp(2050,2150,eo(p2))},${lerp(880,925,eo(p2))}) scale(${lerp(.4,.92,bo(p2))})`);
   const fo=1-pr(t,S[8]-0.1,S[8]+0.3);
   const L=$('loop');L.style.opacity=(t<A.loop1?0:1)*pr(t,A.loop1,A.loop1+0.6)*fo;
   const L2=$('loop2');L2.style.opacity=(t<A.outro?0:1)*pr(t,A.outro,A.outro+0.5)*fo*.85;
   $('loopHead').style.opacity=pr(t,A.ghost,A.ghost+0.3)*fo}
  // lens (lupa) picks ONE weekend
  {const p=pr(t,A.lupa,A.lupa+0.6);const fo=1-pr(t,S[8]-0.1,S[8]+0.35);const pf=pr(t,A.focus,A.focus+0.4);
   const sx=lerp(2300,1300,eo(p)),sy=1480+lerp(-120,0,eo(p));const sc=lerp(.3,1,bo(p))*(1+0.05*Math.sin(Math.PI*pf));
   const l=$('lens');l.style.opacity=(t<A.lupa?0:1)*fo;
   l.setAttribute('transform',`translate(${sx},${sy}) scale(${sc})`);
   const r=600*sc;const cx=sx,cy=sy;
   $('spot').setAttribute('d',`M-1500,-1500 H4200 V6700 H-1500 Z M${cx+r},${cy} A${r},${r} 0 1 0 ${cx-r},${cy} A${r},${r} 0 1 0 ${cx+r},${cy} Z`);
   $('spot').style.opacity=pr(t,A.lupa+0.2,A.lupa+0.7)*fo}
  // building
  {const bt=A.parcela-0.35;const p=pr(t,bt,bt+0.8),k=lerp(BLD[0].k0,BLD[0].k1,eio(pr(t,bt+0.6,bt+1.6)));
   placeB(0,p,k,pr(t,A.dinheiro,A.chave+0.4),1);
   const cr=document.getElementById('crane0');cr.style.opacity=(t<bt+0.7?0:1)*(1-pr(t,A.dinheiro-0.5,A.dinheiro-0.1));
   document.getElementById('gh0').style.opacity=0}
  // line reveal ahead of the stickman
  {pt.setAttribute('stroke-dasharray',`${LT} ${LT+50}`);const sx=smooth(SKT,t);
   const len=Math.min(LT,sx+900-150);pt.setAttribute('stroke-dashoffset',String(LT-len));pt.style.opacity=1;$('pt0').style.opacity=1}
  // props 9/10: cup -> brick -> wall, door, key
  {const pc=pr(t,A.cup9,A.cup9+0.4),tb=pr(t,A.brick,A.brick+0.35),tp=pr(t,A.place,A.place+0.3);
   const cupS=2.2*lerp(.3,1,bo(pc))*(1-eo(tb));
   $('cup9i').setAttribute('transform',`translate(${PX[0]},${PY+Math.sin(t*3)*8}) scale(${Math.max(.001,cupS)}) rotate(${tb*40})`);
   $('cup9i').style.opacity=t<A.cup9?0:1;
   const pw=pr(t,A.parede,A.parede+0.3);
   const sq=1+0.22*Math.sin(Math.PI*tp);
   const bs=2.2*bo(tb)*(t<A.parede?1:1-pw);
   $('brk9i').setAttribute('transform',`translate(${PX[0]},${PY}) scale(${Math.max(.001,bs)*sq},${Math.max(.001,bs)/sq})`);
   $('brk9i').style.opacity=(t<A.brick?0:1)*(t>=A.parede?0:1);
   for(let n=0;n<7;n++){const q=pr(t,A.parede+n*0.07,A.parede+0.3+n*0.07);$('wb'+n).setAttribute('transform',`translate(${PX[0]},${PY}) scale(${Math.max(.001,1.0*bo(q))})`);$('wb'+n).style.opacity=t<A.parede?0:1}
   const pd=pr(t,A.porta,A.porta+0.4);$('door').setAttribute('transform',`translate(${PX[1]},${PY}) scale(${Math.max(.001,1.5*bo(pd))})`);$('door').style.opacity=t<A.porta?0:1;
   const pk=pr(t,A.chave,A.chave+0.4);$('keyp').setAttribute('transform',`translate(${PX[2]},${PY+Math.sin(t*5)*6}) rotate(${lerp(-40,10,eo(pk))}) scale(${Math.max(.001,3*bo(pk))})`);$('keyp').style.opacity=t<A.chave?0:1;
   const pf=1-pr(t,A.cta-0.2,A.cta+0.4);$('p9').style.opacity=pf}
  // stickman
  {let x=smooth(SKT,t),mode='idle';
   const v=Math.abs(smooth(SKT,t+0.05)-smooth(SKT,t-0.05));
   if(t<0.25)mode='hide';
   if(t>=0.9&&t<A.dep1)mode='arms';
   if(v>1&&t<A.chave)mode='walk';
   if(t>=A.chave){x=3250;mode='cheer'}
   setStick(x,1700,mode,t,lerp(.3,1.35,bo(pr(t,0.2,0.5))));SK.x=x;fwFrame(t,SK,FW)}
  ctaLetters(t,A.cta);
  $('dark').style.opacity=1-pr(t,A.cta-0.4,A.cta+0.1);
  legend(t,LEG);
};
render(0);
</script></body></html>
