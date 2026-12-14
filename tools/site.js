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
