// The same projection and depth ordering are used in the live artwork and its still.
export const WIDTH = 500;
export const HEIGHT = 474;
const CX = 250, CY = 226, RADIUS = 179, CAMERA = 595, TAU = Math.PI * 2;
const clamp = (n, low, high) => Math.min(high, Math.max(low, n));

function camera(yaw, pitch, roll) {
  const cy = Math.cos(yaw), sy = Math.sin(yaw);
  const cp = Math.cos(pitch), sp = Math.sin(pitch);
  const cr = Math.cos(roll), sr = Math.sin(roll);
  return ([x, y, z], radius = RADIUS) => {
    const horizontal = cy*x + sy*z, back = cy*z - sy*x;
    const vertical = cp*y - sp*back, depth = cp*back + sp*y;
    const magnification = CAMERA / (CAMERA - depth*radius);
    return {
      x: CX + (cr*horizontal - sr*vertical)*radius*magnification,
      y: CY - (sr*horizontal + cr*vertical)*radius*magnification,
      z: depth*radius/RADIUS, side: horizontal, slope: vertical, magnification
    };
  };
}

function dot(ctx, x, y, radius, color) {
  ctx.fillStyle = color;
  ctx.beginPath(); ctx.arc(x, y, radius, 0, TAU); ctx.fill();
}

// A narrow, curved ribbon of champagne metal and its reflected edge.
// Subdivide it in depth so an approaching logo can travel across the ribbon.
function orbitSegments(phase, yaw, pitch) {
  const project = camera(0, 0, .35 + .07*Math.sin(phase + yaw*.3));
  const tilt = .38 + .08*Math.sin(phase*.7 + pitch);
  const plane = Math.sqrt(1-tilt*tilt);
  const point = (angle, radius) => project(
    [Math.cos(angle), Math.sin(angle)*tilt, Math.sin(angle)*plane], radius
  );
  const segments = [];
  for (let i=0; i<128; i++) {
    const a=TAU*i/128, b=TAU*(i+1)/128, mid=(a+b)*.5;
    const start=point(a,209), end=point(b,209);
    const innerStart=point(a,206.9), innerEnd=point(b,206.9);
    const light=(1+Math.cos(mid*2.7-phase*.5))*.5;
    const front=(1+Math.sin(mid))*.5;
    const color='rgba('+Math.round(149+65*light)+','+Math.round(123+50*light)+','+Math.round(74+29*light)+','+(.32+.44*front)+')';
    segments.push({kind:'arc',z:(start.z+end.z)*.5,start,end,innerStart,innerEnd,color});
  }
  // Two small reflections move along the ribbon as it precesses.
  for (let i=0; i<2; i++) {
    const a=phase*(i?-.72:.92)+i*3.1+.78;
    segments.push({...point(a,208),kind:'glint',large:i===0});
  }
  return segments;
}

function drawArc(ctx, arc) {
  const {start,end,innerStart,innerEnd}=arc;
  ctx.fillStyle=arc.color;
  ctx.beginPath();ctx.moveTo(start.x,start.y);ctx.lineTo(end.x,end.y);
  ctx.lineTo(innerEnd.x,innerEnd.y);ctx.lineTo(innerStart.x,innerStart.y);ctx.closePath();ctx.fill();
  ctx.strokeStyle=arc.color;ctx.lineWidth=.55;
  ctx.beginPath();ctx.moveTo(start.x,start.y);ctx.lineTo(end.x,end.y);ctx.stroke();
}

function drawFilaments(ctx,project,phase) {
  // Broken meridians leave negative space between the marks.
  for (let arc=0; arc<3; arc++) {
    const angle=.45+arc*1.03, ca=Math.cos(angle), sa=Math.sin(angle);
    for(let i=0;i<80;i++) {
      const t=TAU*(i/80), wave=Math.sin(t+phase*.18+arc*.8);
      if(wave<-.26)continue;
      const sample=a=>project([Math.cos(a)*ca,Math.sin(a),Math.cos(a)*sa],RADIUS*.975);
      const p=sample(t),q=sample(t+TAU/80);
      const alpha=(.045+.15*(1-Math.abs(p.z)))*Math.min(1,(wave+.26)*2);
      ctx.strokeStyle='rgba(56,112,107,'+alpha+')';ctx.lineWidth=.65;
      ctx.beginPath();ctx.moveTo(p.x,p.y);ctx.lineTo(q.x,q.y);ctx.stroke();
    }
  }
}

function drawLabel(ctx, label, p) {
  ctx.font='600 13px Arial, sans-serif';
  const w=ctx.measureText(label).width+18, x=clamp(p.x-w/2,4,WIDTH-w-4);
  const y=clamp(p.y+p.r+4,7,HEIGHT-25);
  ctx.fillStyle='#11353a';ctx.beginPath();ctx.roundRect(x,y,w,23,11);ctx.fill();
  ctx.fillStyle='white';ctx.textAlign='center';ctx.fillText(label,x+w/2,y+16);ctx.textAlign='start';
}

export function paint(ctx, model, atlas, time, yawOffset=0, pitchOffset=0, focus=null) {
  ctx.clearRect(0,0,WIDTH,HEIGHT);
  const phase=time*TAU/35;
  const project=camera(phase+yawOffset,.12+.30*Math.sin(phase)+pitchOffset,-.13+.045*Math.sin(phase));
  drawFilaments(ctx,project,phase);
  const layers=orbitSegments(phase,yawOffset,pitchOffset);
  for (let i=0;i<model.points.length;i++) {
    const p=project(model.points[i],RADIUS*(1+.013*Math.sin(phase*2+i*1.73)));
    layers.push({...p,kind:'logo',id:model.tiles[i]});
  }
  layers.sort((a,b)=>a.z-b.z);
  const hits=[];
  for(const p of layers) {
    if(p.kind==='arc'){drawArc(ctx,p);continue;}
    if(p.kind==='glint'){
      const r=p.large?2.45:1.55;
      dot(ctx,p.x,p.y,r+1.6,'rgba(215,166,64,.18)');
      dot(ctx,p.x,p.y,r,'#c89b48');dot(ctx,p.x-.3,p.y-.5,r*.46,'#fff3c9');
      continue;
    }
    const depth=clamp((p.z+1)*.5,0,1);
    const size=(24+23*depth)*p.magnification;
    const width=size*(1-.27*Math.abs(p.side)**1.4);
    ctx.save();ctx.translate(p.x,p.y);
    ctx.rotate(p.side*(.12+.05*Math.sin(phase+p.id))-.035*p.slope);
    ctx.globalAlpha=.34+.66*depth**.86;
    const sx=(p.id%8)*128, sy=Math.floor(p.id/8)*128;
    ctx.drawImage(atlas,sx,sy,128,128,-width/2,-size/2,width,size);
    ctx.restore();
    hits.push({id:p.id,x:p.x,y:p.y,r:size*.5,z:p.z});
  }
  if(focus!==null) {
    const selected=hits.find(item=>item.id===focus);
    if(selected)drawLabel(ctx,model.names[focus],selected);
  }
  return hits;
}
