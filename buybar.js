/* buybar.js: sticky "buy now" bar. Shows after the first screen, hides while
   the page's own prices are on screen, closes for the visit with ×.
   Offer text lives in OFFER() below. One script tag per page:
   <script src="/buybar.js" defer></script> */
(function(){
  var d=document,w=window;
  try{if(sessionStorage.getItem('bb-x'))return}catch(e){}
  function es(){return (d.documentElement.lang||'').slice(0,2)==='es'}
  var HIDE='#which,.which,.bif,footer';
  function OFFER(){
    /* Homepage sells the custom service (price also in buildit.js and scripts/build_custom_sheet.py); other pages sell templates */
    if(/^\/(index\.html)?$/.test(location.pathname))return es()?
      {id:'custom-sheet',name:'Lo hacemos por usted.',price:'Desde $79',sub:'Una hoja a la medida. Precio por correo en 2 días hábiles.',cta:'Pedir Mi Precio',href:'/es/hoja-de-excel-a-la-medida#request'}:
      {id:'custom-sheet',name:"We'll build it for you.",price:'From $79',sub:'A custom spreadsheet. Price by email in 2 business days.',cta:'Get My Price',href:'/custom-spreadsheet#request'};
    var s27=Date.now()<Date.parse('2027-01-01T05:00:00Z');
    if(s27)return es()?
      {id:'start-2027',name:'Paquete Empiece 2027',price:'4 plantillas por $29',sub:'$64 por separado. Hasta el 31 de dic. Hecho por un creador independiente.',cta:'Comprar el paquete',href:'https://cuccio.gumroad.com/l/start-2027'}:
      {id:'start-2027',name:'Start 2027 Bundle',price:'4 templates for $29',sub:'$64 apart. Ends Dec 31. Made by an independent creator.',cta:'Get the Bundle',href:'https://cuccio.gumroad.com/l/start-2027'};
    return es()?
      {id:'money-kit',name:'Kit de Dinero',price:'$29',sub:'Pague una vez, es suyo. Hecho por un creador independiente, no una gran app.',cta:'Comprar el Kit',href:'https://cuccio.gumroad.com/l/money-kit'}:
      {id:'money-kit',name:'Business Money Kit',price:'$29',sub:'Pay once, keep it. Made by an independent creator, not a big app.',cta:'Get the Kit',href:'https://cuccio.gumroad.com/l/money-kit'}}
  var css='.bbar{position:fixed;z-index:9990;left:50%;bottom:14px;transform:translate(-50%,140%);width:min(760px,calc(100vw - 24px));display:flex;align-items:center;gap:14px;padding:10px 10px 10px 18px;background:#0d3f29;color:#f3f7f4;border-radius:999px;box-shadow:0 10px 30px rgba(13,63,41,.3);transition:transform .3s ease;font-family:inherit}#cfab{transition:bottom .3s ease}.bbar.on{transform:translate(-50%,0)}.bb-t{margin:0;flex:1;min-width:0;font-size:15px;line-height:1.3}.bb-t b{font-family:Georgia,"Times New Roman",serif;color:#fff}.bb-p{color:#ffd84d;font-weight:700;margin-left:6px}.bb-s{display:block;font-size:13px;color:#b9cdc1;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}.bb-b{flex:none;background:#c8102e;color:#fff!important;font-weight:700;text-decoration:none;border-radius:999px;padding:12px 22px;min-height:44px;box-sizing:border-box;display:inline-flex;align-items:center;border:0}.bb-b:hover{background:#9e0c24}.bb-x{flex:none;width:32px;height:32px;border:0;border-radius:50%;background:transparent;color:#b9cdc1;font-size:20px;line-height:1;cursor:pointer}.bb-x:hover{color:#fff;background:rgba(255,255,255,.1)}body.bb-on{padding-bottom:var(--bbh,84px)}body.bb-on #ccAbtn,body.bb-on #cfab{bottom:calc(var(--bbh,84px) + 12px)}body.bb-on #ccA{bottom:calc(var(--bbh,84px) + 70px)}@media(max-width:600px){.bbar{bottom:0;border-radius:16px 16px 0 0;width:100vw;padding:10px 6px calc(10px + env(safe-area-inset-bottom,0px)) 14px;gap:8px}.bb-s{display:none}.bb-t{font-size:14px}.bb-p{display:block;margin:0}.bb-b{padding:10px 16px}}@media(prefers-reduced-motion:reduce){.bbar{transition:none}}';
  var st=d.createElement('style');st.textContent=css;d.head.appendChild(st);
  var closed=0,stop=function(){};
  var bar=d.createElement('div');bar.className='bbar';bar.setAttribute('role','region');
  function paint(){var o=OFFER(),e=es();
    bar.setAttribute('aria-label',e?'Oferta':'Offer');
    bar.innerHTML='<p class="bb-t"><b>'+o.name+'</b> <span class="bb-p">'+o.price+'</span><span class="bb-s">'+o.sub+'</span></p>'+
      '<a class="bb-b" href="'+o.href+'" rel="noopener">'+o.cta+'</a>'+
      '<button class="bb-x" type="button" aria-label="'+(e?'Cerrar':'Close')+'">×</button>';
    bar.querySelector('.bb-x').onclick=function(){closed=1;stop();bar.classList.remove('on');d.body.classList.remove('bb-on');try{sessionStorage.setItem('bb-x','1')}catch(e){}setTimeout(function(){bar.remove()},300)};
    bar.querySelector('.bb-b').onclick=function(){try{w.gtag&&gtag('event','buybar_click',{offer:o.id,page:location.pathname})}catch(e){}};
  }
  function start(){
    paint();d.body.appendChild(bar);
    var mo=new MutationObserver(function(){paint();tick()});mo.observe(d.documentElement,{attributes:true,attributeFilter:['lang']});
    var hide=0,io,timer,hs=d.querySelectorAll(HIDE);
    if(hs.length&&w.IntersectionObserver){var vis=new Set();io=new IntersectionObserver(function(es){es.forEach(function(x){x.isIntersecting?vis.add(x.target):vis.delete(x.target)});hide=vis.size;tick()});hs.forEach(function(h){io.observe(h)})}
    function tick(){if(closed)return;var ok=1;try{ok=!!localStorage.getItem('cc-consent')}catch(e){}var on=ok&&!hide&&w.scrollY>w.innerHeight*0.7&&(w.innerHeight+w.scrollY)<d.documentElement.scrollHeight-260;
      [].forEach.call(d.querySelectorAll('.obar,.mbar'),function(ob){var cs=getComputedStyle(ob);if(cs.display!=='none'&&cs.position==='fixed')on=false});
      if(on)d.body.style.setProperty('--bbh',bar.offsetHeight+(parseFloat(getComputedStyle(bar).bottom)||0)+'px'); // text wraps in Spanish, so measure
      bar.classList.toggle('on',on);d.body.classList.toggle('bb-on',on)}
    w.addEventListener('scroll',tick,{passive:true});w.addEventListener('resize',tick);tick();timer=setInterval(tick,1500);
    stop=function(){clearInterval(timer);w.removeEventListener('scroll',tick);w.removeEventListener('resize',tick);mo.disconnect();if(io)io.disconnect()};
  }
  d.readyState==='loading'?d.addEventListener('DOMContentLoaded',start):start();
})();
