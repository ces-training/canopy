// vẽ 2 tranh thẻ thay: "white" (cũ là con cừu, bé nghe white lại chọn cừu) và "pencil" (cũ là bút hình thỏ, gấu)
const {chromium}=require('playwright');(async()=>{const b=await chromium.launch(),p=await b.newPage({viewport:{width:512,height:512}});
const N='stroke="#4a3426" stroke-width="7" stroke-linejoin="round" stroke-linecap="round"';
const giot=(x,y,r)=>`<ellipse cx="${x}" cy="${y}" rx="${r}" ry="${r*1.25}" fill="#fff" ${N}/>`;
const white=`<rect width="512" height="512" rx="40" fill="#D9C6A5"/><path d="M256 92c28 0 26 52 52 58s60-34 82-12-14 56-4 80 62 22 60 52-52 20-66 44 28 62 4 82-52-22-78-10-20 58-52 58-28-46-56-54-58 30-80 6 20-52 8-78-60-16-58-48 50-20 62-44-26-58-2-80 52 18 78 6 22-60 50-60z" fill="#fff" ${N}/><path d="M176 214c10-26 32-42 60-46" fill="none" stroke="#dfe9f0" stroke-width="16" stroke-linecap="round"/>${giot(92,104,16)}${giot(424,92,13)}${giot(434,420,17)}${giot(86,424,12)}`;
const but=(x,g,m,d)=>`<g transform="translate(${x} 256) rotate(${g})"><path d="M-34-150h68v230l-34 84-34-84z" fill="${m}" ${N}/><path d="M-34 80h68l-34 84z" fill="#F6D9A8" ${N}/><path d="M-13 132h26l-13 32z" fill="${d}" ${N}/><path d="M-11-120v190M12-120v190" stroke="rgba(74,52,38,.35)" stroke-width="5" fill="none"/><path d="M-34-150v-26q0-22 34-22t34 22v26z" fill="#F49BB0" ${N}/><path d="M-34-150h68v26h-68z" fill="#D7DDE3" ${N}/></g>`;
const pencil=`<rect width="512" height="512" rx="40" fill="#FDF1DE"/>${but(180,16,'#F7C531','#4a3426')}${but(334,-14,'#3E8FD0','#3E8FD0')}`;
for(const [n,s] of Object.entries({white,pencil})){await p.setContent(`<body style="margin:0;background:transparent"><svg width="512" height="512">${s}</svg>`);await p.screenshot({path:`${__dirname}/${n}.png`,omitBackground:true});}
await b.close();})();
