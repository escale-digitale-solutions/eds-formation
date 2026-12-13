"""Presentation and hands-on examples for EDS training detail pages."""
from bs4 import BeautifulSoup
from html import escape
from math import sin, pi

def icon(name):
    paths = {
        'shield':'<path d="M12 2 3.8 5v6.2C3.8 16 7 19.7 12 22c5-2.3 8.2-6 8.2-10.8V5Z"/><path d="m8.6 11.6 2.2 2.3 4.7-5"/>',
        'note':'<rect x="4" y="4" width="16" height="17" rx="3"/><path d="M8 2v4m8-4v4M8 11h8m-8 4h6"/>',
        'art':'<path d="M9 10 5 19m6-4H3M12 4h8v8M4 8V5a1 1 0 0 1 1-1h2m13 12v3a1 1 0 0 1-1 1h-7"/><path d="M16 8 9 15"/>',
        'code':'<path d="m6 7-5 5 5 5m12-10 5 5-5 5M14 4l-4 16"/>',
        'mail':'<rect x="2" y="5" width="20" height="14" rx="3"/><path d="m3 7 9 6 9-6"/>',
        'bell':'<path d="M6 9a6 6 0 0 1 12 0c0 3.5.5 5 2 7H4c1.5-2 2-3.5 2-7zm4 11c1.4 1 2.6 1 4 0"/>',
        'ok':'<path d="m5 12 4 4L19 6"/>',
        'play':'<path d="M7 4 20 12 7 20Z" fill="currentColor"/>',
        'sound':'<path d="M3 9v6h3l5 4V5L6 9zm12-1.5Q19 12 15 16.5m3-12Q25 12 18 19.5"/>',
        'spark':'<path d="M11 3c0 6 3.5 9 9 9-6 0-9 3.5-9 9 0-5.5-3-9-9-9 5.5 0 9-3 9-9Zm8 0v5m-2.5-2.5h5"/>',
        'refresh':'<path d="M3 11a9 9 0 1 1 2 7M3 5v6h6"/>',
        'mask':'<rect x="5" y="10" width="14" height="11" rx="2"/><path d="M8 10V7a4 4 0 0 1 8 0v3m-4 4v3"/>',
    }
    return f'<svg aria-hidden="true" focusable="false" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round">{paths[name]}</svg>'

def pane(html, step=0):
    return '<div class="lab-pane" data-pane="%s"%s>%s</div>' % (step, ' hidden' if step else '',html)

def action(labels, icons):
    return '<button class="lab-action" type="button" aria-controls="exercise-content">' + ''.join(
        f'<span data-next="{n}"{"" if n==0 else " hidden"}>{icon(pic)}{label}</span>' for n,(label,pic) in enumerate(zip(labels,icons))) + '</button>'

def protect():
    header = f'<div class="lab-bar">{icon("mail")}<b>Demande de devis</b></div>'
    def sample(masked):
        def field(value,label,n):
            return f'<span class="lab-mark" style="--i:{n}">{label if masked else value}</span>'
        return f'''<div class="lab-letter"><p>Bonjour,</p><p>Merci d’envoyer un devis pour <strong>15&nbsp;lampes</strong> à {field("Lou Dubois", "[nom]",0)}.</p><p>Son adresse e-mail<br>{field("lou@example.com", "[e-mail]",1)}</p></div>'''
    return (f'<div class="lab-paper lab-mail">{header}<div id="exercise-content" aria-live="polite" aria-atomic="true">'+
        pane(sample(False)+'<div class="lab-result">Quelles données faut-il masquer&nbsp;?</div>')+
        pane(sample(True)+'<div class="lab-result">'+icon("ok")+'Nom et e-mail masqués. Le besoin reste clair.</div>',1)+
        '</div></div>'+action(['Masquer les données', 'Revoir le message'],['mask','refresh']))

def office():
    plain = '''<div class="lab-notes">
        <p><span>09:10</span>Maya prépare le devis pour <b>lundi</b>.</p>
        <p><span>09:16</span>Léo vérifie les prix <b>mardi</b>.</p>
        <p><span>09:21</span>Envoi <b>mercredi</b> par Maya.</p>
    </div>'''
    def tasks(validated):
        return '<div class="lab-list">'+''.join(
            f'<div style="--i:{i}"><strong>{day}</strong><span>{task}</span><b>{owner}</b></div>'
            for i,(day,task,owner) in enumerate([('Lun.','Préparer le devis','Maya'),('Mar.','Vérifier les prix','Léo'),('Mer.','Envoyer le devis','Maya')]))+'</div>'+(
                '<div class="lab-result">'+icon('ok')+'Rappels simulés. Aucun envoi réel.</div>' if validated else
                '<div class="lab-result">'+icon('bell')+'Vérifiez les dates avant de valider.</div>')
    return '<div class="lab-paper lab-page" id="exercise-content" aria-live="polite" aria-atomic="true">'+''.join(
        pane(f'<div class="lab-bar">{icon("note")}<b>{title}</b></div>{body}',i)
        for i,(title,body) in enumerate([('Notes de réunion',plain),('Plan d’action',tasks(False)),('Rappels validés',tasks(True))]))+'</div>'+action(['Organiser les notes', 'Valider les rappels', 'Revoir les notes'],['spark','bell','refresh'])

