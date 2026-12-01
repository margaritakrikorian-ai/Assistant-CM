"""20 stories « Piatti del giorno » Da Laura, charte Nomade, SANS plats écrits (l'utilisatrice ajoute les suggestions
dans Instagram ou Buffer). Deux formats :
  - plein-ecran : la photo occupe toute la story, titre en haut, réservation en bas ;
  - cadre      : fond noir mat avec grain, photo carrée au centre, grande zone libre en dessous pour écrire.

    python3 outils/stories_piatti_nomade.py
Photos : copies locales du dossier Drive « Photo Cannes » (photos/da-laura/shooting-originaux/cannes).
"""
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageOps

sys.path.insert(0, str(Path(__file__).resolve().parent))
from charte_photo import appliquer_charte  # noqa: E402

R = Path(__file__).resolve().parent.parent
SRC = R / "photos/da-laura/shooting-originaux/cannes"
OUT = R / "stories/da-laura/piatti-nomade/sans-date"
W, H = 1080, 1920
NOIR = (20, 18, 16)
JOURS = ["LUNDI", "MARDI", "MERCREDI", "JEUDI", "VENDREDI", "SAMEDI", "DIMANCHE"]
# 20 jours d'ouverture (mardi-samedi, 25 fermé remplacé par le 29) et 20 photos différentes (index de la liste triée)
DATES = [1, 2, 3, 4, 5, 8, 9, 10, 11, 12, 15, 16, 17, 18, 19, 22, 23, 24, 26, 29]
AVEC_DATE = False  # 30/11/2026 : l'utilisatrice ne veut pas de date sur les stories
PHOTOS = [3, 46, 15, 17, 26, 29, 32, 37, 41, 45, 48, 68, 74, 104, 120, 129, 141, 147, 39, 150]


def police(nom, t):
    return ImageFont.truetype(str(R / "outils/polices" / nom), t)


def espace(d, y, txt, f, ecart, fill=(255, 255, 255)):
    lg = sum(d.textlength(c, font=f) for c in txt) + ecart * (len(txt) - 1)
    x = (W - lg) / 2
    for c in txt:
        d.text((x, y), c, font=f, fill=fill, anchor="ls")
        x += d.textlength(c, font=f) + ecart


def date_txt(j):
    import datetime
    dt = datetime.date(2026, 12, j)
    return f"{JOURS[dt.weekday()]} {'1ER' if j == 1 else j} DÉCEMBRE"


def degrade(img, haut, bas):
    a = np.zeros((H, 1), np.float32)
    y = np.arange(H)[:, None]
    a += np.clip(1 - y / haut, 0, 1) ** 1.2 * 175
    a += np.clip((y - (H - bas)) / bas, 0, 1) ** 1.2 * 165
    m = Image.fromarray(a.repeat(W, 1).astype(np.uint8))
    return Image.composite(Image.new("RGB", (W, H), NOIR), img, m)


def textes(d, j, y0):
    f = police("Chango-Regular.ttf", 96)
    d.text((W / 2, y0), "PIATTI", font=f, fill="white", anchor="ms")
    d.text((W / 2, y0 + 108), "DEL GIORNO", font=f, fill="white", anchor="ms")
    if AVEC_DATE:
        espace(d, y0 + 185, date_txt(j), police("Lato-Bold.ttf", 38), 5)
    espace(d, H - 140, "TABLE BOOKING  ·  04 93 38 40 51", police("Lato-Bold.ttf", 34), 4)


def plein_ecran(photo, j):
    im = ImageOps.fit(photo, (W, H), Image.LANCZOS, centering=(0.5, 0.55))
    im = degrade(appliquer_charte(im, "da-laura"), 720, 420)
    textes(ImageDraw.Draw(im), j, 300)
    return im


def cadre(photo, j, graine):
    a = np.full((H, W, 3), NOIR, np.float32)
    a += np.random.default_rng(graine).normal(0, 9, (H // 2, W // 2, 1)).repeat(2, 0).repeat(2, 1)
    im = Image.fromarray(a.clip(0, 255).astype(np.uint8))
    c = 940
    pv = appliquer_charte(ImageOps.fit(photo, (c, c), Image.LANCZOS, centering=(0.5, 0.5)), "da-laura")
    im.paste(pv, ((W - c) // 2, 500))
    textes(ImageDraw.Draw(im), j, 250)
    return im


if __name__ == "__main__":
    fs = sorted(f for f in SRC.rglob("*") if f.suffix.lower() in (".jpg", ".jpeg", ".png"))
    for sous in ("plein-ecran", "cadre"):
        (OUT / sous).mkdir(parents=True, exist_ok=True)
    for k, (j, idx) in enumerate(zip(DATES, PHOTOS)):
        ph = ImageOps.exif_transpose(Image.open(fs[idx])).convert("RGB")
        nom = f"story-{k + 1:02d}.jpg"
        plein_ecran(ph, j).save(OUT / "plein-ecran" / nom, quality=90)
        cadre(ph, j, k).save(OUT / "cadre" / nom, quality=90)
    print(len(DATES), "stories x 2 formats dans", OUT.relative_to(R))
