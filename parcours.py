"""Parcours en deux niveaux. Le niveau 2 est illustré par la page Jarvis existante."""
from pathlib import Path
from bs4 import BeautifulSoup
import json
import programmes
L1='/formations/ia-metier/'
L2='/jarvis/'
GUIDE='/guides/choisir-formation-ia-entreprise/'
def B(t):return BeautifulSoup(t,'html.parser')
def put(tag,markup):
    tag.clear()
    tag.append(B(markup))
def write(path,b):
    s=str(b)
    for attr in ['viewBox','preserveAspectRatio','pathLength','gradientUnits','gradientTransform','attributeName','repeatCount','clipPathUnits','textLength','filterUnits','stdDeviation','markerWidth','markerHeight','refX','refY']:
        s=s.replace(' '+attr.lower()+'=',' '+attr+'=')
    path.write_text(s)
def icon(k):
    shapes={'arrow':'M5 12h14m-6-6 6 6-6 6','back':'M19 12H5m6-6-6 6 6 6','down':'M6 9l6 6 6-6','check':'m5 12 4 4 10-10','up':'M6 18 18 6M6 6h12v12'}
    return f'<svg class="p-ico" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.85" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="{shapes[k]}"/></svg>'
def levels(n):
    def level(num,name,url):
        current=' aria-current="page"' if num==n else ''
        return f'<a href="{url}"{current}>Niveau {num}<span> · {name}</span></a>'
    return f'''<div class="p-topline"><a class="p-back" href="/formations/">{icon('back')} Formations</a><nav class="p-switch" aria-label="Niveaux de la formation IA métier">{level(1,'Pratique',L1)}{level(2,'Jarvis',L2)}</nav></div>'''
def details(label,answer):
    return f'<details><summary>{label}</summary><div class="faq-answer"><p>{answer}</p></div></details>'
def head(b,title,desc):
    b.title.string=title+' | EDS'
    for m in b.select('meta[property="og:title"],meta[name="twitter:title"]'):m['content']=b.title.string
    for m in b.select('meta[name="description"],meta[property="og:description"],meta[name="twitter:description"]'):m['content']=desc
def common(b,r):
    b.select_one('.j-nav').decompose()
    quick=b.select_one('.j-fast')
    if r in ['formations','jarvis'] or r.startswith('formations/'):
        if quick:quick.decompose()
        b.select_one('#main-nav a[href="/formations/"]')['aria-current']='page'
    elif quick:
        quick['href']='/formations/'
        quick['aria-label']='Voir les formations'
        quick.string='Formations'
    b.select_one('.site-footer a[href="/jarvis/"]').string='IA métier · Niveau 2 avec Jarvis'
    b.select_one('script[src^="/assets/site.js"]')['src']='/assets/site.js?v=25'
    b.head.append(B('<link rel="stylesheet" href="/assets/parcours.css?v=2">'))
    if r=='':
        x=b.select_one('.j-invite')
        x.select_one('.eyebrow').string='IA métier · Niveau 2'
        x.select_one('h2 + p').string='Vous utilisez déjà l’IA ? Apprenez à lui confier une tâche régulière, avec vos consignes et vos modèles.'
        put(x.a,'Découvrir le niveau 2 '+icon('arrow'))
    if r=='accompagnement':
        x=b.select_one('.j-mention')
        x.p.string='Au niveau 2 d’IA métier, vous apprenez à configurer un agent dans ChatGPT. Jarvis en est un exemple.'
        x.a.string='Découvrir le niveau 2'
