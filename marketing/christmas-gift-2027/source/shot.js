// node shot.js stills | node shot.js check P|L
const {chromium}=require('playwright'),B='file://'+__dirname+'/k/x.html?';(async()=>{const b=await chromium.launch();const m=process.argv[2];
if(m=='stills'){const T=[...['c1','c2','c3','c4','c5','c6'].map(c=>[c,1080,1350]),...['s1','s2','s3','cover'].map(c=>[c,1080,1920]),['x1',1600,900]];
await Promise.all([0,1,2,3].map(async w=>{const p=await b.newPage();for(let i=w;i<T.length;i+=4){const[c,W,H]=T[i];await p.setViewportSize({width:W,height:H});await p.goto(B+'c='+c);await p.evaluate(()=>document.fonts.ready);
const o=await p.evaluate(()=>[...document.querySelectorAll('h1,p,.li,.btn,.foot,.top')].filter(e=>{const r=e.getBoundingClientRect();return r.left<20||r.right>innerWidth-20||r.top<10||r.bottom>innerHeight-10}).length);if(o)console.log('OVERFLOW',c,o);
await p.screenshot({path:'k/f/'+c+'.png'})}}))}
else{const L=process.argv[3]=='L',D=require('./k/vo/d.json');const p=await b.newPage({viewport:L?{width:1920,height:1080}:{width:1080,height:1920}});
for(let v=0;v<9;v++){await p.goto(B+'v='+v);await p.evaluate(()=>document.fonts.ready);await p.evaluate(t=>seek(t),D[v]);await p.screenshot({path:`k/f/v${process.argv[3]}${v}.png`})}}
await b.close()})()
