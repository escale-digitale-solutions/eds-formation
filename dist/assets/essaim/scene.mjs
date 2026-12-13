// Orthogonal axes in model space, perspective projection in canvas space.
export const WIDTH = 500, HEIGHT = 474;
const CX = 250, CY = 230, R = 185, F = 680, TAU = Math.PI * 2;
const clamp = (x, a=0, b=1) => Math.max(a, Math.min(b, x));
function ease(x) {
  const t = clamp(x);
  return t*t*(3-2*t);
}
function lens(yaw, pitch, roll) {
  const cy = Math.cos(yaw), sy = Math.sin(yaw), cp = Math.cos(pitch),
        sp = Math.sin(pitch), cr = Math.cos(roll), sr = Math.sin(roll);
  return ([x,y,z]) => {
    const right = cy*x + sy*z, ahead = cy*z - sy*x;
    const up = cp*y - sp*ahead, dz = cp*ahead + sp*y;
    const zoom = F/(F - R*dz), dx = cr*right - sr*up, dy = sr*right + cr*up;
    const r = (11.2+15.8*((dz+1)/2)**1.4)*zoom;
    return {x:CX + dx*R*zoom, y:CY - dy*R*zoom, z:dz, r,
            turn:right*.12, stretch:1-.19*Math.abs(right)**1.8};
  };
}

// A small shift near the silhouette helps neighbouring tiles clear one another.
// Marks further back fade smoothly under the ones in front during crossings.
function separate(tiles) {
  for (let pass=0; pass<3; pass++) {
    for (let i=1; i<tiles.length; i++) {
      const a=tiles[i];
      for (let j=0; j<i; j++) {
        const b=tiles[j], dz=a.z-b.z;
        if (dz>.65) continue;
        const dx=a.x-b.x, dy=a.y-b.y, span=a.r+b.r+5, d2=dx*dx+dy*dy;
        if (d2>=span*span) continue;
        const d=Math.sqrt(d2);
        const push=(span-d)*.45*ease((.65-dz)/.33)*ease(d/(span*.86))/(d+.01);
        a.x+=dx*push; a.y+=dy*push;
        b.x-=dx*push; b.y-=dy*push;
      }
    }
  }
  for (let i=tiles.length-1;i>=0;i--) {
    const p=tiles[i];
    let room=1;
    for (let j=i+1;j<tiles.length;j++) {
      const q=tiles[j], dx=p.x-q.x, dy=p.y-q.y;
      const span=p.r+q.r+6, d2=dx*dx+dy*dy;
      if(d2>=span*span)continue;
      const roomHere=ease((Math.sqrt(d2)-span+12)/12);
      room=Math.min(room, 1-(1-roomHere)*q.exposure);
    }
    p.exposure=room;
    p.r*=.86+.14*room;
    p.alpha=room*(.38+.62*ease((p.z+.95)/1.52));
  }
}

function spark(ctx,x,y,r) {
  ctx.fillStyle='rgba(233,169,63,.18)';
  ctx.beginPath();ctx.arc(x,y,r+2,0,TAU);ctx.fill();
  ctx.fillStyle='#D99227';
  ctx.beginPath();ctx.arc(x,y,r,0,TAU);ctx.fill();
  ctx.fillStyle='#fff9e8';
  ctx.beginPath();ctx.arc(x-r*.28,y-r*.3,r*.47,0,TAU);ctx.fill();
}

function orbit(ctx, phase, pitch, yaw) {
  ctx.save();
  ctx.translate(CX, CY+1);
  ctx.rotate(-.403-.043*Math.sin(phase+yaw*.22));
  const minor=76+15*Math.sin(phase+pitch), major=243;
  const metal=ctx.createLinearGradient(-major,0,major,0);
  for(const [x,c] of [[0,'#e1a237'],[.15,'#f3c878'],[.34,'#c2862a'],[.52,'#f6d69d'],[.71,'#cd8d2b'],[.86,'#fac876'],[1,'#bf832b']])metal.addColorStop(x,c);
  ctx.strokeStyle=metal;
  ctx.lineWidth=1.94;
  ctx.globalAlpha=.92;
  ctx.beginPath();ctx.ellipse(0,0,major,minor,0,0,Math.PI);ctx.stroke();
  ctx.globalAlpha=.6;
  ctx.lineWidth=1.45;
  ctx.beginPath();ctx.ellipse(0,0,major,minor,0,Math.PI,TAU);ctx.stroke();
  ctx.globalAlpha=1;
  for (let i=0;i<2;i++){
    const a=phase*(i?1:-1)+i*2.7+.28;
    spark(ctx,major*Math.cos(a),minor*Math.sin(a), i?2.45:3.2);
  }
  ctx.restore();
}