def garden():
    # The same original artwork is used on the print and motion examples.
    def flower(x,y,r,petal,heart):
        return f'<g transform="translate({x} {y}) scale({r})"><g class="lab-petals" fill="{petal}">' + ''.join(
            f'<ellipse transform="rotate({a*30})" cx="0" cy="-19" rx="5.6" ry="15"/>' for a in range(12))+f'</g><circle r="8" fill="{heart}"/></g>'
    return '''<svg class="lab-garden" viewBox="0 0 352 225" preserveAspectRatio="xMidYMid slice" width="352" height="225" aria-hidden="true" focusable="false">
        <path fill="#fcb19f" d="M0 0h352v225H0z"/>
        <circle class="lab-sun" cx="256" cy="74" r="52" fill="#ffdc72"/>
        <path fill="#d3534d" d="M0 136Q58 179 158 128T352 126V225H0Z"/>
        <path fill="#497567" d="M0 115Q42 102 134 144T352 125V225H0Z"/>
        <path fill="#f5d378" d="M187 139q56-13 70-18-22 8-53 20c-56 22 14 29 71 43s57 31 68 41h-88c14-25-26-37-64-48s-45-24-4-38"/>
        <path fill="#153d3f" d="M0 141Q54 128 114 171t115 54H0ZM352 157q-46 6-84 68h84Z"/>
        <g fill="none" stroke="#1b433e" stroke-width="2.5"><path d="M92 233Q73 175 68 132M11 208l2-92M289 240q49-64 23-131M131 230q-17-35-1-52"/></g>
        <g fill="#7fa88d"><path d="M80 200q-11-40-45-44 10 38 45 44m2 3q0-34 25-42-5 32-25 42M305 201q-1-43-28-55 0 43 28 55m10-15q3-42 33-50-8 36-33 50"/></g>''' + flower(314,109,.93,'#fff3cd','#dd582e')+flower(69,130,1.28,'#fff7dd','#f29e13')+flower(12,104,.82,'#e15544','#ffda7c')+flower(130,178,.68,'#f59694','#ffdd73')+'''</svg>'''

def communication():
    options = '<div class="lab-options" role="group" aria-label="Format de la campagne">'+''.join(
        f'<button type="button" class="lab-option" data-choice="{i}" aria-pressed="{str(i==0).lower()}" aria-controls="exercise-content">{label}</button>' for i,label in enumerate(['Affiche','Vidéo','Audio']))+'</div>'
    waves=''.join(f'<i style="--amp:{int(15+76*abs(sin(i*.42)*sin(i*.18)))}%;--i:{i}"></i>' for i in range(46))
    media=f'''<div id="exercise-content" class="lab-poster">
        {garden()}<b>Jardins<br>en fête</b><span>21 juin &nbsp;·&nbsp; Issoudun</span>
        <button type="button" class="lab-replay" hidden>{icon("play")}Rejouer</button>
        <div class="lab-record" hidden><div class="lab-waves" aria-hidden="true">{waves}</div>
            <p>«&nbsp;Le 21 juin, venez fêter l’été dans les jardins d’Issoudun.&nbsp;»</p>
            <button type="button" class="lab-audio">{icon('sound')}<span>Écouter le jingle</span></button>
        </div></div>'''
    desc=['Une affiche pour annoncer un événement fictif.', 'Une invitation animée à partager sur les réseaux.', 'Un texte à lire et une signature sonore.']
    return '<div class="lab-creative">'+media+options+'<div class="lab-copy" aria-live="polite">'+''.join(pane(txt,i) for i,txt in enumerate(desc))+'</div></div>'

