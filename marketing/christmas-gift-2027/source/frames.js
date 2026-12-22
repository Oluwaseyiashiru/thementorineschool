// node frames.js P|L worker  -> k/seq/<ratio><v>/%04d.jpg (4 workers share the frames)
const {chromium}=require('playwright'),fs=require('fs'),R=process.argv[2],w=+process.argv[3],D=require('./k/vo/d.json');(async()=>{const b=await chromium.launch(),p=await b.newPage({viewport:R=='L'?{width:1920,height:1080}:{width:1080,height:1920}});
for(let v=0;v<7;v++){const n=Math.round((D[v]+(v==6?2.2:.5))*24),d=`k/seq/${R}${v}`;fs.mkdirSync(d,{recursive:true});await p.goto('file://'+__dirname+'/k/x.html?v='+v);await p.evaluate(()=>document.fonts.ready);
for(let i=w;i<n;i+=2){await p.evaluate(t=>seek(t),i/24);await p.screenshot({path:`${d}/${String(i).padStart(4,'0')}.jpg`,type:'jpeg',quality:92})}}await b.close()})()
