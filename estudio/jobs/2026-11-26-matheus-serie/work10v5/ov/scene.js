const A=/*ANCH*/null;
const S=A.S,DU=A.DU,WD=A.WD;
const cl=(x,a=0,b=1)=>Math.max(a,Math.min(b,x));
const pr=(t,a,b)=>cl((t-a)/(b-a));
const eo=p=>1-Math.pow(1-p,3), eio=p=>p<.5?4*p*p*p:1-Math.pow(-2*p+2,3)/2, ei=p=>p*p*p;
const bo=p=>{const c=1.70158,d=c+1;return 1+d*Math.pow(p-1,3)+c*Math.pow(p-1,2)};
const lerp=(a,b,p)=>a+(b-a)*p;
const $=id=>document.getElementById(id);
const NS='http://www.w3.org/2000/svg';
const WH='#E7F0F9',TOM='#FF5233',CREAM='#FFF1DC';
const F=n=>S[n-1];
const T=(n,x)=>S[n-1]+x;
const items=[],balloons=[],pops=[],stamps=[],bars=[];
let GG=null,OX=0,COL=WH;
function grp(k){OX=k*1200;GG=document.createElementNS(NS,'g');GG.setAttribute('transform','translate('+OX+',0)');$('g').appendChild(GG)}
function mk(tag,at,par){const e=document.createElementNS(NS,tag);for(const k in at)e.setAttribute(k,at[k]);(par||GG).appendChild(e);return e}
function reg(e,t0,t1,kind,x){items.push(Object.assign({el:e,t0,t1,kind:kind||'s',ox:OX},x||{}));return e}
function line(x1,y1,x2,y2,t0,t1,w=5,dash){const e=mk('line',{x1,y1,x2,y2,stroke:COL,'stroke-width':w,'stroke-linecap':'round',fill:'none'});if(dash)e.setAttribute('data-dash',dash);return reg(e,t0,t1)}
function path(d,t0,t1,w=5){return reg(mk('path',{d,stroke:COL,'stroke-width':w,'stroke-linecap':'round','stroke-linejoin':'round',fill:'none'}),t0,t1)}
function rect(x,y,w,h,t0,t1,sw=5,rx=0){return reg(mk('rect',{x,y,width:w,height:h,rx,stroke:COL,'stroke-width':sw,'stroke-linejoin':'round',fill:'none'}),t0,t1)}
function circ(cx,cy,r,t0,t1,sw=5){return reg(mk('circle',{cx,cy,r,stroke:COL,'stroke-width':sw,fill:'none'}),t0,t1)}
function poly(pts,t0,t1,w=5,closed=true){return reg(mk('polyline',{points:pts.map(p=>p.join(',')).join(' ')+(closed?' '+pts[0].join(','):''),stroke:COL,'stroke-width':w,'stroke-linecap':'round','stroke-linejoin':'round',fill:'none'}),t0,t1)}
let clipN=0;
function text(x,y,str,size,t0,t1,o={}){
  const id='cp'+(clipN++);const cp=mk('clipPath',{id},$('defs'));const r=mk('rect',{x:x-400,y:y-size*1.1,width:0,height:size*1.5},cp);
  const g=mk('g',{'clip-path':'url(#'+id+')'});
  const t=mk('text',{x,y,'font-size':size,fill:o.fill||WH,'text-anchor':o.anchor||'start','font-family':o.font||"'Barlow Condensed'",'font-weight':700,'letter-spacing':o.ls||'.08em'},g);t.textContent=str;
  return reg(t,t0,t1,'t',{clip:r});
}
function balloon(n,cx,cy,lx,ly,t0){
  const g=mk('g',{opacity:0});
  mk('line',{x1:cx,y1:cy,x2:lx,y2:ly,stroke:WH,'stroke-width':3.5},g);
  mk('circle',{cx,cy,r:46,fill:TOM,stroke:WH,'stroke-width':4},g);
  const t=mk('text',{x:cx,y:cy+21,'font-size':62,fill:'#fff','text-anchor':'middle','font-family':'Oswald','font-weight':700},g);t.textContent=n;
  balloons.push({g,t0,cx,cy});
}
function popEl(el,t0,cx,cy,dur=.28,off=null){el.style.opacity=0;pops.push({el,t0,cx,cy,dur,off})}
function dot(cx,cy,r,fill,t0,off){const e=mk('circle',{cx,cy,r,fill});popEl(e,t0,cx,cy,.22,off);return e}
function ptext(x,y,str,size,fill,font,t0,off,ls){const e=mk('text',{x:x,y:y,'font-size':size,fill,'text-anchor':'middle','font-family':font||'Oswald','font-weight':700,'letter-spacing':ls||'0'});e.textContent=str;popEl(e,t0,x,y-size*.35,.26,off);return e}
function stamp(t0,cx,cy,w,h,rot,str,size){
  const g=mk('g',{opacity:0});
  mk('rect',{x:-w/2,y:-h/2,width:w,height:h,rx:12,fill:'rgba(20,41,90,.55)',stroke:TOM,'stroke-width':10},g);
  mk('rect',{x:-w/2+14,y:-h/2+14,width:w-28,height:h-28,rx:6,fill:'none',stroke:TOM,'stroke-width':3.5},g);
  const t=mk('text',{x:0,y:size*.36,'font-size':size,fill:TOM,'text-anchor':'middle','font-family':'Oswald','font-weight':700,'letter-spacing':'.04em'},g);t.textContent=str;
  stamps.push({g,t0,cx,cy,rot});
}
function stk(x,gy,H,t0,arms){
  const r=H*.125,hy=gy-H+r,ny=hy+r,hip=gy-H*.42,ay=ny+22;
  circ(x,hy,r,t0,t0+.14,5);line(x,ny,x,hip,t0+.1,t0+.26,5);
  line(x,hip,x-H*.13,gy,t0+.22,t0+.38,5);line(x,hip,x+H*.13,gy,t0+.22,t0+.38,5);
  (arms||[[-55,52],[55,52]]).forEach((a,i)=>line(x,ay,x+a[0],ay+a[1],t0+.32+i*.05,t0+.5+i*.05,5));
  return {hy,r,ay};
}
function arrowH(x1,y,x2,t0,t1,w=5){line(x1,y,x2,y,t0,t1,w);poly([[x2-28,y-28],[x2,y],[x2-28,y+28]],t1-.05,t1+.12,w,false)}
function arrowV(x,y1,y2,t0,t1,w=5){line(x,y1,x,y2,t0,t1,w);poly([[x-28,y2-28],[x,y2],[x+28,y2-28]],t1-.05,t1+.12,w,false)}

