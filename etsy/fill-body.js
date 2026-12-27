const sleep=ms=>new Promise(r=>setTimeout(r,ms)); const log=[];
const B=await new Promise((res,rej)=>{const q=indexedDB.open('ccx',1); q.onsuccess=()=>{const g=q.result.transaction('k').objectStore('k').get('B'); g.onsuccess=()=>res(JSON.parse(g.result)); g.onerror=rej;}; q.onerror=rej;});
const P=B[SLUG]; const u8=b=>{const s=atob(b); const a=new Uint8Array(s.length); for(let i=0;i<s.length;i++)a[i]=s.charCodeAt(i); return a;};
const XL='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet';
function crc32(a){let c,t=window._ct||(window._ct=[...Array(256)].map((_,n)=>{c=n;for(let k=0;k<8;k++)c=c&1?0xEDB88320^(c>>>1):c>>>1;return c>>>0;}));let x=0xFFFFFFFF;for(let i=0;i<a.length;i++)x=t[(x^a[i])&255]^(x>>>8);return (x^0xFFFFFFFF)>>>0;}
function zip(files){const enc=new TextEncoder();const parts=[],cen=[];let off=0;for(const f of files){const n=enc.encode(f.name),d=f.data,c=crc32(d);const h=new DataView(new ArrayBuffer(30));h.setUint32(0,0x04034b50,true);h.setUint16(4,20,true);h.setUint16(8,0,true);h.setUint32(14,c,true);h.setUint32(18,d.length,true);h.setUint32(22,d.length,true);h.setUint16(26,n.length,true);parts.push(new Uint8Array(h.buffer),n,d);const ch=new DataView(new ArrayBuffer(46));ch.setUint32(0,0x02014b50,true);ch.setUint16(4,20,true);ch.setUint16(6,20,true);ch.setUint32(16,c,true);ch.setUint32(20,d.length,true);ch.setUint32(24,d.length,true);ch.setUint16(28,n.length,true);ch.setUint32(42,off,true);cen.push(new Uint8Array(ch.buffer),n);off+=30+n.length+d.length;}const cs=cen.reduce((s,x)=>s+x.length,0);const e=new DataView(new ArrayBuffer(22));e.setUint32(0,0x06054b50,true);e.setUint16(8,files.length,true);e.setUint16(10,files.length,true);e.setUint32(12,cs,true);e.setUint32(16,off,true);return new Blob([...parts,...cen,new Uint8Array(e.buffer)],{type:'application/zip'});}
// digital files
let fileObjs=S.files.map(n=>{const f=P.files.find(x=>x.name===n); if(!f) throw new Error('missing '+n); return {name:n,data:u8(f.b)};});
let upl = S.zip ? [new File([zip(fileObjs)],S.zip,{type:'application/zip'})] : fileObjs.map(f=>new File([f.data],f.name,{type:XL}));
const ctx=i=>{let p=i; for(let k=0;k<4;k++) p=p.parentElement; return p.innerText;};
await sleep(3000);
{const da=[...document.querySelectorAll('button')].filter(b=>b.innerText.trim()==='Delete all'); if(da.length){da[0].click(); await sleep(1200); const d2=[...document.querySelectorAll('[role=dialog] button, button')].filter(b=>b.innerText.trim()==='Delete all'); d2[d2.length-1].click(); await sleep(1500);}}
{const fi=[...document.querySelectorAll('input[type=file]')].find(i=>ctx(i).includes('Digital files')); let p=fi; for(let k=0;k<4;k++) p=p.parentElement; const rm=[...p.querySelectorAll('button')].filter(b=>/remove|delete/i.test(b.getAttribute('aria-label')||'')); log.push('rm '+rm.map(b=>b.getAttribute('aria-label')).join('|')); for(const b of rm){b.click(); await sleep(500);}} const fin=[...document.querySelectorAll('input[type=file]')].find(i=>ctx(i).includes('Digital files'));
let dt=new DataTransfer(); upl.forEach(f=>dt.items.add(f)); fin.files=dt.files; fin.dispatchEvent(new Event('change',{bubbles:true})); log.push('files '+upl.map(f=>f.name+':'+f.size).join(','));
// photos
const blobs=[]; for(const k of [S.img,'how']){ blobs.push(new File([await fetch('https://raw.githubusercontent.com/nickcuccio/cuccioandco-site/claude/media-etsy-jan/etsy/'+k+'.jpg').then(r=>r.blob())],k+'.jpg',{type:'image/jpeg'})); }
const pin=[...document.querySelectorAll('input[type=file]')].find(i=>/photos/.test(ctx(i))); dt=new DataTransfer(); blobs.forEach(f=>dt.items.add(f)); pin.files=dt.files; pin.dispatchEvent(new Event('change',{bubbles:true})); log.push('photos '+blobs.map(b=>b.size).join(','));
// text
const setv=(el,v)=>{const pr=el.tagName==='TEXTAREA'?HTMLTextAreaElement.prototype:HTMLInputElement.prototype; Object.getOwnPropertyDescriptor(pr,'value').set.call(el,v); el.dispatchEvent(new Event('input',{bubbles:true})); el.dispatchEvent(new Event('change',{bubbles:true})); el.dispatchEvent(new Event('blur',{bubbles:true}));};
setv(document.querySelector('textarea[name=title]'),S.title);
const D="Buy small. Made by an independent creator in New Jersey, not a big app. Pay once, keep it. Let's work together to get back at big business.\n\n"+S.desc+"\n\nHOW IT WORKS\n1. Download right after you pay\n2. Type in the yellow cells\n3. The math is done for you\n\nWorks in Excel"+(S.gs?" and Google Sheets":"")+". This is a digital download (.xlsx"+(S.zip?" files in one .zip":"")+"). Nothing is shipped.\n\nEN ESPAÑOL\n"+S.es+"\n\nQuestions? Message me here on Etsy.\nNick, Cuccio & Co.";
setv(document.querySelector('textarea[name=description]'),D);
setv(document.querySelector('input[name="variations.configuration.price"]'),S.price);
const cur=()=>[...document.querySelectorAll('button[aria-label^="Delete tag"]')];
for(let g=0;g<30;g++){ const b=cur().find(b=>!S.tags.includes(b.getAttribute('aria-label').slice(11))); if(!b) break; b.click(); await sleep(400);}
const ti=document.getElementById('listing-tags-input');
for(const t of S.tags){ if(cur().some(b=>b.getAttribute('aria-label').slice(11)===t)) continue; setv(ti,t); await sleep(150); const ab=[...document.querySelectorAll('button')].filter(b=>b.innerText.trim()==='Add'); const y=ti.getBoundingClientRect().y; ab.sort((a,b)=>Math.abs(a.getBoundingClientRect().y-y)-Math.abs(b.getBoundingClientRect().y-y))[0].click(); await sleep(250);}
await sleep(4000);
const bar=(document.body.innerText.match(/You changed:[^\n]*/)||[''])[0]; if(cur().length!==13||!/Photos/.test(bar)||!/Digital files/.test(bar)||!/Description/.test(bar)||!/Title/.test(bar)) throw new Error('CHECK FAIL tags='+cur().length+' '+bar+' | '+log.join(' ; '));
log.push('tags '+cur().length, 'title '+document.querySelector('textarea[name=title]').value.slice(0,40), 'price '+document.querySelector('input[name="variations.configuration.price"]').value);
log
