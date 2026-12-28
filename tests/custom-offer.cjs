// Homepage -> custom spreadsheet request, in a real browser. Every request is intercepted:
// nothing reaches the live form, analytics or any outside site.
const {chromium}=require('playwright');
const fs=require('node:fs'), assert=require('node:assert/strict');
const API='ovel.cuccio-nicholas.workers.dev', WORDS='My cake orders and what each one costs me';
const TEXT={en:{h1:"We'll Build It for You.",cta:'Get My Price',path:'/custom-spreadsheet'},es:{h1:'Lo Hacemos por Usted.',cta:'Pedir Mi Precio',path:'/es/hoja-de-excel-a-la-medida'}};
(async()=>{
 const browser=await chromium.launch();
 async function open(lang,width,o={}){
  const ctx=await browser.newContext({viewport:{width,height:800},reducedMotion:'reduce',javaScriptEnabled:o.js!==false});
  const page=await ctx.newPage(), posts=[], errors=[], reply={status:200,down:false};
  page.on('pageerror',e=>errors.push(e.message));
  await ctx.route('**/*',async r=>{
   const u=new URL(r.request().url());
   if(u.hostname===API){
    if(r.request().method()==='POST')posts.push(r.request().postDataJSON());
    if(reply.down)return r.abort();
    return r.fulfill({status:reply.status,headers:{'access-control-allow-origin':'*','access-control-allow-headers':'*'},contentType:'application/json',body:'{"ok":true}'});
   }
   if(u.hostname!=='local.test')return r.abort();
   let f=u.pathname.slice(1)||'index.html'; if(!fs.existsSync(f)&&fs.existsSync(f+'.html'))f+='.html';
   if(!fs.existsSync(f)||!fs.statSync(f).isFile())return r.fulfill({status:404,body:''});
   return r.fulfill({contentType:f.endsWith('.js')?'application/javascript':f.endsWith('.html')?'text/html':f.endsWith('.css')?'text/css':undefined,body:fs.readFileSync(f)});
  });
  if(o.js!==false)await page.addInitScript(({lang,block})=>{
   localStorage.setItem('cc-consent','denied'); localStorage.setItem('lang',lang);
   const setItem=Storage.prototype.setItem;
   window.gtag=function(){window.dataLayer.push(arguments)}; // consent.js replaces this on the real site
   // keep a copy of everything handed to analytics, across page loads
   const log=[]; log.push=function(x){const a=JSON.parse(sessionStorage.getItem('t-ev')||'[]');a.push([].slice.call(x));setItem.call(sessionStorage,'t-ev',JSON.stringify(a));return Array.prototype.push.call(this,x)}; window.dataLayer=log;
   if(block)Storage.prototype.setItem=function(k,v){if(k==='cc-build')throw new Error('blocked');return setItem.call(this,k,v)};
  },{lang,block:!!o.block});
  await page.goto('https://local.test/');
  return {ctx,page,posts,errors,reply};
 }
 try{
  for(const lang of ['en','es'])for(const width of [1366,375]){
   const T=TEXT[lang], {ctx,page,posts,errors,reply}=await open(lang,width);
   assert.equal(await page.locator('h1').innerText(),T.h1);
   const box=page.locator('.hero form.bif'); await box.waitFor();
   assert.equal(await page.locator('.bif').count(),1,'one request box');
   assert.ok(await page.getByRole('form').count()>=1,'box has a name');
   const words=box.getByLabel(lang==='es'?'¿Qué hay que controlar?':'What do you want to track?').and(page.locator('textarea'));
   assert.equal(await words.count(),1,'field has a label');
   // order: the request box comes before the templates button, by eye on phones and by keyboard everywhere
   const [b,t]=await Promise.all([box.boundingBox(),page.locator('.hero .btns a').boundingBox()]);
   if(width<700)assert.ok(b.y+b.height<=t.y,'box above templates button');
   assert.equal(await page.evaluate(()=>document.documentElement.scrollWidth>innerWidth),false,'no sideways scroll');
   assert.equal(await page.locator('a[href*="money-plan"],a[href*="plan-de-dinero-personal"]').count(),0,'no Money Plan promo');
   assert.equal(await page.locator('.hero a[href*="gumroad"]').count(),0,'no template checkout in the hero');
   assert.ok(await page.locator('#branches a[href*="gumroad"]').count()>=5,'templates still sold below');
   for(const h of await page.locator('[data-cs]:visible').evaluateAll(a=>a.map(x=>x.getAttribute('href'))))assert.equal(h,T.path+'#request');
   // bottom bars
   await page.evaluate(()=>document.querySelector('#markets').scrollIntoView({behavior:'instant'})); await page.waitForTimeout(400);
   const bar=width<700?page.locator('.mbar .m1'):page.locator('.bbar.on .bb-b');
   assert.equal((await bar.innerText()).trim(),T.cta); assert.equal(await bar.getAttribute('href'),T.path+'#request');
   // keyboard: type, Tab to the button, Enter
   await words.fill(WORDS); await words.focus(); await page.keyboard.press('Tab');
   assert.equal(await page.evaluate(()=>document.activeElement.textContent),T.cta); await page.keyboard.press('Enter');
   await page.waitForURL('**'+T.path+'#request');
   assert.equal(await page.locator('#cq').inputValue(),WORDS,'words carried over');
   assert.ok(!page.url().includes('cake'),'words not in the address');
   // form: too short, bad email, too many, server error, offline, then sent
   const go=page.locator('#cgo'), err=()=>page.locator('#cerr').innerText();
   await page.locator('#cq').fill('short'); await go.click(); assert.ok(await err());
   await page.locator('#cq').fill(WORDS); await page.locator('#ce').fill('nope'); await go.click(); assert.ok(await err());
   assert.equal(posts.length,0,'nothing sent while invalid');
   await page.locator('#ce').fill('test@example.com');
   for(const s of [429,500,'down']){reply.down=s==='down';reply.status=s==='down'?200:s;await go.click();await page.waitForFunction(()=>!document.querySelector('#cgo').disabled&&document.querySelector('#cerr').textContent);assert.equal(await page.locator('#cq').inputValue(),WORDS,'words kept after '+s)}
   reply.down=false;reply.status=200;posts.length=0;
   await go.dblclick(); await page.locator('#cdone').waitFor();
   assert.equal(posts.length,1,'a double click sends once');
   const p=posts[0]; assert.match(p.message,/^\[Custom Sheet\] \[[^\]]+\] \[[^\]]+\] My cake orders/); assert.equal(p.email,'test@example.com'); assert.equal(p.lang,lang); assert.equal(p.website,'');
   assert.equal(await page.evaluate(()=>sessionStorage.getItem('cc-build')),null,'words cleared after sending');
   const ev=await page.evaluate(()=>sessionStorage.getItem('t-ev')||'[]');
   for(const n of ['build_box_view','build_box_click','custom_sheet_request'])assert.ok(ev.includes(n),n);
   assert.ok(!/cake|example\.com/.test(ev),'no typed words or email in analytics');
   assert.deepEqual(errors,[]); await ctx.close(); console.log('PASS request',lang,width);
  }
  // words typed in the box survive the menu link; each such click is counted by place
  {const {ctx,page}=await open('en',1366); await page.locator('#bifQ').fill(WORDS); await page.locator('nav .getst').click(); await page.waitForURL('**/custom-spreadsheet#request');
   assert.equal(await page.locator('#cq').inputValue(),WORDS); const ev=await page.evaluate(()=>sessionStorage.getItem('t-ev')); assert.ok(ev.includes('"place":"menu"')&&!ev.includes('cake')); await ctx.close(); console.log('PASS menu link')}
  // storage blocked: still reaches the form
  {const {ctx,page}=await open('en',375,{block:true}); await page.locator('#bifQ').fill(WORDS); await page.locator('.bif button').click(); await page.waitForURL('**/custom-spreadsheet#request'); await ctx.close(); console.log('PASS storage blocked')}
  // JavaScript off: a plain link to the form
  {const {ctx,page}=await open('en',375,{js:false}); assert.equal(await page.locator('#buildit a').getAttribute('href'),'/custom-spreadsheet#request'); assert.ok(await page.locator('#buildit a').isVisible()); await ctx.close(); console.log('PASS no JavaScript')}
 }finally{await browser.close()}
})().catch(e=>{console.error(e);process.exitCode=1});
