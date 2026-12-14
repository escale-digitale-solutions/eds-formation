"""Responsive public templates, retaining the existing SEO and course content."""
from bs4 import BeautifulSoup as B
import re
from art import glyph as icon, objectart,under
import demos,courses
def frag(s):return B(s.strip(),'html.parser')
def sethtml(tag,s):
 tag.clear()
 tag.append(frag(s))
def replace(tag,s):
 tag.replace_with(frag(s))
def row(l,txt,cls='button',k='arrow'):
 return f'<a class="{cls}" href="{l}">{txt}{icon(k)}</a>'
guide='/guides/choisir-formation-ia-entreprise/'
contact='/a-propos/#contact'
ask='/a-propos/?besoin=formation#contact'
task='/a-propos/?besoin=automatisation#contact'
newsURL="https://le-brief-ia-eds.florouss.chatgpt.site/"
cardData=[
('responsable','sensibilisation-ia','Sensibilisation IA','Repérer les risques et protéger les données de son équipe.','Confidentialité, RGPD et AI Act','Dès 2 h','Dès 300 € HT'),
('metier','ia-metier','IA métier','Rédiger, résumer et automatiser les tâches courantes.','Documents et automatisations','8 h','600 € HT / pers.'),
('communication','ia-communication','IA communication','Créer des images, des vidéos et du son pour son activité.','Image, vidéo et son','8 h','600 € HT / pers.'),
('vibe-coding','vibe-coding','Vibe coding','Créer son outil avec l’IA, de l’idée à la mise en ligne.','Cadrage, tests et mise en ligne','7 h','Dès 990 €')]
def common_end(title,txt,link,typ=''):
 return f'''<section class="container invite {typ}" data-contact-section><div><h2>{title}</h2><p>{txt}</p></div>{row(link,'Contacter Florian')}</section>'''
def news():
 return f'''<aside class="container news">{icon('news')}<p><b>Le Brief IA</b> <span>Les actualités de l’IA décryptées par EDS.</span></p><a class="text-link" href="{newsURL}" target="_blank" rel="noopener noreferrer">Lire les actus IA {icon("out")}</a></aside>'''
def home(b):
 pic=b.select_one('.swarm-stage')
 img=pic.img
 img['fetchpriority']='high';img['src']='/assets/essaim/affiche.webp?v=23'
 replace(img,'<picture><source srcset="/assets/essaim/affiche.avif" type="image/avif">'+str(img)+'</picture>')
 hero=f'''<section class="container mast">
 <div class="mast-copy"><p class="eyebrow">Formation IA &amp; automatisation</p>
 <h1>L’IA au service<br> de votre<br> {under("vrai métier.")}</h1>
 <p class="lead">Formez votre équipe à l’IA ou faites-vous accompagner pour automatiser les tâches qui se répètent.</p>
 <div class="mast-actions">{row(contact,'Parlons de votre projet')}{row('/formations/','Voir les formations','text-link','out')}</div>
 <p class="mast-note">{icon("time")} Premier échange offert · 30 min · Sans engagement</p>
 <a href="/a-propos/" class="byline">{icon("pin")}<span><b>Florian Rousseau</b> <span>·</span> Issoudun, Centre-Val de Loire</span></a>
 </div>{pic}</section>'''
 choice=f'''<section class="container zones choice" id="vos-besoins">
 <div><p class="eyebrow">Deux façons d’avancer</p><h2>Formation ou<br> <span>accompagnement&nbsp;?</span></h2></div>
 <div class="two-paths">
 <a href="/formations/"><span class="symbol">{icon('book')}</span><div><h3>Former mon équipe</h3><p>Apprendre à utiliser l’IA sur nos documents, nos contenus et nos outils.</p><b>4 formations · Dès 300 € HT</b></div>{icon('out')}</a>
 <a href="/accompagnement/"><span class="symbol">{icon('auto')}</span><div><h3>Simplifier notre travail</h3><p>Faire mettre en place un assistant ou une automatisation adaptée à nos outils.</p><b>Accompagnement sur devis</b></div>{icon('out')}</a>
 </div></section>'''
 demo=f'''<section class="container showcase zones" id="exemples"><div class="intro-pair"><div><p class="eyebrow">L’IA au quotidien</p><h2>Du concret, <span>dès aujourd’hui.</span></h2></div>{row('/accompagnement/','Voir l’accompagnement','text-link','out')}</div>
 {demos.home_demo()}</section>'''
 clients=b.select_one('.client-section')
 clients.h2.string="Ils ont fait appel à EDS"
 voices=b.select_one('.voices')
 sethtml(voices.h2,'Après la formation,<br> <span>leurs mots.</span>')
 cta=b.select_one('.cta-compact')
 cta.h2.string='Parlons de votre projet.'
 cta.select_one('.cta-conversation-copy p').string='30 minutes avec Florian. Gratuit et sans engagement.'
 sethtml(cta.a,icon('cal')+'Prendre rendez-vous · 30 min')
 sethtml(b.main,hero+str(clients)+choice+demo+str(voices)+str(cta)+news())