// ================= FIG. 1 (W0) : imovel a venda =================
grp(0);
line(160,1150,940,1150,.1,.4,6);
rect(250,600,310,550,.25,.95,6);
poly([[560,600],[680,550],[680,1100],[560,1150]],.85,1.2,5,false);
poly([[250,600],[370,550],[680,550],[560,600]],1.1,1.45,5,false);
for(let r=0;r<5;r++)for(let c=0;c<4;c++)rect(275+c*72,640+r*78,50,56,.95+(r*4+c)*.03,1.1+(r*4+c)*.03,3.5);
rect(385,1040,70,110,1.45,1.7,4);
line(405,505,405,1195,1.0,1.3,2.5,'28 10 6 10');
line(250,1210,680,1210,1.2,1.5,2.5);line(250,1190,250,1230,1.2,1.5,2.5);line(680,1190,680,1230,1.2,1.5,2.5);
line(200,550,200,1150,1.3,1.6,2.5);line(180,550,220,550,1.3,1.6,2.5);line(180,1150,220,1150,1.3,1.6,2.5);
line(830,1150,830,900,1.5,1.75,5);rect(730,810,200,90,1.65,1.95,5,6);text(830,872,'À VENDA',46,1.9,2.2,{anchor:'middle'});
balloon('1',830,690,830,810,2.2);

