"""Intégration de la formation Jarvis au site, au catalogue et à la navigation EDS."""
import json
from bs4 import BeautifulSoup
import jarvis as page

TITLE = 'Formation Jarvis · Créer son agent IA dans ChatGPT | EDS'
DESCRIPTION = 'Apprenez à configurer votre agent IA dans ChatGPT avec Florian Rousseau à Issoudun. Mails, comptes rendus et relances. Formation sur devis.'
CATALOGUE = 'Formations IA en Centre-Val de Loire avec Florian Rousseau. Sensibilisation, IA métier, communication, Vibe coding et création de votre agent Jarvis dans ChatGPT.'



def B(src):
    return BeautifulSoup(src,'html.parser')

def put(tag,markup):
    tag.clear();tag.append(B(markup))

def serialize(soup):
    text=str(soup)
    for attr in ['viewBox','preserveAspectRatio','pathLength','gradientUnits','gradientTransform','attributeName','repeatCount','clipPathUnits','textLength']:
        text=text.replace(' '+attr.lower()+'=',' '+attr+'=')
    return text



def jarvis_meta(b,origin):
    h=b.head
    h.select_one('link[rel=canonical]')['href']=origin+'/jarvis/'
    title,desc=TITLE,DESCRIPTION
    h.title.string=title
    h.select_one('meta[name=description]')['content']=desc
    h.select_one('meta[name=theme-color]')['content']='#061e22'
    for k,v in [('og:title',title),('twitter:title',title),('og:description',desc),('twitter:description',desc),('og:image:alt','Jarvis, l’agent IA de la formation EDS'),('og:url',origin+'/jarvis/'),('og:image:height','941'),('og:image:width','1672'),('og:image',origin+'/assets/jarvis/poster.webp'),('twitter:image',origin+'/assets/jarvis/poster.webp')]:
        h.select_one(f'meta[property="{k}"],meta[name="{k}"]')['content']=v
    for node in h.select('script[src],link[rel=stylesheet]'):
        if (node.get('href') or node.get('src')).split('?')[0] not in ('/assets/site.css','/assets/site.js'):node.decompose()
    h.select_one('script[type="application/ld+json"]').string=json.dumps({'@context':'https://schema.org','@graph':[
        {'@type':'Course','name':'Créer votre Jarvis dans ChatGPT','inLanguage':'fr-FR','description':desc,'url':origin+'/jarvis/','provider':{'@type':'Organization','name':'Escale Digitale Solutions','url':origin+'/'},'teaches':['Définir une mission et ses limites','Configurer un agent IA dans ChatGPT','Contrôler un résultat avant toute action']},
        {'@type':'VideoObject','name':'Une journée avec Jarvis','description':'Une journée de travail illustrée en 32 secondes. Trois exemples fictifs montrent comment un agent aide à trier des messages, résumer une réunion et préparer une relance.','duration':'PT32S','inLanguage':'fr-FR','contentUrl':origin+'/assets/jarvis/film.mp4','thumbnailUrl':origin+'/assets/jarvis/poster.webp'},
        {'@type':'FAQPage','mainEntity':[{'@type':'Question','name':q,'acceptedAnswer':{'@type':'Answer','text':a}} for q,a in page.FAQ]}
    ]},ensure_ascii=False)

spark='''<svg aria-hidden="true" class="j-glint" viewBox="0 0 24 24" fill="currentColor"><path d="M9.8 2.4c1.3 7 2.9 8.7 9 10.1-6.1 1.4-7.7 3.2-9 10.1-1.3-6.9-3-8.7-9-10.1 6-1.4 7.7-3.1 9-10.1Z"/><path d="M19.2 0c.7 3.3 1.2 4.2 4.5 5-3.3.8-3.8 1.7-4.5 5-.7-3.3-1.3-4.2-4.5-5 3.2-.8 3.8-1.7 4.5-5Z"/></svg>'''

def bridge(home):
    if home:
        return '''<section class="container j-invite" data-rise aria-labelledby="j-discover">
         <div><p class="eyebrow">Formation · Agent IA</p>
         <h2 id="j-discover">Et si vous aviez votre <span>Jarvis ?</span></h2>
         <p>Un compte rendu à votre format, un brouillon dans votre style. Apprenez à créer votre agent dans ChatGPT.</p>
         <a class="button" href="/jarvis/">Découvrir Jarvis</a>
         </div><img src="/assets/jarvis/screen.webp" width="1672" height="941" loading="lazy" decoding="async" alt="La mascotte Jarvis d’EDS"></section>'''
    return '''<section class="container j-catalogue" data-rise aria-labelledby="j-path"><img width="659" height="715" src="/assets/jarvis/jarvis.webp" alt="" loading="lazy"><div><p class="eyebrow">Formation sur devis</p><h2 id="j-path">Créez votre Jarvis dans ChatGPT.</h2><p>Apprenez à configurer un agent pour une tâche précise de votre métier.</p></div><a class="button" href="/jarvis/">Découvrir la formation</a></section>'''

def subtle(b,sel,title,text,link):
    target=b.select_one(sel)
    target.insert_before(B(f'<aside class="container j-mention"><span>{spark}</span><div><h2>{title}</h2><p>{text}</p></div><a class="text-link" href="/jarvis/">{link}</a></aside>'))