def cat(b):
 cards=''
 for i,(tag,slug,title,benefit,sub,h,price) in enumerate(cardData):
  reg='<span class="reg"><img width="21" height="14" alt="" src="/assets/regulation/europe.svg"> RGPD &amp; AI Act</span>' if i==0 else ''
  cards+=f'''<a href="/formations/{slug}/" class="pick pick-{i}" id="{tag}">
  <div class="pick-visual">{objectart(i)}{reg}</div>
  <div class="pick-copy"><h2 id="title-{tag}">{title}</h2><p>{benefit}</p></div>
  <div class="pick-data"><span>{icon('time')}{h}</span><b>{price}</b></div>
  <div class="pick-open"><span>Voir la formation</span>{icon('out')}</div></a>'''
 intro=f'''<section class="container cat-hero">{b.select_one('.breadcrumb')}
 <div class="intro-pair"><div><p class="eyebrow">Formations IA en présentiel</p><h1>Que voulez-vous {under("apprendre ?")}</h1></div>
 <p>À Issoudun ou dans vos locaux, en Centre-Val de Loire. Vous pratiquez sur votre ordinateur avec Florian Rousseau.</p></div></section>
 <section class="container cat-list" id="programmes" aria-label="Choisir une formation">{cards}</section>
 <div class="container cat-help"><div>{icon('people')}<p><b>Vibe coding à deux</b> · 1 490 € au total, soit 745 € par personne.</p></div>
 {row(guide+'#comparatif','Comparer les formations','text-link','out')}</div>
 <section class="container cat-practical zones"><div><p class="eyebrow">Organisation</p><h2>Une journée ou<br> <span>deux demi-journées.</span></h2><p>Les formations de 7 ou 8 heures peuvent se répartir en deux séances. La sensibilisation s’adapte à votre équipe, à partir de deux heures.</p></div>
 <div class="faq-list">
 <details><summary>Comment se déroule une session ?</summary><div class="faq-answer"><p>Nous précisons vos objectifs et votre niveau ensemble. Je vous montre chaque étape, vous essayez sur votre ordinateur et nous reprenons ensemble ce qui bloque.</p></div></details>
 <details><summary>Quel suivi est inclus ?</summary><div class="faq-answer"><p>IA métier et IA communication comprennent 30 jours de suivi. Pour le Vibe coding, vous bénéficiez de 30 minutes dans les 30 jours. Pour la sensibilisation, les modalités dépendent du format choisi.</p></div></details>
 <details><summary>Comment sont calculés les tarifs ?</summary><div class="faq-answer"><p>Pour la sensibilisation, le format et le tarif sont précisés sur devis. Pour IA métier et IA communication, le tarif est dégressif à partir de deux participants. Le Vibe coding coûte 990 € en individuel ou 1 490 € pour deux.</p><p>Les frais de déplacement sont facturés au réel au-delà de 60 km d’Issoudun. Les éventuels abonnements nécessaires sont précisés avant l’engagement.</p></div></details>
 {row('/faq/','Toutes les questions','text-link','out')}</div></section>'''
 sethtml(b.main,intro+common_end('Vous hésitez entre deux formations ?','Un premier échange gratuit pour partir de vos besoins.',ask)+news())
