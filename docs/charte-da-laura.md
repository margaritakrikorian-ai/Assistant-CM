# Charte graphique Da Laura (version Nomade, à jour du 01/12/2026)

> La seule charte en vigueur pour Da Laura. Elle remplace les versions du 24 et du 29 novembre. Elle appartient à Da Laura seulement : les autres clients ont leur propre charte.

## 1. Le filtre « Nomade » (toutes les photos et vidéos)

Repris du réel Canva « Nomade » choisi par l'utilisatrice.

- **Couleurs désaturées** : saturation réduite d'un tiers (× 0,66), balance des blancs d'origine, aucun réchauffement.
- **Tons moyens plus profonds** (gamma 1,25).
- **Noirs légèrement relevés** (16/255) : rendu mat, comme une pellicule.
- **Grain fin**, qui bouge en vidéo.
- **Aucun flou** sur les photos publiées : la netteté est conservée (seules les stories « Piatti del giorno » ont un léger flou de cinéma derrière l'encadré).

Code : `appliquer_charte(img, "da-laura")` dans `outils/charte_photo.py` (réglages NOMADE : saturation 0,66, gamma 1,25, noir 16, grain 11). Vidéos : table `outils/charte-da-laura-hald.png`.

Dans le Drive : les 152 photos du shooting de Cannes au filtre Nomade sont dans **DA Laura › 05 - Photos Cannes (charte Nomade)**. Les originaux (« Photo Cannes ») ne sont jamais modifiés.

## 2. La typographie

| Usage | Police |
|---|---|
| « DA LAURA », « PIATTI DEL GIORNO », couvertures à la une | **Chango**, capitales épaisses (blanc sur photo, rouge #8E1D1D sur fond crème) |
| « ITALIAN FOOD », « TABLE BOOKING · 04 93 38 40 51 », noms des plats | **Lato Bold**, capitales espacées |
| Descriptions des plats | Lato Regular |

Pas de logo sur les réels ni sur les stories.

## 3. Les couleurs

| Couleur | Code | Usage |
|---|---|---|
| Rouge enseigne | #8E1D1D | Titres sur fond crème, couvertures rouges |
| Rouge vin | #7A1F2B | Touches sur les posts |
| Crème | #F1E6D3 | Fonds clairs, couvertures crème |
| Blanc | #FFFFFF | Textes sur photo |

## 4. Les formats

- **Publications** (posts et carrousels) : 1080 × 1350, photo seule au filtre Nomade, sans texte dessus. Un carrousel finit toujours sur le dessert.
- **Réels** : photos qui défilent toutes les 0,5 s avec grain, « DA LAURA » au centre (Chango), « ITALIAN FOOD » dessous, « TABLE BOOKING · 04 93 38 40 51 » en bas. Outil : `outils/intro_flash.py`.
- **Stories « Piatti del giorno »** : 1080 × 1920, pas de date. Deux formats (« cadre » et « plein écran »), 20 modèles numérotés dans Drive 02. Plats écrits dans un encadré en verre fumé transparent, « TABLE BOOKING · 04 93 38 40 51 » en bas. Outil : `outils/remplir_story.py`.
- **Couvertures à la une** : mots en Chango, taille uniforme, versions crème et rouge (`outils/couvertures_a_la_une.py`).

## 5. Le rythme (formule Essentielle)

Chaque mois : 8 publications, 2 réels, 20 stories « Piatti del giorno ». Laura envoie le plat du jour, l'utilisatrice choisit la story, je la complète et je la range dans Drive 02 › « Stories du jour - complétées (prêtes à poster) ».
