// ===== scene 06 v5 (white model) =====
const A=/*ANCH*/null;
const S=A.S,WD=A.WD;
const F=n=>S[n-1];
const nrm=s=>s.toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g,'').replace(/[^a-z0-9$]/g,'');
function wt(f,txt,def){for(const w of WD[f-1]){if(nrm(w.w).startsWith(nrm(txt)))return w.s}return def==null?S[f-1]:def}
function mkStick2(gid,sfx){const el=$(gid);el.innerHTML=$('stick').innerHTML.replace(/id="(\w+)"/g,'id="$1'+sfx+'"')}
CRE.t='#F3F3F1';CRE.l='#D6D3CC';CRE.r='#B3AFA7';
WC=['#FF5233','#D63A1C'];WC0='#4A4540';
const PTS=[[150,1700],[3300,1700]];
$('pt0').setAttribute('d',rpath(PTS,100));$('pt').setAttribute('d',rpath(PTS,100));
const pt=$('pt'),LT=pt.getTotalLength();
buildBuildings([{sx:2600,sy:1655,k0:.55,k1:1.0,crane:true}]);
const PIG=`<ellipse cx="0" cy="-100" rx="130" ry="95" fill="#F3F3F1" stroke="#A8A29A" stroke-width="5"/><ellipse cx="138" cy="-98" rx="30" ry="25" fill="#E2DED6" stroke="#A8A29A" stroke-width="5"/><circle cx="130" cy="-98" r="5" fill="#6A645C"/><circle cx="148" cy="-98" r="5" fill="#6A645C"/><polygon points="55,-182 28,-146 92,-156" fill="#E2DED6" stroke="#A8A29A" stroke-width="5" stroke-linejoin="round"/><circle cx="92" cy="-130" r="8" fill="#2A2522"/><rect x="-82" y="-26" width="36" height="30" rx="8" fill="#E2DED6" stroke="#A8A29A" stroke-width="5"/><rect x="42" y="-26" width="36" height="30" rx="8" fill="#E2DED6" stroke="#A8A29A" stroke-width="5"/><rect x="-40" y="-192" width="80" height="12" rx="6" fill="#2A2522"/><path d="M-128,-110 q-34,-6 -22,-44" fill="none" stroke="#A8A29A" stroke-width="7" stroke-linecap="round"/>`;
$('pigWi').innerHTML=PIG;$('pigLc').innerHTML=PIG;$('pigRc').innerHTML=PIG;$('pigSi').innerHTML=PIG;
$('hB').innerHTML=ICON.house();$('hB').style.filter='grayscale(1) brightness(1.2)';
const COIN6=`<circle r="40" fill="#FF5233" stroke="#FFF1DC" stroke-width="6"/><circle r="27" fill="none" stroke="#FFF1DC" stroke-width="3" opacity=".6"/><text y="14" font-size="40" text-anchor="middle" fill="#FFF1DC" font-family="Oswald" font-weight="700">R$</text>`;
const NC=11;
$('coins').innerHTML=[...Array(NC).keys()].map(i=>`<g id="cn${i}" opacity="0"><g id="cni${i}">${COIN6}</g></g>`).join('')+`<g id="big" opacity="0"><g id="bigi">${COIN6}</g></g>`;
$('drops').innerHTML=[0,1,2,3,4].map(i=>`<g id="dr${i}" opacity="0"><g id="dri${i}">${COIN6}</g></g>`).join('');
const NF=9;
$('fila').innerHTML=[...Array(NF).keys()].map(i=>`<g id="fl${i}" opacity="0"><g id="fli${i}">${COIN6}</g></g>`).join('');
// queue of stickmen with small piggy banks
$('queue').innerHTML=[0,1,2].map(i=>`<g id="q${i}"></g><g id="qp${i}" opacity="0"><g id="qpi${i}">${PIG}</g></g>`).join('');
[0,1,2].forEach(i=>mkStick2('q'+i,'_q'+i));
// stairs of coins
const STX=i=>2020+i*84,STH=i=>46*(i+1);
$('stairs').innerHTML=[0,1,2,3,4].map(i=>`<g id="sp${i}" opacity="0"><g id="spi${i}"><rect x="-38" y="${-STH(i)}" width="76" height="${STH(i)}" rx="6" fill="#F3F3F1" stroke="#A8A29A" stroke-width="5"/><g transform="translate(0,${-STH(i)-18}) scale(.42)">${COIN6}</g></g></g>`).join('');
$('keySi').innerHTML=ICON.key();
$('s11k').innerHTML=`<g transform="scale(1.35) translate(-6,0)">${ICON.key()}</g>`;
const SK={x:2850,y:1700};
const T14=F(14);
const FW=[[T14+.5,0,-380,1.0],[T14+.95,190,-420,.85],[T14+1.4,-200,-410,.9],[T14+1.8,30,-470,1.0],[T14+2.1,-290,-330,.75],[T14+2.35,290,-330,.75]];
// camera (ay 930)
add(0,650,1500,1.0,8,0,540,930);add(5.0,650,1500,1.0,8,0,540,930);add(5.6,450,1500,.9,8,0,540,930);add(F(4)+.2,450,1500,.9,8,0,540,930);add(F(4)+.9,650,1500,1.0,8,0,540,930);
add(F(5)-.1,650,1500,1.0,8,0,540,930);add(F(5)+.8,1100,1500,.75,8,0,540,930);add(F(7)-.1,1100,1500,.75,8,0,540,930);add(F(7)+.5,780,1500,.95,8,0,540,930);add(F(8)+.1,780,1500,.95,8,0,540,930);
add(F(8)+1.5,1450,1500,.8,8,0,540,930);add(F(9)+.1,1500,1500,.8,8,0,540,930);add(F(9)+1.7,2400,1500,.85,8,0,540,930);add(F(12)-.1,2400,1500,.85,8,0,540,930);add(F(12)+.8,2150,1500,.85,8,0,540,930);add(F(13)+1.6,2300,1500,.85,8,0,540,930);
add(T14-.65,2400,1500,.85,8,0,540,930);add(T14+.15,2600,1900,.9,0,0,540,930);add(60,2600,1900,.9,0,0,540,930);
// stickman path
const SKT=[[0,330],[F(8)+.1,330],[F(9)+.1,1500],[F(10)-.2,2300],[F(11)+.2,2300],[F(11)+1.5,2480],[F(12)+.1,2480],[F(12)+2.1,1950],[F(13)+.25,1960],[F(13)+1.9,2380],[60,2380]];
function stairH(x){const u=(x-1978)/84;if(u<0)return 0;if(u>=5)return 230;const i=Math.floor(u),f=u-i;return 46*i+46*eo(cl(f/.25))}
const pigS=t=>smooth([[0.2,.3],[F(2),.8],[F(3),1.0],[F(4),1.05],[F(5)+.1,1.5],[F(6),1.55],[F(7),1.62]],t);
const slotXY=s=>[700,1700-186*s];
const LEG=A.LEG;
function legend2(t){let cur=null;for(const L of LEG){if(t>=L[0]-0.12&&t<L[1])cur=L}
  const lg=$('legin');
  if(cur){const st=cur[0]-0.12,p=pr(t,st,st+0.12);if(lg._k!==cur[2]){lg._k=cur[2];lg.innerHTML=legHTML(cur[2],cur[3])}
    lg.style.opacity=1;lg.style.transform=`translateY(${lerp(5,0,eo(p))}px) scale(${lerp(.96,1,eo(p))})`}
  else{lg.style.opacity=0;lg._k=null}}
