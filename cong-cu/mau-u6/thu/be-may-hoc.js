// "Bé máy": tự học trọn 8 ngày bằng nút trên trang, giọng thật và micro giả, chạy nhanh NHANH lần. node be.js <web> <cỡ> <từ> <đến>
const {chromium}=require('playwright');const NHANH=+process.env.NHANH||8,CG=+process.env.CG||8820;const s=require('./may.js')(process.argv[2],CG);
(async()=>{const b=await chromium.launch({args:['--autoplay-policy=no-user-gesture-required','--use-fake-ui-for-media-stream','--use-fake-device-for-media-stream']});
const cx=await b.newContext({viewport:process.argv[3]=='dt'?{width:390,height:844}:{width:1366,height:768},permissions:['microphone']});const p=await cx.newPage();const er=[],nf=new Set();
p.on('pageerror',e=>er.push(e.message));p.on('response',r=>r.status()==404&&nf.add(r.url()));await p.route(/youtube|ytimg|fonts\.g/,r=>r.abort());
await p.addInitScript(N=>{const st=window.setTimeout.bind(window),si=window.setInterval.bind(window);window.setTimeout=(f,t,...a)=>st(f,(t||0)/N,...a);window.setInterval=(f,t,...a)=>si(f,Math.max(8,(t||0)/N),...a);
 const D=window.__nhat={chong:[],may:[],phat:0,hong:[]};const dang=new Set(),pl=HTMLMediaElement.prototype.play;
 HTMLMediaElement.prototype.play=function(){this.playbackRate=N;const u=(this.src||'').split('/').pop();for(const x of dang)if(x!==this&&!x.paused&&!x.ended&&!x.loop&&!this.loop)D.chong.push(location.hash+' '+(x.src||'').split('/').pop()+' + '+u);dang.add(this);D.phat++;this.addEventListener('ended',()=>dang.delete(this),{once:true});this.addEventListener('pause',()=>dang.delete(this),{once:true});this.addEventListener('error',()=>D.hong.push(u),{once:true});return pl.call(this)};
 if(window.speechSynthesis)Object.defineProperty(window,'speechSynthesis',{value:{speak(u){D.may.push(location.hash+' '+u.lang+' '+u.text);st(()=>u.onend&&u.onend({}),80)},cancel(){},getVoices(){return[]},addEventListener(){},pause(){},resume(){}}});},NHANH);
const cg=CG;await p.goto(`http://localhost:${cg}/`);await p.waitForTimeout(600);await p.click('.splash');await p.waitForTimeout(300);
const A=+process.argv[4],Z=+process.argv[5];await p.evaluate(A=>{for(let n=49;n<A;n++)P.days[n]={steps:{0:1},done:true};save();},A);
for(let n=A;n<=Z;n++){const T=await p.evaluate(n=>SD.days[n].steps.map(s=>s.type),n);if(n==A)await p.evaluate(n=>{location.hash=`#/ngay/${n}/b1`},n);
 const o=[];let kk=0,t0=Date.now(),sig='',sg=Date.now(),ket=0,tay={};
 while(true){await p.waitForTimeout(90);
  const r=await p.evaluate(()=>{const $=q=>document.querySelector(q),A=q=>[...document.querySelectorAll(q)],hien=e=>e&&e.offsetParent!==null&&!e.disabled;
   if($('.ls-cele'))return{het:1};const k=+(location.hash.match(/b(\d+)$/)||[])[1]||0,B=$('.ls-body');const sig=location.hash+(B?B.textContent.length+B.querySelectorAll('.dung,.goi,.mo,.co').length:'')+($('.ls-cap')||{}).textContent;
   const g=$('#go');if(hien(g)){g.click();return{k,sig}}
   const d=$('.ls-done .btn.g');if(d&&hien(d)&&$('.ls-bigstar')){d.click();return{k,sig,xong:1}}if(d&&hien(d)){d.click();return{k,sig}}
   if(!B||Math.random()<.45)return{k,sig};
   const chon=L=>{L=L.filter(e=>hien(e)&&!e.dataset.thu);if(!L.length){return 0}const e=L.find(x=>x.classList.contains('goi'))||L[Math.random()*L.length|0];e.dataset.thu=1;e.click();return 1};
   if($('.vt')){const L=A('.vt-chu button');if(L.length){const s=L.filter(hien),e=s.find(x=>x.classList.contains('goi'))||s[Math.random()*s.length|0];e&&e.click();return{k,sig}}const I=$('#vtIn');if(I){const i=parseInt($('.vt .ls-lab').textContent.match(/(\d+)\//)[1])-1;I.value=X.step.qs[i].w;I.dispatchEvent(new Event('input'));$('#f').requestSubmit();return{k,sig}}window.__han=(window.__han||0)+1;if(window.__han>12){window.__han=0;$('#nx').click()}else{const m=A('.vt-buoc button');m.length&&m[window.__han%3].click()}return{k,sig}}
   if($('#viec.sb-dien')&&!$('#cb.co')){chon(A('#viec button'));return{k,sig}}
   if($('.mc-k')){if(!$('.mc-c.dang')&&Math.random()<.2)$('#nx').click();return{k,sig}}
   if($('.tm')){if(!$('.dang')&&Math.random()<.2)$('#nx').click();return{k,sig}}
   if($('.mc-ch')&&!$('.mc-ch .dung')){chon(A('.mc-ch button'));return{k,sig}}
   if($('.on-o')&&!$('.on-o.dung')){chon(A('.on-o'));return{k,sig}}
   if($('.cs-ch button')&&!$('.cs-ch .dung')&&!$('.on-ch')){chon(A('.cs-ch button'));return{k,sig}}
   if(X.step.type==='de'){const L=A('.ls-body button').filter(e=>hien(e)&&/[✓✗]/.test(e.textContent));if(L.length&&!$('.right,.dung')&&Math.random()<.3)L[Math.random()*L.length|0].click();return{k,sig}}
   if(X.step.type==='cn'){const e=$('#nx');if(hien(e))e.click();return{k,sig}}
   return{k,sig}});
  if(r.sig!==sig){sig=r.sig;sg=Date.now();ket=0}else if(Date.now()-sg>200000/NHANH&&!r.het){o.push(`KẸT b${r.k}`);console.log('KẸT ngày',n,'bước',r.k,await p.evaluate(()=>document.querySelector('.ls-body').innerText.slice(0,200)));await p.screenshot({path:`lt/ket-${n}-${r.k}.png`});await p.evaluate(()=>{stopAll();X.stars=1;finish()});sg=Date.now();}
  if(r.xong||r.het){if(r.xong)kk=r.k;o.push(`${T[(r.xong?r.k:T.length)-1]} ${((Date.now()-t0)*NHANH/60000).toFixed(1)}`);t0=Date.now();}
  if(r.het)break;}
 const di=await p.innerText('.cn-di').catch(()=>'?');const st=await p.evaluate(n=>JSON.stringify(P.days[n]),n);
 console.log('Ngày',n,'tổng',o.reduce((a,x)=>a+(+x.split(' ')[1]||0),0).toFixed(1),'phút |',o.join(' · '),'|',di,'| xong:',JSON.parse(st).done);
 if(n<Z){await p.click('.cn-di',{force:true});await p.waitForTimeout(3500/NHANH+900);await p.click('.wh-go',{force:true});await p.waitForTimeout(500);const h=await p.evaluate(()=>location.hash);if(!h.includes('/'+(n+1)))console.log('  sang ngày sau sai:',h);if(!/b\d+$/.test(h))await p.evaluate(n=>location.hash=`#/ngay/${n}/b1`,n+1);}}
const D=await p.evaluate(()=>__nhat);console.log('đã phát',D.phat,'tệp · giọng máy:',[...new Set(D.may)],'· hai tiếng chồng nhau:',[...new Set(D.chong)].slice(0,12),'· tệp hỏng:',[...new Set(D.hong)]);console.log('LỖI',[...new Set(er)],[...nf]);await b.close();s.close();})().catch(e=>{console.log('HỎNG',e.message.slice(0,700));process.exit(1)});
