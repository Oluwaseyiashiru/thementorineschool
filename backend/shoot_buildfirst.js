// NODE_PATH=$(npm root -g) node backend/shoot_buildfirst.js [folder ...]   Takes the picture of each finished project for its syllabus page: assets/buildfirst/<folder>.jpg
const {chromium}=require('playwright'),http=require('http'),fs=require('fs'),path=require('path'),root=path.join(__dirname,'..');
const type={html:'text/html',css:'text/css',js:'text/javascript',svg:'image/svg+xml',jpg:'image/jpeg',png:'image/png'};
const srv=http.createServer((q,r)=>fs.readFile(path.join(root,decodeURIComponent(q.url.split('?')[0])),(e,b)=>{r.writeHead(e?404:200,{'content-type':type[q.url.split('.').pop()]||'application/octet-stream'});r.end(b)}));
const jobs=fs.readdirSync(__dirname+'/buildfirst').filter(f=>f.endsWith('.json')).map(f=>[f.slice(0,-5),`training/${f.slice(0,-5)}/${JSON.parse(fs.readFileSync(__dirname+'/buildfirst/'+f)).sample}`]).concat([['fullstack','buildfirst/signup/index.html']]).filter(j=>process.argv.length<3||process.argv.includes(j[0]));
const PRESS={productdesign:/Send money/};
srv.listen(0,'127.0.0.1',async()=>{const b=await chromium.launch();fs.mkdirSync(root+'/assets/buildfirst',{recursive:true});
 await Promise.all([0,1,2,3].map(async()=>{for(let j;j=jobs.shift();){const p=await b.newPage({viewport:{width:390,height:900},deviceScaleFactor:2,serviceWorkers:'block'});
  await p.route('**/assets/{gate,liveliness}.js',r=>r.abort());await p.addInitScript(()=>localStorage.setItem('ms_theme','day'));
  await p.goto(`http://127.0.0.1:${srv.address().port}/${j[1]}`);await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(500);
  // Show each project at work: press the first button of a "Tap a button" box, and wait for the app that loads slowly
  await p.evaluate(()=>{const o=[...document.querySelectorAll('main .k-part')][0];if(o&&/Tap a button\./.test(o.textContent))o.querySelector('button').click()});
  if(PRESS[j[0]])await p.getByRole('button',{name:PRESS[j[0]]}).first().click();
  if(j[0]=='graphic')await p.evaluate(()=>document.querySelectorAll('#cgB button').forEach(x=>x.click()));
  await p.waitForTimeout(j[0]=='mobile'?2500:700);
  const y=await p.evaluate(()=>{const m=document.querySelector('main'),k=[...m.children],i=k.findIndex(e=>e.tagName=='H1'),e=i<0?null:k.slice(i+2).find(e=>!e.matches('style,script,.bf-jump')&&e.offsetHeight>60);return e?e.getBoundingClientRect().top+scrollY-14:document.querySelector('header,nav').getBoundingClientRect().top+scrollY});
  await p.screenshot({path:`${root}/assets/buildfirst/${j[0]}.jpg`,type:'jpeg',quality:80,fullPage:true,clip:{x:0,y,width:390,height:420}});console.log(j[0],Math.round(y));await p.close()}}));
 await b.close();srv.close()});
