"""Régénérer les quatre programmes A4 et le recueil après modification des données."""
from programmes import name, bullets, prog, milieu, entries, note, programmes, commun
from pathlib import Path
BASE = OUT = Path(__file__).parent / "dist"
from weasyprint import HTML
import fitz
def pdf(k,c):
    out=OUT/'assets/programmes'/f'EDS-{k}.pdf'
    out.parent.mkdir(exist_ok=True,parents=True)
    ref=(BASE/'assets/site.css').read_text().split(':root{')[0]
    tax=c.get('fiscal','')
    title=name(c)
    document=f"""<!doctype html><html lang="fr"><head><meta charset="utf-8"><title>{title} · Programme de formation EDS</title><meta name="author" content="Florian Rousseau, Escale Digitale Solutions">
       <style>{ref} :root{{--color:{c['tone']};--soft:{c['tint']}}}
       {Path(__file__).with_name('fiche.css').read_text()}</style></head>
       <body>
       <header><img src="logo-eds-light.png" alt="Escale Digitale Solutions"><div>Programme de formation<br><b>Présentiel · Centre-Val de Loire</b></div></header>
       <h1>{title}</h1>
       <p class="intro">{c['resume']}</p>
       <div class="price">
        <div><b>{c['duree']}</b><p>{c['rythme']}</p></div>
        <div><b>{c['tarif']}</b><p>{c['condition']}</p></div>
        <div><b>Formateur</b><p>Florian Rousseau</p></div>
       </div>
       {f'<p class="fiscal">{tax}</p>' if tax else ''}
       <main><article>
        <h2>Objectifs pédagogiques</h2>{bullets(c['objectifs'])}
        <h2>Programme détaillé</h2>
        <p class="sub">Les exercices s’adaptent à votre métier et à votre niveau.</p>{prog(c)}
       </article>
       <aside><h2>Modalités</h2><dl>{entries(milieu(c))}</dl>{note(c)}</aside></main>
       <section><h2>Organisation de la formation</h2><dl>{entries(commun)}</dl></section>
       <footer><div><b>Escale Digitale Solutions</b><a href="mailto:escale.digitale.solutions@gmail.com">escale.digitale.solutions@gmail.com</a></div>
       <p>Florian Rousseau EI · SIRET 949 409 015 00011 · Déclaration d’activité 24 36 01193 36</p>
       <p>Cet enregistrement ne vaut pas agrément de l’État.</p></footer>
       </body></html>"""
    HTML(string=document,base_url=(BASE/'assets').resolve().as_uri()+'/').write_pdf(out,pdf_tags=True)
    doc=fitz.open(out)
    page=doc[0]
    if not page.get_links():
        email='escale.digitale.solutions@gmail.com'
        region=page.search_for(email)[0]
        page.insert_link({'kind':fitz.LINK_URI,'from':region,'uri':'mailto:'+email})
        doc.saveIncr()
    if len(doc) != 1:
        raise ValueError(f"{title} doit tenir sur une seule page A4")
    doc.close()

for k,c in programmes.items():pdf(k,c)
bundle=fitz.open()
for k,c in programmes.items():
 doc=fitz.open(OUT/f'assets/programmes/EDS-{k}.pdf')
 bundle.insert_pdf(doc)
bundle.set_toc([[1,name(c),i] for i,c in enumerate(programmes.values(),1)])
bundle.set_metadata(dict(title='EDS · Programmes de formation',author='Florian Rousseau · Escale Digitale Solutions'))
path=OUT/'assets/programmes/EDS-programmes.pdf'
bundle.save(path,garbage=4,deflate=True)
bundle=fitz.open(path)
assert len(bundle)==4 and all(len(p.get_links()) for p in bundle)
