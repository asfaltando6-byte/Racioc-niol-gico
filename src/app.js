const carousel=document.querySelector('#sample-carousel');
const track=carousel.querySelector('.sample-carousel-track');
const slides=[...track.querySelectorAll('.sample-carousel-slide')];
const pages=slides.map(slide=>({src:slide.querySelector('img').getAttribute('src'),alt:slide.querySelector('img').alt}));
const dialog=document.querySelector('#map-dialog');
const zoomImage=document.querySelector('#zoom-image');
const motion=matchMedia('(prefers-reduced-motion: reduce)');
let position=0,visible=false,timer=null,returnFocus=null;
const copy=slides[0].cloneNode(true);copy.setAttribute('aria-hidden','true');track.append(copy);
function playback(){
 clearInterval(timer);timer=null;
 if(visible&&!document.hidden&&!dialog.open&&!motion.matches)timer=setInterval(()=>{
  position+=1;
  track.style.transform=`translateX(-${position*100}%)`;
 },11000);
}
track.addEventListener('transitionend',event=>{
 if(event.propertyName!=='transform'||position<slides.length)return;
 track.style.transition='none';position=0;track.style.transform='translateX(0)';
 requestAnimationFrame(()=>requestAnimationFrame(()=>{track.style.transition=''}));
});
new IntersectionObserver(entries=>{visible=entries[0].isIntersecting;playback()},{threshold:.15}).observe(carousel);
document.addEventListener('visibilitychange',playback);
motion.addEventListener('change',playback);
function openPage(index){
 returnFocus=document.activeElement;
 const page=pages[index];if(!page)return;
 zoomImage.src=page.src;zoomImage.alt=page.alt;
 document.querySelector('#zoom-title').textContent=page.alt.replace('Página de amostra: ','').replace(', com questão e resolução guiada','');
 dialog.classList.remove('detail');dialog.showModal();
 document.documentElement.style.overflow='hidden';playback();
}
document.querySelectorAll('[data-page]').forEach(button=>button.addEventListener('click',()=>openPage(Number(button.dataset.page))));
document.querySelector('.close-map').addEventListener('click',()=>dialog.close());
document.querySelector('#zoom-fit').addEventListener('click',()=>dialog.classList.remove('detail'));
document.querySelector('#zoom-detail').addEventListener('click',()=>dialog.classList.add('detail'));
dialog.addEventListener('click',e=>{const r=dialog.getBoundingClientRect();if(e.clientX<r.left||e.clientX>r.right||e.clientY<r.top||e.clientY>r.bottom)dialog.close()});
dialog.addEventListener('close',()=>{document.documentElement.style.overflow='';returnFocus?.focus({preventScroll:true});playback()});
const animationObserver=new IntersectionObserver(entries=>entries.forEach(e=>e.target.classList.toggle('anim-paused',!e.isIntersecting)),{rootMargin:'80px'});
document.querySelectorAll('.ticker-container').forEach(el=>animationObserver.observe(el));
document.addEventListener('visibilitychange',()=>document.body.classList.toggle('tab-hidden',document.hidden));
playback();
