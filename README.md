# Sources du site EDS

La branche `source/eds-redesign` contient le générateur et les ressources de production. Utiliser Python 3.10 ou plus récent.

```sh
python -m pip install -r requirements.txt
python build.py
```

Publier le contenu de `dist/` à la racine de `main` après validation. Conserver les ressources de `dist/assets/`, le fichier `CNAME`, les redirections et `.nojekyll`. Le domaine par défaut est `https://eds-formation.fr`. Pour un autre domaine, définir `SITE_ORIGIN` avant la génération.

- `presentation.py` assemble les pages publiques et les liens de contact à partir des contenus existants. `art.py` contient les illustrations du catalogue.
- Le catalogue propose quatre formations. Les deux niveaux d’IA métier utilisent les adresses /formations/ia-metier/ et /jarvis/.
- parcours.py assemble la navigation, le catalogue, le guide et la page du niveau 2 à partir des modèles existants. jarvis.py et jarvis_site.py fournissent le film et la démonstration de l’agent.
- donnees.py centralise les objectifs, modules, tarifs et modalités des quatre fiches. programmes.py les met en page. Vérifier la concordance des tarifs avec courses.py, la FAQ et le comparatif lors de toute modification.
- Pour régénérer les PDF après modification des fiches, installer les dépendances de requirements-pdf.txt puis exécuter python fiche.py. Contrôler les quatre A4 et leur recueil dans dist/assets/programmes/ avant de les publier avec les pages HTML. Les PDF validés restent disponibles pour les constructions courantes sans dépendances supplémentaires.
- `demos.py` contient les exemples interactifs de l’accueil et la simulation d’accompagnement. Aucune saisie n’est transmise par ces exemples.
- `pages_extra.py`, `guide.py`, `seo.py`, `legacy.py`, `reels.py` et `content/` fournissent les contenus, le guide, les métadonnées, les anciennes adresses et les références publiques.
- Les styles, les scripts, les polices et les images sont locaux. La sphère utilise les fichiers de `dist/assets/essaim/`. Pour une mise à jour de la sphère, vérifier la cohérence des versions de son module, de ses données et de ses images.
