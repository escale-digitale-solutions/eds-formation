from bs4 import BeautifulSoup
import json
from donnees import programmes,commun
def B(t):return BeautifulSoup(t,'html.parser')
def icon(key):
    d=dict(pdf="M12 3v12m-5-5 5 5 5-5M4 15v4a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2v-4",arrow="M4 12h16m-7-7 7 7-7 7",back="M20 12H4m7-7-7 7 7 7",clock="M21 12a9 9 0 1 1-18 0 9 9 0 1 1 18 0M12 7v5l3 2",pin="M20 10c0 6-8 12-8 12S4 16 4 10a8 8 0 1 1 16 0M15 10a3 3 0 1 1-6 0 3 3 0 0 1 6 0",cost="M20 7a8.6 8.6 0 1 0 0 10M3 10h12M3 14h10")[key]
    return f'<svg aria-hidden="true" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="{d}"/></svg>'
def bullets(ls):
    return '<ul>'+''.join(f'<li>{x}</li>' for x in ls)+'</ul>'
def name(c):return c['name']+(' · '+c['level'] if c.get('level') else '')
def prog(c):
    return '<ol class="chapitres">'+''.join(f'<li><span class="ordre" aria-hidden="true">{i:02}</span><div><h3>{title}</h3>{bullets(items)}</div></li>'for i,(title,*items) in enumerate(c['modules'],1))+'</ol>'
def milieu(c):
    return [('Public concerné',c['public']),('Prérequis',c['prerequis']),('Méthodes pédagogiques',c['methode']),('Évaluation des acquis',c['controle']),('Supports et suivi' if 'Attestation' not in c['suivi'] else 'Supports et attestation',bullets([c['support'],c['suivi']]))]
def entries(pairs):
    return ''.join(f'<div><dt>{t}</dt><dd>{v}</dd></div>' for t,v in pairs)
def note(c):return f'<p class="cadre">{c["precision"]}</p>' if c.get('precision') else ''
def markup(b,c,k):
    back=b.select_one('.p-topline')
    if k=='ia-metier':back.select_one('.p-switch a:last-child span').string=' · Agent IA'
    contact=b.select_one('.header-cta')['href']
    level=' <span>· '+c['level']+'</span>' if c.get('level') else ''
    suite=f'<a href="/jarvis/" class="suite">IA métier · Niveau 2 — Créer son agent {icon("arrow")}</a>' if level else ''
    fmt=f"""<div class="fp-stats">
      <div>{icon('clock')}<div><strong>{c['duree']}</strong><p>{c['rythme']}</p></div></div>
      <div>{icon('cost')}<div><strong>{c['tarif']}</strong><p>{c['condition']}</p></div></div>
      <div class="fp-lieu">{icon('pin')}<div><strong>En présentiel</strong><p>À Issoudun ou dans vos locaux</p></div></div>
      <a class="button" href="{contact}">Contacter Florian {icon('arrow')}</a>
      </div>"""
    taxed=f"""<p class="taxe">{c['fiscal']}</p>""" if c.get('fiscal') else ''
    return f"""
    <div class="container fp" style="--fp-tone:{c['tone']};--fp-tint:{c['tint']}">
      {back}
      <div class="fp-intro">
        <div>
         <p class="fp-label">Formation en présentiel</p>
         <h1>{c['name']}{level}</h1>
         <p class="fp-blurb">{c['resume']}</p>
        </div>
        <a class="fp-download" download="EDS-{k}.pdf" href="/assets/programmes/EDS-{k}.pdf">{icon('pdf')} Programme PDF <small>1 page</small></a>
      </div>
      {fmt}{taxed}
      <div class="fp-content">
        <div>
          <section aria-labelledby="objectifs"><h2 id="objectifs">Objectifs pédagogiques</h2>{bullets(c['objectifs'])}</section>
          <section aria-labelledby="programme" class="fp-detail">
            <h2 id="programme">Programme détaillé</h2>
            <p class="fp-sub">Les exercices s’adaptent à votre métier et à votre niveau.</p>
            {prog(c)}
          </section>
        </div>
        <section class="fp-aside" aria-labelledby="modalites">
          <h2 id="modalites">Modalités pédagogiques</h2>
          <dl>{entries(milieu(c))}</dl>{note(c)}
        </section>
      </div>
      <section class="fp-pratique" aria-labelledby="organisation"><h2 id="organisation">Organisation de la formation</h2>
         <dl>{entries(commun)}</dl>
      </section>
      <div class="fp-footer"><div><strong>Florian Rousseau</strong><p>Votre formateur · Escale Digitale Solutions</p></div><a class="button" href="{contact}">Parler de ma formation {icon('arrow')}</a></div>
      <nav class="fp-footnav" aria-label="Autres formations"><a href="/formations/">{icon('back')} Toutes les formations</a>{suite}</nav>
    </div>"""
def course(b,k):
    c=programmes[k]
    for el in b.select('script[src^="/assets/courses.js"],link[href^="/assets/courses.css"]'):el.decompose()
    b.head.append(B('<link rel="stylesheet" href="/assets/programmes.css?v=1">'))
    m=markup(b,c,k)
    b.main.clear()
    del b.main['data-classroom']
    b.main['class']='formation-detail'
    b.main.append(B(m))
    b.title.string=name(c)+' · Programme de formation à Issoudun | EDS'
    for x in b.select('meta[property="og:title"],meta[name="twitter:title"]'):x['content']=b.title.string
    for x in b.select('meta[name=description],meta[property="og:description"],meta[name="twitter:description"]'):x['content']=c['resume']
    script=b.select_one('script[type="application/ld+json"]')
    data=json.loads(script.string)
    for x in data['@graph']:
        if x['@type'] in ['Course','WebPage']:x['description']=c['resume']
        if x['@type']=='WebPage':x['name']=b.title.string
        if x['@type']=='Course':
            x.update(name=name(c),teaches=c['objectifs'],coursePrerequisites=c['prerequis'])
            x['audience']['audienceType']=c['public']
            x['syllabusSections']=[{'@type':'Syllabus','name':title,'description':' '.join(items)}for title,*items in c['modules']]
    script.string=json.dumps(data,ensure_ascii=False,separators=(',',':'))

def catalog(b):
    for key,caption in [('one','Structurer vos consignes, vérifier vos résultats et automatiser des tâches récurrentes.'),('two','Définir les missions de votre agent, le connecter à vos outils et encadrer ses actions.'),('safe','Comprendre les limites de l’IA, protéger les données et partager des règles communes.'),('create','Créer des textes, images, vidéos et contenus audio fidèles à votre identité.'),('code','Apprendre à concevoir un outil numérique avec l’IA, du cadrage à la mise en ligne.')]:
        el=b.select_one('.p-'+key)
        el.select_one('.p-text p').string=caption
        if key!='two':
            label=el.select_one('.p-text h2,.p-text h3').get_text(strip=True)
            el['aria-label']='Voir le programme de la formation '+('IA métier niveau 1' if key=='one' else label)+' · '+el.select_one('.p-cost').get_text(' ',strip=True)
    b.select_one('.p-guide a').insert_before(B(f'<a class="text-link" href="/assets/programmes/EDS-programmes.pdf" download="EDS-programmes.pdf">Les 4 programmes (PDF) {icon("pdf")}</a>'))
    b.select_one('.intro-pair > p').string='Choisissez une formation pour consulter son programme, ses modalités et ses tarifs.'
