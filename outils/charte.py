"""Charte graphique Da Laura (Cannes) : couleurs, polices, filtre photo et visuels.

Usage :
  python3 outils/charte.py photo  <entrée.jpg> <sortie.jpg> [--format 4:5|9:16]
  python3 outils/charte.py titre  <sortie.png> "Titre manuscrit" "petite phrase"
  python3 outils/charte.py fin    <sortie.png>
"""
import os, sys
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter, ImageFont

ICI = os.path.dirname(os.path.abspath(__file__))
POLICES = os.path.join(ICI, '..', 'charte', 'polices')

# Couleurs (charte graphique Da Laura, Google Drive)
ROUGE = (142, 29, 29)      # #8E1D1D rouge enseigne
ROUGE_VIN = (122, 31, 43)  # #7A1F2B
CREME = (241, 230, 211)    # #F1E6D3
BRUN = (74, 52, 40)        # #4A3428
OR_CRAIE = (242, 217, 139) # #F2D98B
OR_DOUX = (184, 146, 90)   # #B8925A
OLIVE = (92, 107, 60)      # #5C6B3C

W, H = 1080, 1920
SIGNATURE = 'la cucina autentica · dal 1992'
ADRESSE = '8 rue du 24 Août · Cannes'
COMPTE = '@dalaura.cannes'

# FILTRE « NOMADE » (charte officielle Da Laura depuis le 29/11/2026, choisi par l'utilisatrice
# sur son réel Canva « Réel Da Laura (style Nomade) ») : base naturelle, couleurs désaturées
# (saturation x0,66), tons moyens plus profonds (gamma 1,25), noirs relevés à 16/255 (rendu mat
# de pellicule), grain fin (écart-type 11). Photos nettes, jamais floutées.
NOMADE = dict(saturation=0.66, gamma=1.25, noir=16, grain=11)
FILTRE = dict(contraste=1.05, saturation=1.06, nettete=1.15)   # base naturelle avant Nomade
# Équivalent ffmpeg pour les vidéos (grain qui bouge image par image)
FILTRE_FFMPEG = ('eq=contrast=1.05:saturation=0.70:gamma=0.80,'
                 'colorlevels=romin=0.063:gomin=0.063:bomin=0.063,noise=alls=11:allf=t')


def police(nom, taille):
    fichiers = {'nomade': 'Chango-Regular.ttf', 'lato': 'Lato-Bold.ttf', 'lato_r': 'Lato-Regular.ttf',
                'manuscrit': 'Caveat-Medium.ttf',
                'classique': 'CormorantGaramond-Medium.ttf',
                'italique': 'CormorantGaramond-MediumItalic.ttf'}
    return ImageFont.truetype(os.path.join(POLICES, fichiers[nom]), taille)


