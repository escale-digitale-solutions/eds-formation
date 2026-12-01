"""Pack the verified publisher icons and the spherical distribution for the renderer."""
from pathlib import Path
import math,json,io
import numpy as np
from PIL import Image,ImageDraw
from subprocess import run,PIPE
ROOT=Path(__file__).resolve().parents[2]
SRC=ROOT/'content/swarm'
OUT=ROOT/'dist/assets/essaim'
logos=json.loads((SRC/'sources.json').read_text())
size=128
# Transparent surrounds, a polished metal edge and a soft glass face. Marks
# retain their own publisher colours, including backgrounds in the source art.
tile_svg='''<svg xmlns="http://www.w3.org/2000/svg" width="128" height="128" viewBox="0 0 128 128">
<defs>
 <linearGradient id="rim" x1="0" y1="0" x2=".85" y2="1">
 <stop stop-color="#fff"/><stop offset=".18" stop-color="#bdd1cc"/><stop offset=".36" stop-color="#f8fcfc"/><stop offset=".55" stop-color="#b2c7c3"/><stop offset=".73" stop-color="#668b88"/><stop offset=".9" stop-color="#b6c8c0"/><stop offset="1" stop-color="#edf6f1"/></linearGradient>
 <radialGradient id="face" cx=".28" cy=".2" r=".91">
 <stop stop-color="#fff" stop-opacity=".90"/><stop offset=".60" stop-color="#fdfefe" stop-opacity=".68"/><stop offset=".86" stop-color="#f1f7f6" stop-opacity=".8"/><stop offset="1" stop-color="#ceddda"/></radialGradient>
 <linearGradient id="glint" x2=".84" y2=".6"><stop stop-color="white"/><stop offset="1" stop-color="white" stop-opacity="0"/></linearGradient>
</defs>
<path d="M6.5 64 A57.5 57.5 0 0 0 121.5 64 Q123 121 66 125 Q12 126 6.5 64Z" fill="url(#rim)"/>
<circle cx="64" cy="62.6" r="57.6" fill="url(#face)" stroke="url(#rim)" stroke-width="1.8"/>
<path d="M12 52 C18 23 43 8 68 9" fill="none" stroke="url(#glint)" stroke-width="3.1" stroke-linecap="round"/>
<path d="M85 114 Q99 109 109 95" fill="none" stroke="#688782" stroke-opacity=".46" stroke-width="1.5" stroke-linecap="round"/>
</svg>'''
render=run(['inkscape','--pipe','--export-type=png','--export-filename=-'],input=tile_svg.encode(),stdout=PIPE,stderr=PIPE,check=True)
base=Image.open(io.BytesIO(render.stdout)).convert('RGBA')
atlas=Image.new('RGBA',(8*size,math.ceil(len(logos)/8)*size))
for i,item in enumerate(logos):
    icon=Image.open(SRC/item['file']).convert('RGBA')
    bb=icon.getchannel('A').getbbox()
    if bb: icon=icon.crop(bb)
    ratio=79/max(icon.size)
    icon=icon.resize(tuple(max(1,round(n*ratio)) for n in icon.size),Image.Resampling.LANCZOS)
    mask=Image.new('L',icon.size);ImageDraw.Draw(mask).rounded_rectangle((0,0,icon.width-1,icon.height-1),radius=15,fill=255)
    clipped=Image.new('RGBA',icon.size);clipped.paste(icon,(0,0),mask)
    tile=base.copy();tile.alpha_composite(clipped,((128-icon.width)//2,(120-icon.height)//2))
    atlas.alpha_composite(tile,(i%8*size,i//8*size))
atlas.save(OUT/'logos.webp',lossless=True,method=6)
count=len(logos)
points=[]
for i in range(count):
    y=1-2*(i+.5)/count;a=i*math.pi*(3-math.sqrt(5));r=math.sqrt(1-y*y)
    points.append((r*math.cos(a),y,r*math.sin(a)))
# Give recognizable tools visible positions in the opening view. Rotation introduces every app.
preferred=['Claude','ChatGPT','Gemini','Nod','Mistral','Perplexity','DeepSeek','Suno','Copilot','n8n','Kling AI','Lovable','ElevenLabs']
entry={a['name']:i for i,a in enumerate(logos)}
def visibility(i):
    x,y,z=points[i];return z-(.58 if abs(x)<.31 and abs(y)<.27 else 0)
visible=sorted(range(count),key=visibility,reverse=True)
others=[i for i,v in enumerate(logos) if v['name'] not in preferred]
rng=np.random.default_rng(42);rng.shuffle(others)
assignment=dict(zip(visible,[entry[n] for n in preferred]+others))
compact=lambda seq:[[round(float(v),5) for v in p] for p in seq]
data={'names':[a['name'] for a in logos],'points':compact(points),'tiles':[int(assignment[i]) for i in range(count)]}
(OUT/'constellation.json').write_text(json.dumps(data,ensure_ascii=False,separators=(',',':'))+'\n')
