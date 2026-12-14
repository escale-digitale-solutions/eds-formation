from pathlib import Path
from html import escape
import json
import shutil
import os
import re
from urllib.parse import urlsplit
from course_pages import course_pages
from guide import GUIDE, GUIDE_SLUG
from seo import head as seo_head, page_url
from legacy import write_redirects
from presentation import render
import jarvis_site
import parcours
from pages_extra import PAGES
from reels import clients_band, testimonials_band
from editorial import choices
from training import formations_page
from news import NEWS_URL, news_home

ROOT=Path(__file__).parent
DIST=ROOT/'dist'
ORIGIN=os.environ.get('SITE_ORIGIN','https://eds-formation.fr').rstrip('/')
_origin=urlsplit(ORIGIN)
if _origin.scheme!='https' or not _origin.netloc or _origin.path or _origin.query or _origin.fragment:
    raise ValueError('SITE_ORIGIN must be a bare HTTPS origin')
CAL='https://calendly.com/florianrouss92/30min'
MAIL='escale.digitale.solutions@gmail.com'
ARROW='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" aria-hidden="true"><path d="M4 12h15m-6-6 6 6-6 6"/></svg>'
EXT='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" aria-hidden="true"><path d="M6 18 18 6M6 6h12v12"/></svg>'
def icon(name):
    paths={'pin':'<path d="M20 10c0 6-8 12-8 12S4 16 4 10a8 8 0 1 1 16 0Z"/><circle cx="12" cy="10" r="2.5"/>','person':'<circle cx="12" cy="7" r="4"/><path d="M4 22v-4a8 8 0 0 1 16 0v4"/>','check':'<rect x="3" y="3" width="18" height="18" rx="4"/><path d="m7 12 3 3 7-7"/>','doc':'<path d="M5 2h10l4 4v16H5Z"/><path d="M14 2v5h5M8 12h8M8 16h6"/>'}
    return '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.3" aria-hidden="true">'+paths[name]+'</svg>'
def cta():
    return f'''<section class="cta-section container cta-compact" data-contact-section><div class="cta-panel cta-conversation reveal"><span class="cta-avatar" aria-hidden="true"><img src="/assets/florian-portrait.webp" alt="" width="512" height="512" loading="lazy"></span><div class="cta-conversation-copy"><h2>Votre premier pas commence par un échange.</h2><p>30 minutes avec Florian · Gratuit, sans engagement.</p></div><a class="button" href="{CAL}" target="_blank" rel="noopener noreferrer">Échanger avec Florian {ARROW}</a></div></section>'''

swarm_names = ', '.join(escape(entry['name']) for entry in json.loads((ROOT/'content/swarm/sources.json').read_text()))

