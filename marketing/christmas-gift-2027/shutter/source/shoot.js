// node shoot.js <d.json> <out dir> <worker> <workers>    every frame        node shoot.js <d.json> <out dir> at 1.5 9    stills        node shoot.js <d.json> <file.jpg> cover
const {chromium}=require('playwright'),http=require('http'),fs=require('fs'),path=require('path'),root=path.join(__dirname,'../../../..');
const type={html:'text/html',css:'text/css',js:'text/javascript',svg:'image/svg+xml',jpg:'image/jpeg',ttf:'font/ttf'};
const srv=http.createServer((q,r)=>fs.readFile(path.join(root,decodeURIComponent(q.url.split('?')[0])),(e,b)=>{r.writeHead(e?404:200,{'content-type':type[q.url.split('.').pop()]||'application/octet-stream'});r.end(b)}));
const [D,out,w,...rest]=process.argv.slice(2),d=JSON.parse(fs.readFileSync(D)),dur=[...Array(9).keys()].map(i=>d[i]||0),FPS=30;
srv.listen(0,'127.0.0.1',async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']}),p=await b.newPage({viewport:{width:1080,height:1920}});p.on('pageerror',e=>console.log('PAGE ERROR',e.message));
 await p.addInitScript(()=>{localStorage.ms_theme='day'});await p.goto(`http://127.0.0.1:${srv.address().port}/${path.relative(root,__dirname)}/ad.html`);
 await p.waitForFunction('window.ready');if(w=='cover'){await p.evaluate(async x=>{await init(x);await document.fonts.ready;cover()},dur);await p.screenshot({path:out,type:'jpeg',quality:92})}
 else{await p.evaluate(async x=>{await init(x);seek(0);await document.fonts.ready;await Promise.all([...document.images].map(i=>i.decode()))},dur);
 const end=await p.evaluate('END'),N=Math.round(end*FPS);fs.mkdirSync(out,{recursive:true});if(w=='0'||w=='at')console.log(JSON.stringify({end,N,T:await p.evaluate('T'),S:await p.evaluate("Array.from({length:Math.round((END+1)*200)},(_,i)=>+SH(i/200-1).toFixed(3))")}));
 for(const i of w=='at'?rest.map(x=>Math.round(x*FPS)):[...Array(N).keys()].filter(i=>i%rest[0]==w)){await p.evaluate(t=>seek(t),i/FPS);await p.screenshot({path:`${out}/${String(i).padStart(5,'0')}.jpg`,type:'jpeg',quality:93})}}
 await b.close();srv.close()});
