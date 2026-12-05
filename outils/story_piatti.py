"""Story « Piatti del giorno » Da Laura : MODÈLE OFFICIEL (validé le 05/12/2026, à refaire à l'identique).

Mise en page (reprise de sa story Canva « Spécial ILTM ») :
  - en haut : « DA LAURA » en Chango blanc, « LA CUCINA AUTENTICA » en Lato Bold très espacé ;
  - la date du jour en italien (Chango), ex. « Sabato / 5 dicembre » ;
  - au centre : encadré gris transparent, plats en Lato Bold blanc, prix alignés à droite ;
  - en bas : « TABLE BOOKING • 04 93 38 40 51 » en Lato Bold espacé.
Photo plein cadre 9:16, filtre Nomade (sauf si la photo l'a déjà : --deja-filtree).

    python3 outils/story_piatti.py photo.jpg sortie.jpg "Plat 1=24 €|Plat 2=28 €" [--date "Sabato 5 dicembre"] [--deja-filtree]
N'écrire que les plats et prix donnés : jamais rien d'inventé.
"""
import argparse, datetime, os, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageOps

ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ICI)
import charte  # noqa: E402

W, H = 1080, 1920
POL = os.path.join(ICI, '..', 'charte', 'polices')
JOURS = ['Lunedì', 'Martedì', 'Mercoledì', 'Giovedì', 'Venerdì', 'Sabato', 'Domenica']
MOIS = ['gennaio', 'febbraio', 'marzo', 'aprile', 'maggio', 'giugno', 'luglio', 'agosto',
        'settembre', 'ottobre', 'novembre', 'dicembre']


def f(nom, t):
    return ImageFont.truetype(os.path.join(POL, nom), t)


def date_it(d=None):
    d = d or datetime.date.today()
    return f'{JOURS[d.weekday()]}', f'{d.day} {MOIS[d.month - 1]}'


def espace(d, y, txt, fo, e, fill):
    lg = sum(d.textlength(c, font=fo) for c in txt) + e * (len(txt) - 1)
    x = (W - lg) / 2
    for c in txt:
        d.text((x, y), c, font=fo, fill=fill, anchor='ls')
        x += d.textlength(c, font=fo) + e


def story(photo, plats, date=None, deja_filtree=False):
    im = ImageOps.fit(ImageOps.exif_transpose(Image.open(photo)).convert('RGB'), (W, H), Image.LANCZOS)
    if not deja_filtree:
        im = charte.filtre(im)
    im = im.convert('RGBA')
    # léger voile sombre en haut et en bas pour la lisibilité
    v = Image.new('RGBA', (W, H)); dv = ImageDraw.Draw(v)
    for y in range(H):
        a = max(0, 1 - y / 700) * 120 + max(0, (y - 1550) / 370) * 110
        dv.line([(0, y), (W, y)], fill=(0, 0, 0, int(min(a, 150))))
    im = Image.alpha_composite(im, v)
    # encadré gris transparent
    x0, x1 = 90, 990
    n = len(plats)
    pas = 105
    hb = 120 + pas * n
    y0 = 1080 - hb // 2 + 40
    y1 = y0 + hb
    box = Image.new('RGBA', (W, H)); ImageDraw.Draw(box).rounded_rectangle(
        [x0, y0, x1, y1], 32, fill=(60, 60, 60, 150), outline=(255, 255, 255, 170), width=3)
    im = Image.alpha_composite(im, box)
    txt = Image.new('RGBA', (W, H)); d = ImageDraw.Draw(txt)
    blanc = (255, 255, 255, 255)
    t = 200
    while f('Chango-Regular.ttf', t).getlength('DA LAURA') > W * 0.86:
        t -= 4
    d.text((W / 2, 240), 'DA LAURA', font=f('Chango-Regular.ttf', t), fill=blanc, anchor='ms')
    espace(d, 330, 'LA CUCINA AUTENTICA', f('Lato-Bold.ttf', 40), 14, blanc)
    j, dm = date if date else date_it()
    fd = f('Chango-Regular.ttf', 58)
    d.text((W / 2, 520), j, font=fd, fill=blanc, anchor='ms')
    d.text((W / 2, 585), dm, font=fd, fill=blanc, anchor='ms')
    fp = f('Lato-Bold.ttf', 46)
    larg = x1 - x0 - 120 - 140
    y = y0 + 60 + pas / 2
    for nom, prix in plats:
        while fp.getlength(nom) > larg and fp.size > 30:
            fp = f('Lato-Bold.ttf', fp.size - 2)
        d.text((x0 + 60, y), nom, font=fp, fill=blanc, anchor='lm')
        if prix:
            d.text((x1 - 60, y), prix, font=fp, fill=blanc, anchor='rm')
        y += pas
        fp = f('Lato-Bold.ttf', 46)
    espace(d, H - 127, 'TABLE BOOKING  •  04 93 38 40 51', f('Lato-Bold.ttf', 34), 6, blanc)
    om = Image.new('RGBA', (W, H)); om.putalpha(txt.split()[3].filter(ImageFilter.GaussianBlur(5)).point(lambda a: int(a * .6)))
    im = Image.alpha_composite(Image.alpha_composite(im, om), txt)
    return im.convert('RGB')


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('photo'); ap.add_argument('sortie'); ap.add_argument('plats')
    ap.add_argument('--date', help='ex. "Sabato 5 dicembre" (par défaut : aujourd\'hui)')
    ap.add_argument('--deja-filtree', action='store_true')
    a = ap.parse_args()
    plats = [(p.split('=')[0].strip(), (p.split('=')[1].strip() if '=' in p else '')) for p in a.plats.split('|')]
    date = None
    if a.date:
        mots = a.date.split(' ', 1)
        date = (mots[0], mots[1] if len(mots) > 1 else '')
    story(a.photo, plats, date, a.deja_filtree).save(a.sortie, quality=95)
    print(a.sortie)
