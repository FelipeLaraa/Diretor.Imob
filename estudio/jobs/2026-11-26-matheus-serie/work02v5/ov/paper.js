const puppeteer=require(process.env.HOME+'/.npm/_npx/50e1605eff08e171/node_modules/puppeteer-core');
(async()=>{
  const out=process.argv[2];
  const br=await puppeteer.launch({executablePath:process.env.HOME+'/.cache/hyperframes/chrome/chrome-headless-shell/linux-152.0.7977.30/chrome-headless-shell-linux64/chrome-headless-shell',args:['--no-sandbox'],headless:'shell'});
  const pg=await br.newPage();await pg.setViewport({width:512,height:512,deviceScaleFactor:1});
  await pg.setContent(`<html><body style="margin:0;background:transparent"><svg width="512" height="512" xmlns="http://www.w3.org/2000/svg">
   <filter id="n" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency="0.9" numOctaves="3" seed="4" stitchTiles="stitch" result="a"/>
    <feColorMatrix in="a" type="matrix" values="0 0 0 0 0.35  0 0 0 0 0.28  0 0 0 0 0.18  0.8 0 0 0 -0.36"/></filter>
   <rect width="512" height="512" filter="url(#n)"/>
   </svg></body></html>`);
  await pg.screenshot({path:out,omitBackground:true});
  await br.close();
})();
