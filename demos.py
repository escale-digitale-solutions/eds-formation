"""Small self-contained examples for the EDS preview. All content is fictional."""

_ICONS = {
    'pencil': '<path d="m15 5 4 4M5 19l4-1L21 6a2.1 2.1 0 0 0-3-3L6 15zM4 22h15"/>',
    'organise': '<path d="M10 5h11M10 12h11M10 19h11M2 5l1.5 1.5L6 3.8M2 12l1.5 1.5L6 11M2 19l1.5 1.5L6 18"/>',
    'flow': '<rect x="3" y="3" width="6" height="6" rx="1.5"/><rect x="15" y="15" width="6" height="6" rx="1.5"/><path d="M9 6h6a3 3 0 0 1 3 3v6M6 9v6a3 3 0 0 0 3 3h6"/>',
    'spark': '<path d="M10 3c1.2 6.7 2.5 8.3 9 10-6.5 1.5-7.8 3.2-9 10-1.1-6.8-2.5-8.5-9-10 6.5-1.7 7.9-3.3 9-10Z" fill="currentColor" stroke="none"/><path d="M19 1v7m-3.5-3.5h7"/>',
    'check': '<path d="m5 12 4.5 4.5L19 7"/>',
    'calendar': '<rect x="3" y="5" width="18" height="16" rx="3"/><path d="M7 3v4M17 3v4M3 10h18M8 14h2M14 14h2M8 17h2"/>',
    'mail': '<rect x="2" y="4.5" width="20" height="15" rx="3"/><path d="m3 6 7.5 6a2.5 2.5 0 0 0 3 0L21 6"/>',
    'analysis': '<path d="M3 9V5a2 2 0 0 1 2-2h4M15 3h4a2 2 0 0 1 2 2v4M3 15v4a2 2 0 0 0 2 2h4m6 0h4a2 2 0 0 0 2-2v-4M7 9h10M7 13h7M7 17h4"/>',
    'approve': '<circle cx="12" cy="12" r="9.5"/><path d="m8 12 2.7 2.7L16 9"/>',
    'replay': '<path d="M3 4v6h6M3 10a9 9 0 1 1 1.8 8"/>',
}

def _icon(name):
    return (f'<svg aria-hidden="true" focusable="false" class="xd-icon xd-i-{name}" '
            'viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" '
            f'stroke-linecap="round" stroke-linejoin="round">{_ICONS[name]}</svg>')

def _tab(key, n, label, icon, short=None):
    text = (f'<span class="xd-label">{label}</span>'
            + (f'<span class="xd-short" aria-hidden="true">{short}</span>' if short else ''))
    return f'''<button role="tab" type="button" class="xd-tab" id="{key}-control-{n}"
        aria-controls="{key}-panel-{n}" aria-selected="{'true' if n == 0 else 'false'}"
        tabindex="{0 if n == 0 else -1}" aria-label="{label}">
        <span class="xd-symbol">{_icon(icon)}</span>{text}</button>'''

def _panel(key, n, html):
    return f'''<div class="xd-panel" role="tabpanel" tabindex="0"
        id="{key}-panel-{n}" aria-labelledby="{key}-control-{n}"
        {'' if n == 0 else 'hidden'}>{html}</div>'''

