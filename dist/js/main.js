(function(){
document.querySelectorAll('button[data-radix-collection-item]').forEach(function(b){
  var item=b.closest('[data-orientation="vertical"][data-state]'); var h3=b.parentElement; var panel=h3&&h3.nextElementSibling;
  if(!panel||!panel.classList.contains('acee-acc-panel'))return; panel.style.color=getComputedStyle(b).color;
  b.addEventListener('click',function(){var open=b.getAttribute('aria-expanded')==='true';var s=open?'closed':'open';
    b.setAttribute('aria-expanded',String(!open));[b,h3,item].forEach(function(e){e&&e.setAttribute('data-state',s)});panel.hidden=open;});
});
document.querySelectorAll('.acee-dd').forEach(function(d){
  var b=d.querySelector('button'),m=d.querySelector('.acee-dd-menu');
  b.addEventListener('click',function(e){e.stopPropagation();var o=!m.hidden;document.querySelectorAll('.acee-dd-menu').forEach(function(x){x.hidden=true});m.hidden=o;b.setAttribute('aria-expanded',String(!o));b.setAttribute('data-state',o?'closed':'open');});
});
document.addEventListener('click',function(){document.querySelectorAll('.acee-dd-menu').forEach(function(x){x.hidden=true})});
var t=document.querySelector('button[aria-label="Toggle menu"]'),mm=document.querySelector('.acee-mobile');
if(t&&mm)t.addEventListener('click',function(){mm.hidden=!mm.hidden;});
})();

/* ===== Modern layer widgets ===== */
(function(){
var reduce=window.matchMedia&&window.matchMedia('(prefers-reduced-motion: reduce)').matches;
// nav shadow on scroll
var nav=document.querySelector('nav.fixed');
function onScroll(){if(nav)nav.classList.toggle('is-scrolled',window.scrollY>10);}
window.addEventListener('scroll',onScroll,{passive:true});onScroll();

// scroll reveal for section content
if(!reduce&&'IntersectionObserver' in window){
  var targets=document.querySelectorAll('main section h2, main section .bg-card, main section .grid > *, .acee-stat, .acee-calc, .acee-area');
  var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('is-in');io.unobserve(e.target);}});},{rootMargin:'0px 0px -8% 0px'});
  targets.forEach(function(t){if(t.getBoundingClientRect().top>window.innerHeight){t.classList.add('acee-reveal');io.observe(t);}});
  // safety net: never leave content hidden (full-page screenshots, crawlers, fast jumps)
  var showAll=function(){document.querySelectorAll('.acee-reveal:not(.is-in)').forEach(function(t){t.classList.add('is-in');});};
  window.addEventListener('load',function(){setTimeout(showAll,2500);});
  window.addEventListener('beforeprint',showAll);
}

// animated counters
var nums=document.querySelectorAll('.acee-stat-num[data-count]');
if(nums.length&&'IntersectionObserver' in window&&!reduce){
  var co=new IntersectionObserver(function(es){es.forEach(function(e){if(!e.isIntersecting)return;co.unobserve(e.target);
    var el=e.target,end=parseFloat(el.dataset.count),dec=+(el.dataset.decimals||0),suf=el.dataset.suffix||'',t0=null;
    function step(ts){if(!t0)t0=ts;var p=Math.min(1,(ts-t0)/1200),v=end*(1-Math.pow(1-p,3));el.textContent=v.toFixed(dec)+suf;if(p<1)requestAnimationFrame(step);}
    requestAnimationFrame(step);});},{threshold:.6});
  nums.forEach(function(n){co.observe(n);});
}

