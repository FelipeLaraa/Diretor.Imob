// ===== scene 13 v5 (paper world: house flip staircase) =====
const A=/*ANCH*/null;
const S=A.S,WD=A.WD;
const F=n=>S[n-1];
const nrm=s=>s.toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g,'').replace(/[^a-z0-9$]/g,'');
function wt(f,txt,def){for(const w of WD[f-1]){if(nrm(w.w).startsWith(nrm(txt)))return w.s}return def==null?S[f-1]:def}
const T=F(14);
const PTS=[[133,1700],[900,1700],[1100,1500],[1700,1500],[1900,1300],[2500,1300],[2700,1100],[3500,1100]];
$('pt0').setAttribute('d',rpath(PTS,110));$('pt').setAttribute('d',rpath(PTS,110));
const pt=$('pt'),LT=pt.getTotalLength();
function lenAt(x,y){let best=0,bd=1e9;for(let s=0;s<=LT;s+=3){const p=pt.getPointAtLength(s);const d=(p.x-x)**2+(p.y-y)**2;if(d<bd){bd=d;best=s}}return best}
const ST=[[650,1700],[1250,1500],[1950,1300],[2650,1100]];
const LS=ST.map(s=>lenAt(s[0],s[1]));
$('hA').innerHTML=ICON.house();
// stations + minor dots
(function(){
  let h=ST.map((s,i)=>`<g id="sn${i}"><circle cx="${s[0]}" cy="${s[1]}" r="34" fill="#fff" stroke="#FF5233" stroke-width="14"/></g>`).join('');
  let k=0;window.MINL=[];
  for(let L=170;L<LT-400;L+=220){if(LS.some(x=>Math.abs(x-L)<130))continue;const p=pt.getPointAtLength(L);h+=`<circle id="mn${k}" cx="${p.x}" cy="${p.y}" r="15" fill="#fff" stroke="#FF5233" stroke-width="8"/>`;MINL.push(L);k++}
  $('minorsG').innerHTML=h;
})();
buildBuildings([{sx:650,sy:1655,k0:.55,k1:.95,crane:true},{sx:1250,sy:1455,k0:1,k1:1,crane:false},{sx:1950,sy:1255,k0:1,k1:1,crane:false},{sx:2650,sy:1055,k0:.5,k1:.5,crane:false}]);
// balcony on building 1 (front-left face), drawn inside the building group
(function(){
  const P=BP;const pr3=(x,y,z)=>{const r=P(x,y,z);return [(r[0]+BOX).toFixed(1),(r[1]+BOY).toFixed(1)]};
  let g=box(P,BOX,BOY,24,BD,66,56,20,5,{t:'#FFF8E8',l:'#E6CDA8',r:'#C9AE88'});
  const poly=(pts,fill,sw)=>`<polygon points="${pts.map(q=>pr3(...q).join(',')).join(' ')}" fill="${fill}" stroke="#1B1918" stroke-width="${sw}" stroke-linejoin="round"/>`;
  g+=poly([[24,BD+20,71],[80,BD+20,71],[80,BD+20,96],[24,BD+20,96]],'rgba(255,248,232,.55)',4);
  g+=poly([[80,BD,71],[80,BD+20,71],[80,BD+20,96],[80,BD,96]],'rgba(230,205,168,.6)',4);
  const c=pr3(40,BD+10,104);g+=`<circle cx="${c[0]}" cy="${c[1]}" r="15" fill="#A9B79A" stroke="#1B1918" stroke-width="4"/>`;
  const c2=pr3(62,BD+10,104);g+=`<circle cx="${c2[0]}" cy="${c2[1]}" r="12" fill="#FF5233" stroke="#1B1918" stroke-width="4"/>`;
  $('bi1').insertAdjacentHTML('beforeend',`<g id="bal" opacity="0">${g}</g>`);
})();
// ---- extras: title, hat, numbers, tag, coins, arrow, sign, trees, glow
const CXW=880;
const TREE=(x,s)=>`<g transform="translate(${x},1490) scale(${s})"><line x1="0" y1="0" x2="0" y2="-70" stroke="#1B1918" stroke-width="9" stroke-linecap="round"/><circle cx="0" cy="-104" r="46" fill="#A9B79A" stroke="#1B1918" stroke-width="7"/><circle cx="-14" cy="-114" r="12" fill="#C7D2B8"/></g>`;
$('extras').innerHTML=`
 <g class="ef" data-xl="500" data-xr="1260"><g id="titleG"><g clip-path="url(#clipT)"><text class="wt" id="titleT" x="${CXW}" y="1330" font-size="170" fill="#1B1918" text-anchor="middle" letter-spacing="4">HOUSE FLIP</text></g><path id="ul" d="M ${CXW-330},1372 Q ${CXW},1396 ${CXW+330},1360" fill="none" stroke="#FF5233" stroke-width="20" stroke-linecap="round" stroke-dasharray="700" stroke-dashoffset="700"/></g></g>
 <g id="hatG"><g id="hatI"><ellipse cx="0" cy="62" rx="104" ry="22" fill="#2A1A13" stroke="#1B1918" stroke-width="7"/><rect x="-64" y="-92" width="128" height="156" rx="10" fill="#2A1A13" stroke="#1B1918" stroke-width="7"/><rect x="-64" y="22" width="128" height="28" fill="#FF5233"/><rect x="-46" y="-78" width="14" height="80" rx="7" fill="#FFF1DC" opacity=".3"/>
   <line id="x1" x1="-120" y1="-80" x2="120" y2="90" stroke="#FF5233" stroke-width="26" stroke-linecap="round" stroke-dasharray="400" stroke-dashoffset="400"/><line id="x2" x1="120" y1="-80" x2="-120" y2="90" stroke="#FF5233" stroke-width="26" stroke-linecap="round" stroke-dasharray="400" stroke-dashoffset="400"/></g></g>
 ${[0,1,2].map(i=>`<g class="ef" data-xl="${CXW-200+i*200-72}" data-xr="${CXW-200+i*200+72}"><g id="nm${i}"><circle cx="${CXW-200+i*200}" cy="1262" r="72" fill="#FF5233" stroke="#1B1918" stroke-width="8" filter="url(#ds)"/><text class="wt" x="${CXW-200+i*200}" y="1298" font-size="104" fill="#fff" text-anchor="middle">${i+1}</text></g></g>`).join('')}
 <g class="ef" data-xl="820" data-xr="1180"><g id="tag"><rect x="820" y="1300" width="360" height="104" rx="12" fill="#1B1918"/><text class="wt" x="1000" y="1384" font-size="86" fill="#FF5233" text-anchor="middle">R$ 800</text></g></g>
 ${[0,1,2,3,4].map(i=>`<g id="cn${i}"><g class="ii" transform="translate(${900+i*88},1420) scale(.95)">${ICON.coin().replace(/<text[^>]*>R\$<\/text>/,'')}</g></g>`).join('')}
 <g id="arr"><rect x="965" y="1360" width="70" height="160" rx="8" fill="#FF5233" stroke="#1B1918" stroke-width="6"/><polygon points="915,1364 1085,1364 1000,1240" fill="#FF5233" stroke="#1B1918" stroke-width="6" stroke-linejoin="round"/></g>
 <g class="ef" data-xl="850" data-xr="1150"><g id="sign"><line x1="1000" y1="1385" x2="1000" y2="1595" stroke="#1B1918" stroke-width="9" stroke-linecap="round"/><rect x="850" y="1275" width="300" height="110" rx="12" fill="#FF5233" stroke="#1B1918" stroke-width="6" filter="url(#ds)"/><text class="wt" x="1000" y="1360" font-size="82" fill="#fff" text-anchor="middle">VENDIDO</text></g></g>
 <g id="tr0">${TREE(1540,1)}</g><g id="tr1">${TREE(1660,1.25)}</g>
 <path id="arc" d="M 690,1090 Q 960,760 1180,880" fill="none" stroke="#FF5233" stroke-width="16" stroke-linecap="round" stroke-dasharray="700" stroke-dashoffset="700"/><polygon id="arh" points="1180,880 1120,846 1130,920" fill="#FF5233" stroke="#FF5233" stroke-width="6" stroke-linejoin="round" opacity="0"/>
 <g id="hx"><line id="hx1" x1="40" y1="1440" x2="260" y2="1690" stroke="#FF5233" stroke-width="22" stroke-linecap="round" stroke-dasharray="400" stroke-dashoffset="400"/><line id="hx2" x1="260" y1="1440" x2="40" y2="1690" stroke="#FF5233" stroke-width="22" stroke-linecap="round" stroke-dasharray="400" stroke-dashoffset="400"/></g>
 <circle id="glow3" cx="2650" cy="1250" r="340" fill="url(#glow)" opacity="0"/>
`;
{const bb=$('titleT').getBBox();window.TB=bb;$('clipTR').setAttribute('x',bb.x-20);$('clipTR').setAttribute('y',bb.y-30);$('clipTR').setAttribute('height',bb.height+80)}
// ---- stickman, fireworks
const S4=ST[3],SK={x:S4[0],y:S4[1]},CX=S4[0]+110;
$('ct1').setAttribute('x',CX);$('ct1').setAttribute('y',S4[1]+290);$('ct2').setAttribute('x',CX);$('ct2').setAttribute('y',S4[1]+500);$('ct3').setAttribute('x',CX);$('ct3').setAttribute('y',S4[1]+620);
const FWB=[[0,-380,1.0],[190,-420,.85],[-200,-410,.9],[30,-470,1.0],[-290,-330,.75],[290,-330,.75],[110,-360,.9],[-120,-450,.85],[0,-340,1.0]];
const FW=FWB.map((f,i)=>[T+.4+i*.38,f[0],f[1]+110,f[2]*.85]);
(function(){let h='';for(let b=0;b<FW.length;b++){h+=`<g id="fb${b}">`;for(let i=0;i<14;i++){const col=i%2?'#FF5233':'#FFF1DC';h+=`<line id="fb${b}r${i}" x1="0" y1="0" x2="0" y2="0" stroke="#1B1918" stroke-width="13" stroke-linecap="round"/><line id="fb${b}c${i}" x1="0" y1="0" x2="0" y2="0" stroke="${col}" stroke-width="8" stroke-linecap="round"/>`}h+=`</g>`}$('fw').innerHTML=h})();
// ---- timeline anchors
const RT=[wt(5,'planta')+.05,wt(9,'maior')-.3,wt(12,'subindo')+.15,wt(13,"passo")-.1];
const TKT=[wt(5,'planta')+.2,wt(9,'maior')-.1,wt(12,'subindo')+.3,wt(13,"passo")+.0];
const tTitle0=wt(2,'nome')+.05,tTitle1=wt(2,'house'),tHat=wt(3,'investidor')-.25,tRico=wt(3,'rico');
// ---- camera
const AY=985,TL=8;
add(0,450,1421,.7,TL,0,540,AY);add(F(1)+1.5,520,1421,.7,TL,0,540,AY);add(F(2)+.45,880,1440,.84,TL,0,540,AY);
add(F(9)-.05,880,1440,.84,TL,0,540,AY);add(F(9)+1.45,1380,1240,.84,TL,0,540,AY);
add(F(11)-.05,1380,1240,.84,TL,0,540,AY);add(F(11)+1.0,680,1258,.6,TL,0,540,AY);
add(F(12)-.05,680,1258,.6,TL,0,540,AY);add(F(12)+1.5,1980,1040,.84,TL,0,540,AY);
add(F(13)-.05,1980,1040,.84,TL,0,540,AY);add(F(13)+.8,2300,1000,.84,TL,0,540,AY);
add(T-.5,2300,1000,.84,TL,0,540,AY);add(T+.15,CX,S4[1]+230,.9,0,0,540,930);add(90,CX,S4[1]+230,.9,0,0,540,930);
// ---- stickman path in time
const ease=(tt,t)=>{if(t<=tt[0][0])return tt[0][1];for(let i=1;i<tt.length;i++){if(t<=tt[i][0]){const p=(t-tt[i-1][0])/(tt[i][0]-tt[i-1][0]);const q=p*p*(3-2*p);return lerp(tt[i-1][1],tt[i][1],q*.6+p*.4)}}return tt[tt.length-1][1]};
const SKT=[[0,0],[.25,0],[1.0,260],[F(2)-.05,LS[0]],[F(9)+.05,LS[0]],[F(9)+1.5,LS[1]],[F(12)+.1,LS[1]],[F(12)+1.55,LS[2]],[F(13)+.05,LS[2]],[F(13)+1.0,LS[3]],[90,LS[3]]];
const LEG=A.LEG.map((l,i,a)=>{const n=a[i+1];return (n&&n[0]-l[1]<.3&&n[0]>l[1])?[l[0],n[0],l[2],l[3]]:l});
function legend2(t){let cur=null;for(const L of LEG){if(t>=L[0]-0.12&&t<L[1])cur=L}
  const lg=$('legin');
  if(cur){const st=cur[0]-0.12,p=pr(t,st,st+0.12);if(lg._k!==cur[2]){lg._k=cur[2];lg.innerHTML=legHTML(cur[2],cur[3])}
    lg.style.opacity=1;lg.style.transform=`translateY(${lerp(5,0,eo(p))}px) scale(${lerp(.96,1,eo(p))})`}
  else{lg.style.opacity=0;lg._k=null}}
