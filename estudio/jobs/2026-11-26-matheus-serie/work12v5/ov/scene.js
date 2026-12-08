// ===== scene 12 v5 (paper world: December -> 2027 checklist) =====
const A=/*ANCH*/null;
const S=A.S,WD=A.WD;
const F=n=>S[n-1];
const nrm=s=>s.toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g,'').replace(/[^a-z0-9$]/g,'');
function wt(f,txt,def){for(const w of WD[f-1]){if(nrm(w.w).startsWith(nrm(txt)))return w.s}return def==null?S[f-1]:def}
const T=F(12);
function mkStick2(gid,sfx){const el=$(gid);el.innerHTML=$('stick').innerHTML.replace(/id="(\w+)"/g,'id="$1'+sfx+'"')}
const PTS=[[200,1700],[3800,1700]];
$('pt0').setAttribute('d',rpath(PTS,100));$('pt').setAttribute('d',rpath(PTS,100));
const pt=$('pt'),LT=pt.getTotalLength();
$('hA').innerHTML=ICON.house();$('hB').innerHTML=ICON.house();
mkStick2('stick2','B');
$('keyWi').innerHTML=ICON.key();
const STOPX=[1000,1800,2600],STOPN=['EXTRATO','SIMULAÇÃO','NATAL'];
$('stops').innerHTML=STOPX.map((x,i)=>`<g class="ef" data-xl="${x-60}" data-xr="${x+290}"><g id="st${i}"><circle cx="${x}" cy="1700" r="34" fill="#fff" stroke="#FF5233" stroke-width="14"/><text class="wt" x="${x+105}" y="1625" font-size="80" fill="#2A1A13" text-anchor="middle" font-family="Barlow Condensed" font-weight="700" letter-spacing="4">${STOPN[i]}</text></g></g>`).join('');
const MINX=[620,1420,2220,3050];
$('minorsG').innerHTML=MINX.map(x=>`<circle cx="${x}" cy="1700" r="15" fill="#fff" stroke="#FF5233" stroke-width="8"/>`).join('');
const EXTRATO=`<rect x="-62" y="-90" width="124" height="180" rx="8" fill="#FFFDF6" stroke="#1B1918" stroke-width="6"/><line x1="-40" y1="-58" x2="40" y2="-58" stroke="#1B1918" stroke-width="6"/><line x1="-40" y1="-28" x2="22" y2="-28" stroke="#1B1918" stroke-width="6"/><line x1="-40" y1="2" x2="40" y2="2" stroke="#1B1918" stroke-width="6"/><line x1="-40" y1="32" x2="10" y2="32" stroke="#1B1918" stroke-width="6"/><rect x="-6" y="58" width="46" height="14" rx="7" fill="#FF5233"/>`;
const CALC=`<rect x="-70" y="-92" width="140" height="184" rx="14" fill="#2A1A13" stroke="#1B1918" stroke-width="6"/><rect x="-52" y="-74" width="104" height="44" rx="6" fill="#FFF1DC"/><rect x="-34" y="-58" width="72" height="14" rx="7" fill="#2A1A13"/><g fill="#FF5233"><rect x="-52" y="-12" width="30" height="26" rx="5"/><rect x="-15" y="-12" width="30" height="26" rx="5"/><rect x="22" y="-12" width="30" height="26" rx="5"/><rect x="-52" y="26" width="30" height="26" rx="5"/><rect x="-15" y="26" width="30" height="26" rx="5"/><rect x="22" y="26" width="30" height="26" rx="5"/></g>`;
const STAR=`<polygon points="0,-90 26,-30 90,-26 40,14 58,76 0,40 -58,76 -40,14 -90,-26 -26,-30" fill="#FFD98A" stroke="#1B1918" stroke-width="6" stroke-linejoin="round"/><circle r="12" fill="#FF5233"/>`;
const PHONE=`<rect x="-34" y="-58" width="68" height="116" rx="12" fill="#2A1A13" stroke="#1B1918" stroke-width="6"/><rect x="-24" y="-44" width="48" height="76" rx="4" fill="#FFF1DC"/><rect x="-18" y="-38" width="16" height="16" rx="3" fill="#FF5233"/><rect x="2" y="-38" width="16" height="16" rx="3" fill="#2A1A13"/><rect x="-18" y="-16" width="16" height="16" rx="3" fill="#2A1A13"/><rect x="2" y="-16" width="16" height="16" rx="3" fill="#FF5233"/>`;
const IT=[{h:EXTRATO,x:1130,y:1330,t:wt(3,"quanto")+.05,s:1.8},{h:CALC,x:1930,y:1330,t:F(6)+.5,s:1.8},{h:STAR,x:2730,y:1330,t:F(8)+.45,s:1.6}];
$('items').innerHTML=IT.map((o,i)=>`<g><g id="it${i}"><g id="iti${i}"><g class="ii">${o.h}</g></g></g></g>`).join('');
const ITOUT=[1e9,1e9,F(9)+.25];
const TKT=[wt(3,'mes')+.12,wt(6,'financiamento')+.65,wt(8,'natal')+.2];
$('ticks').innerHTML=STOPX.map((x,i)=>`<g id="tk${i}"><circle cx="${x}" cy="1700" r="50" fill="#FF5233" stroke="#1B1918" stroke-width="6"/><polyline points="${x-26},1700 ${x-7},1722 ${x+27},1678" fill="none" stroke="#fff" stroke-width="16" stroke-linecap="round" stroke-linejoin="round"/></g>`).join('');
// sheet rows
const ROWY=[1165,1245,1325],ROWW=[70,120,90];
const ROWI=[`<g transform="scale(.3) translate(-130,-10)">${ICON.house()}</g>`,`<g transform="translate(0,12) scale(.6)">${ICON.bag()}</g>`,`<g transform="scale(.62)">${PHONE}</g>`];
$('folrows').innerHTML=ROWY.map((y,i)=>`<g id="fg${i}"><rect id="fgl${i}" x="1440" y="${y-14}" width="170" height="14" rx="7" fill="#D9CFB8" opacity="0"/><rect id="fgb${i}" x="1440" y="${y+8}" width="2" height="18" rx="9" fill="#FF5233" opacity="0"/><g id="fi${i}" opacity="0">${ROWI[i]}</g></g>`).join('');
$('rtk').innerHTML=[0,1,2,3,4,5,6,7,8].map(i=>`<line x1="${2125+i*40}" y1="1350" x2="${2125+i*40}" y2="1370"/>`).join('');
buildBuildings([{sx:3470,sy:1655,k0:.55,k1:1.15,crane:false}]);
const SKX0=450,SKXB=3235;
const SK={x:SKXB,y:1700};
const CX=SKXB+110;
['ct1','ct2','ct3'].forEach(id=>$(id).setAttribute('x',CX));
const FWB=[[0,-380,1.0],[190,-420,.85],[-200,-410,.9],[30,-470,1.0],[-290,-330,.75],[290,-330,.75],[110,-360,.9],[-120,-450,.85],[0,-340,1.0]];
const FW=FWB.map((f,i)=>[T+.4+i*.38,f[0],f[1]+110,f[2]*.85]);
(function(){let h='';for(let b=0;b<FW.length;b++){h+=`<g id="fb${b}">`;for(let i=0;i<14;i++){const col=i%2?'#FF5233':'#FFF1DC';h+=`<line id="fb${b}r${i}" x1="0" y1="0" x2="0" y2="0" stroke="#1B1918" stroke-width="13" stroke-linecap="round"/><line id="fb${b}c${i}" x1="0" y1="0" x2="0" y2="0" stroke="${col}" stroke-width="8" stroke-linecap="round"/>`}h+=`</g>`}$('fw').innerHTML=h})();
const AY=985;
add(0,420,1440,.84,8,0,540,AY);add(F(3)-.05,420,1440,.84,8,0,540,AY);add(F(3)+1.1,1250,1440,.84,8,0,540,AY);
add(F(6)-.05,1250,1440,.84,8,0,540,AY);add(F(6)+1.15,2050,1440,.84,8,0,540,AY);
add(F(8)-.05,2050,1440,.84,8,0,540,AY);add(F(8)+1.1,2650,1440,.84,8,0,540,AY);
add(F(9)-.05,2650,1440,.84,8,0,540,AY);add(F(9)+1.15,3150,1440,.8,8,0,540,AY);
add(T-.65,3150,1440,.8,8,0,540,AY);add(T+.15,CX,1930,.9,0,0,540,930);add(70,CX,1930,.9,0,0,540,930);
const SKT=[[0,SKX0],[F(3),SKX0],[F(3)+1.15,800],[F(6),800],[F(6)+1.25,1600],[F(8),1600],[F(8)+1.15,2400],[F(9),2400],[F(9)+1.25,2700],[90,2700]];
const tMuda=wt(10,'muda');
const SKB=[[F(10)+.1,2700],[F(10)+.4,2700],[tMuda+.15,SKXB],[90,SKXB]];
const LEG=A.LEG.map((l,i,a)=>{const n=a[i+1];return (n&&n[0]-l[1]<.3&&n[0]>l[1])?[l[0],n[0],l[2],l[3]]:l});
function legend2(t){let cur=null;for(const L of LEG){if(t>=L[0]-0.12&&t<L[1])cur=L}
  const lg=$('legin');
  if(cur){const st=cur[0]-0.12,p=pr(t,st,st+0.12);if(lg._k!==cur[2]){lg._k=cur[2];lg.innerHTML=legHTML(cur[2],cur[3])}
    lg.style.opacity=1;lg.style.transform=`translateY(${lerp(5,0,eo(p))}px) scale(${lerp(.96,1,eo(p))})`}
  else{lg.style.opacity=0;lg._k=null}}