// ================= FIG. 2 (W1) : documento =================
grp(1);
rect(200,520,320,630,T(2,0),T(2,.4),6,10);
rect(200,520,320,120,T(2,.25),T(2,.42),4);
text(360,580,'REFORMA',46,T(2,.3),T(2,.5),{anchor:'middle',font:'Oswald'});
text(360,624,'TRIBUTÁRIA',40,T(2,.4),T(2,.62),{anchor:'middle',font:'Oswald'});
for(let i=0;i<9;i++)line(240,690+i*46,i%3==2?400:480,690+i*46,T(2,.4+i*.025),T(2,.5+i*.025),2.5);
circ(440,1100,38,T(2,.5),T(2,.7),4);
path('M440,1072 L448,1092 L470,1092 L453,1105 L460,1128 L440,1114 L420,1128 L427,1105 L410,1092 L432,1092 Z',T(2,.55),T(2,.72),3);
balloon('2',700,700,520,700,T(2,.6));
text(620,810,'REFORMA',58,T(2,.65),T(2,.85));text(620,872,'TRIBUTÁRIA',58,T(2,.72),T(2,.95));

// ================= FIG. 2 cont. (W2) : ninguem explica =================
grp(2);
line(160,1150,940,1150,T(3,.05),T(3,.3),6);
line(170,610,910,610,T(3,.3),T(3,.6),2.5);line(170,592,170,628,T(3,.3),T(3,.6),2.5);line(910,592,910,628,T(3,.3),T(3,.6),2.5);
text(540,576,'TODO MUNDO',54,T(3,.45),T(3,.8),{anchor:'middle'});
[[260,.1],[540,.25],[820,.4]].forEach(([x,d],i)=>{
  stk(x,1150,270,T(3,d));
  const bt=.7+i*.15;
  rect(x-90,660,180,110,T(3,bt),T(3,bt+.25),5,24);poly([[x-22,770],[x,812],[x+22,770]],T(3,bt+.2),T(3,bt+.35),5,false);
  const dt=1.0+i*.1,qt=1.55+i*.12;
  [-34,0,34].forEach(dx=>dot(x+dx,715,9,WH,T(3,dt),T(3,qt-.02)));
  ptext(x,745,'?',96,TOM,'Oswald',T(3,qt));
});

// ================= FIG. 3 (W3) : pais -> % -> imovel =================
grp(3);
path('M250,650 L370,590 L480,630 L560,720 L540,840 L460,920 L410,1010 L310,990 L270,910 L190,850 L200,740 Z',T(4,0),T(4,.6),6);
balloon('3',370,520,370,592,T(4,.6));
arrowH(570,730,672,T(4,.65),T(4,.85));
circ(740,730,52,T(4,.7),T(4,1.0),5);ptext(740,755,'%',70,CREAM,'Oswald',T(4,.95));
text(740,652,'IMPOSTOS',58,T(4,.9),T(4,1.2),{anchor:'middle'});
text(375,820,'PAÍS',64,T(4,1.15),T(4,1.45),{anchor:'middle'});
arrowV(740,795,862,T(5,0),T(5,.25));
line(580,1150,940,1150,T(5,0),T(5,.2),6);
rect(640,880,200,270,T(5,.15),T(5,.55),6);
poly([[840,880],[900,850],[900,1120],[840,1150]],T(5,.45),T(5,.7),5,false);
poly([[640,880],[700,850],[900,850],[840,880]],T(5,.6),T(5,.85),5,false);
for(let r=0;r<2;r++)for(let c=0;c<3;c++)rect(660+c*60,905+r*70,40,48,T(5,.7+(r*3+c)*.02),T(5,.8+(r*3+c)*.02),3);
rect(720,1050,60,100,T(5,.8),T(5,.95),4);
balloon('4',870,770,870,852,T(5,.95));
text(430,1058,'IMÓVEL',58,T(5,.95),T(5,1.2));