function paths(ctx,phase) {
  ctx.save();ctx.translate(CX,CY);
  ctx.lineWidth=.9;
  for (let i=0; i<3; i++){
    const angle=.76+i*1.03+.23*Math.sin(phase+i*.3);
    ctx.strokeStyle='rgba(43,114,104,.16)';
    ctx.beginPath();
    ctx.ellipse(0,0,191,100+32*Math.sin(phase+i),angle,.64+i,4.76+i);
    ctx.stroke();
  }
  ctx.restore();
}

function label(ctx,name,p,scale) {
  ctx.save();
  const h=23*scale;
  ctx.font='600 '+13*scale+'px "Hanken Grotesk",sans-serif';
  const w=ctx.measureText(name).width+18*scale;
  const x=clamp(p.x-w/2,4,WIDTH-w-4);
  const below=p.y+p.r+4;
  const y=below+h>HEIGHT-4 ? p.y-p.r-4-h : below;
  ctx.fillStyle='#0b2b30';
  ctx.beginPath();
  if(ctx.roundRect) ctx.roundRect(x,y,w,h,h/2);
  else ctx.rect(x,y,w,h);
  ctx.fill();
  ctx.fillStyle='white';ctx.textAlign='center';ctx.textBaseline='middle';
  ctx.fillText(name,x+w/2,y+h/2+.5);ctx.restore();
}

export function paint(ctx, model, atlas, time, yaw=0, pitch=0, focus=null, labelScale=1) {
  ctx.clearRect(0,0,WIDTH,HEIGHT);
  const phase=time*TAU/35;
  const project=lens(phase+yaw,.12+.30*Math.sin(phase)+pitch,.11+.045*Math.sin(phase));
  const tiles=model.points.map((point,i)=>({...project(point),id:model.tiles[i]}));
  tiles.sort((a,b)=>a.z-b.z);
  separate(tiles);
  paths(ctx,phase);
  const w=atlas.width/8;
  const hits=[];
  let ring=false;
  // One reusable gradient per frame for the shadow of each visible badge.
  const shadow=ctx.createRadialGradient(0,.24,.52,0,.24,1.56);
  shadow.addColorStop(0,'rgba(9,43,48,.16)');
  shadow.addColorStop(.46,'rgba(15,62,54,.068)');
  shadow.addColorStop(1,'rgba(9,43,48,0)');
  for (const p of tiles) {
    if(!ring&&p.z>=-.58) {
      orbit(ctx,phase,pitch,yaw); ring=true;
    }
    if (p.alpha<.025)continue;
    ctx.save();ctx.translate(p.x,p.y);
    const r=p.r*(p.id===focus?1.09:1);
    ctx.scale(r,r);
    ctx.globalAlpha=p.id===focus ? 1 : p.alpha;
    ctx.rotate(p.turn);ctx.scale(p.stretch,1);
    if(p.z>-.35) {
      ctx.fillStyle=shadow;ctx.fillRect(-1.6,-1.2,3.2,3.2);
    }
    const sx=(p.id%8)*w, sy=Math.floor(p.id/8)*w;
    ctx.drawImage(atlas,sx,sy,w,w,-1,-1,2,2);
    ctx.restore();
    if(p.alpha>=.22) hits.push(p);
  }
  if(focus!==null) {
    const selected=hits.find(item=>item.id===focus);
    if(selected)label(ctx,model.names[focus],selected,labelScale);
  }
  return hits;
}