const KW=[null,wt(1,'coisas'),wt(2,'2027'),wt(3,'ja'),wt(4,'papel'),wt(5,'clara'),wt(6,'simulacao'),wt(7,'cabe'),wt(8,'natal'),wt(9,'ano'),wt(10,'muda'),wt(11,'conversa')];
let cntN=-1;
function tcRender(t){
  const tc=$('tc');const a1=T-.12;
  const cp=pr(t,0,.3);tc.style.opacity=1-pr(t,a1,a1+.1);
  tc.style.transform=`translateY(${lerp(-40,0,eo(cp))}px) scale(${lerp(.92,1,bo(cp))})`;
  for(let k=1;k<=11;k++){
    const aB=F(k)-.05,bB=k<11?F(k+1)-.05:1e9;
    const el=$('s'+k);
    const inn=k===1?1:pr(t,aB-.01,aB+.13), out=k<11?1-pr(t,bB-.09,bB-.01):1;
    el.style.opacity=Math.min(inn,out);
    el.style.transform=`translateY(${k===1?0:lerp(14,0,eo(pr(t,aB-.01,aB+.22)))}px)`;
    const kk=$('k'+k);if(kk){const q=pr(t,KW[k]-.05,KW[k]+.35);kk.style.transform=`scale(${1+.1*Math.sin(Math.PI*q)})`}
  }
  const n=t>=TKT[2]?3:t>=TKT[1]?2:t>=TKT[0]?1:0;
  if(n!==cntN){cntN=n;$('cnt').textContent=n+'/3';[...document.querySelectorAll('.pips i')].forEach((e,i)=>e.classList.toggle('on',i<n))}
  const tn=[TKT[0],TKT[1],TKT[2]][Math.max(0,n-1)];const pq=n>0?pr(t,tn,tn+.35):0;
  $('cnt').style.transform=`scale(${1+.35*Math.sin(Math.PI*pq)})`;$('cnt').style.transformOrigin='0 50%';
}
function ctaLetters2(t,T0){for(let i=1;i<=3;i++){const e=$('cl'+i);const t0=T0+(i-1)*.04,p=pr(t,t0,t0+.22);e.style.opacity=p;e.setAttribute('transform','translate(0,'+lerp(40,0,eo(p))+')');e.style.filter=p>=1?'none':'blur('+((1-eo(p))*8)+'px)'}}
const EFS=[...document.querySelectorAll('.ef')];
function efApply(c){EFS.forEach(e=>{const xl=+e.dataset.xl,xr=+e.dataset.xr;const l=540+(xl-c.fx)*c.z,r=540+(xr-c.fx)*c.z;e.style.opacity=pr(l,140,195)*(1-pr(r,915,955))})}
function mset(id,tr,op){const e=$(id);e.setAttribute('transform',tr);if(op!=null)e.style.opacity=op}
window.render=function(tt){
  t=tt;
  const c=applyCam(t);efApply(c);
  // ---- F1 calendar pops, page flips DEZ -> 2027 ; F2 pulse on "2027"
  {const p=pr(t,.2,.55),fl=pr(t,1.6,1.95),pu=pr(t,wt(2,'2027')-.05,wt(2,'2027')+.4);
   $('calT').textContent=t<1.775?'DEZ':'2027';$('calT').setAttribute('font-size',t<1.775?130:100);
   $('calIn').setAttribute('transform',`scale(1,${fl>0&&fl<1?Math.max(.05,Math.abs(1-2*fl)):1})`);
   const g=$('calA');g.style.opacity=t<.2?0:1;
   g.setAttribute('transform',`translate(640,${lerp(1290,1210,eo(p))}) scale(${lerp(.4,1,bo(p))*(1+.12*Math.sin(Math.PI*pu))})`)}
  // ---- F2 rent house blinks, save icon pops
  {const ta=wt(2,'aluguel'),bl=(t>=ta&&t<F(3)+.3)?(Math.sin((t-ta)*9)>0?1:0):0;$('haloA').style.opacity=bl;
   $('plA').style.opacity=t<.3?0:1;
   const hp=pr(t,.1,.5);$('houseA').setAttribute('transform',`translate(140,1700) scale(${lerp(.5,1,bo(hp))}) translate(-140,-1700)`);
   const ts=wt(2,'salva'),sp=pr(t,ts,ts+.35),sg=$('svb');sg.style.opacity=(t<ts?0:1)*(1-pr(t,F(3)+.9,F(3)+1.2));
   $('svbi').setAttribute('transform',`translate(300,1190) scale(${Math.max(.001,bo(sp))*(1+.15*Math.sin(Math.PI*pr(t,ts+.3,ts+.7)))})`);
   $('svp').setAttribute('fill',t>ts+.3?'#FF5233':'none')}
  // ---- stops, items, ticks
  [F(3)+.4,F(6)+.35,F(8)+.35].forEach((a,i)=>{$('st'+i).style.opacity=pr(t,a,a+.4)});
  IT.forEach((o,i)=>{const pa=pr(t,o.t,o.t+.4);const bob=Math.sin(t*2.6+i*1.7)*10;
    $('it'+i).style.opacity=(t<o.t?0:1)*(1-pr(t,ITOUT[i],ITOUT[i]+.3));
    $('iti'+i).setAttribute('transform',`translate(${o.x},${o.y+bob}) scale(${o.s*lerp(.3,1,bo(pa))})`)});
  TKT.forEach((a,i)=>{const g=$('tk'+i);popG(g,a,STOPX[i],1700,.35);g.style.opacity=t<a?0:1});
  // ---- F4/F5 the sheet of paper: items fall in, total drops
  {const t0=F(4)-.1,sp=pr(t,t0,t0+.3);const fo=$('fol');fo.style.opacity=(t<t0?0:1);
   $('foli').setAttribute('transform',`translate(1480,1276) scale(${lerp(.4,1,bo(sp))}) translate(-1480,-1276)`);
   const FT=[F(4)+.02,wt(4,'delivery'),wt(4,'aplicativo')];
   const BT=[wt(4,'coloca')+.05,wt(4,'coloca')+.3,wt(4,'papel')+.0];
   const RP=[wt(5,'quando')+.15,wt(5,'voce')+.25,wt(5,'tudo')+.1];
   for(let i=0;i<3;i++){const p=pr(t,FT[i],FT[i]+.48),land=bo(p);
     const y=lerp(ROWY[i]-380,ROWY[i],land);
     const pul=1+.28*Math.sin(Math.PI*pr(t,RP[i],RP[i]+.3));
     $('fi'+i).style.opacity=pr(t,FT[i],FT[i]+.08)*(t<t0?0:1);
     $('fi'+i).setAttribute('transform',`translate(1385,${y}) scale(${pul})`);
     $('fgl'+i).style.opacity=pr(t,FT[i]+.4,FT[i]+.6);
     const bw=ROWW[i]*eo(pr(t,BT[i],BT[i]+.28));$('fgb'+i).setAttribute('width',Math.max(2,bw));$('fgb'+i).style.opacity=t>=BT[i]?1:0}
   const d0=wt(5,'junto')+.25,d1=wt(5,'junto')+.6,dp=pr(t,d0,d1);
   const Y=lerp(1020,1413,ei(dp))-(t>d1?10*Math.exp(-(t-d1)*9)*Math.abs(Math.sin((t-d1)*20)):0);
   $('totG').style.opacity=t<d0-.05?0:1;$('toti').setAttribute('transform',`translate(0,${Y})`);
   const gp=pr(t,wt(5,'muita'),wt(5,'clara')+.35);$('folh').style.opacity=.85*Math.sin(Math.PI*gp)}
  // ---- F7 ruler + CABE stamp
  {const t0=F(7)+.05,rp=pr(t,t0,t0+.35),r=$('rul'),rfo=1-pr(t,F(8)+.2,F(8)+.5);r.style.opacity=(t<t0?0:rp)*rfo;
   r.setAttribute('transform',`translate(${lerp(-90,0,eo(rp))},0)`);
   const m0=wt(7,'quanto')-.25,m1=wt(7,'cabe')+.02,mp=pr(t,m0,m1),mk=$('rmk');
   mk.style.opacity=(t<t0?0:rp)*rfo;
   $('rmki').setAttribute('transform',`translate(${lerp(2125,2415,eio(mp))+lerp(-90,0,eo(rp))},1340)`);
   const ts=wt(7,'cabe')+.02,sp=pr(t,ts,ts+.2),sh=(t>ts+.18&&t<ts+.45)?Math.sin((t-ts-.18)*90)*4*(1-pr(t,ts+.18,ts+.45)):0;
   $('stM').style.opacity=(t<ts?0:1)*rfo;
   $('stMi').setAttribute('transform',`translate(${2380+sh},1130) rotate(${4+(1-eo(sp))*-12}) scale(${.8*lerp(2.2,1,eo(sp))})`)}
  // ---- F9 house B + ghost + sign + key
  {const hp=pr(t,F(9)+.55,F(9)+1.0);const h=$('houseB');h.style.opacity=t<F(9)+.55?0:1;
   h.setAttribute('transform',`translate(2910,1700) scale(${lerp(.5,1,bo(hp))}) translate(-2910,-1700)`);
   const tsg=wt(9,'ano'),sp=pr(t,tsg,tsg+.35);const sgE=$('sg');sgE.style.opacity=t<tsg?0:1;
   $('sg').setAttribute('transform',`translate(3110,1700) scale(${Math.max(.001,bo(sp))}) translate(-3110,-1700)`);
   const k0=wt(9,'chave')-.05,kp=pr(t,k0,k0+.8),kb=$('keyW');kb.style.opacity=t<k0?0:1;
   const kx=lerp(2700,3110,eio(kp)),ky=lerp(1560,1590,kp)-Math.sin(kp*Math.PI)*190,spin=kp*Math.PI*4;
   $('keyWi').setAttribute('transform',`translate(${kx},${ky}) scale(${2.1}) scale(${Math.cos(spin)},1)`);
   const tr=wt(10,'isso')+.15,pb=pr(t,tr,tr+.7),k=lerp(BLD[0].k0,BLD[0].k1,eio(pb));
   placeB(0,pb,k,pr(t,tMuda-.6,tMuda+.4),1);
   const gh=$('gh0');gh.style.opacity=pr(t,F(9)+.7,F(9)+1.1)*(pb>0?0:1)*.9}
  // ---- F11 message bubble with three checks
  {const t0=F(11)+.1,p=pr(t,t0,t0+.38),m=$('msg');m.style.opacity=(t<t0?0:1)*(1-pr(t,T-.5,T-.2));
   const jb=t>wt(11,'conversa')?Math.abs(Math.sin((t-wt(11,'conversa'))*7))*46*Math.exp(-(t-wt(11,'conversa'))*.5):0;
   m.setAttribute('transform',`translate(2880,${1175-jb}) scale(${lerp(.4,1,bo(p))})`);
   [wt(11,'resolver')+.1,wt(11,'tres'),wt(11,'conversa')+.1].forEach((a,i)=>{const e=$('mc'+i);const q=pr(t,a,a+.25);e.style.opacity=t<a?0:1;e.setAttribute('stroke-dasharray','200');e.setAttribute('stroke-dashoffset',200*(1-eo(q)))})}
  // ---- line reveal ahead of the stickman
  {pt.setAttribute('stroke-dasharray',`${LT} ${LT+50}`);const sx=Math.max(smooth(SKT,t),t>F(10)?smooth(SKB,t):0);
   const len=Math.min(LT,sx+900-200);pt.setAttribute('stroke-dashoffset',String(LT-len));pt.style.opacity=1;$('pt0').style.opacity=1}
  // ---- stickmen
  {const sc=lerp(.3,1.5,bo(pr(t,0.2,0.5)));
   const x=smooth(SKT,t);let mode='idle';
   const v=Math.abs(smooth(SKT,t+0.05)-smooth(SKT,t-0.05));
   if(t<0.25)mode='hide';
   if(t>=0.9&&t<F(3))mode='arms';
   if(v>1)mode='walk';
   setStick(x,1700,mode,t,sc);
   const tb=F(10)+.1,xb=smooth(SKB,t);let mb='idle';
   const vb=Math.abs(smooth(SKB,t+0.05)-smooth(SKB,t-0.05));
   if(t<tb)mb='hide';else if(vb>1)mb='walk';
   if(t>=T-.1)mb='cheer';
   setStick(xb,1700,mb,t,1.5*Math.max(.2,bo(pr(t,tb,tb+.3))),'B','stick2');
   $('stick').style.opacity=(mode==='hide'||t>=T-.3)?0:1;
   SK.x=SKXB;fwFrame(t,SK,FW)}
  $('world').style.opacity=1-pr(t,T-.5,T-.2);
  ctaLetters2(t,T);
  $('dark').style.opacity=1-pr(t,T-.4,T);
  tcRender(t);
  legend2(t);
};
render(0);
function camAt(t){
  let i=0;while(i<KF.length-2&&t>KF[i+1].t)i++;
  const a=KF[i],b=KF[i+1],u=cl((t-a.t)/(b.t-a.t)),e=u*u*(3-2*u);const out={};
  KEYS.forEach(k=>{out[k]=a[k]+(b[k]-a[k])*e});return out;
}