def catalog(b):
    head(b,'Formations IA en entreprise à Issoudun','Sensibilisation, IA métier en deux niveaux, communication et Vibe coding. Choisissez selon vos besoins et pratiquez sur des exemples de votre activité.')
    arts={x['id']:str(x.select_one('.cat-art')) for x in b.select('.cat-list .pick')}
    arts['jarvis']='<img src="/assets/jarvis/jarvis.webp" width="659" height="715" alt="" fetchpriority="high">'
    def card(k,slug,tag,title,caption,rate,kind):
        href='/formations/'+slug+'/' if k!='jarvis' else L2
        eyebrow=f'<div class="p-tag">{tag}</div>' if tag else ''
        hd='h3' if tag else 'h2'
        return f'''<a href="{href}" class="p-option p-{kind}" id="{k}">
           <div class="p-art" aria-hidden="true">{arts[k]}</div>
           <div class="p-text">{eyebrow}<{hd} id="title-{k}">{title}</{hd}><p>{caption}</p></div>
           <div class="p-cost"><span>{rate}</span><span class="p-open">{icon('arrow')}</span></div>
        </a>'''
    intro=b.select_one('.cat-hero')
    intro.select_one('.eyebrow').string='Formations IA en présentiel'
    intro.select_one('.intro-pair > p').string='À Issoudun ou dans vos locaux, j’adapte chaque séance à votre métier.'
    intro.select_one('.breadcrumb').decompose()
    for x in b.select('.j-catalogue,.cat-practical,.cat-help,.news'):x.decompose()
    b.select_one('.cat-list').replace_with(B(f'''
    <div class="container p-catalog" id="programmes">
      <section class="p-track" aria-labelledby="p-job">
        <h2 id="p-job">IA métier</h2>
        <div class="p-pair">
        {card('metier','ia-metier','Niveau 1','Simplifier vos tâches','Comparez des devis, repérez les écarts et automatisez une partie du suivi avec vos propres modèles.','8 h <i></i> <b>600 € HT / pers.</b>','one')}
        {card('jarvis','','Niveau 2','Créer son agent IA','Configurez un agent comme Jarvis et apprenez-lui quand vous demander confirmation.','<b>Durée et tarif sur devis</b>','two')}
        </div>
      </section>
      <div class="p-others">
        {card('responsable','sensibilisation-ia','','Sensibilisation IA','Un client reste-t-il identifiable sans son nom ? Apprenez en équipe à protéger vos données.','Dès 2 h <i></i> <b>Dès 300 € HT</b>','safe')}
        {card('communication','ia-communication','','IA communication','Déclinez une campagne en image, vidéo et audio en gardant la signature de votre marque.','8 h <i></i> <b>600 € HT / pers.</b>','create')}
        {card('vibe-coding','vibe-coding','','Vibe coding','Passez de votre idée à un prototype. Apprenez à le tester, à corriger un bug et à le publier.','7 h <i></i> <b>Dès 990 €</b>','code')}
      </div>
      <div class="p-guide"><a class="text-link" href="/faq/">Questions fréquentes {icon("up")}</a></div>
    </div>'''))
    b.select_one('.invite h2').string='Par où commencer ?'
    b.select_one('.invite p').string='En 30 minutes, on choisit ensemble le bon point de départ. C’est gratuit.'
    b.select_one('.invite a')['href']='/a-propos/?besoin=formation#contact'
def course(b,k):
    hero=b.select_one('.course-hero')
    lead=hero.select_one('.lesson-intro')
    if k=='ia-metier':
        hero.select_one('.breadcrumb').replace_with(B(levels(1)))
    else:
        hero.select_one('.breadcrumb').replace_with(B(f'<div class="p-topline"><a class="p-back" href="/formations/">{icon("back")} Toutes les formations</a></div>'))
    contact=lead.select_one('.lesson-actions .button')['href']
    put(lead.select_one('.button'), 'Contacter Florian '+icon('arrow'))
    lead.select_one('.lesson-more').string='Voir le déroulé'
    b.select_one('.header-cta')['href']=contact
    sticky=b.select_one('.mobile-sticky a')
    sticky['href']=contact
    for prop in ['target','rel']:sticky.attrs.pop(prop,None)
    put(sticky,'Contacter Florian '+icon('arrow'))
    programmes.course(b,k)