// ================= FIG. 4 (W4) : planta do 1o ape + chave =================
grp(4);
rect(180,560,720,380,T(6,0),T(6,.6),8);
line(540,560,540,780,T(6,.5),T(6,.7),6);line(180,780,420,780,T(6,.55),T(6,.75),6);
line(540,860,760,860,T(6,.6),T(6,.8),6);line(840,860,900,860,T(6,.65),T(6,.8),6);line(700,860,700,940,T(6,.7),T(6,.85),6);
path('M420,780 A120,120 0 0 1 540,660',T(6,.75),T(6,.95),3.5);path('M760,860 A80,80 0 0 1 840,780',T(6,.8),T(6,1.0),3.5);
line(180,520,900,520,T(6,.5),T(6,.85),2.5);line(180,502,180,538,T(6,.5),T(6,.85),2.5);line(900,502,900,538,T(6,.5),T(6,.85),2.5);
text(720,745,'1º APÊ',70,T(6,.8),T(6,1.1),{anchor:'middle',font:'Oswald',ls:'.02em'});
circ(300,1060,36,T(6,1.4),T(6,1.7),6);line(336,1060,470,1060,T(6,1.6),T(6,1.9),7);line(440,1060,440,1100,T(6,1.8),T(6,2.0),6);line(400,1060,400,1090,T(6,1.9),T(6,2.1),6);
COL=TOM;rect(140,470,800,510,T(7,0),T(7,.8),6,40);COL=WH;
stamp(T(7,1.1),540,1192,680,130,-4,'DECIDIR MELHOR',84);

// ================= NOTA A (W5) : pergunta =================
grp(5);
stk(260,1190,240,T(8,0),[[60,45],[-50,40]]);
rect(200,540,680,330,T(8,.5),T(8,1.1),6,60);poly([[300,870],[262,935],[360,870]],T(8,.95),T(8,1.2),5,false);
ptext(540,790,'?',300,TOM,'Oswald',T(8,1.1));
balloon('5',840,560,780,600,T(8,1.45));
arrowH(350,1100,468,T(8,1.65),T(8,1.85));
rect(480,990,110,200,T(8,1.8),T(8,2.2),5,6);line(500,1030,570,1030,T(8,2.0),T(8,2.2),3);line(500,1070,570,1070,T(8,2.05),T(8,2.25),3);line(500,1110,550,1110,T(8,2.1),T(8,2.3),3);
arrowH(610,1100,708,T(8,2.15),T(8,2.35));
poly([[730,1190],[730,1105],[805,1040],[880,1105],[880,1190]],T(8,2.2),T(8,2.7),5,true);
COL=TOM;circ(805,1115,100,T(8,2.5),T(8,2.85),5);COL=WH;

