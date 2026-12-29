const {chromium}=require('playwright');const s=require('./may.js')(process.argv[2],8806);
(async()=>{const b=await chromium.launch();const er=[],nf=new Set();
for(const [v,vp] of [['mt',{width:1440,height:820}],['dt',{width:390,height:844}]]){
const p=await b.newPage({viewport:vp});p.on('pageerror',e=>er.push(v+' '+e.message));p.on('response',r=>r.status()==404&&nf.add(r.url()));await p.route(/youtube|ytimg/,r=>r.abort());
await p.goto('http://localhost:8806/');await p.waitForTimeout(500);await p.click('.splash');
await p.evaluate(()=>{for(let n=49;n<56;n++)P.days[n]={steps:{0:1},done:true};save();window.NOI=[];say=async u=>{NOI.push(u.t+(u.a?'':'[máy]'))};playFile=async()=>true;wait=ms=>new Promise(r=>setTimeout(r,15));hd=async()=>{};micTurn=async()=>'rec';});
for(let n=49;n<=56;n++)for(const t of['on','cs','sach','goi']){
 await p.evaluate(()=>location.hash='#/hanh-trinh');await p.waitForTimeout(80);const k=await p.evaluate(([n,t])=>SD.days[n].steps.findIndex(s=>s.type==t)+1,[n,t]);if(!k)continue;await p.evaluate(h=>location.hash=h,`#/ngay/${n}/b${k}`);if(t=='sach')await p.evaluate(()=>{wait=ms=>new Promise(r=>setTimeout(r,ms))});await p.waitForSelector('#go');await p.click('#go',{force:true});
 if(t=='on'){await p.waitForTimeout(150);if(n==49)await p.screenshot({path:`lt/f-${v}-on.png`});let sai=n==49;for(let i=0;i<9;i++){if(await p.$('#nx'))break;const im=await p.evaluate(()=>{const u=NOI[NOI.length-1].replace('[máy]','');const q=X.step.qs.find(q=>(q.L=='zh'?q.the.zh:q.the.en)==u);return q&&q.the.img});
   if(sai){sai=false;await p.click(`.on-o:not([data-i="${im}"])`);await p.waitForTimeout(60);}await p.click(`.on-o[data-i="${im}"]`);await p.waitForTimeout(150);}
   await p.waitForSelector('#nx');if(n==49)await p.screenshot({path:`lt/f-${v}-on5.png`});await p.click('#nx');}
 if(t=='cs'){await p.waitForTimeout(150);if(n==49||n==54)await p.screenshot({path:`lt/f-${v}-cs${n}.png`});let sai=n==49;for(let i=0;i<9;i++){if(await p.$('.ls-bigstar'))break;const w=await p.evaluate(()=>{const c=document.querySelector('.cs-cau').textContent;return X.step.qs.find(q=>q.truoc+q.sau==c)?.opts[0].w});
   if(sai){sai=false;await p.evaluate(w=>[...document.querySelectorAll('.cs-ch button')].find(b=>b.dataset.w!=w).click(),w);}
   await p.evaluate(w=>document.querySelector(`.cs-ch [data-w="${CSS.escape(w)}"]`).click(),w);if(n==50&&i==0){await p.waitForTimeout(12);await p.screenshot({path:`lt/f-${v}-csd.png`});}await p.waitForTimeout(130);}}
 if(t=='sach'){await p.evaluate(()=>{wait=ms=>new Promise(r=>setTimeout(r,ms))});await p.waitForTimeout(200);let tim=new Set();const N=await p.evaluate(()=>X.step.scenes.length);
   for(const ps of[0,1]){await p.waitForSelector('#sPlay',{timeout:3000}).catch(async()=>{throw Error('kẹt '+n+' '+ps+' '+await p.evaluate(()=>location.hash+document.querySelector('.ls-body').innerText.slice(0,150)))});await p.click('#sPlay');await p.waitForTimeout(40);for(let i=0;i<N;i++){if(!await p.$('#sNext'))break;const ms=await p.$$('.sb-tim');for(const m of ms){tim.add(ps+':'+await m.getAttribute('data-k'));await m.click();}if((n==49&&i==4)||(n==54&&i==5))await p.screenshot({path:`lt/f-${v}-s${n}-${ps}.png`});await p.click('#sNext',{timeout:3000}).catch(async()=>{throw Error('kẹt next '+n+' '+ps+' '+i+' '+await p.evaluate(()=>location.hash+document.querySelector('.ls-body').innerText.slice(0,150)))});await p.waitForTimeout(40);}await p.click('#nx');await p.waitForTimeout(60);}
   if(v=='mt')console.log(n,'tìm được trong sách',[...tim].sort().join(' '));await p.evaluate(()=>{wait=ms=>new Promise(r=>setTimeout(r,15))});}
 await p.waitForSelector('.ls-bigstar,.ls-cele',{timeout:15000});}
await p.evaluate(()=>{for(let n=50;n<57;n++)delete P.days[n];save();location.hash='#/hop-on'});await p.waitForTimeout(400);await p.screenshot({path:`lt/f-${v}-hop.png`});
console.log(v,'lượt ôn:',await p.evaluate(()=>onPick(onBank()).map(x=>x.en+'('+x.n+')').join(', ')));await p.close();}
console.log('LỖI',er,[...nf]);await b.close();s.close();})().catch(e=>{console.log('HỎNG','',e.message.slice(0,500));process.exit(1)});
