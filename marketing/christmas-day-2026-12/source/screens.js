// node screens.js      photographs the real course pages into shots/. Run again if a course page changes.
const {chromium}=require('playwright'),http=require('http'),fs=require('fs'),path=require('path'),root=path.join(__dirname,'../../..'),out=path.join(__dirname,'shots');fs.mkdirSync(out,{recursive:true});
const type={html:'text/html',css:'text/css',js:'text/javascript',svg:'image/svg+xml',jpg:'image/jpeg',png:'image/png',webp:'image/webp'};
const srv=http.createServer((q,r)=>fs.readFile(path.join(root,decodeURIComponent(q.url.split('?')[0])),(e,b)=>{r.writeHead(e?404:200,{'content-type':type[q.url.split('?')[0].split('.').pop()]||'application/octet-stream'});r.end(b)}));
const M={va:'virtual-assistant',bookkeeping:'bookkeeper',support:'customer-support',dataanalyst:'data-analyst',socialmedia:'social-media-manager',copywriter:'copywriter',graphic:'graphic-designer',video:'video-editor',shopify:'shopify-assistant',aiagentcreation:'ai-agent-creation'};
const J={},o={type:'jpeg',quality:90};
srv.listen(0,'127.0.0.1',async()=>{const b=await chromium.launch(),u=`http://127.0.0.1:${srv.address().port}/training/`;
 await Promise.all(Object.entries(M).map(async([f,s])=>{const c=await b.newContext({viewport:{width:390,height:900},deviceScaleFactor:2.6,serviceWorkers:'block',reducedMotion:'reduce'});await c.route(/googletag|script\.google/,r=>r.abort());
  await c.addInitScript(s=>{if(!localStorage.ms_theme)localStorage.ms_theme='day';sessionStorage.ms_session='t@example.com';localStorage.ms_student=JSON.stringify({name:'T',email:'t@example.com',course:s,accessCode:'MS-XXXX-335-AB12-XXXX',codeVerified:true,expiresAt:new Date(Date.now()+9e9).toISOString(),progress:{},usedCodes:[]})},s);
  const p=await c.newPage(),J1=J[f]=[],full=async()=>{await p.waitForTimeout(500);await p.evaluate(()=>document.activeElement.blur())};
  await p.goto(u+f+'/'+(f=='dataanalyst'?'sample-report.html':'sample-kit.html'));await p.evaluate(()=>document.fonts.ready);await full();
  // a picture of the page from `sel` down, h pixels tall, with the place that will be tapped next
  const snap=async(name,sel,h,tap)=>{const y=await p.locator(sel).first().evaluate(e=>e.getBoundingClientRect().top+scrollY),t=tap&&await tap.evaluate(e=>{const r=e.getBoundingClientRect();return[r.left+r.width*.75,r.top+scrollY+r.height/2]});
   await p.screenshot({...o,fullPage:true,clip:{x:0,y:y-14,width:390,height:h},path:`${out}/${name}.jpg`});J1.push({h:h/390,x:t?t[0]/390:0,y:t?(t[1]-y+14)/h:0})};
  if(f=='bookkeeping'||f=='shopify'){const st=JSON.parse(fs.readFileSync(path.join(root,'backend/buildfirst',f+'.json'))).kit.talk.steps[0][0][0],k=p.locator('.k-demo').first(),q=p.locator('#clB button',{hasText:st});await snap(f+'-0','.k-demo',(await k.boundingBox()).height+28,q);await q.click();await full();await snap(f+'-1','.k-demo',(await k.boundingBox()).height+28)}
  if(f=='aiagentcreation'){const q=p.locator('#p1 button').first();await snap(f+'-0','#p1',560,q);await q.click();await p.waitForTimeout(2500);await full();await snap(f+'-1','#p1',560)}
  if(f=='graphic'){const q=p.locator('.k-demo button');await snap(f+'-0','.k-demo',620,q.nth(0));for(let i=0;i<4;i++)await q.nth(i).click();await full();await snap(f+'-1','.k-demo',620)}
  if(f=='video')await snap(f+'-0','.k-demo',620);
  if(f=='support')await snap(f+'-0','#p2',640);
  if(f=='va'||f=='socialmedia')await snap(f+'-0','#p1',640); if(f=='copywriter')await snap(f+'-0','#p2',640);
  if(f=='dataanalyst'){await snap(f+'-0','.r-filters',780,p.locator('#reg'));await p.selectOption('#reg','Lagos');await full();await snap(f+'-1','.r-filters',780,p.locator('#to'));await p.selectOption('#to',{label:'Mar'});await full();await snap(f+'-2','.r-filters',780);
   await p.goto(u+f+'/buildfirst.html');await full();
   const card=t=>p.locator('.bf-mod,.bf-join,.bf-card,li,div').filter({has:p.locator('h3,h4',{hasText:new RegExp('^\\s*'+t+'\\s*$')})}).last().locator('xpath=ancestor-or-self::*[contains(@class,"bf-")][1]');
   for(const[i,t]of['Your first answer in an hour','Tables that answer','Ask the database','The cleaning','The charts','The full report','Show it','Say it','Change it','The dashboard'].entries())await card(t).screenshot({...o,path:`${out}/c${i}.jpg`});
   const l=p.locator('label',{hasText:'I can show, say and change it'}).first();await l.screenshot({...o,path:out+'/tick-0.jpg'});await l.click();await full();await l.screenshot({...o,path:out+'/tick-1.jpg'});
   await p.reload();await full();const top=t=>card(t).evaluate(e=>e.getBoundingClientRect().top+scrollY);for(const[i,t]of['Your first answer in an hour','Tables that answer','Ask the database'].entries()){if(i==2){await p.evaluate(()=>{localStorage.ms_theme='night'});await p.reload();await full()}await p.screenshot({...o,fullPage:true,clip:{x:0,y:await top(t)-14,width:390,height:470},path:`${out}/pace-${i}.jpg`})}}
  await c.close()}));fs.writeFileSync(out+'/shots.json',JSON.stringify(J));await b.close();srv.close()});
