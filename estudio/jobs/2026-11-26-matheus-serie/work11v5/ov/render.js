const puppeteer=require(process.env.HOME+'/.npm/_npx/50e1605eff08e171/node_modules/puppeteer-core');
const fs=require('fs');
(async()=>{
  const [,, mode, a, b, out]=process.argv;
  const br=await puppeteer.launch({executablePath:process.env.HOME+'/.cache/hyperframes/chrome/chrome-headless-shell/linux-152.0.7977.30/chrome-headless-shell-linux64/chrome-headless-shell',args:['--no-sandbox','--force-device-scale-factor=1','--font-render-hinting=none'],headless:'shell'});
  const pg=await br.newPage();pg.on('pageerror',e=>console.error('PAGEERR',e.message));pg.on('console',m=>{if(m.type()==='error')console.error('CONSOLE',m.text())});await pg.setViewport({width:1080,height:1920,deviceScaleFactor:1});
  await pg.goto('file://'+process.env.HOME+'/Downloads/editonny/2026-11-26-matheus-serie/work11v5/ov/ov.html');
  await pg.evaluate(()=>Promise.all([document.fonts.load("700 40px Oswald"),document.fonts.load("700 40px 'Barlow Condensed'")]));
  await pg.evaluate(()=>document.fonts.ready);
  await pg.evaluate(()=>{ready=false;render(0)});
  if(mode==='chk'){
    const res=await pg.evaluate((a,b)=>chk(a,b),+a,+b);
    for(const r of res)console.log(r.join(' | '));console.log('chk done',res.length);
  } else {
    fs.mkdirSync(out,{recursive:true});
    if(mode==='times'){ for(const t of a.split(',')){await pg.evaluate(t=>render(t),+t);await pg.screenshot({path:`${out}/t_${t}.png`});} }
    else { for(let f=+a;f<+b;f++){await pg.evaluate(t=>render(t),f/30);await pg.screenshot({path:`${out}/f${String(f).padStart(4,'0')}.png`});} }
  }
  await br.close();
})();
