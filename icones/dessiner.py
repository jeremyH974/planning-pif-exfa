#!/usr/bin/env python3
"""Dessine l'icone d'ecran d'accueil du planning, en SVG et en PNG.

Une seule geometrie, decrite une fois ci-dessous, sert aux deux formats : le
SVG est ecrit a la main depuis ces nombres, les PNG sont rasterises depuis les
memes nombres avec Pillow. Un seul endroit a corriger si le dessin change.

Le motif est celui de la page : trois blocs de cours poses en colonnes a des
hauteurs differentes, et le trait horizontal qui marque l'heure courante dans
la grille de semaine. En niveaux de gris le trait reste visible sur le bleu
comme sur le blanc, donc l'icone ne repose pas sur la couleur seule.

Trois cadrages, parce que les plateformes ne rognent pas pareil :

  « plate »    coins arrondis dessines par nous, motif a 76 % : c'est le
               fichier que les navigateurs affichent tel quel (purpose "any")
               et le favicon de l'onglet.
  « masque »   fond bord a bord, motif reduit a 66 % pour tenir dans le cercle
               de securite de rayon 40 % qu'Android peut decouper
               (purpose "maskable").
  « ios »      fond bord a bord et opaque, motif a 74 % : iOS applique son
               propre masque arrondi par-dessus et ne comprend pas
               "maskable", et une icone transparente y apparait sur fond noir.

Usage :  python dessiner.py
Ecrit les fichiers a cote de ce script. Demande Pillow, qui ne sert qu'ici et
n'est pas une dependance de la page : les PNG produits sont versionnes, donc
personne n'a besoin de relancer ce script pour servir le site.
"""

from __future__ import annotations

from pathlib import Path

from PIL import Image, ImageDraw

# --- couleurs, reprises des jetons de la page ------------------------------
# --accent du theme clair, qui reste lisible sous les deux themes de systeme
FOND = (31, 79, 143)        # #1f4f8f
BLOC = (255, 255, 255)      # les blocs de cours
# entre --maintenant clair (#c0392b) et sombre (#f2756a) : assez clair pour se
# voir sur le bleu, assez sombre pour se voir sur le blanc
TRAIT = (226, 87, 74)       # #e2574a

# --- geometrie du motif, dans un repere local de 0 a 100 -------------------
# trois blocs (x1, y1, x2, y2) et leur rayon de coin
BLOCS = [
    (0.0, 12.0, 30.0, 48.0),
    (35.0, 30.0, 65.0, 82.0),
    (70.0, 6.0, 100.0, 32.0),
]
RAYON_BLOC = 5.0
# le trait de l'heure courante : hauteur de son axe, epaisseur, rayon de la
# pastille posee a gauche
TRAIT_Y = 61.0
TRAIT_EPAISSEUR = 6.0
PASTILLE_R = 8.5
PASTILLE_X = 2.0

# --- cadrages ---------------------------------------------------------------
# part de l'icone occupee par le motif, et rayon des coins du fond en part de
# la largeur ; None pour un fond carre bord a bord
CADRAGES = {
    "plate": (0.76, 0.22),
    "masque": (0.66, None),
    "ios": (0.74, None),
}

SURECHANTILLON = 8  # facteur de supersampling, pour les bords lisses


def _place(cadrage: str):
    """Rend une fonction qui envoie une coordonnee locale (0-100) sur 0-1."""
    part, _ = CADRAGES[cadrage]
    marge = (1.0 - part) / 2.0
    return lambda v: marge + v / 100.0 * part