// ================= NOTA B (W6) : calculadora =================
grp(6);
rect(360,520,360,570,T(9,0),T(9,.5),6,28);rect(390,550,300,100,T(9,.3),T(9,.5),4,10);
const KP=[];for(let r=0;r<4;r++)for(let c=0;c<4;c++){const cx=420+c*80,cy=740+r*85;circ(cx,cy,28,T(9,.4+(r*4+c)*.03),T(9,.55+(r*4+c)*.03),4);KP.push([cx,cy])}
[[0,.85],[6,1.0],[11,1.15]].forEach(([k,d])=>dot(KP[k][0],KP[k][1],28,TOM,T(9,d)));
line(260,520,260,1090,T(9,.2),T(9,.5),2.5);line(240,520,280,520,T(9,.2),T(9,.5),2.5);line(240,1090,280,1090,T(9,.2),T(9,.5),2.5);
bars.push({el:mk('rect',{x:410,y:585,width:0,height:30,rx:6,fill:TOM}),t0:T(9,1.15),t1:T(9,1.45),w:260});
circ(850,700,60,T(9,.9),T(9,1.2),6);line(850,648,850,660,T(9,1.1),T(9,1.2),4);line(850,740,850,752,T(9,1.1),T(9,1.2),4);line(798,700,810,700,T(9,1.1),T(9,1.2),4);line(890,700,902,700,T(9,1.1),T(9,1.2),4);
const hM=mk('line',{x1:850,y1:700,x2:850,y2:656,stroke:WH,'stroke-width':6,'stroke-linecap':'round'}),hH=mk('line',{x1:850,y1:700,x2:850,y2:674,stroke:TOM,'stroke-width':8,'stroke-linecap':'round'});
const hands={m:hM,h:hH,t0:T(9,1.15)};hM.style.opacity=0;hH.style.opacity=0;

// ================= NOTA C (W7) : regua CABE =================
grp(7);
rect(160,780,760,130,T(10,0),T(10,.45),6,6);
for(let i=0;i<20;i++){const L=i%5==0?58:32;line(160+i*40,780,160+i*40,780+L,T(10,.3+i*.02),T(10,.4+i*.02),3)}
bars.push({el:mk('rect',{x:163,y:783,width:0,height:124,fill:'rgba(255,82,51,.82)'}),t0:T(10,.65),t1:T(10,1.2),w:437});
COL=TOM;line(160,725,600,725,T(10,.6),T(10,.9),4);line(160,705,160,745,T(10,.6),T(10,.9),4);line(600,705,600,745,T(10,.6),T(10,.9),4);COL=WH;
text(380,690,'CABE',130,T(10,.85),T(10,1.2),{anchor:'middle',font:'Oswald',fill:TOM,ls:'.02em'});
rect(400,990,280,150,T(10,1.1),T(10,1.55),6,22);path('M400,1035 H680',T(10,1.4),T(10,1.6),5);circ(640,1065,16,T(10,1.5),T(10,1.7),4);
COL=TOM;path('M450,1080 L500,1125 L600,1020',T(10,1.6),T(10,1.85),9);COL=WH;

// ================= NOTA D/E (W8) : conversar + entender antes =================
grp(8);
line(150,1100,940,1100,T(11,0),T(11,.25),6);
rect(170,640,220,460,T(11,0),T(11,.4),6);
poly([[390,640],[470,600],[470,1060],[390,1100]],T(11,.3),T(11,.55),5,false);
poly([[170,640],[250,600],[470,600],[390,640]],T(11,.45),T(11,.7),5,false);
for(let r=0;r<4;r++)for(let c=0;c<3;c++)rect(195+c*66,672+r*84,44,52,T(11,.5+(r*3+c)*.02),T(11,.62+(r*3+c)*.02),3.5);
rect(262,1010,56,90,T(11,.7),T(11,.85),4);
stk(740,1100,300,T(11,.2),[[85,45],[-45,60]]);
rect(555,700,150,90,T(11,.6),T(11,.85),5,18);poly([[690,790],[708,830],[672,790]],T(11,.8),T(11,.95),4,false);
[-34,0,34].forEach(dx=>dot(630+dx,745,9,WH,T(11,.9)));
rect(810,930,84,110,T(11,1.0),T(11,1.3),5,6);rect(838,918,28,24,T(11,1.2),T(11,1.35),4,4);
[0,1,2].forEach(i=>line(826,970+i*22,878,970+i*22,T(11,1.3+i*.05),T(11,1.45+i*.05),3));
for(let i=0;i<7;i++){rect(540+i*54,560,44,44,T(11,1.5+i*.03),T(11,1.62+i*.03),3.5,6);dot(562+i*54,582,13,TOM,T(11,1.8+i*.08))}
const LU=mk('g',{opacity:0});mk('circle',{cx:0,cy:0,r:110,fill:'rgba(255,255,255,.10)',stroke:WH,'stroke-width':12},LU);mk('line',{x1:78,y1:78,x2:150,y2:150,stroke:WH,'stroke-width':18,'stroke-linecap':'round'},LU);
const LC=mk('path',{d:'M-52,4 L-12,46 L58,-42',stroke:TOM,'stroke-width':16,'stroke-linecap':'round','stroke-linejoin':'round',fill:'none'},LU);
balloon('6',360,520,330,605,T(12,.75));
stamp(T(13,.2),540,1198,680,130,-4,'SEM SUSTO',92);

