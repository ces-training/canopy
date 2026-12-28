// Lấy truyện web Little Seed, Seedling không trùng cốt truyện với reader, big book: node lay-lssd.js <kho web lớp offline> <ra.json>
const fs=require('fs'),path=require('path');const B=path.resolve(process.argv[2])+'/';
const PICK={'little-seed':[4,5,10,11],'seedling':[7]};const out={};
for(const [d,us] of Object.entries(PICK)){global.window={};(0,eval)(fs.readFileSync(B+d+'/'+d+'-data.js','utf8'));const S=window.SD,o=[];
 for(const u of us){const r=S.reader[u],T={};for(const k in S.days)for(const s of S.days[k].steps||[])if(s.type=='truyen'&&s.scenes){const p=r.pages.find(x=>x.en===s.scenes[0].en&&x.img===s.scenes[0].img);if(p&&!T[p.part]&&s.title.startsWith(r.t+' · '))T[p.part]=[s.title.split(' · ').slice(1).join(' · '),(s.title_zh||'').split(' · ').slice(1).join(' · ')]}
  const st=[];for(const p of r.pages){let s=st[p.part-1];if(!s)s=st[p.part-1]={d:p.part,t:(T[p.part]||['?'])[0],z:(T[p.part]||['','?'])[1],rows:[]};const w=p.who==='narr'?null:(S.who[p.who]||[''])[0].split(' · ');s.rows.push({img:B+path.posix.normalize(d+'/'+p.img),en:[{w,t:p.en}],zh:[{w,t:p.zh,py:p.py}]})}
  const m=S.map.find(x=>x.unit==String(u));o.push({key:'u'+u,name:'Unit '+u,topic:m.topic,t:r.t,z:r.zh,st});console.log(d,u,r.t,m.topic,st.map(s=>s.t+'|'+s.z+'|'+s.rows.length).join(' ; '))}
 out[d]=o}
fs.writeFileSync(process.argv[3],JSON.stringify(out));