const KW=[null,wt(1,'sobe'),wt(2,'house'),wt(3,'rico'),wt(4,'assim'),wt(5,'oitocentos'),wt(6,'obra',1),wt(7,'valorizar'),wt(8,'vende'),wt(9,'maior'),wt(10,'jeito'),wt(11,'voltar'),wt(12,'degrau'),wt(13,'pequeno')];
let cntN=-1;
function tcRender(t){
  const tc=$('tc');const a1=T-.12;
  const cp=pr(t,0,.3);tc.style.opacity=1-pr(t,a1,a1+.1);
  tc.style.transform=`translateY(${lerp(-40,0,eo(cp))}px) scale(${lerp(.92,1,bo(cp))})`;
  for(let k=1;k<=13;k++){
    const aB=F(k)-.05,bB=k<13?F(k+1)-.05:1e9;
    const el=$('s'+k);
    const inn=k===1?1:pr(t,aB-.01,aB+.13), out=k<13?1-pr(t,bB-.09,bB-.01):1;
    el.style.opacity=Math.min(inn,out);
    el.style.transform=`translateY(${k===1?0:lerp(14,0,eo(pr(t,aB-.01,aB+.22)))}px)`;
    const kk=$('k'+k);if(kk){const q=pr(t,KW[k]-.05,KW[k]+.35);kk.style.transform=`scale(${1+.1*Math.sin(Math.PI*q)})`}
  }
  const n=TKT.filter(x=>t>=x).length;
  if(n!==cntN){cntN=n;$('cnt').textContent=n+'/4';[...document.querySelectorAll('.pips i')].forEach((e,i)=>e.classList.toggle('on',i<n))}
  const tn=TKT[Math.max(0,n-1)];const pq=n>0?pr(t,tn,tn+.35):0;
  $('cnt').style.transform=`scale(${1+.35*Math.sin(Math.PI*pq)})`;$('cnt').style.transformOrigin='0 50%';
}
function ctaLetters2(t,T0){for(let i=1;i<=3;i++){const e=$('cl'+i);const t0=T0+(i-1)*.04,p=pr(t,t0,t0+.22);e.style.opacity=p;e.setAttribute('transform','translate(0,'+lerp(40,0,eo(p))+')');e.style.filter=p>=1?'none':'blur('+((1-eo(p))*8)+'px)'}}
const EFS=[...document.querySelectorAll('.ef')];
function efApply(c){EFS.forEach(e=>{const xl=+e.dataset.xl,xr=+e.dataset.xr;const l=540+(xl-c.fx)*c.z,r=540+(xr-c.fx)*c.z;e.style.opacity=pr(l,136,160)*(1-pr(r,920,944))})}
window.render=function(tt){
  t=tt;
  const c=applyCam(t);efApply(c);
  const Lk=ease(SKT,t);
  // ---- house A: pop, blink on "aluguel", grey when left behind (F11)
  {const hp=1;$("plA").style.opacity=1;
   const ta=wt(1,'aluguel'),bl=(t>=ta&&t<F(2)+.3)?(Math.sin((t-ta)*9)>0?1:0):0;$('haloA').style.opacity=bl;
   const g=pr(t,F(11)+.05,F(11)+.9),ha=$('houseA');ha.style.opacity=(1-pr(t,F(4),F(4)+.4)+pr(t,F(11)-.05,F(11)+.5))*(1-.62*g);ha.style.filter=g>0?`grayscale(${g})`:'none';
   ha.setAttribute('transform',`translate(140,1700) scale(${lerp(.5,1,bo(hp))}) translate(-140,-1700)`)}
  // ---- ghosts of the staircase (dashed), stations
  [-.35,-.15,.05,.25].forEach((a,n)=>{const g=$('gh'+n);const real=pr(t,RT[n],RT[n]+.2);
    const tv=n===0?1-.65*(pr(t,tTitle0,tTitle0+.2)*(1-pr(t,F(3)+.5,F(3)+.8))):1;
    g.style.opacity=pr(t,a,a+.45)*(1-real)*tv});
  ST.forEach((s,i)=>{const a=[2.6,F(9)+1.35,F(12)+1.4,F(13)+.95][i];popG($('sn'+i),a,s[0],s[1],.35);$('sn'+i).style.opacity=t<a?0:1});
  MINL.forEach((q,i)=>{$('mn'+i).style.opacity=(t>.5&&Lk+500>=q)?1:0});
  // ---- F2 title lettering HOUSE FLIP + underline
  {const tb=TB,p=pr(t,tTitle0,tTitle1+.55);$('clipTR').setAttribute('width',(tb.width+40)*eio(p));
   const up=pr(t,tTitle1+.15,tTitle1+.5);$('ul').setAttribute('stroke-dashoffset',700*(1-eo(up)));
   const g=$('titleG');g.style.opacity=(t<tTitle0?0:1)*(1-pr(t,F(3)+.5,F(3)+.8))}
  // ---- F3 top hat struck with marker
  {const p=pr(t,tHat,tHat+.4),o=(t<tHat?0:1)*(1-pr(t,F(4)-.12,F(4)+.1));$('hatG').style.opacity=o;
   $('hatI').setAttribute('transform',`scale(${1.9*Math.max(.001,bo(p))})`);$('hatG').setAttribute('transform',`translate(${CXW},1250)`);
   $('x1').setAttribute('stroke-dashoffset',400*(1-eo(pr(t,tRico,tRico+.22))));$('x2').setAttribute('stroke-dashoffset',400*(1-eo(pr(t,tRico+.2,tRico+.42))))}
  // ---- F4 numbers 1 2 3
  [0,1,2].forEach(i=>{const a=F(4)+.05+i*.3;const cx=CXW-200+i*200;popG($('nm'+i),a,cx,1262,.3);
    const o=1-pr(t,F(5)-.12,F(5)+.1);$('nm'+i).style.opacity=(t<a?0:1)*o});
  // ---- F5 building 0 (planta) + R$ 800 tag
  {const p1=pr(t,RT[0],RT[0]+.5),grow=pr(t,F(6)+.15,wt(6,'sobe')+.4),k=lerp(BLD[0].k0,BLD[0].k1,eio(grow));
   placeB(0,p1,k,pr(t,wt(7,'valorizar')-.1,wt(7,'valorizar')+1.0),1);
   const cr=$('crane0');cr.style.opacity=(t<RT[0]+.45?0:1)*(1-pr(t,wt(6,"sobe")+.0,wt(6,"sobe")+.3));
   const ta=wt(5,'oitocentos')+.02;popG($('tag'),ta,1000,1352,.35);
   $('tag').style.opacity=(t<ta?0:1)*(1-pr(t,F(6)+.05,F(6)+.25))}
  // ---- F6 coins in a queue
  for(let i=0;i<5;i++){const a=F(6)+.1+i*.36,p=pr(t,a,a+.3);const g=$('cn'+i);
    g.setAttribute('transform',`translate(0,${lerp(-150,0,bo(p))})`);g.style.opacity=(t<a?0:1)*(1-pr(t,F(7)+.2,F(7)+.45))}
  // ---- F7 arrow up (valorizar)
  {const a=F(7)+.3,p=pr(t,a,a+.4),g=$('arr');g.style.opacity=(t<a?0:1)*(1-pr(t,F(8)-.05,F(8)+.2));
   g.setAttribute('transform',`translate(0,${lerp(70,0,eo(p))-9*Math.sin(t*6)*p})`)}
  // ---- F8 VENDIDO sign
  {const a=wt(8,'vende')-.12,p=pr(t,a,a+.3);const g=$('sign');g.style.opacity=(t<a?0:1)*(1-pr(t,F(9)+.1,F(9)+.4));
   const sh=(t>a+.28&&t<a+.55)?Math.sin((t-a-.28)*80)*3*(1-pr(t,a+.28,a+.55)):0;
   g.setAttribute('transform',`translate(${sh},${lerp(-130,0,bo(p))})`)}
  // ---- F9 building 1, F10 lit + balcony + trees
  {const p=pr(t,RT[1],RT[1]+.5);placeB(1,p,1.0,pr(t,F(10)+.1,wt(10,'queria')+.3),1);
   const b=pr(t,wt(10,'espaco')+.1,wt(10,'espaco')+.45);$('bal').style.opacity=b;$('bal').setAttribute('transform',`translate(0,${lerp(-18,0,eo(b))})`);
   [0,1].forEach(i=>{const a=wt(10,'bairro')+.15+i*.28;popG($('tr'+i),a,[1540,1660][i],1490,.35);$('tr'+i).style.opacity=t<a?0:1})}
  // ---- F12 building 2, F13 step lights up
  {placeB(2,pr(t,RT[2],RT[2]+.5),1.0,pr(t,RT[2]+.3,RT[2]+1.1),1);
   const p3=pr(t,RT[3],RT[3]+.4);placeB(3,p3,.5,pr(t,RT[3]+.1,RT[3]+.6),1);
   const gl=pr(t,RT[3],RT[3]+.3);$('glow3').style.opacity=.9*gl*(.75+.25*Math.sin(t*10))}
  // ---- F11 hop arc first -> next apê, X over the rent house
  {const a0=F(11)+.15,a1=wt(11,'proximo')+.25,p=pr(t,a0,a1),o=1-pr(t,F(12)+.1,F(12)+.4);
   $('arc').setAttribute('stroke-dashoffset',700*(1-eio(p)));$('arc').style.opacity=o;$('arh').style.opacity=(p>.93?1:0)*o;
   const tv=wt(11,'voltar')-.05;$('hx1').setAttribute('stroke-dashoffset',400*(1-eo(pr(t,tv,tv+.22))));$('hx2').setAttribute('stroke-dashoffset',400*(1-eo(pr(t,tv+.2,tv+.42))))}
  // ---- line reveal ahead of the stickman
  {pt.setAttribute('stroke-dasharray',`${LT} ${LT+50}`);const len=Math.min(LT,Lk+650);pt.setAttribute('stroke-dashoffset',String(LT-len));pt.style.opacity=1;$('pt0').style.opacity=1}
  // ---- stickman
  {const p=pt.getPointAtLength(Math.min(Lk,LT-.5));
   const v=Math.abs(ease(SKT,t+0.05)-ease(SKT,t-0.05));
   let mode='idle';if(t<.25)mode='hide';else if(v>1)mode='walk';else if(t>=tTitle1&&t<F(3)+.2)mode='arms';
   if(t>=T-.1)mode='cheer';
   const sc=1.5*Math.max(.2,bo(pr(t,.25,.55)));
   setStick(p.x,p.y,mode,t,sc);
   SK.x=ST[3][0];SK.y=ST[3][1];fwFrame(t,SK,FW)}
  $('world').style.opacity=1-pr(t,T-.3,T-.05);
  ctaLetters2(t,T);
  $('dark').style.opacity=1-pr(t,T-.4,T);
  tcRender(t);
  legend2(t);
};
render(0);
