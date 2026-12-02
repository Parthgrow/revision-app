const {chromium}=require('playwright');const path=require('path');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:540,height:960},deviceScaleFactor:2});
await p.goto('file://'+path.resolve('video.html'));const FPS=30,D=48;
for(let f=0;f<FPS*D;f++){await p.evaluate(t=>seek(t),f/FPS);await p.screenshot({path:`frames/${String(f).padStart(5,'0')}.jpg`,quality:92,type:'jpeg'})}
await b.close()})();
