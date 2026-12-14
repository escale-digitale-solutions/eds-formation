(() => {
 'use strict';
 const doc=document, $=s=>doc.querySelector(s), $$=s=>doc.querySelectorAll(s);
 const reduced=matchMedia('(prefers-reduced-motion: reduce)');
 const header=$('.site-header'), bar=$('.progress-line'),menu=$('.main-nav'),toggle=$('.menu-toggle'),sticky=$('.mobile-sticky');
 const blockers=new Set();
 let pending=false;
 function refresh(){
   const top=scrollY,full=doc.documentElement.scrollHeight-innerHeight;
   bar.style.transform='scaleX('+(full>0?Math.min(1,top/full):0)+')';
   header.classList.toggle('scrolled',top>12);
   const show=innerWidth<761 && innerHeight>490 && top>605 && !blockers.size && !$('.profile') && !$('.legal-content') && !menu.classList.contains('open') && !doc.activeElement?.matches('input,textarea,select');
   sticky.classList.toggle('visible',show);sticky.inert=!show;sticky.setAttribute('aria-hidden',!show);
   pending=false;
 }
 function queue(){if(!pending){pending=true;requestAnimationFrame(refresh)}}
 function setMenu(on){
   toggle.setAttribute('aria-expanded',on);
   toggle.setAttribute('aria-label',on?'Fermer le menu':'Ouvrir le menu');
   menu.classList.toggle('open',on);doc.body.classList.toggle('menu-open',on);
   $$('main,.site-footer').forEach(n=>n.inert=on);refresh()
 }
 toggle.addEventListener('click',()=>setMenu(!menu.classList.contains('open')));
 doc.addEventListener('keydown',e=>{
   if(!menu.classList.contains('open'))return;
   if(e.key==='Escape'){setMenu(false);toggle.focus()}
   if(e.key==='Tab'){
    const first=menu.querySelector('a');
    if(e.shiftKey && doc.activeElement===first){e.preventDefault();toggle.focus()}
    else if(!e.shiftKey && doc.activeElement===toggle){e.preventDefault();first.focus()}
   }
 });
 menu.addEventListener('click',()=>setMenu(false));
 doc.addEventListener('pointerdown',e=>{if(menu.classList.contains('open')&&!header.contains(e.target))setMenu(false)});
 addEventListener('pageshow',()=>setMenu(false));
 addEventListener('resize',()=>{if(innerWidth>850)setMenu(false);queue()},{passive:true});
 addEventListener('scroll',queue,{passive:true});
 $('.back-top').addEventListener('click',()=>{scrollTo({top:0,behavior:reduced.matches?'instant':'smooth'});$('.brand').focus({preventScroll:true})});
 const mail=$('.contact-route-mail');
 if(mail){
   const params=new URLSearchParams(location.search);
   const topics=new Map([['responsable','Sensibilisation à l’IA'],['metier','IA métier · Niveau 1'],['jarvis','IA métier · Niveau 2 (Jarvis)'],['communication','Formation IA communication'],['vibe-coding','Formation Vibe coding'],['performance','Formation Vibe coding'],['formation','Formation IA'],['automatisation','Accompagnement et automatisation']]);
   let subject=topics.get(params.get('programme'))||topics.get(params.get('besoin'));
   if(params.get('programme')==='jarvis'){
     const use=new Map([['mails','Tri des mails'],['reunions','Comptes rendus'],['devis','Relances de devis'],['outil','Compatibilité de mon outil']]).get(params.get('tache'));
     if(use)subject+=' · '+use;
   }
   if(subject){
     const label=$('#request-topic');label.textContent='Votre demande · '+subject;label.hidden=false;
     mail.href+='?subject='+encodeURIComponent('Échange EDS – '+subject);
     const book=$('.contact-route-booking'),url=new URL(book.href);url.searchParams.set('utm_content',subject);book.href=url;
   }
 }
 if('IntersectionObserver' in window){
   const blocks=new IntersectionObserver(all=>{all.forEach(e=>e.isIntersecting?blockers.add(e.target):blockers.delete(e.target));queue()});
   $$('.site-footer,[data-contact-section],.course-next,.lesson-actions,.xd-demo,.lesson-lab,.j-lab,.j-hero,.j-course,.j-story,.support-next,.mast-actions').forEach(el=>blocks.observe(el));
   if(!reduced.matches){
    const show=new IntersectionObserver(all=>all.forEach(e=>{if(e.isIntersecting){e.target.classList.add('rise');show.unobserve(e.target)}}));
    $$('[data-rise]').forEach(el=>{if(el.getBoundingClientRect().top>innerHeight)show.observe(el)});
   }
 }
 refresh()
})();