// ---------- camera ----------
const KF=[];const add=(t,k)=>KF.push({t,fx:540+1200*k});
add(0,0);
[[2,1],[3,2],[4,3],[6,4],[8,5],[9,6],[10,7],[11,8]].forEach(([n,k])=>{add(F(n)-.35,k-1);add(F(n)+.15,k)});
add(F(14)-.4,8);add(F(14)+.1,9);add(80,9);
KF.sort((a,b)=>a.t-b.t);
function camAt(t){let i=0;while(i<KF.length-2&&t>KF[i+1].t)i++;const a=KF[i],b=KF[i+1];return {fx:lerp(a.fx,b.fx,eio(pr(t,a.t,b.t)))}}
function applyCam(t){const c=camAt(t);$('sheet').style.transform='translate('+(540-c.fx)+'px,0px)';
  const gx=((540-c.fx)%100+100)%100;$('cam').style.backgroundPosition='0 0,'+gx+'px 0,0 0,0 0';return c}

// ---------- header ----------
const HS=[[0,'FIG.','1','IMÓVEL NOVO',1],[F(2),'FIG.','2','REFORMA TRIBUTÁRIA',2],[F(4),'FIG.','3','IMPOSTOS',3],[F(6),'FIG.','4','1º APÊ',4],[F(8),'NOTA','A','PERGUNTAR',5],[F(9),'NOTA','B','SIMULAR',5],[F(10),'NOTA','C','QUANTO CABE',5],[F(11),'NOTA','D','CONVERSAR',5],[F(12),'NOTA','E','ENTENDER ANTES',5]];
HS.forEach((h,i)=>{
  const L=document.createElement('div');L.className='hs';L.innerHTML='<div class="kick">'+h[1]+'</div><div class="big">'+h[2]+'</div>';$('hcL').appendChild(L);
  const M=document.createElement('div');M.className='hs';M.innerHTML='<div class="ser">A CONTA QUE NINGUÉM TE MOSTRA</div><div class="nm">'+h[3]+'</div>';$('hcM').appendChild(M);
  h.L=L;h.M=M;h.e0=i?h[0]-.15:-9;h.e1=i?h[0]+.05:-8;h.x0=i<HS.length-1?HS[i+1][0]-.3:1e9;h.x1=h.x0+.15;
});
function hdr(t){
  HS.forEach(h=>{const p=pr(t,h.e0,h.e1),q=pr(t,h.x0,h.x1);const vis=t>=h.e0&&t<h.x1;const y=(1-eo(p))*70-ei(q)*70;
    [h.L,h.M].forEach(e=>{e.style.opacity=vis?1:0;e.style.transform='translateY('+y+'px)'})});
  let cur=0;HS.forEach((h,i)=>{if(t>=h[0]-.1)cur=i});const fig=HS[cur][4];
  [...$('pg').children].forEach((s,i)=>{s.className='sq'+((i+1)==fig?' on':(fig==5||(i+1)<fig?' dn':''))});
  const ex=pr(t,F(13)+.7,F(13)+1.0);$('hd').style.transform='translateY('+(-ei(ex)*520)+'px)';
}
// ---------- legend ----------
const LEG=A.LEG.map((l,i,a)=>{const n=a[i+1];return (n&&n[0]-l[1]<.3&&n[0]>l[1])?[l[0],n[0],l[2],l[3]]:l});
function legHTML(txt,kw){return txt.split(' ').map(w=>w===kw?'<span class="kw">'+w+'</span>':w).join(' ')}
function legend(t){let cur=null;for(const L of LEG){if(t>=L[0]-.12&&t<L[1])cur=L}
  const lg=$('legin');
  if(cur){const st=cur[0]-.12,p=pr(t,st,st+.12);if(lg._k!==cur[2]){lg._k=cur[2];lg.innerHTML=legHTML(cur[2],cur[3])}
    lg.style.opacity=1;lg.style.transform='translateY('+lerp(5,0,eo(p))+'px) scale('+lerp(.96,1,eo(p))+')'}
  else{lg.style.opacity=0;lg._k=null}}
