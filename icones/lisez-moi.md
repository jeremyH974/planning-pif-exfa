# Les icônes de l'écran d'accueil

Ces fichiers sont servis à côté de la page, et référencés par `app/manifeste.json`
et par l'en-tête de `app/index.html`. Ils n'ajoutent aucune requête vers un tiers :
tout est dans le dépôt.

| Fichier | Ce qu'il sert |
| --- | --- |
| `icone.svg` | l'icône de l'onglet du navigateur, et la source du dessin |
| `icone-192.png`, `icone-512.png` | les deux tailles qu'un navigateur Chromium exige dans le manifeste, affichées telles quelles |
| `icone-masque-192.png`, `icone-masque-512.png` | les mêmes, cadrées pour qu'Android puisse les découper en rond ou en goutte sans manger le dessin |
| `icone-ios-180.png` | l'icône d'un iPhone ou d'un iPad, opaque parce qu'iOS pose les icônes transparentes sur du noir |
| `dessiner.py` | le programme qui fabrique les six fichiers ci-dessus |

## Refaire les icônes

Le dessin est décrit une seule fois, en haut de `dessiner.py` : trois blocs de
cours en colonnes et le trait de l'heure courante, dans les couleurs de la page.
Le même jeu de nombres produit le SVG et les PNG, donc il n'y a pas deux dessins
qui peuvent diverger.

```bash
python app/icones/dessiner.py
```

Le programme demande Pillow, qui ne sert qu'à cette fabrication et n'est pas une
dépendance du site. Les PNG sont versionnés, donc personne n'a besoin de lancer
ce programme pour publier la page. Si vous changez le dessin, relancez-le et
vérifiez dans les outils du navigateur, onglet Application puis Manifest, que la
case « Show only the minimum safe area for maskable icons » laisse encore voir
l'essentiel du motif sur les deux fichiers `icone-masque-*.png`.

## Pourquoi trois cadrages

Les plateformes ne rognent pas pareil. Les fichiers `icone-192` et `icone-512`
gardent leurs coins arrondis dessinés et sont affichés sans découpe. Les fichiers
`icone-masque-*` remplissent le carré bord à bord et gardent le motif dans le
cercle central de rayon 40 % que le système peut conserver, le reste pouvant être
coupé. Le fichier iOS remplit lui aussi le carré, parce qu'iOS applique son propre
masque arrondi et ignore la notion de découpe déclarée dans le manifeste.

## Si le site déménage

Rien à changer ici. Le manifeste désigne ces fichiers par un chemin relatif à
lui-même, donc ils suivent le dossier où la page est publiée, que ce soit le
sous-dossier de GitHub Pages ou la racine d'un domaine propre.
