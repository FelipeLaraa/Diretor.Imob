// usage: node render.js <mode> <a> <b> <step> <outdir> [page]
// mode: frames (a..b step, frame numbers @30fps) | times (comma list in a)
const puppeteer=require(process.env.HOME+'/.npm/_npx/50e1605eff08e171/node_modules/puppeteer-core');
const fs=require('fs'),http=require('http'),path=require('path');
const ROOT=__dirname;
const MIME={'.html':'text/html','.js':'text/javascript','.glb':'model/gltf-binary','.png':'image/png','.json':'application/json'};
function serve(){return new Promise(r=>{const s=http.createServer((q,res)=>{const p=path.join(ROOT,decodeURIComponent(q.url.split('?')[0]));fs.readFile(p,(e,d)=>{if(e){res.writeHead(404);res.end();return}res.writeHead(200,{'Content-Type':MIME[path.extname(p)]||'application/octet-stream'});res.end(d)})}).listen(0,'127.0.0.1',()=>r(s))})}
(async()=>{
  const [,, mode,a,b,step,out,page]=process.argv;
  const srv=await serve();const port=srv.address().port;
  const br=await puppeteer.launch({executablePath:process.env.HOME+'/.cache/hyperframes/chrome/chrome-headless-shell/linux-152.0.7977.30/chrome-headless-shell-linux64/chrome-headless-shell',
    args:['--no-sandbox','--force-device-scale-factor=1','--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist','--enable-webgl'],headless:'shell',protocolTimeout:600000});
  const pg=await br.newPage();
  pg.on('pageerror',e=>console.error('PAGEERR',e.message));
  pg.on('console',m=>{const t=m.type();if(t==='error'||t==='warning'||m.text().startsWith('LOG'))console.error(t.toUpperCase(),m.text())});
  await pg.setViewport({width:1080,height:1920,deviceScaleFactor:1});
  await pg.goto(`http://127.0.0.1:${port}/${page||'scene.html'}`);
  await pg.waitForFunction('window.READY===true',{timeout:120000});
  fs.mkdirSync(out,{recursive:true});
  const shot=async(name,t)=>{await pg.evaluate(t=>window.renderAt(t),t);await pg.screenshot({path:`${out}/${name}.jpg`,type:'jpeg',quality:96});};
  if(mode==='times'){for(const t of a.split(','))await shot('t_'+(+t).toFixed(2).padStart(6,'0'),+t);}
  else{for(let f=+a;f<+b;f+=+step){await shot('f'+String(f).padStart(5,'0'),f/30);}}
  await br.close();srv.close();
})();
