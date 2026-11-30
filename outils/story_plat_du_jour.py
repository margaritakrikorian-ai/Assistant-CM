"""Story « Piatti del giorno » Da Laura, à la demande (30/11/2026) :
l'utilisatrice annonce le plat du jour, je choisis la photo du shooting qui lui ressemble le plus, puis je fais la
mise en page : photo au filtre Da Laura (Nomade), légèrement floutée comme un plan de cinéma (vignettage),
encadré en verre dépoli transparent par-dessus (on devine la photo) avec le plat écrit dessus. Pas de date.

    python3 outils/story_plat_du_jour.py <photo> "<plat>" ["<description>"] ["<prix>"] [--sortie chemin.jpg]
    <photo> : nom d'une photo de photos/da-laura/cannes (ex. risotto-champignons) ou chemin d'une photo.
Plusieurs plats : séparer par « | » dans <plat> (ex. "Risotto aux cèpes|Tiramisù"), descriptions et prix aussi.
"""
import argparse
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageOps

sys.path.insert(0, str(Path(__file__).resolve().parent))
from charte_photo import appliquer_charte  # noqa: E402

R = Path(__file__).resolve().parent.parent
W, H = 1080, 1920
BLANC = (255, 255, 255)


def police(nom, t):
    return ImageFont.truetype(str(R / "outils/polices" / nom), t)


def lignes(d, txt, f, largeur):
    mots, res, cur = txt.split(), [], ""
    for m in mots:
        essai = (cur + " " + m).strip()
        if d.textlength(essai, font=f) <= largeur or not cur:
            cur = essai
        else:
            res.append(cur)
            cur = m
    return res + ([cur] if cur else [])


def espace(d, y, txt, f, ecart, fill=BLANC):
    lg = sum(d.textlength(c, font=f) for c in txt) + ecart * (len(txt) - 1)
    x = (W - lg) / 2
    for c in txt:
        d.text((x, y), c, font=f, fill=fill, anchor="ls")
        x += d.textlength(c, font=f) + ecart


def fond_cinema(chemin):
    im = ImageOps.exif_transpose(Image.open(chemin)).convert("RGB")
    im = appliquer_charte(ImageOps.fit(im, (W, H), Image.LANCZOS, centering=(0.5, 0.5)), "da-laura")
    flou = im.filter(ImageFilter.GaussianBlur(7))                       # léger flou de cinéma
    a = np.asarray(flou).astype(np.float32)
    y, x = np.mgrid[0:H, 0:W]
    v = 1 - 0.45 * np.clip(((x - W / 2) / (W * 0.75)) ** 2 + ((y - H / 2) / (H * 0.7)) ** 2, 0, 1)  # vignettage
    a = a * v[..., None] * 0.92
    a += np.random.default_rng(1).normal(0, 9, (H // 2, W // 2, 1)).repeat(2, 0).repeat(2, 1)  # grain de la charte
    return Image.fromarray(a.clip(0, 255).astype(np.uint8))


def story(photo, plats, descs, prix):
    chemin = Path(photo) if Path(photo).exists() else R / f"photos/da-laura/cannes/{photo}.jpg"
    img = fond_cinema(chemin)
    d0 = ImageDraw.Draw(img)
    f_t, f_p, f_d, f_x = police("Chango-Regular.ttf", 54), police("Lato-Bold.ttf", 58), police("Lato-Regular.ttf", 40), police("Lato-Bold.ttf", 46)
    larg = 760
    # contenu de l'encadré
    blocs = []
    for i, p in enumerate(plats):
        bl = [("p", l) for l in lignes(d0, p.upper(), f_p, larg)]
        if i < len(descs) and descs[i]:
            bl += [("d", l) for l in lignes(d0, descs[i], f_d, larg)]
        if i < len(prix) and prix[i]:
            bl.append(("x", prix[i]))
        blocs.append(bl)
    pas = {"p": 70, "d": 52, "x": 62}
    h_txt = sum(sum(pas[k] for k, _ in b) for b in blocs) + 50 * (len(blocs) - 1)
    hb = 150 + 60 + h_txt + 70
    x0, x1 = 110, W - 110
    y0 = int((H - hb) / 2) + 40
    y1 = y0 + hb
    # verre dépoli : flou plus fort + voile clair à l'intérieur de l'encadré, bord fin
    zone = img.crop((x0, y0, x1, y1)).filter(ImageFilter.GaussianBlur(22))
    voile = Image.new("RGB", zone.size, (18, 14, 12))
    zone = Image.blend(zone, voile, 0.34)  # verre fumé : on devine la photo, le texte blanc reste lisible
    m = Image.new("L", zone.size, 0)
    ImageDraw.Draw(m).rounded_rectangle([0, 0, zone.width - 1, zone.height - 1], 34, fill=255)
    za = np.asarray(zone).astype(np.float32) + np.random.default_rng(2).normal(0, 7, (zone.height, zone.width, 1))
    img.paste(Image.fromarray(za.clip(0, 255).astype(np.uint8)), (x0, y0), m)
    d = ImageDraw.Draw(img, "RGBA")
    d.rounded_rectangle([x0, y0, x1, y1], 34, outline=(255, 255, 255, 150), width=2)
    # textes
    y = y0 + 100
    d.text((W / 2, y), "PIATTI DEL GIORNO", font=f_t, fill=BLANC, anchor="ms")
    y += 45
    d.line([(W / 2 - 60, y), (W / 2 + 60, y)], fill=(255, 255, 255, 200), width=3)
    y += 85
    fonts = {"p": f_p, "d": f_d, "x": f_x}
    for i, b in enumerate(blocs):
        for k, txt in b:
            d.text((W / 2, y), txt, font=fonts[k], fill=BLANC if k != "d" else (240, 236, 230), anchor="ms")
            y += pas[k]
        y += 50 if i < len(blocs) - 1 else 0
    espace(d, H - 140, "TABLE BOOKING  ·  04 93 38 40 51", police("Lato-Bold.ttf", 34), 4)
    return img


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("photo")
    ap.add_argument("plat")
    ap.add_argument("description", nargs="?", default="")
    ap.add_argument("prix", nargs="?", default="")
    ap.add_argument("--sortie")
    a = ap.parse_args()
    sp = lambda s: [x.strip() for x in s.split("|")] if s else []
    out = Path(a.sortie) if a.sortie else R / f"stories/da-laura/plats-du-jour/{Path(a.photo).stem}.jpg"
    out.parent.mkdir(parents=True, exist_ok=True)
    story(a.photo, sp(a.plat), sp(a.description), sp(a.prix)).save(out, quality=92)
    print(out)
