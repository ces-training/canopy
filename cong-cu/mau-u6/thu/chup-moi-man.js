// chụp mọi màn của mọi bước, 8 ngày: node xem.js thư-mục cỡ từ đến
const {chromium}=require('playwright');const s=require('./may.js')(process.argv[2],8811),v=process.argv[3];
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:v=='dt'?{width:390,height:844}:{width:1366,height:768}});const er=[];p.on('pageerror',e=>er.push(e.message));p.on('response',r=>r.status()==404&&er.push('404 '+r.url()));await p.route(/youtube|ytimg/,r=>r.abort());
await p.goto('http://localhost:8811/');await p.waitForTimeout(500);await p.click('.splash');
await p.evaluate(()=>{for(let n=49;n<56;n++)P.days[n]={steps:{0:1},done:true};save();say=async u=>{await new Promise(r=>setTimeout(r,60))};playFile=async()=>true;hd=async()=>{};micTurn=async m=>{m.className='ls-mic rec';await new Promise(r=>setTimeout(r,350));return 'rec'};const st=document.createElement('style');st.textContent='canvas,.toast,.ls-toast,[class*=toast],[class*=confetti]{display:none!important}*{animation:none!important;transition:none!important}';document.head.append(st)});
for(let n=+process.argv[4];n<=+process.argv[5];n++){const T=await p.evaluate(n=>SD.days[n].steps.map(s=>s.type),n);
 for(let k=0;k<T.length;k++){await p.evaluate(()=>{stopAll();location.hash='#/hanh-trinh'});await p.waitForTimeout(60);await p.evaluate(h=>location.hash=h,`#/ngay/${n}/b${k+1}`);await p.waitForTimeout(150);const go=await p.$('#go');if(go){if(n==49)await p.screenshot({path:`xem/${v}-${n}-${String(k+1).padStart(2,0)}-${T[k]}-0.jpg`,quality:70,type:'jpeg'});await go.click({force:true});}
  await p.waitForTimeout(700);await p.screenshot({path:`xem/${v}-${n}-${String(k+1).padStart(2,0)}-${T[k]}-1.jpg`,quality:70,type:'jpeg'});}}
console.log('LỖI',[...new Set(er)]);await b.close();s.close();})();
