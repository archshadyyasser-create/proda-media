const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1350}});
for(const k of process.argv.slice(2)){await p.goto('file://'+process.cwd()+'/'+k+'.html');await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(250);
const r=await p.evaluate(()=>{const out=[];const els=[...document.querySelectorAll('.kicker,h1,h2,.step b,.step span,.num,.card b,.card span,.card img,.big,.line,.wa,.web,.note,.logo img,.hero')];
const R=els.map(e=>[e,e.getBoundingClientRect()]);
for(const [e,r] of R){if(r.right>1080-30||r.left<30||r.bottom>1350||r.top<30)if(!e.classList.contains('hero'))out.push('edge:'+(e.className||e.tagName)+JSON.stringify([r.left,r.top,r.right,r.bottom].map(Math.round)));}
for(let i=0;i<R.length;i++)for(let j=i+1;j<R.length;j++){const [ea,a]=R[i],[ec,c]=R[j];if(ea.contains(ec)||ec.contains(ea))continue;
if(ea.classList.contains('hero')&&ec.classList.contains('note')||ec.classList.contains('hero')&&ea.classList.contains('note'))continue;
if(a.left<c.right-1&&c.left<a.right-1&&a.top<c.bottom-1&&c.top<a.bottom-1)out.push('overlap:'+(ea.className||ea.tagName)+':'+ea.textContent.slice(0,15)+' / '+(ec.className||ec.tagName)+':'+ec.textContent.slice(0,15));}
return out;});console.log(k,JSON.stringify(r));
await p.screenshot({path:k+'.jpg',type:'jpeg',quality:93});}
await b.close();})();