def support(b):
 hero=f'''<section class="container services">{b.select_one('.breadcrumb')}<div class="service-lead"><div>
 <p class="eyebrow">Accompagnement IA &amp; automatisation</p><h1>Moins de saisie.<br>Plus de temps pour <span>votre métier.</span></h1></div>
 <div><p class="lead">Vous recopiez les mêmes informations d’un outil à l’autre ? Je vous aide à relier ces outils et à préparer les tâches que votre équipe doit valider.</p>{row(task,'Contacter Florian')}<p class="fine">Premier échange offert · Accompagnement sur devis</p></div></div></section>
 <section class="container service-sim" id="exemples" aria-label="Simulation d’une relance de devis">{demos.support_demo()}</section>'''
 examples=b.select_one('.support-examples')
 for tag,new in zip(examples.select('h3'),['Éviter la double saisie','Préparer un premier jet','Partager une méthode']):
  tag.string=new
 for z in examples.select('.support-result'):z.decompose()
 for z in examples.select('.support-index'):z.decompose()
 proc=b.select_one('.support-process')
 proc.select_one('.support-heading > p').decompose()
 sethtml(proc.select_one('h2'),'Du premier essai à <span>la prise en main.</span>')
 proc.select_one('.support-handoff h3').string="Un devis détaillé"
 proc.select_one('.support-handoff p').decompose()
 blocks=f'''<section class="container zones jobs"><div><p class="eyebrow">Dans votre équipe</p><h2>Qu’aimeriez-vous <span>arrêter de refaire ?</span></h2></div>{examples}</section>
 {proc}<section class="container guard"><div><p class="eyebrow">Données et contrôle</p><h2>Vous gardez la décision.</h2><p>Ensemble, nous définissons les données utilisables, les droits d’accès et les étapes où une personne doit vérifier le résultat avant toute action.</p></div>
 <div class="integrations"><span>Selon vos besoins</span><div><img src="/assets/brands/n8n.svg" alt="n8n" width="104" height="21" loading="lazy"></div><div><img src="/assets/brands/make.svg" alt="Make" width="88" height="28" loading="lazy"></div><div>Google Workspace</div></div></section>
 {b.select_one('.support-faq')}'''
 sethtml(b.main,hero+blocks+common_end('Une tâche à simplifier ?','Parlons de vos outils et de votre façon de travailler.',task))
def about(b):
 portrait=b.select_one('.snapshot-round img')
 del portrait['loading']
 links=b.select_one('.contact-routes')
 for a in links.select('.contact-route-arrow'):sethtml(a,icon('out'))
 links.select_one('.contact-route-booking strong').string='Prendre rendez-vous · 30 min'
 links.select_one('.contact-route-booking .contact-route-copy span').string='Choisir un créneau sur Calendly'
 intro=f'''<div class="container profile-top">{b.select_one('.breadcrumb')}</div>
 <section class="container profile" id="contact" data-contact-section>
 <div class="bio"><p class="eyebrow">À propos &amp; contact</p><h1>Faisons <span>connaissance.</span></h1>
 <div class="identity">{portrait}<div><b>Florian Rousseau</b><span>Fondateur d’Escale Digitale Solutions</span></div></div>
 <p>À Issoudun, j’aide les professionnels à prendre en main l’IA et à simplifier le travail de leur équipe. Vous échangez directement avec moi, de la première question jusqu’au suivi.</p></div>
 <div class="contact-box"><h2>Parlons de votre projet.</h2><p id="request-topic" hidden></p><p>Le premier échange est gratuit, sans engagement.</p>{links}</div></section>'''
 approach=b.select_one('.about-approach')
 sethtml(approach.h2,'Ma façon de <span>travailler.</span>')
 approach.select_one('.eyebrow').string='Sur le terrain'
 sethtml(approach.select_one('.about-local > span'),icon("pin"))
 faq=b.select_one('.about-faq')
 faq.select_one('.eyebrow').string='Questions fréquentes'
 faq.h2.string="Avant le rendez-vous"
 faq.select_one('h2 + p').decompose()
 sethtml(b.main,intro+str(approach)+str(faq))
def info_pages(b,r):
 if r=='faq':
  groups=b.select('main .section')[:3]
  links=''
  for group,k,label in zip(groups,['debuter','organisation','donnees'],['Débuter','Organisation et tarifs','Outils et données']):
   group['id']=k
   group.select_one('.eyebrow').decompose()
   links+=f'<a href="#{k}">{label}</a>'
  sethtml(b.h1,'Vos questions <span>sur l’IA et les formations.</span>')
  b.select_one('.page-hero .lead').decompose()
  b.select_one('.page-hero').append(frag(f'<nav aria-label="Rubriques FAQ" class="toc">{links}</nav>'))
  replace(b.select('main .section')[-1], common_end('Une autre question ?','Échangez directement avec Florian.',contact))
 elif r=='mentions-legales':
  links=''
  for a,k in zip(b.select('.legal-content article'),['editeur','hebergement','demandes','droits','cookies','contenus','prestations']):
   a['id']=k
   links+=f'<a href="#{k}">{a.h2.get_text(strip=True)}</a>'
  b.select_one('.page-hero').append(frag(f'<nav aria-label="Rubriques légales" class="toc">{links}</nav>'))
 else:
  b.select_one('.guide-toc')['class'].append('toc')
  for i,t in enumerate(b.select('tbody tr')):
   t['class']=['pick-'+str(i)]
   t.select_one("td:last-child br").replace_with(" · ")