def ecrire_svg(chemin: Path, cadrage: str, cote: int = 512) -> None:
    p = _place(cadrage)
    _, rayon = CADRAGES[cadrage]

    def u(v: float) -> str:
        """Coordonnee locale vers unite du SVG, arrondie court."""
        return f"{p(v) * cote:.2f}".rstrip("0").rstrip(".")

    def d(v: float) -> str:
        """Dimension locale vers unite du SVG."""
        part, _ = CADRAGES[cadrage]
        return f"{v / 100.0 * part * cote:.2f}".rstrip("0").rstrip(".")

    rx = "" if rayon is None else f' rx="{rayon * cote:.0f}"'
    lignes = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {cote} {cote}"'
        ' role="img" aria-label="Planning M2 PIF-EXFA">',
        "  <title>Planning M2 PIF-EXFA</title>",
        f'  <rect width="{cote}" height="{cote}"{rx} fill="rgb{FOND}"/>',
    ]
    for x1, y1, x2, y2 in BLOCS:
        lignes.append(
            f'  <rect x="{u(x1)}" y="{u(y1)}" width="{d(x2 - x1)}"'
            f' height="{d(y2 - y1)}" rx="{d(RAYON_BLOC)}" fill="rgb{BLOC}"/>'
        )
    lignes.append(
        f'  <rect x="{u(0)}" y="{u(TRAIT_Y - TRAIT_EPAISSEUR / 2)}"'
        f' width="{d(100)}" height="{d(TRAIT_EPAISSEUR)}"'
        f' rx="{d(TRAIT_EPAISSEUR / 2)}" fill="rgb{TRAIT}"/>'
    )
    lignes.append(
        f'  <circle cx="{u(PASTILLE_X)}" cy="{u(TRAIT_Y)}" r="{d(PASTILLE_R)}"'
        f' fill="rgb{TRAIT}"/>'
    )
    lignes.append("</svg>")
    # newline explicite : le depot est en fins de ligne LF, y compris sous Windows
    with open(chemin, "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(lignes) + "\n")


def rendre_png(chemin: Path, cadrage: str, cote: int) -> None:
    part, rayon = CADRAGES[cadrage]
    grand = cote * SURECHANTILLON
    marge = (1.0 - part) / 2.0

    def px(v: float) -> float:
        return (marge + v / 100.0 * part) * grand

    def dim(v: float) -> float:
        return v / 100.0 * part * grand

    img = Image.new("RGBA", (grand, grand), (0, 0, 0, 0))
    dessin = ImageDraw.Draw(img)

    if rayon is None:
        dessin.rectangle([0, 0, grand - 1, grand - 1], fill=FOND + (255,))
    else:
        dessin.rounded_rectangle(
            [0, 0, grand - 1, grand - 1], radius=rayon * grand, fill=FOND + (255,)
        )

    for x1, y1, x2, y2 in BLOCS:
        dessin.rounded_rectangle(
            [px(x1), px(y1), px(x2), px(y2)],
            radius=dim(RAYON_BLOC),
            fill=BLOC + (255,),
        )

    demi = TRAIT_EPAISSEUR / 2
    dessin.rounded_rectangle(
        [px(0), px(TRAIT_Y - demi), px(100), px(TRAIT_Y + demi)],
        radius=dim(demi),
        fill=TRAIT + (255,),
    )
    dessin.ellipse(
        [
            px(PASTILLE_X) - dim(PASTILLE_R),
            px(TRAIT_Y) - dim(PASTILLE_R),
            px(PASTILLE_X) + dim(PASTILLE_R),
            px(TRAIT_Y) + dim(PASTILLE_R),
        ],
        fill=TRAIT + (255,),
    )

    img = img.resize((cote, cote), Image.LANCZOS)
    if cadrage == "ios":
        # iOS rend une icone transparente sur fond noir : on aplatit sur le
        # bleu du fond pour qu'il ne reste aucun pixel translucide.
        plat = Image.new("RGB", (cote, cote), FOND)
        plat.paste(img, (0, 0), img)
        plat.save(chemin, "PNG", optimize=True)
    else:
        img.save(chemin, "PNG", optimize=True)


def main() -> None:
    ici = Path(__file__).resolve().parent
    ecrire_svg(ici / "icone.svg", "plate")
    for cote in (192, 512):
        rendre_png(ici / f"icone-{cote}.png", "plate", cote)
        rendre_png(ici / f"icone-masque-{cote}.png", "masque", cote)
    rendre_png(ici / "icone-ios-180.png", "ios", 180)
    for fichier in sorted(ici.glob("icone*")):
        print(f"{fichier.name}  {fichier.stat().st_size} octets")


if __name__ == "__main__":
    main()
