const puppeteer=require(process.env.HOME+'/.npm/_npx/50e1605eff08e171/node_modules/puppeteer-core');
const fs=require('fs');
(async()=>{
  const [,, mode, a, b, out]=process.argv;
  const br=await puppeteer.launch({executablePath:process.env.HOME+'/.cache/hyperframes/chrome/chrome-headless-shell/linux-152.0.7977.30/chrome-headless-shell-linux64/chrome-headless-shell',args:['--no-sandbox','--force-device-scale-factor=1','--font-render-hinting=none'],headless:'shell'});
  const pg=await br.newPage();pg.on('pageerror',e=>console.error('PAGEERR',e.message));pg.on('console',m=>{if(m.type()==='error')console.error('CONSOLE',m.text())});await pg.setViewport({width:1080,height:1920,deviceScaleFactor:1});
  await pg.goto('file://'+process.env.HOME+'/Downloads/editonny/2026-11-26-matheus-serie/work'+process.env.PIECE+'/ov/ov.html');
  await pg.evaluate(()=>document.fonts.ready);
  if(mode==='chk'){
    const res=await pg.evaluate((a,b)=>{
      const eff=el=>{let o=1;for(let e=el;e&&e.nodeType===1;e=e.parentElement){o*=parseFloat(getComputedStyle(e).opacity);}return o};
      const out=[];
      const els=[...document.querySelectorAll('#map text.wt, #ctaG text, #tc .tx, #tc .lab, #legin')];
      for(let f=a;f<b;f+=3){render(f/30);
        for(const el of els){const o=eff(el);if(o<0.12)continue;const r=(el.id==='legin')?(()=>{const g=document.createRange();g.selectNodeContents(el);return g.getBoundingClientRect()})():el.getBoundingClientRect();if(r.width<2||r.height<2)continue;
          const inTc=el.closest&&el.closest('#tc');const bad=inTc?(r.left<(el.classList.contains('lab')?120:130)||r.right>(el.classList.contains('lab')?960:950)||r.top<244||r.bottom>634):(r.left<118||r.right>962||r.top<218||r.bottom>1542);
          if(bad)out.push([+(f/30).toFixed(2),el.id||el.textContent.slice(0,14),Math.round(r.left),Math.round(r.top),Math.round(r.right),Math.round(r.bottom),+o.toFixed(2)]);}
      }
      return out;},+a,+b);
    for(const r of res)console.log(r.join(' | '));console.log('chk done',res.length);
  } else {
  fs.mkdirSync(out,{recursive:true});
  if(mode==='times'){ for(const t of a.split(',')){await pg.evaluate(t=>render(t),+t);await pg.screenshot({path:`${out}/t_${t}.png`,omitBackground:true});} }
  else { for(let f=+a;f<+b;f++){await pg.evaluate(t=>render(t),f/30);await pg.screenshot({path:`${out}/f${String(f).padStart(4,'0')}.png`,omitBackground:true});} }
  }
  await br.close();
})();