JARVIS=dict(lead='Au niveau 1, vous apprenez à guider l’IA sur un dossier. Ici, vous configurez dans ChatGPT un agent qui applique vos règles d’un dossier à l’autre. Jarvis en est un exemple.',
win='Quand l’agent doit-il vous passer la main ?',
proof='Retirez le montant d’une facture. L’agent prépare-t-il quand même une relance ? Ensemble, on ajuste ses règles pour qu’il vous demande le chiffre manquant avant de continuer.')
ART={
'ia-metier':'M8 3h8l4 4v11H8z M15 3v5h5 M4 7v15h12 M11 11h6m-6 3h4',
'ia-communication':'M4 5h16v14H4z M4 16l5-5 4 4 3-3 4 4 M14 8.5a1 1 0 1 0 2 0 1 1 0 1 0-2 0',
'sensibilisation-ia':'M12 2 21 6v5q0 7-9 11Q3 18 3 11V6Z M9 11.5l2 2 4-4',
'vibe-coding':'m8 7-5 5 5 5m8-10 5 5-5 5m-2-14-4 18',
'jarvis':'M4 5h16v12h-9l-5 4v-4H4z M9 11h.2m3 0h.2m3 0h.2'}
def outcome(k,c):
    flag='<img alt="" src="/assets/regulation/europe.svg" width="23" height="15">' if k=='sensibilisation-ia' else ''
    return f"""<div class="atelier"><span aria-hidden="true"><svg width="23" height="23" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><path d="{ART[k]}"></path></svg></span>
    <div><strong>{c['win']}</strong><p>{c['proof']}{flag}</p></div></div>"""

def jarvis(b):
    head(b,'IA métier niveau 2 · Créer son agent avec Jarvis','Jarvis illustre le niveau 2 de la formation IA métier. Apprenez à configurer un agent dans ChatGPT pour une tâche de votre choix.')
    hero=b.select_one('.j-hero')
    hero['id']='formation'
    top=B(levels(2)).div
    top['class'].append('container')
    hero.select_one('.j-front').insert_before(top)
    intro=hero.select_one('.j-intro')
    intro.select_one('.eyebrow').string='IA métier · Niveau 2'
    put(intro.select_one('.lead'),JARVIS['lead'])
    intro.select_one('.lead').insert_after(B(outcome('jarvis',JARVIS)))
    cta=intro.select_one('.button')
    cta['href']=intro.select_one('.j-free')['href']
    cta['data-intent']=''
    put(cta,'Contacter Florian '+icon('arrow'))
    intro.select_one('.j-see').string='Essayer Jarvis'
    intro.select_one('.j-free').replace_with(B('<p class="p-quote">Durée et tarif sur devis · Premier échange offert</p>'))
    b.select_one('.j-course').decompose()
    lab=b.select_one('.j-lab-pitch')
    lab.select_one('.eyebrow').string='Exemple interactif'
    put(lab.h2,'Que ferait <span>votre agent ?</span>')
    lab.select_one('h2+p').string='Choisissez une tâche et changez la consigne pour voir la différence.'
    b.select_one('.j-next p').string='Aucun accès à vos comptes.'
    b.select_one('.j-sample-top span').string='Données fictives'
    faq=b.select_one('.j-faq')
    faq.decompose()
    story=b.select_one('.j-story')
    story['aria-label']='Le film par chapitre et les questions pratiques'
    story.select_one('.j-personal').replace_with(B(f'''<div class="p-jarvis-faq" id="faq"><h2>Le niveau 2 en pratique</h2>
      <div class="faq-list">
      {details('Quel niveau faut-il avoir ?', 'Si vous savez déjà rédiger une consigne et vérifier une réponse, on peut partir de là. Vous débutez ? Découvrez le <a href="/formations/ia-metier/">niveau 1 d’IA métier</a>. Aucune programmation n’est nécessaire.')}
      {details('Que vais-je apprendre sur mon cas ?', 'Prenons le suivi des devis. Vous indiquez à votre agent comment repérer une échéance, quel modèle de relance utiliser et quels dossiers écarter. On le teste sur un devis en attente, un devis déjà signé et un dossier incomplet. Vous ajustez ses consignes jusqu’à savoir expliquer chacune de ses décisions.')}
      {details('Peut-on utiliser mes outils ?', 'Cela dépend de vos accès et de votre abonnement. On peut commencer avec des documents fictifs. Vous apprenez à limiter les accès et à contrôler chaque résultat.')}
      {details('Comment définir la durée et le prix ?', 'Lors du premier échange, nous choisissons les usages à travailler. Je précise ensuite la durée, le tarif et les éventuels abonnements dans votre devis.')}
      {details('Comment Florian utilise-t-il Jarvis ?', 'Je l’utilise pour faire le point sur mes mails à 10 h, suivre mes factures à 10 h 45 et vérifier mon hébergement web le lundi. <a href="/a-propos/">Faire connaissance</a>')}
      </div></div>'''))
    put(b.select_one('.j-cta h2'),'Quelle tâche aimeriez-vous <br>confier à votre agent ?')
    b.select_one('.j-other-contact')['href']='https://calendly.com/florianrouss92/30min?utm_content=ia-metier-niveau-2'
    put(b.select_one('.mobile-sticky a'),icon('arrow')+'Parler du niveau 2')