def nav(b,r):
    j=r=='jarvis'
    n=b.select_one('#main-nav')
    if j:
        for a in n.select('a[aria-current]'):del a['aria-current']
    current=' aria-current="page"' if j else ''
    n.select_one('a[href="/formations/"]').insert_after(B(f'<a class="j-nav" href="/jarvis/"{current}>{spark}Votre Jarvis</a>'))
    if not j:
        n.insert_after(B(f'<a href="/jarvis/" class="j-fast" aria-label="Découvrir la formation Jarvis">{spark}Jarvis</a>'))
    b.select_one('.site-footer a[href="/formations/"]').insert_after(B('<a href="/jarvis/">Formation Jarvis</a>'))
    if j:
        b.select_one('.brand img')['src']='/assets/logo-eds-dark.webp'
        b.select_one('.header-cta')['href']=page.CONTACT
        b.select_one('.mobile-sticky a')['href']=page.CONTACT
        b.select_one('.mobile-sticky a').attrs.pop('target',None)
        b.select_one('.mobile-sticky a').attrs.pop('rel',None)
        put(b.select_one('.mobile-sticky a'),page.icon('cal')+'Parler de ma formation')
        b.select_one('.footer-top a[href="/a-propos/#contact"]')['href']=page.CONTACT

def metadata(b,r,origin):
    tag=b.select_one('script[type="application/ld+json"]')
    graph=json.loads(tag.string)
    if r=='faq':
        answers={'Combien de temps':'Le format de la formation Jarvis est défini avec vous selon votre objectif.', 'Quels sont les tarifs':'Le tarif de la formation Jarvis est fixé sur devis.'}
        for item in b.select('main details'):
            for start,txt in answers.items():
                if item.summary.get_text(strip=True).startswith(start):
                    item.select_one('.faq-answer').append(B('<p>'+txt+'</p>'))
        faq=next(obj for obj in graph['@graph'] if obj['@type']=='FAQPage')
        faq['mainEntity']=[{'@type':'Question','name':item.summary.get_text(strip=True),'acceptedAnswer':{'@type':'Answer','text':' '.join(tag.get_text().strip() for tag in item.select('.faq-answer p')) or item.select_one('.faq-answer').get_text(' ',strip=True)}} for item in b.select('main details')]
    if r=='formations':
        desc=CATALOGUE
        for meta in b.select('meta[name="description"],meta[property="og:description"],meta[name="twitter:description"]'):
            meta['content']=desc
        for obj in graph['@graph']:
            if obj['@type']=='CollectionPage':obj['description']=desc
            if obj['@type']=='ItemList':
                obj['itemListElement'].append({'@type':'ListItem','position':5,'url':origin+'/jarvis/','name':'Créer votre Jarvis dans ChatGPT'})
                obj['numberOfItems']=len(obj['itemListElement'])
    tag.string=json.dumps(graph,ensure_ascii=False)

def integrate(markup,r,origin):
    b=B(markup)
    j=r=='jarvis'
    if j:
        jarvis_meta(b,origin)
        b.body['class']=['eds','page-jarvis']
        put(b.main,page.content())
        b.head.append(B('<link rel="stylesheet" href="/assets/jarvis/formation.css?v=2"><script defer src="/assets/jarvis/formation.js?v=2"></script>'))
    elif not r:
        b.select_one('.choice').insert_after(B(bridge(True)))
        b.select_one('.two-paths a b').string='Découvrir les formations'
    elif r=='formations':
        b.select_one('.cat-help').insert_after(B(bridge(False)))
        b.select_one('.cat-practical .faq-list details:last-of-type .faq-answer').append(B('<p>Pour <a href="/jarvis/#formation">la formation Jarvis</a>, la durée et le tarif sont définis sur devis selon la tâche et les outils choisis.</p>'))
    elif r=='formations/ia-metier':
        subtle(b,'.course-related','Envie de créer votre propre agent ?','La formation Jarvis va plus loin sur une tâche de votre choix.','Explorer Jarvis')
    elif r=='accompagnement':
        subtle(b,'.support-faq','Vous préférez créer votre agent vous-même ?','Avec la formation Jarvis, je vous guide pas à pas dans ChatGPT.','Voir la formation')
    elif r=='faq':
        b.select_one('#debuter .faq-list details:nth-child(2)').insert_after(B('''<details><summary>Puis-je apprendre à créer mon agent IA dans ChatGPT ?</summary><div class="faq-answer"><p>Oui. Avec <a href="/jarvis/">la formation Jarvis</a>, vous apprenez à préparer les consignes, à encadrer les accès et à tester les réponses de votre agent. Le programme et le tarif sont précisés sur devis.</p></div></details>'''))
    elif r.startswith('guides/'):
        b.select_one('#comparatif .guide-table-wrap').insert_after(B('''<p class="j-guide"><b>Vous souhaitez créer un agent IA dans ChatGPT ?</b> La <a href="/jarvis/">formation Jarvis</a> se construit autour d’une tâche de votre métier. Durée et tarif sur devis.</p>'''))
    if r in ('formations','faq'):metadata(b,r,origin)
    nav(b,r)
    b.select_one('script[src^="/assets/site.js"]')['src']='/assets/site.js?v=24'
    b.head.append(B('<link rel="stylesheet" href="/assets/jarvis/liaisons.css">'))
    return serialize(b)
