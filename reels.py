"""Client logos and testimonials. The logo loop works without JavaScript."""
from html import escape
from pathlib import Path
import json
BASE=Path(__file__).parent

def read_data(file):
    path=BASE/'content'/file
    return json.loads(path.read_text()) if path.exists() else []

def client_logo(client):
    """Preserve original marks; frame JILAY's public announcement without redrawing it."""
    slug=escape(client['slug'],quote=True)
    alt=escape(client.get('alt',client['name']),quote=True)
    src='/assets/clients/'+escape(client['file'],quote=True)
    if client['slug']=='jilay':
        art=f'<svg viewBox="130 225 570 225" role="img" aria-label="{alt}" xmlns="http://www.w3.org/2000/svg"><image href="{src}" width="800" height="800"/></svg>'
    else:
        art=f'<img src="{src}" alt="{alt}" width="220" height="80" draggable="false" decoding="async">'
    return f'<span class="client-logo-art" data-logo="{slug}">{art}</span>'

def viewport(id, label, items):
    # One accessible list, one group for the automatic loop and one for dragging.
    copy=f'<div class="reel-group" data-reel-copy aria-hidden="true" inert>{items}</div>'
    return f'<div class="reel-window" id="{id}" tabindex="0" role="region" aria-label="{label} — défilement horizontal"><div class="reel-track"><div class="reel-group" role="list">{items}</div>{copy}{copy}</div></div>'

def clients_band():
    data=read_data('social-proof.json')
    clients=data.get('clients',[]) if isinstance(data,dict) else []
    if not clients:return ''
    cards=''.join(f'<div class="client-plaque" data-client="{escape(c.get("slug",""),quote=True)}" role="listitem">{client_logo(c)}<span>{escape(c["name"])}</span></div>' for c in clients)
    return f'''<section class="client-section reel" data-reel aria-labelledby="clients-heading"><div class="container client-layout"><div class="client-intro"><h2 id="clients-heading">Ils ont fait appel à EDS.</h2></div>{viewport('clients-reel','Les organisations accompagnées par EDS',cards)}</div></section>'''

def testimonials_band():
    reviews = read_data('social-proof.json').get('testimonials', [])
    if not reviews:
        return ''
    stories = []
    for review in reviews:
        attribution = escape(review['company'])
        if review.get('source_kind') == 'Avis Google' and review.get('source_url'):
            url = escape(review['source_url'], quote=True)
            attribution = f'<a href="{url}" target="_blank" rel="noopener noreferrer">{attribution} <span aria-hidden="true">↗</span></a>'
        stories.append(f'''
          <figure class="reader-quote">
            <blockquote><p>{escape(review['quote'])}</p></blockquote>
            <figcaption><strong>{escape(review['name'])}</strong><span>{attribution}</span></figcaption>
          </figure>''')
    marks = ''.join('<i></i>' for _ in stories)
    arrow = '<svg aria-hidden="true" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12h14m-6-6 6 6-6 6"/></svg>'
    return f'''
    <section id="temoignages" class="voices container" aria-labelledby="review-heading">
      <div class="voices-panel">
        <h2 id="review-heading">Après la formation,<br><span>leurs mots.</span></h2>
        <div class="reader-pages" id="avis-participants">{''.join(stories)}</div>
        <div class="reader-controls" hidden>
          <button type="button" data-step="-1" aria-controls="avis-participants" aria-label="Avis précédent">{arrow}</button>
          <span class="reader-marks" aria-hidden="true">{marks}</span>
          <button type="button" data-step="1" aria-controls="avis-participants" aria-label="Avis suivant">{arrow}</button>
        </div>
        <span class="reader-status" role="status" aria-atomic="true"></span>
      </div>
    </section>'''
