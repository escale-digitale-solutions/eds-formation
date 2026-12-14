"""Formation Jarvis pour EDS. Les exemples sont de simples données locales."""
from pathlib import Path
from html import escape
CONTACT='/a-propos/?besoin=formation&programme=jarvis#contact'
def icon(i):
    return f'<svg class="ji" aria-hidden="true" focusable="false"><use href="#j-{i}"></use></svg>'
def sprite():
    return (Path(__file__).parent / 'content' / 'jarvis-icons.svg').read_text().strip()


def practice():
    # Deux règles de travail par tâche. Les exemples sont volontairement fictifs.
    cases=[
        ('mail','Mails','Trier mes mails','mails','Comment classer les messages ?',[
            ('Par urgence','Mes priorités du matin','Classe les e-mails fournis par échéance. Pour chacun, indique la prochaine action et l’heure limite si elle est précisée. Signale les informations manquantes. Ne réponds à aucun message.',[
                ('Avant 10 h','Confirmer le créneau de livraison au fournisseur.'),
                ('Avant 11 h','Vérifier le devis de Léa avant de la rappeler.'),
                ('Cette semaine','Lire le bilan mensuel reçu lundi.')]),
            ('Par interlocuteur','Les personnes à contacter','Regroupe les e-mails fournis par interlocuteur. Pour chaque personne, indique l’action attendue et l’échéance connue. Sépare les messages à lire qui n’appellent pas de réponse. Ne réponds à aucun message.',[
                ('Client','Léa attend un rappel sur son devis avant 11 h.'),
                ('Fournisseur','La confirmation du créneau est attendue avant 10 h.'),
                ('À lire','Le bilan du mois ne demande pas de réponse.')])]),
        ('doc','Réunions','Résumer une réunion','reunions','Quelle forme donner au compte rendu ?',[
            ('Résumé','Les décisions du chantier','À partir de mes notes de réunion, sépare les décisions, les actions et les questions en suspens. Rédige une phrase par point. Ne complète pas les informations absentes.',[
                ('Décision','Le client valide les plans de la cuisine.'),
                ('Action','Paul commande les matériaux mercredi.'),
                ('À confirmer','La date de livraison du plan de travail.')]),
            ('Plan d’action','La suite du chantier','Transforme les notes en plan d’action. Indique pour chaque tâche le responsable et l’échéance. Si une information manque, écris « à préciser ». Distingue ce qui est déjà validé.',[
                ('Paul · mercredi','Passer la commande de matériaux.'),
                ('À attribuer','Confirmer la livraison du plan de travail. Date à préciser.'),
                ('Déjà validé','Les plans de la cuisine ont reçu l’accord du client.')])]),
        ('send','Devis','Relancer un devis','devis','Quel ton adopter pour la relance ?',[
            ('Chaleureux','Brouillon pour Léa','Prépare un brouillon de relance chaleureux à partir de mon devis. Demande si le client a des questions et propose un appel jeudi matin. Garde le vouvoiement et ne fais aucun envoi.',[
                'Bonjour Léa,','J’espère que vous allez bien. Avez-vous eu le temps de regarder le devis pour votre cuisine ?','Je peux vous appeler jeudi matin pour en discuter. Quel horaire vous conviendrait ?','Bonne journée !']),
            ('Plus direct','Brouillon pour Léa','Rédige un brouillon de relance en deux phrases courtes. Rappelle l’objet du devis et propose un appel jeudi matin. Garde le vouvoiement et ne fais aucun envoi.',[
                'Bonjour Léa,','Avez-vous des questions sur le devis de votre cuisine ? Seriez-vous disponible jeudi matin pour en parler ?','Bien cordialement,'])])]
    buttons, panels=[],[]
    for i,(sym,short,long,task,question,variants) in enumerate(cases):
        buttons.append(f'''<button type="button" class="j-topic" data-topic="{i}" aria-pressed="{'true' if i==0 else 'false'}" aria-controls="j-examples">{icon(sym)}<span class="long">{long}</span><span class="short">{short}</span>{icon("right")}</button>''')
        opts=''.join(f'''<button type="button" class="j-variant" data-variant="{k}" aria-pressed="{'true' if k==0 else 'false'}">{escape(v[0])}</button>''' for k,v in enumerate(variants))
        results=[]
        for k,(_,heading,prompt,answer) in enumerate(variants):
            if i<2:
                response='<dl>'+''.join(f'<div><dt>{escape(q)}</dt><dd>{escape(a)}</dd></div>' for q,a in answer)+'</dl>'
            else:
                response='<div class="j-letter">'+''.join(f'<p>{escape(txt)}</p>' for txt in answer)+'</div>'
            results.append(f'''<div class="j-result" data-result="{k}" {'' if k==0 else 'hidden'}>
            <div class="j-response"><h3>{heading}</h3>{response}</div>
            <details class="j-prompt"><summary>Voir la consigne</summary><div><p>{escape(prompt)}</p><button type="button" class="j-copy">{icon("copy")}<span>Copier la consigne</span></button></div></details>
            </div>''')
        panels.append(f'''<div class="j-task" data-task="{task}" {'' if i==0 else 'hidden'}>
        <p class="j-rule">{question}</p>
        <div class="j-variants" role="group" aria-label="{question}">{opts}</div>
        {''.join(results)}</div>''')
    return f'''<section class="container j-lab zones" id="usages" aria-labelledby="titre-exemples" tabindex="-1">
      <div class="j-lab-pitch"><p class="eyebrow">Exercice interactif</p>
        <h2 id="titre-exemples">Vous changez la règle.<br> <span>Jarvis s’adapte.</span></h2>
        <p>Choisissez une tâche, puis changez une consigne pour comparer les résultats.</p>
        <div class="j-topics" role="group" aria-label="Choisir une tâche">{''.join(buttons)}</div>
      </div>
      <div data-rise class="j-lab-desk" id="j-examples">
        <div class="j-sample"><div class="j-sample-top">
        <div class="j-avatar"><img src="/assets/jarvis/jarvis.webp" alt="" width="659" height="715" loading="lazy"></div>
        <b>Jarvis</b><span>Simulation · Données fictives</span></div>
        {''.join(panels)}
        <span aria-live="polite" class="j-sr" id="j-state"></span></div>
      </div>
      <div class="j-next">{icon('shield')}<p>Vos comptes restent privés. Ces exemples fonctionnent sans connexion à vos outils.</p></div>
    </section>'''