// ---------- cta ----------
const TC=F(14);
function wtime(w){for(const x of WD[13])if(x.w.toLowerCase().replace(/[^a-zç]/g,'').startsWith(w))return x.s;return TC+.5}
function cta(t){for(let i=1;i<=3;i++){const e=$('cl'+i);const t0=TC+(i-1)*.04,p=pr(t,t0,t0+.2);e.style.opacity=p;
  let sc=1;if(i===2){const q=pr(t,wtime('reforma'),wtime('reforma')+.3);sc=1+.05*Math.sin(Math.PI*q)}
  e.style.transform='translateY('+lerp(40,0,eo(p))+'px) scale('+sc+')';e.style.filter=p>=1?'none':'blur('+((1-eo(p))*8)+'px)'}}
// ---------- measure / fit ----------
let ready=false;
function prep(){
  items.forEach(it=>{if(it.kind==='s'){it.len=it.el.getTotalLength();it.dash=it.el.getAttribute('data-dash')}
    else{const bb=it.el.getBBox();it.bx=bb.x-14;it.bw=bb.width+28;it.clip.setAttribute('x',it.bx);it.clip.setAttribute('width',0);it.by=bb.y+bb.height*.65}});
  document.querySelectorAll('#hcM .nm').forEach(el=>{let fs=72,n=0;el.style.fontSize=fs+'px';while(el.scrollWidth>430&&fs>30&&n++<60){fs-=2;el.style.fontSize=fs+'px'}});
  document.querySelectorAll('#hcM .ser').forEach(el=>{let fs=26,n=0;while(el.scrollWidth>440&&fs>14&&n++<30){fs-=1;el.style.fontSize=fs+'px'}});
  const r=$('cl2');let fs=220,n=0;const tw=el=>{const g=document.createRange();g.selectNodeContents(el);return g.getBoundingClientRect().width};while(tw(r)>800&&n++<40){fs-=4;r.style.fontSize=fs+'px'}
  ready=true}