def filtre(img, grain=True, graine=0):
    import numpy as np
    img = ImageEnhance.Contrast(img.convert('RGB')).enhance(FILTRE['contraste'])
    img = ImageEnhance.Color(img).enhance(FILTRE['saturation'])
    img = ImageEnhance.Sharpness(img).enhance(FILTRE['nettete'])
    c = NOMADE; x = np.asarray(img, dtype=np.float64) / 255.0
    lum = (x * [0.299, 0.587, 0.114]).sum(-1, keepdims=True)
    x = np.clip(lum + (x - lum) * c['saturation'], 0, 1) ** c['gamma']
    x = c['noir'] + (255 - c['noir']) * x
    if grain and c['grain']:
        h, w = x.shape[:2]
        g = np.random.default_rng(graine).normal(0, c['grain'], ((h + 1) // 2, (w + 1) // 2, 1))
        x = x + g.repeat(2, 0).repeat(2, 1)[:h, :w]
    return Image.fromarray(np.clip(x, 0, 255).astype(np.uint8))


def recadrer(img, ratio):
    w, h = img.size
    if w / h > ratio:
        nw = int(h * ratio); return img.crop(((w - nw) // 2, 0, (w - nw) // 2 + nw, h))
    nh = int(w / ratio); return img.crop((0, (h - nh) // 2, w, (h - nh) // 2 + nh))


def photo(entree, sortie, fmt='4:5'):
    taille = (1080, 1350) if fmt == '4:5' else (1080, 1920)
    img = recadrer(Image.open(entree), taille[0] / taille[1]).resize(taille, Image.LANCZOS)
    filtre(img).save(sortie, quality=95)


def _centre(d, y, texte, f, couleur, espace=0):
    if espace:
        ws = [d.textbbox((0, 0), c, font=f)[2] for c in texte]
        x = (W - (sum(ws) + espace * (len(texte) - 1))) / 2
        for c, w in zip(texte, ws):
            d.text((x, y), c, font=f, fill=couleur); x += w + espace
    else:
        b = d.textbbox((0, 0), texte, font=f)
        d.text(((W - (b[2] - b[0])) / 2 - b[0], y), texte, font=f, fill=couleur)


def titre(sortie, ligne1='DA LAURA', ligne2='ITALIAN FOOD', bas='TABLE BOOKING  ·  04 93 38 40 51'):
    """Calque 1080x1920 style Nomade : « DA LAURA » au centre en Chango blanc, sous-titre en
    Lato Bold capitales espacées, réservation en bas. Ombre très légère, pas de cadre ni de logo."""
    cal = Image.new('RGBA', (W, H)); d = ImageDraw.Draw(cal)
    t = 170
    while police('nomade', t).getlength(ligne1) > W * 0.82:
        t -= 4
    d.text((W / 2, 1000), ligne1, font=police('nomade', t), fill=(255, 255, 255, 255), anchor='ms')
    def espace(y, txt, f, e):
        lg = sum(d.textlength(ch, font=f) for ch in txt) + e * (len(txt) - 1); x = (W - lg) / 2
        for ch in txt:
            d.text((x, y), ch, font=f, fill=(255, 255, 255, 255), anchor='ls'); x += d.textlength(ch, font=f) + e
    if ligne2:
        espace(1075, ligne2.upper(), police('lato', 40), 6)
    if bas:
        espace(H - 150, bas, police('lato', 34), 4)
    ombre = Image.new('RGBA', (W, H))
    ombre.putalpha(cal.split()[3].filter(ImageFilter.GaussianBlur(14)).point(lambda v: int(v * .3)))
    Image.alpha_composite(ombre, cal).save(sortie)


def fin(sortie):
    """Carte de fin : fond crème, triangle, DA LAURA, signature, Réserve ta table, vichy."""
    im = Image.new('RGB', (W, H), CREME); d = ImageDraw.Draw(im); cx = W // 2
    d.polygon([(cx - 70, 560), (cx + 70, 560), (cx, 680)], outline=ROUGE, width=3)
    _centre(d, 740, 'DA LAURA', police('nomade', 118), ROUGE)
    _centre(d, 905, SIGNATURE, police('italique', 50), BRUN)
    d.line([(cx - 90, 1010), (cx + 90, 1010)], fill=OR_DOUX, width=2)
    _centre(d, 1050, 'Réserve ta table', police('manuscrit', 96), ROUGE)
    _centre(d, 1190, ADRESSE, police('italique', 44), BRUN)
    _centre(d, 1250, COMPTE, police('italique', 44), BRUN)
    pas = 30
    for y in range(H - 150, H, pas):
        for x in range(0, W, pas):
            d.rectangle([x, y, x + pas, y + pas], fill=ROUGE if (x // pas + y // pas) % 2 == 0 else CREME)
    im.save(sortie)


if __name__ == '__main__':
    a = sys.argv[1:]
    if a[0] == 'photo':
        photo(a[1], a[2], a[4] if len(a) > 4 and a[3] == '--format' else '4:5')
    elif a[0] == 'titre':
        titre(a[1], a[2], a[3] if len(a) > 3 else '')
    elif a[0] == 'fin':
        fin(a[1])
