const slides=[
 {
  "title": "Proposições lógicas",
  "src": "assets/amostra-01-proposicoes-logicas.webp"
 },
 {
  "title": "Conectivos lógicos",
  "src": "assets/amostra-02-conectivos-logicos.webp"
 },
 {
  "title": "Tabela-verdade da condicional",
  "src": "assets/amostra-03-tabela-verdade-condicional.webp"
 },
 {
  "title": "Negação da condicional",
  "src": "assets/amostra-04-negacao-da-condicional.webp"
 },
 {
  "title": "Equivalência lógica",
  "src": "assets/amostra-05-equivalencia-da-condicional.webp"
 },
 {
  "title": "Leis de De Morgan",
  "src": "assets/amostra-06-leis-de-de-morgan.webp"
 },
 {
  "title": "Quantificadores",
  "src": "assets/amostra-07-negacao-de-quantificadores.webp"
 },
 {
  "title": "Argumentação lógica",
  "src": "assets/amostra-08-argumentos-validos.webp"
 },
 {
  "title": "Conjuntos e diagramas",
  "src": "assets/amostra-09-conjuntos-e-diagramas.webp"
 },
 {
  "title": "Princípio multiplicativo",
  "src": "assets/amostra-10-principio-multiplicativo.webp"
 }
];
const image=document.querySelector('#mapActiveImage');
const frame=document.querySelector('#mapViewportFrame');
const title=document.querySelector('#map-slider-topic');
const dots=[...document.querySelectorAll('.map-dot')];
const toggle=document.querySelector('#toggle-autoplay');
const dialog=document.querySelector('#map-dialog');
const zoomImage=document.querySelector('#zoom-image');
const motion=matchMedia('(prefers-reduced-motion: reduce)');
let active=0,playing=!motion.matches,visible=false,timer=null,hovering=false,focused=false,returnFocus=null;
function playback(){
 clearInterval(timer);timer=null;
 toggle.textContent=playing?'Pausar carrossel':'Reproduzir carrossel';
 toggle.setAttribute('aria-pressed',String(!playing));
 if(playing&&visible&&!document.hidden&&!dialog.open&&!hovering&&!focused)timer=setInterval(()=>show(active+1),5000);
}
function show(index){
 active=(index+slides.length)%slides.length;
 image.src=slides[active].src;
 image.alt=`Página de amostra: ${slides[active].title}, com questão e resolução visual`;
 image.setAttribute('aria-label',`Ampliar página: ${slides[active].title}`);
 title.textContent=`${String(active+1).padStart(2,'0')} · ${slides[active].title}`;
 dots.forEach((d,i)=>{d.classList.toggle('active',i===active);d.setAttribute('aria-pressed',String(i===active))});
 if(!motion.matches)image.animate([{opacity:.5},{opacity:1}],{duration:220});
}
function manual(index){show(index);playback()}
document.querySelector('#mapPrevBtn').addEventListener('click',()=>manual(active-1));
document.querySelector('#mapNextBtn').addEventListener('click',()=>manual(active+1));
dots.forEach((d,i)=>d.addEventListener('click',()=>manual(i)));
toggle.addEventListener('click',()=>{playing=!playing;playback()});
frame.addEventListener('keydown',e=>{if(e.key==='ArrowLeft'||e.key==='ArrowRight'){e.preventDefault();manual(active+(e.key==='ArrowRight'?1:-1))}});
let start=null;
frame.addEventListener('touchstart',e=>{start={x:e.changedTouches[0].clientX,y:e.changedTouches[0].clientY}},{passive:true});
frame.addEventListener('touchend',e=>{if(!start)return;const dx=e.changedTouches[0].clientX-start.x,dy=e.changedTouches[0].clientY-start.y;start=null;if(Math.abs(dx)>45&&Math.abs(dx)>Math.abs(dy))manual(active+(dx<0?1:-1))},{passive:true});
frame.addEventListener('mouseenter',()=>{hovering=true;playback()});
frame.addEventListener('mouseleave',()=>{hovering=false;playback()});
frame.addEventListener('focusin',()=>{focused=true;playback()});
frame.addEventListener('focusout',()=>{focused=false;playback()});
document.addEventListener('visibilitychange',playback);
motion.addEventListener('change',()=>{if(motion.matches)playing=false;playback()});
new IntersectionObserver(entries=>{visible=entries[0].isIntersecting;playback()},{threshold:.15}).observe(frame);
function openPage(index){
 returnFocus=document.activeElement;
 const page=slides[index];
 zoomImage.src=page.src;zoomImage.alt=`${page.title} — página ampliada do PDF`;
 document.querySelector('#zoom-title').textContent=page.title;
 dialog.classList.remove('detail');dialog.showModal();
 document.documentElement.style.overflow='hidden';playback();
}
document.querySelectorAll('[data-page]').forEach(button=>button.addEventListener('click',()=>openPage(Number(button.dataset.page))));
document.querySelector('#zoom-map').addEventListener('click',()=>openPage(active));
image.addEventListener('click',()=>openPage(active));
image.addEventListener('keydown',e=>{if(e.key==='Enter'||e.key===' '){e.preventDefault();openPage(active)}});
document.querySelector('.close-map').addEventListener('click',()=>dialog.close());
document.querySelector('#zoom-fit').addEventListener('click',()=>dialog.classList.remove('detail'));
document.querySelector('#zoom-detail').addEventListener('click',()=>dialog.classList.add('detail'));
dialog.addEventListener('click',e=>{const r=dialog.getBoundingClientRect();if(e.clientX<r.left||e.clientX>r.right||e.clientY<r.top||e.clientY>r.bottom)dialog.close()});
dialog.addEventListener('close',()=>{document.documentElement.style.overflow='';returnFocus?.focus({preventScroll:true});playback()});
const animated=document.querySelectorAll('.ticker-container');
const animationObserver=new IntersectionObserver(entries=>entries.forEach(e=>e.target.classList.toggle('anim-paused',!e.isIntersecting)),{rootMargin:'80px'});
animated.forEach(el=>animationObserver.observe(el));
document.addEventListener('visibilitychange',()=>document.body.classList.toggle('tab-hidden',document.hidden));
show(0);playback();
