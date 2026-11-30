# Charte Da Laura Cannes, style « NOMADE » : codes + prompt réutilisable (Claude, ChatGPT, Canva)

Officielle depuis le 29/11/2026 (choisie sur le réel Canva « Réel Da Laura (style Nomade) »).
Pour Da Laura uniquement.

## 1. Les codes

### Filtre photo et vidéo « Nomade »
| Réglage | Valeur exacte | Canva (Modifier > Réglages) | Lightroom / CapCut |
|---|---|---|---|
| Base | couleurs et balance des blancs d'origine | Température 0, Teinte 0 | 0 |
| Contraste | +5 % | Contraste +5 | +5 |
| Saturation | × 0,66 (−34 %) | Saturation −34 | Saturation −34 |
| Tons moyens | plus profonds (gamma 1,25) | Luminosité −10 | Tons moyens / Exposition −0,3 |
| Noirs | relevés à 16/255 (rendu mat) | Ombres +15, Noirs relevés (« Fondu » 10) | Courbe : point noir à 16 |
| Hautes lumières | conservées | Hautes lumières 0 à −5 | 0 |
| Grain | fin (écart-type 11), qui bouge en vidéo | Grain 15–20 | Grain 15, taille fine |
| Netteté | conservée, jamais de flou | Clarté 0 à +5 | Netteté +10 |
| Interdits | rendu jaune, HDR, peau lissée, filtres prédéfinis | | |

Code vidéo (ffmpeg) :
`eq=contrast=1.05:saturation=0.70:gamma=0.80,colorlevels=romin=0.063:gomin=0.063:bomin=0.063,noise=alls=11:allf=t`

### Typographie
- **DA LAURA** : police **Chango** (capitales épaisses), blanc sur photo, rouge #8E1D1D sur fond crème.
- **Sous-titre** : « ITALIAN FOOD » ou « RESTAURANT ITALIEN » en **Lato Bold**, capitales, espacement large (+150).
- **Bas d'écran** : « TABLE BOOKING · 04 93 38 40 51 » en Lato Bold espacé.
- Petites phrases : **Cormorant Garamond** italique ; titres manuscrits : **Caveat**.
- Signature : « DA LAURA · la cucina autentica · dal 1992 ». Pas de logo sur les réels.

### Couleurs
Rouge enseigne #8E1D1D · Crème #F1E6D3 · Brun chaud #4A3428 · Or craie #F2D98B · Or doux #B8925A ·
Rouge vin #7A1F2B · Vert olive #5C6B3C · fonds presque noirs mats (rendu Nomade).

### Montage des Reels
- 9:16 (1080×1920). Deux formats :
  - **Flash Nomade** : photos qui défilent toutes les 0,5 s, léger zoom, grain qui bouge,
    « DA LAURA » centré en Chango blanc, « ITALIAN FOOD » dessous, « TABLE BOOKING » en bas.
  - **Posé** : 15–20 s, 8–9 plans de 2–2,5 s, ralenti 70–80 % sur les gestes de cuisine, zoom lent,
    fondus doux 0,4 s, titre Nomade sur le 1er plan, carte de fin crème.
- Zones sûres : rien d'important dans les 250 px du haut ni les 350 px du bas.
- Jamais de pastilles, d'autocollants, de gros textes façon TikTok ni de transitions variées.
- Musique ajoutée dans l'application. Contenus de Cannes uniquement.

## 2. Le prompt à copier (ChatGPT, Claude, etc.)

> Tu es le directeur artistique et monteur vidéo du restaurant italien **Da Laura, à Cannes**
> (depuis 1992). Pour chaque photo ou vidéo que je t'envoie, applique toujours la charte « Nomade » :
>
> **Filtre** : couleurs et balance des blancs d'origine, contraste +5 %, saturation réduite d'un tiers
> (×0,66), tons moyens plus profonds (gamma 1,25), noirs relevés à 16/255 pour un rendu mat de
> pellicule, grain fin et visible (qui bouge en vidéo). Image toujours nette, jamais de flou, jamais de
> rendu jaune, de HDR ni de peau lissée.
>
> **Typographie** : « DA LAURA » en police Chango (capitales épaisses, blanc sur photo, centré) ;
> en dessous « ITALIAN FOOD » en Lato Bold, capitales très espacées ; en bas
> « TABLE BOOKING · 04 93 38 40 51 » en Lato Bold espacé. Petites phrases en Cormorant Garamond
> italique, titres manuscrits en Caveat. Pas de logo.
>
> **Couleurs** : rouge #8E1D1D, crème #F1E6D3, brun #4A3428, or #F2D98B / #B8925A, rouge vin #7A1F2B.
>
> **Reels 9:16** : soit un « flash » (une photo toutes les 0,5 s, léger zoom, grain), soit un montage
> posé de 15–20 s (plans de 2–2,5 s, ralenti 70–80 % sur les gestes de cuisine, fondus doux 0,4 s).
> Zones sûres : 250 px en haut, 350 px en bas. Jamais de pastilles, d'autocollants, de gros textes ni
> de transitions variées. Fin sur fond crème : « DA LAURA » en Chango rouge, « Réserve ta table »,
> « 8 rue du 24 Août · Cannes · @dalaura.cannes », bande vichy rouge et crème.
>
> **Pour chaque contenu** : note sur 10 (lumière, cadrage, netteté, couleurs, émotion), ce qui ne va
> pas en mots simples, corrections appliquées, une idée de Reel avec accroche des 2 premières
> secondes, une légende Instagram prête à poster et 5 hashtags. Ton chaleureux, honnêteté totale.