FAQ=[
 ('Qu’est-ce qu’un Jarvis, concrètement ?', 'C’est le nom que donne EDS à un agent que vous configurez dans ChatGPT pour une tâche de votre métier. Vous lui donnez des consignes, des exemples et un format de réponse. Le petit personnage du film illustre cet assistant numérique.'),
 ('Faut-il déjà savoir programmer ?', 'Les exercices portent sur les consignes, les exemples et la vérification des résultats. Vous pouvez commencer sans écrire de code. Lors du premier échange, nous vérifions votre niveau et les accès nécessaires à votre projet.'),
 ('Combien de temps dure la formation et quel est son tarif ?', 'Le premier échange de 30 minutes est offert et sans engagement. Nous définissons la tâche à travailler, vos outils et votre niveau. Je vous propose ensuite une durée et un tarif sur devis. Les éventuels abonnements nécessaires sont précisés avant de commencer.'),
 ('Est-ce que Jarvis peut utiliser ma messagerie ?', 'Cela dépend de votre abonnement, des applications disponibles dans ChatGPT et des autorisations de votre organisation. Lire des messages, préparer un brouillon et envoyer un e-mail sont des actions distinctes. Nous vérifions ensemble ce qui est possible avec vos outils.'),
 ('Comment protéger les données de mon entreprise ?', 'Vous pouvez commencer avec des documents fictifs et sans accès à vos comptes. En formation, vous apprenez à limiter les accès, à masquer les données sensibles et à vérifier les réponses. Contrôlez les dates, les montants et les destinataires avant tout envoi.'),
 ('Que préparer pour notre premier échange ?', 'Une tâche qui se répète, le nom de vos outils et un exemple de résultat attendu suffisent. Vous pouvez tout décrire à l’oral. Gardez vos documents confidentiels pour vous.')]
