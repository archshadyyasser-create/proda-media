const { chromium } = require('playwright');const path=require('path');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1350},deviceScaleFactor:1});
await p.goto('file://'+path.join(__dirname,'post.html'));await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(300);
const r=await p.evaluate(()=>{const els=[...document.querySelectorAll('.tag,h1,.sub,.en,.row b,.note,.foot .c,.foot img')];const bx=els.map(e=>{const r=e.getBoundingClientRect();return [e.className||e.tagName,r.left|0,r.top|0,r.right|0,r.bottom|0]});return bx});
console.log(JSON.stringify(r));await p.screenshot({path:path.join(__dirname,'../../shops2026/feed/PRODA_Ramadan_Kiosk_0108.jpg'),type:'jpeg',quality:92});await b.close();})();
