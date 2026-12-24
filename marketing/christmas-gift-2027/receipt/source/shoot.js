// node shoot.js <durations.json> <out dir> <worker> <workers>   |  <durations.json> <out dir> at 1.5 9 20  |  <durations.json> <cover.jpg> cover
const {chromium}=require('playwright'),fs=require('fs');const [D,out,w,...r]=process.argv.slice(2),F=30;
(async()=>{const b=await chromium.launch(),p=await b.newPage({viewport:{width:1080,height:1920}});p.on('pageerror',e=>{console.log('ERROR',e.message);process.exit(1)});
await p.goto('file://'+__dirname+'/receipt.html');await p.evaluate(async()=>{await Promise.all([...document.fonts].map(f=>f.load()));});
const I=await p.evaluate(d=>{init(d);return{T,END,FX,FEED,N:Math.round(END*30)}},JSON.parse(fs.readFileSync(D)));await p.evaluate(()=>Promise.all([...document.images].map(i=>i.decode())));
if(w==='cover'){await p.evaluate(()=>cover());await p.screenshot({path:out,type:'jpeg',quality:93});return b.close()}
fs.mkdirSync(out,{recursive:true});if(w==='0'||w==='at')console.log(JSON.stringify(I));
const fr=w==='at'?r.map(x=>Math.round(x*F)):[...Array(I.N).keys()].filter(i=>i%r[0]==w);
for(const i of fr){await p.evaluate(t=>seek(t),i/F);await p.screenshot({path:`${out}/${String(i).padStart(5,'0')}.jpg`,type:'jpeg',quality:93})}await b.close()})();