def faq(b):
    answers={
    'Faut-il déjà connaître': 'La sensibilisation est accessible à tous. En IA métier, choisissez le <a href="/formations/ia-metier/">niveau 1</a> pour les usages du quotidien ou le <a href="/jarvis/">niveau 2</a> pour apprendre à créer un agent. Pour le Vibe coding, il faut avoir déjà utilisé un assistant IA.',
    'Comment choisir la bonne': 'Votre objectif guide le choix. Sensibiliser une équipe, simplifier une tâche, produire des contenus ou créer un outil ? <a href="/formations/">Voir les quatre formations</a>.',
    'Puis-je apprendre': 'Oui. C’est le <a href="/jarvis/">niveau 2 de la formation IA métier</a>. Jarvis illustre ce que vous apprenez à faire en adaptant un agent à votre activité.',
    'Combien de temps': 'Sensibilisation dès 2 h. IA métier niveau 1 et IA communication en 8 h. Vibe coding en 7 h. Ces journées peuvent être réparties en deux séances. La durée du niveau 2 d’IA métier dépend de votre objectif.',
    'Quels sont les tarifs': 'Sensibilisation dès 300 € HT. IA métier niveau 1 et IA communication à 600 € HT par personne, tarif dégressif dès 2 participants. Le niveau 2 d’IA métier est chiffré sur devis. Le Vibe coding coûte 990 € en individuel ou 1 490 € pour deux (prix nets, TVA non applicable, art. 293 B du CGI). Les frais éventuels sont précisés avant inscription.',
    'Un suivi est-il': 'IA métier niveau 1 et IA communication comprennent 30 jours de suivi. Pour le Vibe coding, 30 minutes sont incluses dans les 30 jours. Pour les autres formats, on précise les modalités ensemble.',
    'Peut-on répartir': 'Oui, en deux séances de 4 h pour IA métier niveau 1 et IA communication, ou deux séances de 3 h 30 pour le Vibe coding. Les autres formats se définissent ensemble.'}
    for item in b.main.select('details'):
        for prefix,answer in answers.items():
            if item.summary.get_text(strip=True).startswith(prefix):put(item.select_one('.faq-answer'),f'<p>{answer}</p>')
def guide(b):
    head(b,'Quelle formation IA choisir ?', 'Comparez les usages, les durées et les prix des formations IA EDS. Retrouvez les deux niveaux d’IA métier, de la pratique quotidienne à la création d’un agent.')
    b.select_one('.page-hero .lead').string='Partez d’une tâche que vous aimeriez mieux réaliser. Les exemples et le rythme s’adaptent ensuite à votre équipe.'
    b.select_one('#comparatif h2').string='Quel est votre objectif ?'
    b.select_one('.j-guide').decompose()
    b.select_one('table .pick-1 a').string='IA métier · Niveau 1'
    b.select_one('table .pick-1').insert_after(B('<tr class="pick-1"><th scope="row">Créer son agent IA</th><td><a href="/jarvis/">IA métier · Niveau 2</a><br>Missions, instructions, connexions et contrôle des actions.</td><td>Durée et tarif sur devis</td></tr>'))
    item=b.find(string=lambda x:x and 'Emails, documents, prompts et petites automatisations simples.' in x)
    if item:item.replace_with(item.replace('Emails, documents, prompts et petites automatisations simples.', 'Consignes métier, analyse de documents et automatisations simples.'))
    guide=b.select_one('.seo-guide')
    guide.select_one('.guide-toc').decompose()
    guide.select_one('.guide-byline').decompose()
    first=guide.select_one('#objectif')
    table=guide.select_one('#comparatif')
    table.h2.decompose()
    for par in table.select('p'):par.decompose()
    table.select_one('caption').string='Objectif, durée et tarif'
    table.select_one('.guide-table-wrap').insert_after(B('<p class="course-small">Tarif dégressif dès 2 participants pour IA métier niveau 1 et IA communication. Vibe coding à deux, 745 € par personne. Prix nets pour le Vibe coding, TVA non applicable, art. 293 B du CGI.</p>'))
    first.insert_before(table.extract())
    put(first,details('Quel niveau d’IA métier choisir ?', 'Au <a href="/formations/ia-metier/">niveau 1</a>, vous pratiquez sur vos documents. Au <a href="/jarvis/">niveau 2</a>, vous apprenez à configurer un agent qui reprend vos consignes. Jarvis en est un exemple.'))
    put(guide.select_one('#preparer'),details('Comment préparer la session ?', 'Pensez à une tâche qui vous prend du temps et au résultat que vous aimeriez obtenir. Avec <a href="/a-propos/">Florian</a>, vous choisissez les exercices, les outils et le format avant de fixer une date.'))
    put(guide.select_one('#verifier'),details('Formation ou accompagnement ?', 'En formation, vous apprenez à refaire les étapes vous-même. Si vous souhaitez me confier la mise en place d’une automatisation, découvrez <a href="/accompagnement/">l’accompagnement</a>.'))
    sources=guide.select_one('.guide-sources')
    links=sources.ul.extract()
    put(sources,'<details><summary>Ressources sur les données et l’IA</summary><div class="faq-answer">'+str(links)+'</div></details>')
    guide.select_one('.course-next h2').string='Besoin d’un avis ?'
