const pageSources=['assets/pagina-mapa-1.webp', 'assets/pagina-mapa-2.webp', 'assets/pagina-mapa-3.webp', 'assets/pagina-mapa-4.webp', 'assets/pagina-mapa-5.webp', 'assets/pagina-mapa-6.webp'];
const names=['Negação de proposições','Tabela-verdade da condicional','Conectivos lógicos','Conjuntos e diagramas','Equivalências da condicional','Leis de De Morgan'];
const tabs=[...document.querySelectorAll('.map-tab')];
const viewer=document.querySelector('.viewer');
const track=document.querySelector('.map-track');
const zoom=document.querySelector('#map-dialog');
const toggle=document.querySelector('#toggle-autoplay');
const reducedMotion=matchMedia('(prefers-reduced-motion: reduce)');
const mobile=matchMedia('(max-width: 700px)');
let active=0,position=0,playing=true,visible=false,timer=null;
// Extra pages make the last-to-first automatic transition continuous.
[...track.children].slice(0,2).forEach(slide=>{const clone=slide.cloneNode(true);clone.setAttribute('aria-hidden','true');track.append(clone)});
function applyPosition(animate=true){
 track.style.transition=animate?'':'none';
 track.style.transform=`translateX(-${position*(mobile.matches?100:50)}%)`;
}
function setMap(index,focus=false){
 active=(index+names.length)%names.length;
 position=index===names.length?names.length:active;
 applyPosition();
 document.querySelector('#map-count').textContent=`${String(active+1).padStart(2,'0')} / 06`;
 tabs.forEach((tab,i)=>{tab.classList.toggle('active',i===active);tab.setAttribute('aria-selected',String(i===active));tab.tabIndex=i===active?0:-1});
 if(focus)tabs[active].focus();
}
track.addEventListener('transitionend',()=>{if(position===names.length){position=0;applyPosition(false)}});
function syncPlayback(){
 clearInterval(timer);timer=null;
 toggle.textContent=playing?'Pausar':'Reproduzir';
 toggle.setAttribute('aria-label',playing?'Pausar passagem automática':'Iniciar passagem automática');
 if(playing&&visible&&!document.hidden&&!zoom.open)timer=setInterval(()=>setMap(active+1),4500);
}
function manualMap(index,focus=false){setMap(index,focus);syncPlayback()}
tabs.forEach((tab,i)=>{
 tab.addEventListener('click',()=>manualMap(i));
 tab.addEventListener('keydown',e=>{if(['ArrowRight','ArrowLeft','Home','End'].includes(e.key)){e.preventDefault();manualMap(e.key==='Home'?0:e.key==='End'?names.length-1:active+(e.key==='ArrowRight'?1:-1),true)}});
});
document.querySelector('#prev-map').addEventListener('click',()=>manualMap(active-1));
document.querySelector('#next-map').addEventListener('click',()=>manualMap(active+1));
toggle.addEventListener('click',()=>{playing=!playing;syncPlayback()});
document.addEventListener('visibilitychange',syncPlayback);
new IntersectionObserver(entries=>{visible=entries[0].isIntersecting;syncPlayback()},{threshold:.1}).observe(viewer);
mobile.addEventListener('change',()=>{position=active;applyPosition(false)});
let touchX=null;
const canvas=document.querySelector('.map-canvas');
canvas.addEventListener('touchstart',e=>{touchX=e.touches[0].clientX},{passive:true});
canvas.addEventListener('touchend',e=>{if(touchX===null)return;const delta=e.changedTouches[0].clientX-touchX;if(Math.abs(delta)>45)manualMap(active+(delta<0?1:-1));touchX=null},{passive:true});
function openPage(index){
 active=index;
 const img=document.querySelector('#zoom-image');img.src=pageSources[active];img.alt=`${names[active]}, página ampliada do ebook`;zoom.showModal();syncPlayback();
}
document.querySelector('#zoom-map').addEventListener('click',()=>openPage(active));
[...track.children].forEach((slide,i)=>{
 const image=slide.querySelector('img');
 image.addEventListener('click',()=>openPage(i%names.length));
 if(i<names.length){image.tabIndex=0;image.setAttribute('role','button');image.setAttribute('aria-label',`Ampliar página: ${names[i]}`);image.addEventListener('keydown',e=>{if(e.key==='Enter'||e.key===' '){e.preventDefault();openPage(i)}})}
});
document.querySelector('.close-map').addEventListener('click',()=>zoom.close());
zoom.addEventListener('close',()=>{setMap(active);syncPlayback()});
zoom.addEventListener('click',e=>{const r=zoom.getBoundingClientRect();if(e.clientX<r.left||e.clientX>r.right||e.clientY<r.top||e.clientY>r.bottom)zoom.close()});
setMap(0);syncPlayback();