// price calculator (prices match the live package tables)
var form=document.querySelector('.acee-calc-form');
if(form){
  var P={sonic:{int:{std:150,xl:150},full:{std:250,xl:250},name:'Sonic Detail'},
         deluxe:{int:{std:235,xl:275},full:{std:435,xl:475},name:'Deluxe Detail'},
         signature:{int:{std:425,xl:475},full:{std:850,xl:1100},name:'ACEE Signature'}};
  var price=document.getElementById('calc-price'),note=document.getElementById('calc-note');
  function val(n){var x=form.querySelector('input[name="'+n+'"]:checked');return x?x.value:null;}
  function upd(){var k=val('pkg'),c=val('cov'),s=val('size'),pk=P[k];var v=pk[c][s];
    price.textContent='$'+v.toLocaleString('en-US');
    note.textContent=pk.name+', '+(c==='int'?'interior only':'interior + exterior')+(k==='sonic'?', all vehicles':(s==='xl'?', XL / large vehicle':', sedan / small SUV'));}
  form.addEventListener('change',upd);upd();
  var pre=({'/packages/sonic-detail':'sonic','/packages/deluxe-detail':'deluxe','/packages/acee-signature':'signature'})[location.pathname.replace(/\/$/,'')]; if(pre){var r=form.querySelector('input[name="pkg"][value="'+pre+'"]');if(r){r.checked=true;upd();}}
}

// "Do we come to you?" town checker
var inp=document.getElementById('area-input'),out=document.getElementById('area-result');
if(inp&&out){
  var pages={'windsor':'/service-area/windsor','fort collins':'/service-area/fort-collins','loveland':'/service-area/loveland','greeley':'/service-area/greeley','timnath':'/service-area/timnath','severance':'/service-area/severance','wellington':'/service-area/wellington','johnstown':'/service-area/johnstown'};
  var also=['berthoud','laporte','la porte','milliken','evans','eaton','bellvue','garden city','pierce','nunn','lucerne','buckeye','carr','kersey','ault','mead','berthoud','masonville','livermore'];
  function esc(s){return s.replace(/[&<>"']/g,function(c){return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c];});}
  function check(){var q=inp.value.trim().toLowerCase().replace(/,?\s*(co|colorado)$/,'');
    if(!q){out.textContent='';return;}
    if(pages[q]){out.innerHTML='Yes! We come to '+esc(inp.value.trim())+'. <a href="'+pages[q]+'">See local pricing</a>';return;}
    if(also.indexOf(q)>-1){out.innerHTML='Yes, '+esc(inp.value.trim())+' is in our Larimer and Weld County service area. <a href="https://app.urable.com/virtual-shop/gcps4J2CbBRbtyAAWeKE" target="_blank" rel="noopener noreferrer">Book online</a>';return;}
    if(q.length>2) out.innerHTML='Not sure about that one. Call or text <a href="tel:+19705458595">(970) 545-8595</a> and we\'ll let you know.';}
  inp.addEventListener('input',check);inp.addEventListener('change',check);
}

// auto-scrolling reviews on the homepage "What Our Clients Say" block
var h=[].slice.call(document.querySelectorAll('h2')).filter(function(x){return /What Our Clients Say/.test(x.textContent);})[0];
if(h&&!reduce&&window.innerWidth>767){
  var sec=h.closest('section'),grid=null;
  sec.querySelectorAll('div').forEach(function(d){if(!grid&&d.children.length>=6)grid=d;});
  if(grid){var wrap=document.createElement('div');wrap.className='acee-marquee';var track=document.createElement('div');track.className='acee-marquee-track';
    [].slice.call(grid.children).forEach(function(c){track.appendChild(c);});
    [].slice.call(track.children).forEach(function(c){var k=c.cloneNode(true);k.setAttribute('aria-hidden','true');track.appendChild(k);});
    wrap.appendChild(track);grid.parentNode.replaceChild(wrap,grid);}
}
})();

// before/after sliders
(function(){
  document.querySelectorAll('[data-ba]').forEach(function(box){
    var r=box.querySelector('.acee-ba-range'); if(!r) return;
    var set=function(v){box.style.setProperty('--pos',v+'%');};
    r.addEventListener('input',function(){set(r.value);}); set(r.value);
  });
})();