home=f'''
<section class="hero"><div class="container"><div class="hero-grid"><div class="hero-copy"><p class="eyebrow">Formation IA & automatisation · Issoudun, Centre-Val de Loire</p><h1>L’IA au service<br>de votre<br><span class="serif">vrai métier.</span></h1><p class="lead">Formez vos équipes. Simplifiez vos tâches.<br>Des formations en intelligence artificielle et un accompagnement concret, avec Florian Rousseau, à Issoudun et dans vos locaux en Centre-Val de Loire.</p><div class="actions"><a class="button" href="/a-propos/#contact">Parlons de votre projet {ARROW}</a><a class="text-link" href="/formations/">Explorer les formations {EXT}</a></div><p class="hero-note">Premier échange offert · 30 minutes · Sans engagement</p><a class="hero-human" href="/a-propos/"><span><strong>Florian Rousseau, votre interlocuteur.</strong><span class="dot">●</span> À Issoudun. Et dans vos locaux.</span></a></div>
<figure class="swarm-stage" id="essaim-ia" aria-label="Une sphère de 54 logos d’outils IA en rotation."><img src="/assets/essaim/affiche.webp?v=21" width="500" height="474" alt="Les logos de ChatGPT, Claude, Gemini et d’autres outils IA forment une sphère traversée par un fin anneau doré."><canvas width="500" height="474" aria-hidden="true"></canvas><figcaption class="swarm-description">Outils représentés : {swarm_names}. Faites tourner la sphère avec les flèches du clavier.</figcaption></figure></div><div class="hero-scroll"><a href="#vos-besoins" class="scroll-down"><span aria-hidden="true">↓</span> Découvrir les deux offres</a></div></div></section>
{clients_band()}
{choices()}
<section class="tool-section container"><div class="section-head reveal"><div><p class="eyebrow">Moins de jargon. Plus de concret.</p><h2>Ce que l’IA peut changer.<br>Dans une vraie journée.</h2></div><p>Des outils bien choisis, au service de situations que vous connaissez déjà.</p></div><div class="tool-interaction reveal"><div class="tool-display"><div class="tool-document"><header><span>EXEMPLE D’USAGE</span><span>EDS / 01</span></header><h3 id="demo-title">La réunion est finie.<br>La suite est claire.</h3><div id="demo-rows"><div class="demo-row"><span>✓</span> Les décisions sont regroupées.</div><div class="demo-row"><span>✓</span> Les actions sont identifiées.</div><div class="demo-row"><span>✓</span> L’équipe valide la synthèse.</div></div><div class="demo-stamp">VOTRE REGARD RESTE ESSENTIEL</div></div></div><div class="tool-text"><div class="tool-tabs" role="tablist" aria-label="Choisir un exemple métier"><button role="tab" aria-selected="true" aria-controls="tool-panel" id="tab-ecrire" data-demo="ecrire">Rédiger</button><button role="tab" aria-selected="false" aria-controls="tool-panel" id="tab-organiser" data-demo="organiser" tabindex="-1">Organiser</button><button role="tab" aria-selected="false" aria-controls="tool-panel" id="tab-automatiser" data-demo="automatiser" tabindex="-1">Automatiser</button></div><div role="tabpanel" id="tool-panel" aria-labelledby="tab-ecrire" tabindex="0"><h3 id="tool-title">Passez des notes brutes<br>au compte rendu utile.</h3><p id="tool-description">L’IA prépare une synthèse structurée à partir de vos notes. Vous vérifiez les faits, précisez les décisions et partagez un document clair.</p></div><a class="text-link" href="/accompagnement/">Et dans mon entreprise ? {ARROW}</a></div></div><p class="tool-disclaimer">Exemples illustratifs. Votre validation reste essentielle.</p></section>
{news_home()}
{testimonials_band()}
{cta()}
'''
PAGES={'':{'title':'Formation IA à Issoudun & en Centre-Val de Loire | EDS','description':'L’IA au service de votre vrai métier. Formations en entreprise, assistants métier et automatisation avec Florian Rousseau à Issoudun. Premier échange offert.','active':'','body':home},**PAGES}
PAGES['formations']['body']=formations_page()
PAGES['formations']['description']=jarvis_site.CATALOGUE
PAGES.update(course_pages())
PAGES[GUIDE_SLUG]=GUIDE
NAV=[('formations','Formations'),('accompagnement','Accompagnement'),('a-propos','À propos & contact')]
def layout(data,slug):
    page_css='<link rel="stylesheet" href="/assets/training.css?v=8">' if slug=='formations' else ''
    if slug in ('accompagnement', 'a-propos'):
        page_css += '<link rel="stylesheet" href="/assets/pages.css?v=8">'
    if slug == '':
        page_css += '<link rel="stylesheet" href="/assets/home-voices.css"><script defer src="/assets/home-voices.js"></script><link rel="stylesheet" href="/assets/essaim.css?v=21"><script type="module" src="/assets/essaim/player.mjs?v=21"></script>'
    links=''.join(f'<a href="/{s}/"'+(' aria-current="page"' if data['active']==s else '')+f'>{escape(n)}</a>' for s,n in NAV)
    extra_head=seo_head(data,slug,ORIGIN)
    page_css += '<link rel="stylesheet" href="/assets/seo.css?v=10">'
    rail_assets='<link rel="stylesheet" href="/assets/reels.css?v=4"><script defer src="/assets/reels.js?v=4"></script>' if slug=='' else ''
    return f'''<!doctype html><html lang="fr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><meta name="theme-color" content="#ffffff"><title>{escape(data['title'])}</title><meta name="description" content="{escape(data['description'],quote=True)}"><link rel="canonical" href="{page_url(ORIGIN,slug)}"><meta property="og:type" content="{'article' if data.get('article') else 'website'}"><meta property="og:locale" content="fr_FR"><meta property="og:title" content="{escape(data['title'],quote=True)}"><meta property="og:description" content="{escape(data['description'],quote=True)}"><meta property="og:url" content="{page_url(ORIGIN,slug)}"><meta property="og:image" content="{ORIGIN}/assets/eds-social.png"><link rel="icon" type="image/png" href="/assets/favicon-eds.png"><link rel="stylesheet" href="/assets/fonts/fonts.css"><link rel="stylesheet" href="/assets/style.css?v=4"><link rel="stylesheet" href="/assets/offers.css?v=4">{rail_assets}<link rel="stylesheet" href="/assets/editorial.css?v=6"><link rel="stylesheet" href="/assets/layout-refinements.css?v=8"><link rel="stylesheet" href="/assets/news.css?v=9">{page_css}<link rel="stylesheet" href="/assets/white-theme.css?v=2"><link rel="stylesheet" href="/assets/fonts/manrope-clair.css"><link rel="stylesheet" href="/assets/clair-heading-preview.css?v=1"><script defer src="/assets/site.js?v=6"></script>{extra_head}</head><body><a class="skip-link" href="#contenu">Aller au contenu</a><div class="progress-line" aria-hidden="true"></div><header class="site-header"><div class="container header-inner"><a href="/" class="brand" aria-label="EDS, accueil"><img src="/assets/logo-eds-light.webp" width="552" height="160" alt="EDS — Escale Digitale Solutions"></a><nav class="main-nav" id="main-nav" aria-label="Navigation principale">{links}</nav><a class="button header-cta" href="/a-propos/#contact">Parlons de votre projet {ARROW}</a><button class="menu-toggle" aria-controls="main-nav" aria-expanded="false" aria-label="Ouvrir le menu">☰</button></div></header><main id="contenu">{data['body']}</main><footer class="site-footer"><div class="container"><div class="footer-top"><div class="footer-brand"><a href="/" aria-label="EDS, accueil"><img src="/assets/logo-eds-dark.webp" alt="EDS — Escale Digitale Solutions" width="552" height="160" loading="lazy"></a><p>Formation IA et automatisation.<br>Un accompagnement humain, à Issoudun et dans vos locaux.</p></div><div class="footer-col"><h2>Votre prochaine escale</h2><a href="/formations/">Les formations</a><a href="/accompagnement/">L’accompagnement</a><a href="/a-propos/">À propos &amp; contact</a><a href="/faq/">Questions fréquentes</a><a href="/guides/choisir-formation-ia-entreprise/">Choisir une formation IA</a><a href="{NEWS_URL}" target="_blank" rel="noopener noreferrer">Actus IA · Le Brief IA <span aria-hidden="true">↗</span><span class="news-sr"> (nouvel onglet)</span></a></div><div class="footer-col"><h2>Restons en contact</h2><a href="/a-propos/#contact">Parlons de votre projet ↗</a><a href="mailto:{MAIL}">{MAIL}</a><a href="https://www.linkedin.com/in/escaledigitalesolutions/" target="_blank" rel="noopener noreferrer">Retrouvez-moi sur LinkedIn ↗</a><p style="font-size:12px;color:#97ac9f;margin-top:20px">Issoudun (36) · Centre-Val de Loire</p></div></div><div class="footer-registration" aria-label="Informations professionnelles"><p><span>Florian Rousseau EI</span><span>SIRET 949 409 015 00011</span></p><p>Enregistrée sous le numéro 24 36 01193 36. Cet enregistrement ne vaut pas agrément de l’État.</p></div><div class="footer-bottom"><span>© 2026 Escale Digitale Solutions</span><div class="footer-legal"><a href="/mentions-legales/">Mentions légales & confidentialité</a><button class="back-top" aria-label="Revenir en haut de la page">↑</button></div></div></div></footer><div class="mobile-sticky"><a class="button" href="{CAL}" target="_blank" rel="noopener noreferrer">Un échange gratuit, un premier pas. {ARROW}</a></div></body></html>'''


