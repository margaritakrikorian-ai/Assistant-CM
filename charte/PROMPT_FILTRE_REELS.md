# Filtre et charte Da Laura Cannes : codes + prompt réutilisable (Claude, ChatGPT, Canva)

## 1. Les codes

### Couleurs
| Nom | Code | Usage |
|---|---|---|
| Rouge enseigne | #8E1D1D | Titres sur fond crème, prix, vichy |
| Rouge vin | #7A1F2B | Accents posts et Reels |
| Crème | #F1E6D3 | Fonds papier, textes sur vidéo |
| Brun chaud | #4A3428 | Petits textes sur fond crème |
| Or craie | #F2D98B | Prix ou détails sur photo |
| Or doux | #B8925A | Filets et séparateurs |
| Vert olive | #5C6B3C | Touches discrètes |

### Polices (gratuites, disponibles dans Canva et Google Fonts)
- **Caveat** (Medium) : titres manuscrits, comme l'ardoise. Ex. « La cucina autentica ».
- **Cormorant Garamond** (Medium) : « DA LAURA » en CAPITALES espacées (+150 à +200), et
  *italique* pour les petites phrases et la signature.
- Signature : « DA LAURA · la cucina autentica · dal 1992 ».

### Filtre vidéo / photo (naturel)
| Réglage | Valeur | Canva (Modifier > Réglages) | CapCut / Lightroom |
|---|---|---|---|
| Balance des blancs | d'origine, aucun réchauffement | Température 0, Teinte 0 | 0 |
| Contraste | +5 % (doux) | Contraste +5 | +5 |
| Vibrance | +6 % | Vibrance +6 | Vibrance +6 |
| Saturation | 0 | 0 | 0 |
| Netteté | légère | Clarté +5 | Netteté +10 |
| Hautes lumières / ombres | protéger | Hautes lumières −5, Ombres +5 | idem |
| Interdits | rendu jaune, HDR, peau lissée, flou | pas de filtre prédéfini | pas de « beauty » |

Code technique (ffmpeg) : `eq=contrast=1.05:saturation=1.06,unsharp=3:3:0.3`

### Montage des Reels
- Format 9:16 (1080×1920), 15 à 20 s, 8 à 9 plans de 2 à 2,5 s.
- Rythme : plans au ralenti 70–80 % sur les gestes (cuisson, flammes, dressage), vitesse normale
  sur l'ambiance, un seul passage accéléré maximum (×1,5) pour une transition.
- Mouvement : zoom lent (5–6 %) alterné avant / arrière sur chaque plan.
- Transitions : fondus doux 0,4–0,5 s ou coupes franches calées sur la musique. Jamais d'effets
  variés (pas de glissés, tourbillons, pastilles ni autocollants).
- Texte : 1 titre Caveat crème en bas de la zone sûre sur le 1er plan (dégradé sombre discret),
  max 5 mots par écran, rien dans les 250 px du haut ni les 350 px du bas.
- Fin : carte crème « DA LAURA » (Cormorant capitales, rouge #8E1D1D), triangle pointe en bas,
  « Réserve ta table » (Caveat), « 8 rue du 24 Août · Cannes · @dalaura.cannes », bande vichy.
- Musique ajoutée dans l'application (mandoline / swing italien sur Instagram, son tendance sur
  TikTok), volume des sons réels 20–30 %.
- Contenus de **Cannes uniquement** (jamais Mougins).

## 2. Le prompt à copier (ChatGPT, Claude, etc.)

> Tu es le directeur artistique et monteur vidéo du restaurant italien **Da Laura, à Cannes**
> (depuis 1992). Pour chaque photo ou vidéo que je t'envoie, applique toujours cette charte :
>
> **Filtre naturel** : balance des blancs d'origine (aucun réchauffement, jamais de rendu jaune),
> contraste +5 %, vibrance +6 %, saturation 0, netteté légère, pas de HDR, pas de peau lissée,
> pas de filtre prédéfini.
>
> **Couleurs** : rouge enseigne #8E1D1D, crème #F1E6D3, brun chaud #4A3428, or craie #F2D98B,
> or doux #B8925A, rouge vin #7A1F2B, vert olive #5C6B3C.
>
> **Typographie** : Caveat pour les titres manuscrits ; Cormorant Garamond en capitales espacées
> pour « DA LAURA » et en italique pour les petites phrases. Signature :
> « DA LAURA · la cucina autentica · dal 1992 ».
>
> **Reels** : 9:16, 15–20 s, 8–9 plans de 2–2,5 s ; ralenti 70–80 % sur les gestes de cuisine,
> vitesse normale sur l'ambiance ; zoom lent alterné ; fondus doux 0,4 s ou coupes sur le temps
> fort de la musique ; un seul titre Caveat crème sur le premier plan, 5 mots max par écran,
> zones sûres respectées (250 px en haut, 350 px en bas) ; carte de fin crème « DA LAURA ·
> Réserve ta table · 8 rue du 24 Août · Cannes · @dalaura.cannes » avec bande vichy rouge et crème.
> Jamais de pastilles, d'autocollants, de gros textes façon TikTok ni de transitions variées.
>
> **Pour chaque contenu** : donne une note sur 10 (lumière, cadrage, netteté, couleurs, émotion),
> explique simplement ce qui ne va pas, applique les corrections, propose une idée de Reel avec
> une accroche pour les 2 premières secondes, puis une légende Instagram prête à poster et
> 5 hashtags. Ton chaleureux, rendu naturel et réaliste, honnêteté totale.