def shared(b,r,css,js):
 b.body['class']=['eds', ('home' if not r else 'page-'+r.split('/')[0])]
 b.html['lang']='fr'
 for t in b.select('link[rel="preload"],link[rel="stylesheet"],script[src]'):t.decompose()
 b.head.append(frag('<link rel="preload" href="/assets/fonts/manrope.woff2" as="font" type="font/woff2" crossorigin><link rel="preload" href="/assets/fonts/hanken-grotesk-400-700-latin.woff2" as="font" type="font/woff2" crossorigin>'))
 for name in ['site']+css:
  b.head.append(frag(f'<link rel="stylesheet" href="/assets/{name}.css?v=23">'))
 for file in ['site.js']+js:
  t='type="module"' if file.endswith('mjs') else 'defer'
  version=24 if file=='reels.js' else 23
  b.head.append(frag(f'<script {t} src="/assets/{file}?v={version}"></script>'))
 for a in b.select('a[href^="https://eds-formation.fr/"]'):
  a['href']=a['href'].replace('https://eds-formation.fr/','/')
 for el in b.select('a span[aria-hidden="true"]'):
  if el.get_text(strip=True)=='↗':replace(el, icon('out'))
 for a in b.select('a'):
  if a.string and '↗' in str(a.string):a.string=str(a.string).replace("↗","").strip()
 sethtml(b.select_one('.menu-toggle'),icon('bars')+icon('cross'))
 sethtml(b.select_one('.back-top'),icon('up'))
 sethtml(b.select_one('.header-cta'),icon('message')+'Contacter Florian')
 sethtml(b.select_one('.mobile-sticky a'),icon('cal')+'Prendre rendez-vous · 30 min')
 b.select_one('.footer-top .footer-col:last-child a').string='Contacter Florian'
 b.select_one('.footer-brand p').string='Formation IA et automatisation à Issoudun et en Centre-Val de Loire.'
 for el in b.select('br'):
  if el.next_sibling is not None and isinstance(el.next_sibling,str) and not el.next_sibling.startswith(" "):
   el.insert_after(' ')
 for a in b.select('main a.button'):
  if '#contact' in a['href'] and 'Contacter Florian' not in a.get_text() and r: sethtml(a,'Contacter Florian'+icon('arrow'))
 for t in b.select('.course-section, .choice, .showcase .intro-pair, .support-examples article, .support-steps li, .about-approach li, .invite, .cat-practical'):
  t['data-rise']=''
 for el in b.select('main h1 > span,main h2 > span'):
  if isinstance(el.previous_sibling,str) and not el.previous_sibling.endswith(" "):el.insert_before(' ')
 for t in b.select('main p,main h1,main h2,main h3,main li,main td,main .pick-data,main .faq-answer'):
  for x in t.find_all(string=True):
   if x.parent.name not in ['script','style']:
    out=re.sub(r'(?<=\d) (?=\d{3}\b|€|%|h\b|min\b|km\b)', '\u00a0',x)
    out=re.sub(r' (?=[?!:])','\u00a0',out)
    if out!=x:x.replace_with(out)
 html=str(b).replace('viewbox=','viewBox=').replace('preserveaspectratio=','preserveAspectRatio=').replace('pathlength=','pathLength=')
 return html

def render(markup, r):
 b=B(markup,'html.parser')
 css=[];js=[]
 if not r:
  home(b);css=['globe','home-voices','demos','clients'];js=['reels.js','home-voices.js','essaim/player.mjs','demos.js']
 elif r=='formations':
  cat(b); css=['catalogue']
 elif r.startswith('formations/'):
  courses.apply(b,r); css=['seo','pages','courses'];js=['courses.js']
 elif r=='accompagnement':
  support(b);css=['pages','demos'];js=['demos.js']
 elif r=='a-propos':
  about(b);css=['pages']
 elif r=='404':
  sethtml(b.select_one('.error-page a'), 'Revenir à l’accueil'+icon('arrow'))
 else:
  info_pages(b,r);css=['seo','pages']
 return shared(b,r,css,js)
