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

// price calculator: real ACEE prices (interior + exterior = the two added together)
var form=document.querySelector('.acee-calc-form');
if(form){
  var P={
    sonic:{name:'Sonic Detail',int:{std:150,xl:150},ext:{std:100,xl:100},full:{std:250,xl:250},
      time:{int:'About 1 hour',ext:'',full:'About 2 to 3 hours'},
      inc:{int:['Wipe-down of dash, door panels, cup holders and console','Thorough vacuum of seats, carpets and mats','Leather seat cleaning (if applicable)','Interior glass cleaned'],
           ext:['Complete hand wash','Bug removal (best effort)','Wheels, tires and wheel wells cleaned','Exterior glass cleaned']},
      has:[]},
    deluxe:{name:'Deluxe Detail',int:{std:235,xl:275},ext:{std:200,xl:200},full:{std:435,xl:475},
      time:{int:'About 2 to 3 hours',ext:'About 2 to 3 hours',full:'About 2 to 3 hours'},
      inc:{int:['Full wipe-down and detail of all plastics and vinyl','Dash, door panels, cup holders and console','Door jambs','Upholstery and carpet shampoo + stain removal','Leather cleaning and conditioning','Interior glass cleaned','Full interior UV protection'],
           ext:['Wheels, tires and wheel wells','Door jamb detail','Complete wash','Clay bar / paint decontamination','Bug, tar and tree sap removal','Gas cap degrease and detail','Exterior paint protection','Glass detail and protection']},
      has:{int:['stain'],ext:[]}},
    signature:{name:'ACEE Signature',int:{std:425,xl:475},ext:{std:425,xl:625},full:{std:850,xl:1100},
      time:{int:'About 4 to 6 hours',ext:'About 4 to 6 hours',full:'About 4 to 6 hours'},
      inc:{int:['Full wipe-down and detail of all plastics and vinyl','Full steam cleaning and extraction','Upholstery and carpet shampoo + stain removal','Headliner cleaning','Ozone odor treatment','Leather cleaning and conditioning','Door jambs, interior glass and UV protection'],
           ext:['Everything in the Deluxe exterior','Engine bay cleaning','Black trim restoration','Headlight restoration','Gloss enhancement (light surface defects)','1 year ceramic coating']},
      has:{int:['stain'],ext:['engine','trim','headlight','ceramic']}}
  };
  var XN={pet:'pet hair removal',stain:'shampoo + stain removal',engine:'engine bay cleaning',headlight:'headlight restoration',trim:'black trim restoration',ceramic:'ceramic coating'};
  var $=function(id){return document.getElementById(id)};
  function val(n){var x=form.querySelector('input[name="'+n+'"]:checked');return x?x.value:null;}
  function upd(){
    var k=val('pkg'),c=val('cov'),s=val('size'),pk=P[k],v=pk[c][s];
    var flat=pk[c].std===pk[c].xl;
    form.querySelector('.acee-calc-size').classList.toggle('is-flat',flat);
    $('calc-size-hint').textContent=flat?'Same price for every vehicle.':'XL means full-size SUVs like a Tahoe, Yukon or Expedition, every pickup truck (a Tacoma or Ranger too), minivans and vans. Not sure? Text us your make and model.';
    $('calc-price').textContent='$'+v.toLocaleString('en-US');
    var cov={int:'interior',ext:'exterior',full:'interior + exterior'}[c];
    var veh=flat?'all vehicles':(s==='xl'?'XL vehicle':'standard vehicle');
    $('calc-note').textContent=pk.name+', '+cov+', '+veh;
    var tm=pk.time[c];$('calc-time').hidden=!tm;$('calc-time').textContent=tm?tm+(flat||s==='std'?'':', a bit longer for XL'):'';
    var parts=c==='full'?['int','ext']:[c],inc=[],has=[];
    parts.forEach(function(p){inc=inc.concat(pk.inc[p]);has=has.concat((pk.has[p])||[]);});
    $('calc-inc').innerHTML=inc.map(function(t){return '<li>'+t+'</li>'}).join('');
    var picked=[],incl=[];
    form.querySelectorAll('.acee-calc-extras label').forEach(function(l){
      var x=l.getAttribute('data-x'),cb=l.querySelector('input'),inside=has.indexOf(x)>-1;
      l.classList.toggle('is-included',inside);cb.disabled=inside;
      var sm=l.querySelector('small');if(inside&&!sm){sm=document.createElement('small');sm.textContent='Included';l.querySelector('span').appendChild(sm);}if(!inside&&sm)sm.remove();
      if(inside)incl.push(XN[x]);else if(cb.checked)picked.push(XN[x]);
    });
    var en=$('calc-extra-note');
    if(picked.length){en.hidden=false;en.textContent='Plus '+picked.join(', ')+'. We price these after a quick look at the vehicle, before any work starts.';}else{en.hidden=true;}
    var msg='Hi ACEE! I would like a quote: '+pk.name+' ('+cov+'), '+veh+', starting at $'+v.toLocaleString('en-US')+(picked.length?'. Extras: '+picked.join(', '):'')+'. My vehicle is: ';
    $('calc-text').href='sms:+19705458595?&body='+encodeURIComponent(msg);
  }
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
