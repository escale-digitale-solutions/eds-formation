# Sources du site EDS

La branche `source/eds-redesign` contient le générateur et les ressources de production. Utiliser Python 3.10 ou plus récent.

```sh
python -m pip install -r requirements.txt
python build.py
```

Publier le contenu de `dist/` à la racine de `main` après validation. Conserver les ressources de `dist/assets/`, le fichier `CNAME`, les redirections et `.nojekyll`. Le domaine par défaut est `https://eds-formation.fr`. Pour un autre domaine, définir `SITE_ORIGIN` avant la génération.

- `presentation.py` assemble les pages publiques et les liens de contact à partir des contenus existants. `art.py` contient les illustrations du catalogue.
- `jarvis.py` contient les exercices et la page de formation Jarvis. `jarvis_site.py` l’intègre à la navigation et au catalogue. Le film, les sous-titres, les visuels et les commandes de lecture sont dans `dist/assets/jarvis/`.
- `courses.py` et `course_pages.py` regroupent les exercices, les prix et les programmes. Les médias de l’exercice de communication sont des exemples et le jingle se lance à la demande.
- `demos.py` contient les exemples interactifs de l’accueil et la simulation d’accompagnement. Aucune saisie n’est transmise par ces exemples.
- `pages_extra.py`, `guide.py`, `seo.py`, `legacy.py`, `reels.py` et `content/` fournissent les contenus, le guide, les métadonnées, les anciennes adresses et les références publiques.
- Les styles, les scripts, les polices et les images sont locaux. La sphère utilise les fichiers de `dist/assets/essaim/`. Pour une mise à jour de la sphère, vérifier la cohérence des versions de son module, de ses données et de ses images.