def movie(kind):
    hero=kind=='screen'
    priority='fetchpriority="high"' if hero else 'loading="lazy"'
    label='Voir le film de présentation de Jarvis, 32 secondes' if hero else 'Voir le film complet, 32 secondes'
    triangle='<svg class="ji" viewBox="0 0 24 24" width="18" height="18" aria-hidden="true" focusable="false"><use href="#j-play" width="24" height="24"></use></svg>'
    play=f'<span class="j-play"><span>{triangle}</span>Voir le film <small>00:32</small></span>' if hero else f'<span>{triangle} Voir le film · 32 s</span>'
    return f'''<div class="j-movie j-{kind}">
       <video id="film-{kind}" controls playsinline webkit-playsinline preload="none" width="1600" height="900" aria-label="Une journée avec Jarvis, 32 secondes" poster="/assets/jarvis/{kind}.webp" src="/assets/jarvis/film.mp4">
         <track kind="captions" label="Français" srclang="fr" src="/assets/jarvis/fr.vtt">
       </video>
       <button class="j-cover" type="button" data-film="0" aria-controls="film-{kind}" aria-label="{label}" hidden>
         <img width="1672" height="941" {priority} src="/assets/jarvis/{kind}.webp" alt="">
         {play}
       </button>
       <div class="j-error" hidden><span role="alert">La vidéo n’a pas pu démarrer.</span><button type="button" aria-controls="film-{kind}">Réessayer</button></div>
    </div>'''
