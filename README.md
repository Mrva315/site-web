# Novatech Digital

La page d'accueil (`index.html`) présente dix sites de démonstration, un dossier par site :

- `architecte` : Delorme & Vasseur
- `immobilier` : Montrevel Immobilier
- `restaurant` : La Table de Marceau
- `coiffure` : Maison Aubry
- `sport` : O Fitness
- `fleuriste` : Les Fleurs de Margaux
- `bijoux` : Maison Valcourt
- `barber` : Massilia Barber
- `concessionnaire` : Fontanel Automobiles
- `boisson` : ORVANE, en 3D

Nouveaux sites, prêts à remplacer `architecte`, `coiffure` et `concessionnaire` : `montre` (Delorme & Vasseur), `soin` (Maison Aubry) et `clavier` (Fontanel). Leur mise en page commune est dans `commun/vitrine.css`.

Cinq sites (`immobilier`, `restaurant`, `montre`, `soin`, `clavier`) ont un film photoréaliste : de vraies images calculées, lues au défilement par `commun/realite.js`. Leur fabrication est dans `atelier`.

Les couleurs qui changent pendant les films 3D se règlent avec `tons` au début de chaque film.

Le dossier `commun` contient les neuf gestes partagés par toutes les pages (interrupteur, maintenir pour confirmer, onglets, menu, recherche…). Chaque site règle ses couleurs et ses formes avec les variables `--g-…`.

`boisson/vendor` contient une copie de Three.js (licence MIT, fournie à côté).

## Ouvrir le projet sur son ordinateur

Pages en HTML, CSS et JavaScript, sans installation. La 3D d'ORVANE a besoin d'un petit serveur :

```
python3 -m http.server 8000
```

Puis ouvrir `http://localhost:8000` dans un navigateur.

## Photos

Chaque photo existe en deux tailles : `nom.webp` (1600 px au maximum) et `nom-800.webp`. Les originaux ne sont pas publiés.

Les entreprises, les produits et les textes sont fictifs.
