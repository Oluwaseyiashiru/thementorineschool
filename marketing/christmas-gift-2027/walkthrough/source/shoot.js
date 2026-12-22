// node shoot.js <durations.json> <out dir> <worker> <workers>      every frame
// node shoot.js <durations.json> <out dir> at 1.5 9 20             stills to check
// The ad films the real gift page, so it runs from the repo through a local server.
const {chromium}=require('playwright'),http=require('http'),fs=require('fs'),path=require('path'),root=path.join(__dirname,'../../../..');
const type={html:'text/html',css:'text/css',js:'text/javascript',svg:'image/svg+xml',jpg:'image/jpeg',png:'image/png',ttf:'font/ttf'};
const srv=http.createServer((q,r)=>{let f=path.join(root,decodeURIComponent(q.url.split('?')[0]));if(f.endsWith('/'))f+='index.html';fs.readFile(f,(e,b)=>{r.writeHead(e?404:200,{'content-type':type[f.split('.').pop()]||'application/octet-stream'});r.end(b)})});
const [D,out,w,...rest]=process.argv.slice(2),d=JSON.parse(fs.readFileSync(D)),dur=[...Array(11).keys()].map(i=>d[i]),FPS=30;
srv.listen(0,'127.0.0.1',async()=>{const b=await chromium.launch(),c=await b.newContext({viewport:{width:1080,height:1920}}),p=await c.newPage();
 await c.route(/liveliness\.js|script\.google\.com/,r=>r.abort()); p.on('pageerror',e=>{console.log('PAGE ERROR',e.message)});
 await p.clock.install({time:new Date('2026-12-23T09:00:00+01:00')}); await p.goto(`http://127.0.0.1:${srv.address().port}${'/'+path.relative(root,__dirname)}/ad.html`); await p.clock.pauseAt(new Date('2026-12-23T09:01:00+01:00'));
 await p.evaluate(async x=>{init(x);seek(0);await document.fonts.ready;await scr.document.fonts.ready},dur); const end=await p.evaluate('END'),N=Math.round(end*FPS); fs.mkdirSync(out,{recursive:true});
 const pick=w=='at'?new Set(rest.map(x=>Math.round(x*FPS))):null; if(w==='0'||pick)console.log(JSON.stringify({end,N,T:await p.evaluate('T')}));
 for(let i=0;i<N;i++){await p.evaluate(t=>seek(t),i/FPS); if(pick?pick.has(i):i%rest[0]==w)await p.screenshot({path:`${out}/${String(i).padStart(5,'0')}.jpg`,type:'jpeg',quality:93}); if(pick&&i>Math.max(...pick))break}
 await b.close();srv.close()});