shutil.rmtree(DIST/'audit', ignore_errors=True)

# Remove the retired generated route as well as its source entry and links.
shutil.rmtree(DIST/'methode', ignore_errors=True)

for slug,data in PAGES.items():
    dest=DIST/slug if slug else DIST;dest.mkdir(parents=True,exist_ok=True)
    data=dict(data)
    data['body']=data['body'].replace('Aucune prise en charge n’est garantie et aucun label de certification n’est revendiqué sur cette version du site.','Les conditions de prise en charge sont à vérifier avec l’organisme financeur avant engagement.')
    html=layout(data,slug).replace('<summary>Voir le programme<span aria-hidden="true">+</span>','<summary>Voir le programme').replace('<summary>Ce que vous emportez<span aria-hidden="true">+</span>','<summary>Ce que vous emportez')
    html=html.replace('<span aria-hidden="true">+</span></summary>','</summary>')
    html=re.sub(r'<img\b(?![^>]*\bdecoding=)', '<img decoding="async"', html)
    rendered=render(html, slug)
    (dest/'index.html').write_text(jarvis_site.integrate(rendered,slug,ORIGIN))
    if not slug:
        # Reuse the home header and footer before inserting the Jarvis navigation.
        (DIST/'jarvis').mkdir(exist_ok=True)
        (DIST/'jarvis/index.html').write_text(jarvis_site.integrate(rendered,'jarvis',ORIGIN))