def build_tool():
    def booking(left):
        return '<div class="lab-capacity">'+''.join('<i class="taken"></i>' if j>=left else '<i></i>' for j in range(6))+'</div>'
    app=(
        ('Cadrer','Les réservations','Je veux suivre les places disponibles pour un atelier de six personnes.','Une inscription doit retirer une place.'),
        ('Créer','Atelier du mercredi',booking(3),'3 places disponibles sur 6.'),
        ('Tester','Atelier du mercredi',booking(2),'Il reste bien 2 places après une inscription.'),
        ('Publier','Avant la mise en ligne','Vérifier les accès, conserver une version et tester le site sur mobile.','Simulation terminée. Aucun site publié.'))
    return '<div class="lab-browser"><div class="lab-browser-head"><span aria-hidden="true"><i></i><i></i><i></i></span>Atelier &nbsp;/&nbsp; Réservations</div><div id="exercise-content" aria-live="polite" aria-atomic="true">'+''.join(pane(
        f'<div class="lab-steps"><span>{title}</span>'+''.join(f'<i class="{"done" if j<=i else ""}"></i>' for j in range(4))+f'</div><b>{heading}</b><div>{content}</div><div class="lab-result">{icon("ok" if i>1 else "code")}{note}</div>',i)
        for i,(title,heading,content,note) in enumerate(app))+'</div></div>'+action(['Voir le prototype','Tester une réservation','Préparer la mise en ligne','Revoir le besoin'],['code','note','ok','refresh'])

# title, coloured end, lead, duration, format note, price, price note, demonstration heading, pictogram
COURSES={
    'sensibilisation-ia': ('Sensibilisation à l’IA','en entreprise','Apprenez à repérer les données à protéger, à vérifier les réponses d’un assistant et à comprendre les enjeux du RGPD et de l’AI Act.', 'Dès 2 h','Format adapté à votre équipe','Dès 300 € HT','Selon la durée et le format','Un e-mail fictif','shield',protect),
    'ia-metier': ('IA métier et petites','automatisations','Passez de vos notes à un compte rendu clair. Apprenez à rédiger vos e-mails et à automatiser les actions répétitives, en gardant la main.', '8 h','1 journée ou 2 séances de 4 h','600 € HT / pers.','Dégressif dès 2 participants','Une réunion fictive','note',office),
    'ia-communication': ('IA communication','Image, vidéo et audio','Découvrez les outils IA adaptés à votre activité. Transformez une même idée en visuel, en vidéo courte et en bande-son, à l’image de votre marque.', '8 h','1 journée ou 2 séances de 4 h','600 € HT / pers.','Dégressif dès 2 participants','Une campagne, trois formats','art',communication),
    'vibe-coding': ('Vibe coding','Du cadrage à la mise en ligne','Un outil vous manque au quotidien ? Apprenez à cadrer votre idée, à guider Codex et Claude Code, puis à tester et publier un prototype. Aucun prérequis en programmation.', '7 h','1 journée ou 2 séances de 3 h 30','990 € en solo','1 490 € à deux, soit 745 € par personne','Un prototype à tester','code',build_tool)
}

def fragment(html):
    return BeautifulSoup(html,'html.parser')

def apply(soup, route):
    key = str(route).removesuffix('index.html').strip('/').split('/')[-1]
    if key not in COURSES: return
    hero=soup.select_one('.course-hero')
    if not hero or hero.has_attr('data-updated'): return
    hero['data-updated']=''
    soup.find('main')['data-classroom']=key
    crumbs=hero.select_one('.breadcrumb').extract()
    url=escape(hero.select_one('a.button')['href'],quote=True)
    name,em,lead,duration,mode,price,details,label,pic,exercise=COURSES[key]
    legal='<p class="lab-net">Prix nets · TVA non applicable, art. 293 B du CGI.</p>' if key=='vibe-coding' else ''
    hero.clear()
    hero.append(crumbs)
    hero.append(fragment(f'''
        <div class="lesson-grid">
        <div class="lesson-intro">
            <p class="lesson-where">Formation en présentiel · Centre-Val de Loire</p>
            <h1>{name} <span>{em}</span></h1>
            <p class="lead">{lead}</p>
            <div class="lesson-rates"><div><strong>{duration}</strong><span>{mode}</span></div><div><strong>{price}</strong><span>{details}</span></div></div>
            {legal}
            <div class="lesson-actions"><a class="button" href="{url}">Contacter Florian</a><a href="#programme" class="lesson-more">Voir le programme</a></div>
        </div>
        <div class="lesson-lab" data-exercise="{key}" role="group" aria-label="Exemple interactif. {label}">
          <div class="lab-heading">{icon(pic)}<span>{label}</span></div>
          {exercise()}
        </div></div>'''))
    programme=soup.select_one('.course-program')
    if programme:
        programme.find_parent('section')['id']='programme'
    for a in soup.select('.course-next a.button'):
        a.clear()
        a.string='Contacter Florian'
    if key=='sensibilisation-ia':
        objective=soup.select_one('.course-objective')
        if objective:
            objective.append(fragment('<div class="lesson-eu"><img src="/assets/regulation/europe.svg" width="27" height="18" loading="lazy" alt="">RGPD et AI Act</div>'))