const nib=$('nib');
window.render=function(t){
  if(!ready)prep();
  applyCam(t);
  let nibPos=null,nibT=-1;
  items.forEach(it=>{const p=pr(t,it.t0,it.t1);
    if(it.kind==='s'){
      if(it.dash){it.el.setAttribute('stroke-dasharray',it.dash);it.el.style.opacity=p>0?Math.min(1,p*6):0}
      else{it.el.setAttribute('stroke-dasharray',(it.len*p)+' '+(it.len+10));it.el.style.opacity=p>0?1:0}
      if(p>0&&p<1&&it.t0>nibT&&!it.dash){nibT=it.t0;const pt=it.el.getPointAtLength(it.len*p);nibPos=[pt.x+it.ox,pt.y]}
    }else{it.clip.setAttribute('width',it.bw*p);it.el.style.opacity=p>0?1:0;
      if(p>0&&p<1&&it.t0>nibT){nibT=it.t0;nibPos=[it.bx+it.bw*p+it.ox,it.by]}}});
  if(nibPos){nib.setAttribute('transform','translate('+nibPos[0]+','+nibPos[1]+')');nib.style.opacity=1}else nib.style.opacity=0;
  balloons.forEach(b=>{const p=pr(t,b.t0,b.t0+.3);b.g.style.opacity=t<b.t0?0:1;b.g.setAttribute('transform','translate('+b.cx+','+b.cy+') scale('+Math.max(.001,bo(p))+') translate('+(-b.cx)+','+(-b.cy)+')')});
  pops.forEach(o=>{const p=pr(t,o.t0,o.t0+o.dur);const on=t>=o.t0&&(o.off==null||t<o.off);o.el.style.opacity=on?1:0;
    o.el.setAttribute('transform','translate('+o.cx+','+o.cy+') scale('+Math.max(.001,bo(p))+') translate('+(-o.cx)+','+(-o.cy)+')')});
  stamps.forEach(s=>{const p=pr(t,s.t0,s.t0+.16),on=t>=s.t0;const sc=lerp(2.6,1,ei(p));const sh=(t>s.t0+.16&&t<s.t0+.4)?Math.sin((t-s.t0)*90)*5*(1-pr(t,s.t0+.16,s.t0+.4)):0;
    s.g.style.opacity=on?Math.min(1,p*3):0;s.g.setAttribute('transform','translate('+(s.cx+sh)+','+(s.cy+sh*.6)+') rotate('+s.rot+') scale('+sc+')')});
  bars.forEach(b=>{b.el.setAttribute('width',b.w*eio(pr(t,b.t0,b.t1)))});
  {const a=pr(t,hands.t0,hands.t0+.25);hands.m.style.opacity=a>0?1:0;hands.h.style.opacity=a>0?1:0;const tt=t-hands.t0;hands.m.setAttribute('transform','rotate('+(tt*420)+' 850 700)');hands.h.setAttribute('transform','rotate('+(tt*35)+' 850 700)')}
  {const p=pr(t,T(12,0),T(12,.7)),on=t>=T(12,0);const e=eio(p);const x=lerp(900,330,e),y=lerp(960,880,e)+(p>=1?Math.sin(t*4)*5:0);
   LU.style.opacity=on?1:0;LU.setAttribute('transform','translate('+x+','+y+') scale('+lerp(.4,1,bo(pr(t,T(12,0),T(12,.35))))+')');
   const ck=pr(t,T(12,1.15),T(12,1.45));LC.style.opacity=ck>0?1:0;LC.setAttribute('stroke-dasharray',(160*ck)+' 300')}
  hdr(t);legend(t);cta(t);
  $('dark').style.opacity=1-pr(t,F(13)+.8,F(13)+1.2);
};
window.chk=function(a,b){
  if(!ready)prep();const out=[];
  const els=[];items.forEach(it=>{if(it.dash)return;els.push([it.el,it.t1+.02])});
  balloons.forEach(x=>els.push([x.g,x.t0+.4]));stamps.forEach(x=>els.push([x.g,x.t0+.5]));pops.forEach(x=>els.push([x.el,x.t0+.4,x.off]));
  for(let f=a;f<b;f+=2){const t=f/30,c1=camAt(t-.05).fx,c2=camAt(t+.05).fx;if(Math.abs(c1-c2)>.5)continue;render(t);
    for(const [el,tt,off] of els){if(t<tt)continue;if(off&&t>=off)continue;if(parseFloat(getComputedStyle(el).opacity)<.5)continue;const r=el.getBoundingClientRect();if(r.width<1)continue;
      if(r.right<-50||r.left>1130)continue;
      if(r.left<116||r.right>964||r.top<218||r.bottom>1542)out.push([+t.toFixed(2),el.tagName,(el.textContent||'').slice(0,10),Math.round(r.left),Math.round(r.top),Math.round(r.right),Math.round(r.bottom)])}}
  return out};
render(0);
</script></body></html>