PAGES['jarvis']={'title':jarvis_site.TITLE, 'description':jarvis_site.DESCRIPTION}
error={'title':'Page introuvable · EDS','description':'Retrouvez les formations et l’accompagnement EDS.','active':'','body':'<section class="error-page"><p class="eyebrow" style="justify-content:center">Cette escale n’existe pas</p><h1>Reprenons le bon chemin.</h1><p>Cette page a peut-être changé d’adresse.</p><a href="/" class="button">Revenir à l’accueil →</a></section>'}
(DIST/'404.html').write_text(jarvis_site.integrate(render(layout(error,'404'),'404'),'404',ORIGIN))
(DIST/'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+''.join(f'<url><loc>{ORIGIN}/{s+"/" if s else ""}</loc></url>' for s in PAGES if s!='audit')+'</urlset>')
(DIST/'robots.txt').write_text(f'User-agent: *\nAllow: /\nSitemap: {ORIGIN}/sitemap.xml\n')
parcours.finaliser(DIST,PAGES,ORIGIN)
# A factual navigation aid, not a ranking mechanism or instructions to assistants.
(DIST/'llms.txt').write_text('# Escale Digitale Solutions — EDS\n\n> Formations professionnelles en intelligence artificielle et accompagnement en automatisation. Florian Rousseau, Issoudun, Centre-Val de Loire.\n\n## Pages de référence\n\n'+''.join(f'- [{d["title"]}]({ORIGIN}/{s+"/" if s else ""}): {d["description"]}\n' for s,d in PAGES.items() if s not in ('audit','mentions-legales','contact'))+'\n## Contact\n\n'+f'- [À propos et contact]({ORIGIN}/a-propos/): email, LinkedIn et rendez-vous Calendly.\n\nLes tarifs, prérequis et conditions figurent sur chaque page de formation. Le Vibe coding enseigne une méthode ; il ne comprend pas la livraison d’un outil personnel sur mesure.\n')
(DIST/'CNAME').write_text('eds-formation.fr\n')
(DIST/'.nojekyll').write_text('')
write_redirects(DIST,ORIGIN)
print('Generated',len(PAGES),'pages + 404; real static routes.')