def home_demo():
    cases = (
        ('Rédiger', 'pencil', 'Notes de réunion',
         '<span>Salon de mai, stand confirmé.</span><span><mark>Nora</mark> relit la plaquette <mark>jeudi</mark>.</span><span>Imprimeur <mark>vendredi</mark>.</span>',
         'Compte rendu',
         '<p>La réservation du stand pour le salon de mai est confirmée. <b>Nora</b> relira la plaquette <b>jeudi</b> pour un envoi à l’imprimeur <b>vendredi</b>.</p>',
         'Vous vérifiez les noms et les dates.'),
        ('Organiser', 'organise', 'Tâches en vrac',
         '<span>Finir le dossier <mark>vendredi</mark>.</span><span>Revoir le budget <mark>demain</mark>.</span><span>Appeler Jules <mark>aujourd’hui</mark>.</span>',
         'Planning proposé',
         '<dl class="xd-plan"><div><dt>Aujourd’hui</dt><dd>Appeler Jules</dd></div><div><dt>Demain</dt><dd>Revoir le budget</dd></div><div><dt>Vendredi</dt><dd>Finir le dossier</dd></div></dl>',
         'Vous ajustez les priorités.'),
        ('Automatiser', 'flow', 'Message reçu',
         '<span>« Pouvez-vous me rappeler <mark>jeudi à 10 h</mark> au sujet du devis ?</span><span>Merci, <mark>Léa</mark>. »</span>',
         'Rappel préparé',
         f'<div class="xd-event"><span>{_icon("calendar")}</span><div><b>Jeudi à 10 h</b><p>Rappeler Léa au sujet du devis.</p></div></div>',
         'Vous confirmez la création du rappel.')
    )
    tabs, panels = [], []
    for n, (label, icon, note, source, result, detail, action) in enumerate(cases):
        tabs.append(_tab('xd-work', n, label, icon))
        panels.append(_panel('xd-work', n, f'''
            <div class="xd-board">
                <div class="xd-paper">
                    <span class="xd-kicker">{note}</span>
                    <div class="xd-notes">{source}</div>
                </div>
            </div>
            <span class="xd-transfer" aria-hidden="true">{_icon('spark')}</span>
            <div class="xd-out">
                <span class="xd-kicker">Proposition de l’IA</span>
                <strong class="xd-heading">{result}</strong>
                <div class="xd-detail">{detail}</div>
                <div class="xd-owner">{_icon('approve')}<span>{action}</span></div>
            </div>'''))
    return f'''<div class="xd-demo xd-work">
      <div class="xd-work-head">
        <div role="tablist" aria-label="Choisir un exemple d’usage" class="xd-tabs">{''.join(tabs)}</div>
        <span class="xd-kicker">Exemples fictifs</span>
      </div>
      <div class="xd-panels">{''.join(panels)}</div>
    </div>'''

def support_demo():
    # The example uses no forms or remote services. Values never leave the page.
    def mail(title, body, button, kind='xd-next'):
        return f'''<div class="xd-message">
          <strong class="xd-heading">{title}</strong>
          <div class="xd-body">{body}</div>
          <button type="button" class="xd-action {kind}">{button}</button>
        </div>'''
    data = (
        ('E-mail reçu', 'E-mail', 'mail',
         mail('À propos de votre devis',
              '<div class="xd-sender"><span aria-hidden="true">L</span>Léa</div>'
              '<p>Bonjour, j’ai bien reçu votre devis. Pourriez-vous me rappeler <mark>jeudi matin</mark> pour en discuter ?</p><p>Merci, Léa</p>',
              'Analyser le message')),
        ('Analyse de la demande', 'Analyse', 'analysis',
         mail('La demande en bref',
              '<dl class="xd-plan"><div><dt>Contact</dt><dd>Léa</dd></div><div><dt>Objet</dt><dd>Rappel au sujet du devis</dd></div><div><dt>Créneau</dt><dd>Jeudi matin</dd></div></dl>'
              '<p class="xd-callout">L’heure reste à préciser.</p>',
              'Préparer une réponse')),
        ('Brouillon de réponse', 'Réponse', 'pencil',
         mail('Réponse proposée',
              '<p>Bonjour Léa,</p><p>Merci pour votre retour. Je vous propose de vous appeler jeudi à <mark>[heure à préciser]</mark> pour discuter du devis.</p><p>Est-ce que cela vous convient ?</p>',
              'Choisir une heure')),
        ('Votre validation', 'Accord', 'approve',
         mail('À vous de vérifier',
              '<fieldset class="xd-hours"><legend>Votre disponibilité jeudi matin</legend>'
              + ''.join(f'<label><input type="radio" name="xd-hour" value="{h}" {"checked" if h == 10 else ""}><span>{h} h</span></label>' for h in [9,10,11]) +
              '</fieldset><p>Je vous propose de vous appeler jeudi à <b class="xd-hour">10 h</b> pour discuter du devis.</p>',
              'Valider l’exemple', 'xd-validate')
         + mail('Réponse validée',
                f'<div class="xd-done">{_icon("check")}</div><p>Le brouillon propose à Léa un appel jeudi à <b class="xd-hour">10 h</b>.</p><p>Aucun message n’a été envoyé.</p>',
                _icon("replay")+'Rejouer l’exemple', 'xd-restart'))
    )
    controls = ''.join(_tab('xd-mail', n, title, icon, short) for n,(title,short,icon,_) in enumerate(data))
    panels = ''.join(_panel('xd-mail', n, body) for n,(*_,body) in enumerate(data))
    return f'''<div class="xd-demo xd-mail">
      <div class="xd-flow">
        <span class="xd-kicker">Demande de rappel · Cas fictif</span>
        <div class="xd-tabs" role="tablist" aria-label="Étapes de la réponse à Léa" aria-orientation="vertical">{controls}</div>
        <span class="xd-limits">Simulation sans envoi d’e-mail.</span>
      </div>
      <div class="xd-panels">{panels}</div>
      <span class="xd-live" role="status"></span>
    </div>'''