const popS=(el,t0,dur=.3)=>{const p=pr(t,t0,t0+dur);el.style.opacity=t<t0?0:1;el.style.transform=`scale(${Math.max(.001,bo(p))})`};
// ---- top card
function tcRender(t){
  const tc=$('tc');const a0=0.12,a1=T14-.12;
  const cp=pr(t,a0,a0+.3);tc.style.opacity=(t<a0?0:1)*(1-pr(t,a1,a1+.1));
  tc.style.transform=`translateY(${lerp(-40,0,eo(cp))}px) scale(${lerp(.92,1,bo(cp))})`;
  for(let k=1;k<=13;k++){
    const ts=(k===7)?wt(7,'mito')-.05:F(k)-.05,te=(k===6)?wt(7,'mito')-.05:F(k+1)-.05;const a=k===1?a0:ts,b=k<13?te:a1;
    const el=$('s'+k);const op=pr(t,a,a+.14)*(1-pr(t,b,b+.12));el.style.opacity=op;
    el.style.transform=`translateY(${lerp(18,0,eo(pr(t,a,a+.25)))}px)`;
  }
  // 1
  // 2
  {const tt=wt(2,'30');const n=$('s2n');n.textContent=t<tt?'R$ 20 MIL?':'R$ 30 MIL?';n.style.transform=`scale(${1+.14*(1-eo(pr(t,tt,tt+.22)))*(t>=tt?1:0)})`}
  // 3
  [0,1,2].forEach(i=>popS($('y'+i),F(3)+.9+i*.55,.3));
  // 4
  [0,1,2].forEach(i=>{const c=$('c'+i);popS(c,F(4)+.05+i*.2,.3);
    const s0=wt(4,'cortando')+i*.45,pp=pr(t,s0,s0+.25);c.querySelector('s').style.width=(pp*(c.offsetWidth-20))+'px';
    c.style.color=pp>.5?'#8E857B':'#FFF1DC';c.style.borderColor=pp>.5?'#4A433D':'#FFF1DC'});
  // 5
  {const b=$('s5b');let sc=1;for(let i=0;i<3;i++){const t0=F(5)+.7+i*.55;sc+=.18*Math.max(0,1-Math.abs((t-t0-.1)/.18))}b.style.transform=`scale(${sc})`;
   b.style.opacity=pr(t,F(5)+.2,F(5)+.45)}
  // 6
  {$('b1').style.width=(22*pr(t,F(6),F(7)))+'%';
   const cyc=(t-F(6)-.1)/.72;const ph=cyc-Math.floor(cyc);const fr=cyc<0?0:cl(ph/.8);$('b2').style.width=(100*fr)+'%';$('b2').style.background=(ph>.8&&cyc>0)?'#FFF1DC':'#FF5233'}
  // 7
  {const m=$('s7m'),tm=wt(7,'mito');const p=pr(t,tm,tm+.16);m.style.opacity=t<tm?0:1;
   const sh=(t>tm+.16&&t<tm+.5)?Math.sin(t*80)*6*(1-pr(t,tm+.16,tm+.5)):0;
   m.style.transform=`translateX(${sh}px) rotate(${lerp(-9,-4,eo(p))}deg) scale(${lerp(2.4,1,eo(p))})`}
  // 8
  [0,1,2,3,4].forEach(i=>{const c=$('cells').children[i];c.classList.toggle('on',t>=F(8)+.38+i*.27)});
  // 9
  popS($('s9n'),wt(9,'oitocentos')-.05,.3);
  // 10
  {const L=pr(t,F(10)+.5,F(11)-.15);[...$('floors').children].forEach((c,i)=>c.classList.toggle('on',L>i/5+.04))}
  // 11
  popS($('s11k'),F(11)+.1,.3);
  // 12
  {const sx=$('s12x');sx.style.width=(pr(t,F(12)+.25,F(12)+.5)*100)+'%';popS($('s12b'),wt(12,'esperar'),.3)}
  // 13
  [['k0',F(13)+.05],['k1',wt(13,'pequeno')],['k2',wt(13,'chave')]].forEach(([id,t0],i,arr)=>{const el=$(id);popS(el,t0,.3);
    const active=t>=t0&&(i===2||t<arr[i+1][1]);el.style.color=active?'#FF5233':'#FFF1DC';el.style.borderColor=active?'#FF5233':'#FFF1DC'});
}
function ctaLetters2(t,T0){for(let i=1;i<=3;i++){const e=$('cl'+i);const t0=T0+(i-1)*.04,p=pr(t,t0,t0+.22);e.style.opacity=p;e.setAttribute('transform','translate(0,'+lerp(40,0,eo(p))+')');e.style.filter=p>=1?'none':'blur('+((1-eo(p))*8)+'px)'}}
window.render=function(tt){
  t=tt;
  applyCam(t);
  // piggy
  {const pop=pr(t,0.2,0.6);let s=pigS(t)*lerp(.5,1,bo(pop));
   const wob=(t>3&&t<F(7))?Math.sin(t*3)*0.012:0;
   const mx=F(7),tm=wt(7,'mito');
   $('pigW').style.opacity=(t<0.2?0:1)*(t<tm+.5?1:0);
   $('pigWi').setAttribute('transform',`translate(700,1700) rotate(${wob*57}) scale(${s})`);
   const sp=pr(t,tm+.5,tm+1.3),sh=(t>=mx+.1&&t<tm+.5)?Math.sin(t*90)*6:0;
   $('pigL').style.opacity=t>=tm+.5?1:0;$('pigR').style.opacity=t>=tm+.5?1:0;
   const s7=pigS(F(7));
   $('pigLi').setAttribute('transform',`translate(${700-sp*130},${1700+sp*30}) rotate(${-sp*14}) scale(${s7})`);
   $('pigRi').setAttribute('transform',`translate(${700+sp*130},${1700+sp*30}) rotate(${sp*14}) scale(${s7})`);
   $('pigW').setAttribute('transform',`translate(${sh},0)`);
   const gone=pr(t,F(8)+.1,F(8)+.7);$('pigL').style.opacity=(t>=tm+.5?1:0)*(1-gone);$('pigR').style.opacity=(t>=tm+.5?1:0)*(1-gone);
   const c=$('crack');c.style.opacity=(t<mx+.15?0:1)*(t<tm+.5?1:1-pr(t,tm+.5,tm+.9));c.setAttribute('stroke-dasharray','400');c.setAttribute('stroke-dashoffset',String(400*(1-pr(t,mx+.15,tm+.3))));
   c.setAttribute('transform',`translate(700,1700) scale(${s7/1.5}) translate(-700,-1700)`);
   $('spot').style.opacity=.6*(1-pr(t,F(9),F(9)+.5))}
  // queue of stickmen (fala 3)
  [0,1,2].forEach(i=>{const t0=F(3)+.15+i*.45,p=pr(t,t0,t0+.3),x=30+i*110;
    const fade=t<F(4)+.1?1:1-pr(t,F(4)+.1,F(4)+.5);
    setStick(x,1700,t<t0?'hide':'idle',t+i*.4,lerp(.3,1.0,bo(p)),'_q'+i,'q'+i);
    $('q'+i).style.opacity=(t<t0?0:1)*fade;
    $('qp'+i).style.opacity=(t<t0?0:1)*fade;$('qpi'+i).setAttribute('transform',`translate(${x+62},1700) scale(${.24*lerp(.4,1,bo(p))})`)});
  // coins dropping into the piggy (fala 4)
  [0,1,2,3,4].forEach(i=>{const t0=F(4)+.25+i*.5,p=pr(t,t0,t0+.45);const [sx,sy]=slotXY(pigS(t));
    const el=$('dr'+i);el.style.opacity=(t<t0||p>=1)?0:1;el.setAttribute('transform',`translate(${sx},${lerp(sy-330,sy,ei(p))}) scale(.8)`)});
  // rent house + coins leaving (falas 5 and 6)
  {const p=pr(t,F(5)+.05,F(5)+.5);const h=$('hseB');h.style.opacity=(t<F(5)+.05?0:1)*(1-pr(t,F(8),F(8)+.45));
   $('hseBi').setAttribute('transform',`translate(1480,1700) scale(${.8*lerp(.5,1,bo(p))}) translate(-130,-140)`);
   const q=pr(t,F(5)+.85,F(5)+1.2);$('plB').style.opacity=(t<F(5)+.85?0:1)*(1-pr(t,F(7)-.3,F(7)-.05));
   $('plB').setAttribute('transform',`translate(0,${lerp(30,0,eo(q))})`);
   const starts=[0,1,2].map(i=>F(5)+.7+i*.55).concat([...Array(8).keys()].map(i=>F(6)+.12+i*.3));
   starts.forEach((t0,i)=>{const dur=i<3?.9:.65,u=pr(t,t0,t0+dur),el=$('cn'+i);const s=pigS(t0);
     const x=lerp(700,1480,eio(u)),y=lerp(1700-170*s,1560,eio(u))-Math.sin(u*Math.PI)*(i<3?260:200);
     el.style.opacity=(t<t0?0:1)*(1-pr(t,t0+dur-.1,t0+dur));
     el.setAttribute('transform',`translate(${x},${y})`);$('cni'+i).setAttribute('transform',`scale(1.2) rotate(${u*500})`)})}
  // small coins in a row (fala 8)
  [...Array(NF).keys()].forEach(i=>{const t0=F(8)+.2+i*.17,p=pr(t,t0,t0+.3),el=$('fl'+i);
    const x=700+i*200,y=1660;
    el.style.opacity=(t<t0?0:1)*(1-pr(t,F(9)+.9,F(9)+1.3));
    $('fli'+i).setAttribute('transform',`translate(${x},${y}) scale(${lerp(.3,.95,bo(p))})`)});
  // one coin rolls (fala 9)
  {const t0=F(9)+.05,t1=F(10)-.05,p=pr(t,t0,t1),el=$('big');const x=lerp(700,2450,eio(p));
   el.style.opacity=(t<t0?0:1)*(1-pr(t,t1,t1+.3));
   $('bigi').setAttribute('transform',`translate(${x},1640) scale(1.6) rotate(${(x-700)/40*57})`)}
  // building (fala 10)
  {const p=pr(t,F(10)-.1,F(10)+.6),k=lerp(BLD[0].k0,BLD[0].k1,eio(pr(t,F(10)+.4,F(11)-.2)));
   placeB(0,p,k,pr(t,F(10)+.5,F(11)-.15),1);
   const cr=$('crane0');cr.style.opacity=(t<F(10)+.5?0:1)*(1-pr(t,F(11)-.1,F(11)+.4));
   const g=$('gh0');g.style.opacity=pr(t,F(9)+.7,F(10)-.1)*(p>=1?0:1)*.9;
   const L=pr(t,F(10)+.5,F(11)-.15);const hgt=430*k*L;
   const lv=$('lvl');lv.setAttribute('y',String(1700-hgt));lv.setAttribute('height',String(hgt));lv.style.opacity=(t<F(10)+.5?0:.4)*(1-pr(t,F(11)-.1,F(11)+.3));
   const tp=$('lvlTop');tp.setAttribute('y',String(1700-hgt-6));tp.style.opacity=(t<F(10)+.5?0:1)*(1-pr(t,F(11)-.1,F(11)+.2))}
  // door glow + key (fala 11)
  {const d=$('door');d.style.opacity=pr(t,F(11)+.1,F(11)+.6)*(1-pr(t,F(12)+.3,F(12)+.8))*.9}
  // stairs of coins (fala 13)
  [0,1,2,3,4].forEach(i=>{const t0=F(13)+.3+i*.26,p=pr(t,t0,t0+.3);const g=$('sp'+i);g.style.opacity=(t<t0?0:1)*(1-pr(t,T14-.35,T14-.1));
    g.setAttribute('transform',`translate(${STX(i)},1700) scale(1,${Math.max(.001,bo(p))})`)});
  // dim piggy (fala 12)
  {const p=pr(t,F(12)+.1,F(12)+.45);const g=$('pigS');g.style.opacity=(t<F(12)+.1?0:.7)*(1-pr(t,F(13)+.05,F(13)+.35));
   $('pigSi').setAttribute('transform',`translate(2150,1700) scale(${.95*lerp(.4,1,bo(p))})`)}
  // red line ahead of the stickman
  {pt.setAttribute('stroke-dasharray',`${LT} ${LT+50}`);const sx=smooth(SKT,t);
   const len=Math.min(LT,Math.max(sx+900,1000)-150);pt.setAttribute('stroke-dashoffset',String(LT-len));
   const lf=1-pr(t,T14-.45,T14-.15);pt.style.opacity=lf;$('pt0').style.opacity=lf}
  // stickman
  {let x=smooth(SKT,t),mode='idle',y=1700;
   const v=Math.abs(smooth(SKT,t+0.05)-smooth(SKT,t-0.05));
   if(t<0.25)mode='hide';
   if(t>=F(2)&&t<F(3))mode='arms';
   if(v>1)mode='walk';
   if(t>=F(13)+.25)y=1700-stairH(x);
   if(t>=T14-.1){x=2850;y=1700;mode='cheer'}
   setStick(x,y,mode,t,lerp(.3,1.15,bo(pr(t,0.2,0.5))));SK.x=x;SK.y=y;
   const so=t<T14-.35?1:(t<T14-.15?1-pr(t,T14-.35,T14-.15):(t<T14-.1?0:pr(t,T14-.1,T14+.15)));
   $('stick').style.opacity=(mode==='hide'?0:1)*so;
   // key: follows stickman in fala 11, then sits on top of the stairs in fala 13
   const kg=$('keyS');let ko=0,kx=0,ky=0,ks=1;
   if(t>=wt(11,'chave')-.1&&t<F(12)+.3){const p=pr(t,wt(11,'chave')-.1,wt(11,'chave')+.3);ko=bo(p)>0?1:0;kx=x+48;ky=1700-250;ks=2.0*Math.max(.001,bo(p))}
   else if(t>=wt(13,'chave')-.1&&t<T14-.1){const p=pr(t,wt(13,'chave')-.1,wt(13,'chave')+.3);ko=1;kx=2440;ky=1700-230-90;ks=2.2*Math.max(.001,bo(p))}
   kg.style.opacity=ko;$('keySi').setAttribute('transform',`translate(${kx},${ky}) scale(${ks})`);
   fwFrame(t,SK,FW.map(f=>[f[0],f[1],f[2]+150,f[3]*.85]))}
  ctaLetters2(t,T14);
  $('dark').style.opacity=1-pr(t,T14-.4,T14);
  tcRender(t);
  legend2(t);
};
render(0);
