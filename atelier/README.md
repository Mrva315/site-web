# Atelier

Fabrication des films photoréalistes (rien ici n'est chargé par les sites).

- `immo.py` : le chantier, modélisé et éclairé dans Blender (Cycles).
- `montre.js`, `flacons.js`, `clavier.js`, `pizza.js` : formes et mouvements, avec `film3d-export.js` à la place de `commun/film3d.js`. `export.js` les lit, `objets.py` leur donne de vraies matières et les photographie en studio.
- `rend.py` et `file2.sh` : calcul des images, ensuite rangées en WebP dans `<site>/img/film/p` (téléphone) et `l` (ordinateur).

Outils : `pip install bpy`, Playwright.
