import {paint,WIDTH,HEIGHT} from './scene.mjs?v=21';

const stage=document.getElementById('essaim-ia');
if(stage) init(stage).catch(()=>{}); // The still is also the fallback if assets are unavailable.

async function init(stage) {
  const canvas=stage.querySelector('canvas'), ctx=canvas.getContext('2d',{alpha:true});
  const motion=matchMedia('(prefers-reduced-motion: reduce)');
  if(!ctx) return;
  const local=(name)=>new URL(name,import.meta.url);
  const picture=async name=>{
    const img=new Image();
    img.src=local(name);
    await img.decode();return img;
  };
  const [model,atlas]=await Promise.all([
    fetch(local('constellation.json')).then(r=>{if(!r.ok) throw Error(r.status);return r.json();}),
    picture('logos.webp?v=21')
  ]);
  let visible=false,time=0,last=0,frame=0,yaw=0,pitch=0,focus=null,hits=[];
  let pointer=null, spin=0, tiltSpeed=0;
  const limit=(v,lo,hi)=>Math.min(hi,Math.max(lo,v));
  function size(){
    const w=Math.min(1200, Math.max(1,Math.round(stage.getBoundingClientRect().width*Math.min(devicePixelRatio||1,2))));
    if(canvas.width!==w){canvas.width=w;canvas.height=Math.round(w*HEIGHT/WIDTH);}
  }
  function draw(){
    size();ctx.setTransform(canvas.width/WIDTH,0,0,canvas.height/HEIGHT,0,0);
    hits=paint(ctx,model,atlas,time,yaw,pitch,focus);
    stage.classList.add('swarm-ready');
  }
  function step(now){
    frame=0;
    if(document.hidden||!visible||motion.matches) return;
    const elapsed=last?Math.min(.075,(now-last)/1000):0;
    if(!pointer){
      time+=elapsed;
      yaw+=spin*elapsed;
      pitch=limit(pitch+tiltSpeed*elapsed,-.9,.9);
      const friction=Math.exp(-5.3*elapsed);
      spin*=friction;
      tiltSpeed*=friction;
    }
    last=now;draw();frame=requestAnimationFrame(step);
  }
  function sync(){
    cancelAnimationFrame(frame);frame=0;last=0;
    if(visible&&!document.hidden) {
      draw();
      if(!motion.matches)frame=requestAnimationFrame(step);
    }
  }
  stage.tabIndex=0;
  stage.setAttribute('aria-keyshortcuts','ArrowLeft ArrowRight ArrowUp ArrowDown');
  stage.addEventListener('keydown',e=>{
    if(!['ArrowLeft','ArrowRight','ArrowUp','ArrowDown'].includes(e.key))return;
    e.preventDefault();
    if(e.key==='ArrowLeft')yaw-=.19;
    if(e.key==='ArrowRight')yaw+=.19;
    if(e.key==='ArrowUp')pitch=Math.max(-.9,pitch-.13);
    if(e.key==='ArrowDown')pitch=Math.min(.9,pitch+.13);
    draw();
  });
  const observable=new IntersectionObserver(entries=>{visible=entries[0].isIntersecting;sync();});
  observable.observe(stage);
  new ResizeObserver(()=>{if(visible)draw();}).observe(stage);
  document.addEventListener('visibilitychange',sync);motion.addEventListener('change',sync);
  function hit(e){
    const r=canvas.getBoundingClientRect(),x=(e.clientX-r.left)*WIDTH/r.width,y=(e.clientY-r.top)*HEIGHT/r.height;
    return hits.slice().reverse().find(p=>Math.hypot(p.x-x,p.y-y)<p.r+2)?.id??null;
  }
  canvas.addEventListener('pointerdown',e=>{
    if(!e.isPrimary||e.button!==0)return;
    spin=0;tiltSpeed=0;
    pointer={id:e.pointerId,x:e.clientX,y:e.clientY,yaw,pitch,drag:false,at:e.timeStamp};
  });
  canvas.addEventListener('pointermove',e=>{
    if(pointer&&e.pointerId===pointer.id){
      const dx=e.clientX-pointer.x,dy=e.clientY-pointer.y;
      if(!pointer.drag&&Math.abs(dx)<6)return;
      if(!pointer.drag&&e.pointerType==='touch'&&Math.abs(dy)>Math.abs(dx))return;
      pointer.drag=true;canvas.setPointerCapture(e.pointerId);
      const nextYaw=pointer.yaw+dx*4/stage.clientWidth;
      const nextPitch=limit(pointer.pitch+dy*2/stage.clientWidth,-.9,.9);
      const dt=limit((e.timeStamp-pointer.at)/1000,.008,.15);
      spin=limit((nextYaw-yaw)/dt,-3.3,3.3);
      tiltSpeed=limit((nextPitch-pitch)/dt,-1.7,1.7);
      pointer.at=e.timeStamp;
      yaw=nextYaw;pitch=nextPitch;
      focus=null;draw();
    } else if(!pointer&&e.pointerType==='mouse') {focus=hit(e);if(motion.matches)draw();}
  });
  function release(e){
    if(!pointer||e.pointerId!==pointer.id)return;
    focus=!pointer.drag&&e.type==='pointerup'?hit(e):null;
    if(motion.matches||e.type==='pointercancel'||e.timeStamp-pointer.at>100){spin=0;tiltSpeed=0;}
    pointer=null;if(canvas.hasPointerCapture(e.pointerId))canvas.releasePointerCapture(e.pointerId);
    draw();
  }
  window.addEventListener('pointerup',release);window.addEventListener('pointercancel',release);
  canvas.addEventListener('pointerleave',()=>{if(!pointer){focus=null;if(motion.matches)draw();}});
}