def content():
    notices=''.join(f'''<a href="#usages" data-go="{i}" class="j-bubble j-bubble-{i}">{icon(k)}{t}<span>{icon('check')}</span></a>''' for i,(k,t) in enumerate([('mail','Mails triés'),('doc','Compte rendu prêt'),('send','Relance préparée')]))
    logos=''.join(f'<li><img src="/assets/jarvis/{src}.svg" alt="" width="28" height="28">{name}</li>' for src,name in [('gmail','Gmail'),('outlook','Outlook'),('agenda','Google Agenda'),('drive','Drive'),('notion','Notion')])
    faqs=''.join(f'<details><summary>{q}</summary><div class="faq-answer"><p>{a}</p></div></details>' for q,a in FAQ)
    return f'''{sprite()}
<section class="j-hero" aria-labelledby="j-title">
  <div class="j-wash" aria-hidden="true"></div>
  <div class="container j-front">
    <div class="j-intro">
      <p class="eyebrow">Formation · Agent IA dans ChatGPT</p>
      <h1 id="j-title">Et si vous aviez<br> votre <span>Jarvis<svg aria-hidden="true" viewBox="0 0 300 27" preserveAspectRatio="none"><path fill="currentColor" d="M2 14C67 2 193-4 285 8l11 3-7 1c-81-6-199-3-277 8l-11-3z"/><path fill="currentColor" d="M36 22Q179 4 268 19q-112-6-211 5z"/></svg></span> ?</h1>
      <p class="lead">Apprenez à créer votre agent dans ChatGPT pour trier vos mails, résumer vos réunions et préparer vos relances. <strong>Vous gardez la main.</strong></p>
      <div class="j-actions"><a class="button j-gold" href="#formation">Découvrir la formation</a><a href="#usages" class="j-see">Essayer un exemple</a></div>
      <a class="j-free" href="{CONTACT}">{icon("time")} Premier échange offert · 30 min</a>
    </div>
    <div class="j-stage">
      <div class="j-monitor"><img class="j-room" width="1672" height="941" src="/assets/jarvis/desk.webp" alt="" fetchpriority="high">
        {movie('screen')}
      </div>
      <div class="j-alerts" hidden>{notices}</div>
    </div>
  </div>
</section>
<section class="j-tools" aria-label="Exemples de connexions"><div class="container">
  <div class="j-tools-inner">
    <div class="j-tool-title"><img src="/assets/jarvis/chatgpt.svg" alt="" width="31" height="31"><p><b>ChatGPT</b><br>et vos outils</p></div>
    <ul>{logos}</ul>
    <button type="button" aria-expanded="false" aria-controls="j-other" class="j-other-btn">Et mon outil ? <span></span></button>
  </div>
  <div id="j-other" hidden><div><b>Vérifions la compatibilité ensemble.</b><p>Les connexions dépendent de votre abonnement, des applications disponibles et de vos autorisations. On peut aussi commencer avec un simple document.</p></div><a class="text-link" href="{CONTACT.replace('#contact','&tache=outil#contact')}">Parler de mon outil</a></div>
</div></section>
{practice()}
<section id="formation" class="j-course" aria-labelledby="j-outcome" tabindex="-1">
 <div class="container">
   <div class="j-course-grid">
     <div class="j-course-copy"><p class="eyebrow">La formation Jarvis</p>
      <h2 id="j-outcome">Apprenez à créer<br> <span>votre propre agent.</span></h2>
      <p>Vous configurez Jarvis sur votre ordinateur. Je vous guide sur une tâche de votre métier, du premier essai aux ajustements. Vous apprenez ensuite à modifier ses consignes en autonomie.</p>
      <div class="j-offer"><b>Formation sur devis</b><p>Durée et tarif définis avec vous selon votre objectif, votre niveau et vos outils.</p></div>
      <a href="{CONTACT}" class="button" data-intent>Parler de ma formation</a>
     </div>
     <ol class="j-steps" data-rise>
      <li><div>{icon('doc')}</div><div><h3>Choisir une tâche précise</h3><p>Partez d’un exemple, comme le suivi d’un devis. Repérez les informations dont Jarvis a besoin et celles que vous voulez garder privées.</p></div></li>
      <li><div>{icon('spark')}</div><div><h3>Lui apprendre votre façon de faire</h3><p>Dans ChatGPT, donnez-lui un rôle, un modèle et vos consignes. Définissez le ton et le format du résultat attendu.</p></div></li>
      <li><div>{icon('shield')}</div><div><h3>Tester ses limites</h3><p>Essayez un cas incomplet. Si une date manque, apprenez à Jarvis à vous la demander. Vérifiez les accès et gardez la validation finale.</p></div></li>
     </ol>
   </div>
 </div>
</section>
<section class="container j-story zones" id="demo" aria-label="Le film et les usages de Florian">
  <div class="j-film-column" data-rise>
    {movie('poster')}
    <div class="j-cues" role="group" aria-label="Accès direct aux chapitres du film" hidden>
     <button type="button" aria-controls="film-poster" data-film="10.4"><small>00:10</small> Les mails</button>
     <button type="button" aria-controls="film-poster" data-film="14.5"><small>00:14</small> La réunion</button>
     <button type="button" aria-controls="film-poster" data-film="18.6"><small>00:18</small> La relance</button>
    </div>
    <details class="j-summary"><summary>Résumé du film</summary><p>Il est 18 h 30. Entre les messages, la réunion et la relance d’un client, trois tâches restent à faire. Jarvis met en avant une échéance, résume une décision et prépare un brouillon. Une personne relit et valide. Ces situations sont fictives.</p></details>
  </div>
  <div class="j-personal"><p class="eyebrow">Florian Rousseau · EDS</p><h2>Mon Jarvis <span>au quotidien.</span></h2>
    <p>Voici trois tâches pour lesquelles j’utilise mon propre agent.</p>
    <dl><div><dt>10 h</dt><dd>Faire le point sur mes mails.</dd></div><div><dt>10 h 45</dt><dd>Suivre mes factures.</dd></div><div><dt>Le lundi</dt><dd>Faire le bilan de mon hébergement web.</dd></div></dl>
    <a href="/a-propos/" class="text-link">Faire connaissance avec Florian</a>
  </div>
</section>
<section class="container j-faq zones" id="faq" aria-labelledby="j-questions"><div><p class="eyebrow">Questions fréquentes</p><h2 id="j-questions">Avant de <span>vous lancer.</span></h2></div><div class="faq-list">{faqs}</div></section>
<section class="container j-cta" id="contact" data-contact-section>
 <div><p class="eyebrow">30 minutes offertes · Sans engagement</p><h2>Demain matin, que fera<br> votre Jarvis pour vous ?</h2></div>
 <div><a href="{CONTACT}" class="button j-gold" data-intent>Contacter Florian</a><a class="j-other-contact" href="https://calendly.com/florianrouss92/30min?utm_content=formation-jarvis" target="_blank" rel="noopener noreferrer">{icon('cal')} Choisir un créneau</a></div>
</section>'''
