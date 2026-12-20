
(function(){
var rm=window.matchMedia('(prefers-reduced-motion: reduce)').matches;
// intro: once per session, skippable, removed from DOM
var intro=document.getElementById('intro');
if(intro){
  var seen=false;try{seen=sessionStorage.getItem('gccIntro')==='1'}catch(e){}
  if(seen||rm){intro.remove();}
  else{
    try{sessionStorage.setItem('gccIntro','1')}catch(e){}
    var done=false;
    var end=function(){if(done)return;done=true;intro.classList.add('out');setTimeout(function(){intro.remove()},600)};
    setTimeout(end,1150);
    intro.addEventListener('click',end);
    window.addEventListener('keydown',end,{once:true});
    setTimeout(function(){if(intro.parentNode)intro.remove()},2600);
  }
}
// nav
var nav=document.querySelector('.nav');
var onScroll=function(){nav.classList.toggle('solid',window.scrollY>30)};
onScroll();window.addEventListener('scroll',onScroll,{passive:true});
var burger=document.querySelector('.burger'),links=document.querySelector('.links');
if(burger){burger.addEventListener('click',function(){var o=links.classList.toggle('open');burger.setAttribute('aria-expanded',o)})}
// bubbles
var bb=document.querySelector('.bubbles');
if(bb&&!rm){for(var i=0;i<14;i++){var s=document.createElement('i');var z=8+Math.random()*34;s.style.width=s.style.height=z+'px';s.style.left=Math.random()*100+'%';s.style.animationDuration=(9+Math.random()*10)+'s';s.style.animationDelay=(-Math.random()*14)+'s';bb.appendChild(s)}}
// reveal
var rvs=document.querySelectorAll('.rv');
if('IntersectionObserver' in window&&!rm){var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}})},{threshold:.12,rootMargin:'0px 0px -40px 0px'});rvs.forEach(function(el){io.observe(el)})}
else rvs.forEach(function(el){el.classList.add('in')});
// counters
var cs=document.querySelectorAll('[data-count]');
var run=function(el){var t=parseFloat(el.dataset.count),dec=(el.dataset.count.split('.')[1]||'').length,st=performance.now(),dur=1400;
 var tick=function(n){var p=Math.min(1,(n-st)/dur),e=1-Math.pow(1-p,3);el.textContent=(t*e).toFixed(dec)+(el.dataset.suffix||'');if(p<1)requestAnimationFrame(tick)};
 if(rm){el.textContent=t.toFixed(dec)+(el.dataset.suffix||'');return}requestAnimationFrame(tick)};
if('IntersectionObserver' in window){var co=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){run(e.target);co.unobserve(e.target)}})},{threshold:.4});cs.forEach(function(el){co.observe(el)})}else cs.forEach(run);
// before/after
document.querySelectorAll('.ba').forEach(function(ba){
  var set=function(p){p=Math.max(0,Math.min(100,p));ba.style.setProperty('--p',p+'%');var r=ba.querySelector('input');if(r)r.value=p};
  var fromX=function(x){var b=ba.getBoundingClientRect();set((x-b.left)/b.width*100)};
  var drag=false;
  ba.addEventListener('pointerdown',function(e){drag=true;fromX(e.clientX);try{ba.setPointerCapture(e.pointerId)}catch(_){}});
  ba.addEventListener('pointermove',function(e){if(drag)fromX(e.clientX)});
  ba.addEventListener('pointerup',function(){drag=false});ba.addEventListener('pointercancel',function(){drag=false});
  var inp=ba.querySelector('input');if(inp)inp.addEventListener('input',function(){set(+inp.value)});
  var box=ba.closest('.ba-box')||document;
  box.querySelectorAll('[data-ba]').forEach(function(b){b.addEventListener('click',function(){var v=+b.dataset.ba;
    if(rm){set(v);return}
    var start=parseFloat(ba.style.getPropertyValue('--p'))||50,st=performance.now();
    var an=function(n){var p=Math.min(1,(n-st)/700),e=1-Math.pow(1-p,3);set(start+(v-start)*e);if(p<1)requestAnimationFrame(an)};requestAnimationFrame(an)})});
  set(50);
  if(!rm&&'IntersectionObserver' in window){var bo=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){bo.disconnect();var st=performance.now();var an=function(n){var p=Math.min(1,(n-st)/1600);set(50+32*Math.sin(p*Math.PI*2)*(1-p));if(p<1)requestAnimationFrame(an)};requestAnimationFrame(an)}})},{threshold:.5});bo.observe(ba)}
});
// lightbox
var gal=[].slice.call(document.querySelectorAll('.gal button'));
var lb=document.getElementById('lb');
if(gal.length&&lb){var idx=0,img=lb.querySelector('img');
 var show=function(i){idx=(i+gal.length)%gal.length;var b=gal[idx];img.src=b.dataset.full;img.alt=b.querySelector('img').alt};
 var open=function(i){show(i);lb.classList.add('open');document.body.style.overflow='hidden'};
 var close=function(){lb.classList.remove('open');document.body.style.overflow=''};
 gal.forEach(function(b,i){b.addEventListener('click',function(){open(i)})});
 lb.querySelector('.x').addEventListener('click',close);
 lb.querySelector('.pv').addEventListener('click',function(){show(idx-1)});
 lb.querySelector('.nx').addEventListener('click',function(){show(idx+1)});
 lb.addEventListener('click',function(e){if(e.target===lb)close()});
 document.addEventListener('keydown',function(e){if(!lb.classList.contains('open'))return;if(e.key==='Escape')close();if(e.key==='ArrowLeft')show(idx-1);if(e.key==='ArrowRight')show(idx+1)});
}
// ticket builder (preview only)
var tb=document.getElementById('ticket');
if(tb){var picked=[];
 var upd=function(){var nm=(document.getElementById('t-name')||{}).value||'';var note=(document.getElementById('t-note')||{}).value||'';
  var s='Gulf Coast Carpet and Upholstery Cleaning\nService request'+(nm?' for '+nm.trim():'')+'\n';
  s+=picked.length?'Services: '+picked.join(', ')+'\n':'Services: choose one or more above\n';
  if(note.trim())s+='Notes: '+note.trim()+'\n';
  s+='Call (239) 482-6663 to schedule.';tb.textContent=s};
 document.querySelectorAll('.svc-pick button').forEach(function(b){b.addEventListener('click',function(){var on=b.getAttribute('aria-pressed')==='true';b.setAttribute('aria-pressed',!on);var n=b.textContent.trim();if(on)picked=picked.filter(function(x){return x!==n});else picked.push(n);upd()})});
 ['t-name','t-note'].forEach(function(id){var el=document.getElementById(id);if(el)el.addEventListener('input',upd)});
 var cp=document.getElementById('t-copy');if(cp)cp.addEventListener('click',function(){var txt=tb.textContent;var ok=function(){cp.textContent='Copied';setTimeout(function(){cp.textContent='Copy request'},1600)};if(navigator.clipboard)navigator.clipboard.writeText(txt).then(ok,ok);else ok()});
 upd();
}
// pill
var pill=document.querySelector('.pill');if(pill){var pb=pill.querySelector('button');pb.addEventListener('click',function(){pill.remove()})}
})();