def meta(b,r,origin):
    # Ne pas présenter Jarvis comme une formation autonome au sein des métadonnées.
    script=b.select_one('script[type="application/ld+json"]')
    if not script:return
    g=json.loads(script.string)
    graph=g.get('@graph',[])
    if r.startswith('guides/'):
        graph=[v for v in graph if v.get('@type') not in ('Article','FAQPage')]
    if r=='jarvis':
        graph=[v for v in graph if v['@type']=='VideoObject']
        graph.append({'@type':'WebPage','name':b.title.string,'isPartOf':{'@type':'Course','name':'IA métier','url':origin+'/formations/ia-metier/','provider':{'@type':'Organization','name':'Escale Digitale Solutions'}},'url':origin+'/jarvis/'})
    if r.startswith('formations/'):
        graph=[v for v in graph if v.get('@type')!='FAQPage']
    for node in graph:
        if node['@type'] in ('WebPage','CollectionPage','Article','Course') and (r.startswith('formations') or r.startswith('guides/')):
            node['description']=b.select_one('meta[name=description]')['content']
            if r=='formations/ia-metier':node['name']='IA métier · Niveau 1' if node['@type']=='Course' else b.title.string
        if node['@type']=='ItemList' and r=='formations':
            node['itemListElement']=[item for item in node['itemListElement'] if not item['url'].endswith('/jarvis/')]
            for x in node['itemListElement']:
                if x['url'].endswith(L1):x['name']='IA métier · Niveaux 1 et 2'
            node['numberOfItems']=len(node['itemListElement'])
        if node['@type']=='FAQPage' and r in ['faq','a-propos']:
            node['mainEntity']=[{'@type':'Question','name':t.summary.get_text(strip=True),'acceptedAnswer':{'@type':'Answer','text':t.select_one('.faq-answer').get_text(' ',strip=True)}} for t in b.main.select('details') if t.select_one('.faq-answer')]
    g['@graph']=graph
    script.string=json.dumps(g,ensure_ascii=False,separators=(',',':'))
def finaliser(dist,pages,origin):
    for r in [*pages,'404']:
        f=dist/r/'index.html' if r!='404' else dist/'404.html'
        b=B(f.read_text())
        common(b,r)
        if r=='formations':
            catalog(b)
            programmes.catalog(b)
        if r.startswith('formations/'):course(b,r.split('/')[-1])
        if r=='jarvis':jarvis(b)
        if r in ['faq','a-propos']:faq(b)
        if r.startswith('guides/'):guide(b)
        meta(b,r,origin)
        if r!='404':
            pages[r]['title']=b.title.string
            pages[r]['description']=b.select_one('meta[name=description]')['content']
        write(f,b)
