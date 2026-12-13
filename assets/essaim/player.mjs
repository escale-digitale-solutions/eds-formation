import {paint, WIDTH, HEIGHT} from './scene.mjs?v=23';

const stage=document.getElementById('essaim-ia');
if(stage) init(stage);

function init(stage) {
  const canvas=stage.querySelector('canvas'), ctx=canvas?.getContext('2d',{alpha:true});
  if(!ctx || !window.IntersectionObserver) return;
  const motion=matchMedia('(prefers-reduced-motion: reduce)');
  const limit=(v,lo,hi)=>Math.min(hi,Math.max(lo,v));
  const local=(name)=>new URL(name,import.meta.url);
  let frame=0, last=0, time=0, yaw=0, pitch=0, spin=0, tilt=0;
  let visible=false, ready=false, pending=false, model, atlas, width=0;
  let pointer=null, selected=null, hits=[], tapTimer=0, focused=false;
  stage.tabIndex=0;
  stage.setAttribute('aria-keyshortcuts','ArrowLeft ArrowRight ArrowUp ArrowDown');
  stage.setAttribute('aria-description','Flèches pour faire tourner la sphère, Échap pour reprendre la rotation.');

  // When motion is disabled, leave the poster in place until the first interaction.
  async function load() {
    if(pending||ready)return;
    pending=true;
    try {
      atlas=new Image();
      atlas.decoding='async';
      atlas.src=local('logos.webp?v=23');
      [model]=await Promise.all([
        fetch(local('constellation.json?v=23')).then(r=>{if(!r.ok)throw Error(r.status);return r.json();}),
        atlas.decode()
      ]);
      ready=true;
      resize();
      sync();
    }catch{
      // The still also works without a canvas or when a resource failed to load.
      ready=false;
    }finally{pending=false}
  }
  function resize() {
    width=stage.getBoundingClientRect().width;
    if(!ready||!width)return;
    const w=Math.min(1200, Math.round(width*Math.min(devicePixelRatio||1,2)));
    if(canvas.width!==w || canvas.height!==Math.round(w*HEIGHT/WIDTH)){
      canvas.width=w;canvas.height=Math.round(w*HEIGHT/WIDTH);
    }
    if(visible)draw();
  }
  function draw() {
    if(!ready||!visible||!width||document.hidden)return;
    ctx.setTransform(canvas.width/WIDTH,0,0,canvas.height/HEIGHT,0,0);
    hits=paint(ctx,model,atlas,time,yaw,pitch,selected,limit(WIDTH/width,1,1.7));
    if(!stage.classList.contains('swarm-ready'))stage.classList.add('swarm-ready');
  }
  function running() {
    return visible&&ready&&!document.hidden&&!pointer&&!motion.matches&&selected===null&&!focused;
  }
  function step(now) {
    frame=0;
    if(!running())return;
    if(!last||now-last>=15.8) {
      const dt=last?Math.min(.075,(now-last)/1000):0;
      time+=dt; yaw+=spin*dt;
      pitch=limit(pitch+tilt*dt,-.86,.86);
      const friction=Math.exp(-5.3*dt);
      spin*=friction;tilt*=friction;
      last=now;draw();
    }
    frame=requestAnimationFrame(step);
  }
  function sync() {
    cancelAnimationFrame(frame);frame=0;last=0;
    if(!visible||document.hidden)return;
    if(!ready){if(!motion.matches)load();return}
    draw();
    if(running())frame=requestAnimationFrame(step);
  }
  function hit(e) {
    const rect=canvas.getBoundingClientRect();
    const x=(e.clientX-rect.left)*WIDTH/rect.width,y=(e.clientY-rect.top)*HEIGHT/rect.height;
    for(let i=hits.length-1;i>=0;i--){
      const p=hits[i];
      if(Math.hypot(p.x-x,p.y-y)<p.r+2)return p.id;
    }
    return null;
  }

  const observer=new IntersectionObserver(entries=>{
    visible=entries[entries.length-1].isIntersecting;
    if(!visible){selected=null;pointer=null;clearTimeout(tapTimer)}
    sync();
  });
  observer.observe(stage);
  if('ResizeObserver' in window)new ResizeObserver(resize).observe(stage);
  else window.addEventListener('resize',resize);
  document.addEventListener('visibilitychange',sync);
  motion.addEventListener?.('change',sync);

  stage.addEventListener('focus',()=>{
    if(!stage.matches(':focus-visible'))return;
    focused=true; load();sync();
  });
  stage.addEventListener('blur',()=>{focused=false;selected=null;sync()});
  stage.addEventListener('keydown',e=>{
    if(!['ArrowLeft','ArrowRight','ArrowUp','ArrowDown','Escape'].includes(e.key))return;
    e.preventDefault();load();spin=0;tilt=0;selected=null;focused=e.key!=='Escape';
    if(e.key==='ArrowLeft')yaw-=.19;
    if(e.key==='ArrowRight')yaw+=.19;
    if(e.key==='ArrowUp')pitch=Math.max(-.86,pitch-.13);
    if(e.key==='ArrowDown')pitch=Math.min(.86,pitch+.13);
    sync();
  });

  canvas.addEventListener('pointerenter',e=>{
    if(e.pointerType==='mouse')load();
  });
  canvas.addEventListener('pointerdown',e=>{
    if(!e.isPrimary||e.button!==0)return;
    load();clearTimeout(tapTimer);
    spin=0;tilt=0;focused=false;selected=null;
    pointer={id:e.pointerId,x:e.clientX,y:e.clientY,yaw,pitch,drag:false,at:e.timeStamp};
    canvas.setPointerCapture(e.pointerId);
    sync();
  });
  canvas.addEventListener('pointermove',e=>{
    if(pointer&&e.pointerId===pointer.id){
      const dx=e.clientX-pointer.x,dy=e.clientY-pointer.y;
      if(!pointer.drag&&Math.hypot(dx,dy)<6)return;
      if(!pointer.drag&&e.pointerType==='touch'&&Math.abs(dy)>Math.abs(dx))return;
      pointer.drag=true;
      const nextYaw=pointer.yaw+dx*4/width;
      const nextPitch=limit(pointer.pitch+dy*2/width,-.86,.86);
      const dt=limit((e.timeStamp-pointer.at)/1000,.008,.15);
      spin=limit((nextYaw-yaw)/dt,-3.3,3.3);
      tilt=limit((nextPitch-pitch)/dt,-1.7,1.7);
      pointer.at=e.timeStamp;
      yaw=nextYaw;pitch=nextPitch;draw();
    }else if(!pointer&&e.pointerType==='mouse'){
      const id=hit(e);
      if(id!==selected){selected=id;sync()}
    }
  });
  function release(e){
    if(!pointer||e.pointerId!==pointer.id)return;
    const tap=!pointer.drag&&e.type==='pointerup';
    if(motion.matches||e.type!=='pointerup'||e.timeStamp-pointer.at>100){spin=0;tilt=0}
    pointer=null;
    if(canvas.hasPointerCapture(e.pointerId))canvas.releasePointerCapture(e.pointerId);
    if(tap) {
      selected=hit(e);
      if(e.pointerType!=='mouse'){
        tapTimer=setTimeout(()=>{selected=null;sync()},2600);
      }
    }
    sync();
  }
  for(const name of ['pointerup','pointercancel','lostpointercapture'])canvas.addEventListener(name,release);
  canvas.addEventListener('pointerleave',e=>{
    if(e.pointerType==='mouse'&&!pointer&&selected!==null){selected=null;sync()}
  });
}
