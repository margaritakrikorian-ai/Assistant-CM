"""Complète une story « Piatti del giorno » Da Laura avec les plats du jour (01/12/2026).

Chaque jour l'utilisatrice choisit une story (numéro 01 à 20 d'un des deux formats, ou le nom d'une photo du
dossier Drive « Photo Cannes », ex. _DSC7642) et me donne les plats : j'écris les plats dans la zone libre.

    python3 outils/remplir_story.py <story> "<plat 1>|<plat 2>" ["<desc 1>|<desc 2>"] ["<prix 1>|<prix 2>"] [--format cadre|plein-ecran]
    <story> : 7, story-07, cadre/story-07, plein-ecran/story-07, ou _DSC7642 (photo du shooting de Cannes)
Sortie : stories/da-laura/plats-du-jour/<date du jour>-<story>.jpg
N'écrire que ce que l'utilisatrice donne : jamais de prix ni de description inventés.
"""
import argparse
import datetime
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, ImageOps

sys.path.insert(0, str(Path(__file__).resolve().parent))
import stories_piatti_nomade as sp  # noqa: E402

R = Path(__file__).resolve().parent.parent
W, H = sp.W, sp.H
MODELES = R / "stories/da-laura/piatti-nomade/sans-date"


def base(story, fmt):
    s = story.strip()
    if "/" in s:
        fmt, s = s.split("/", 1)
    if s.replace("story-", "").isdigit():
        n = int(s.replace("story-", ""))
        return Image.open(MODELES / fmt / f"story-{n:02d}.jpg").convert("RGB"), fmt, f"{fmt}-story-{n:02d}"
    nom = s.replace(".JPG", "").replace(".jpg", "")
    trouves = [f for f in sp.SRC.rglob("*") if nom.lower() in f.name.lower()]
    if not trouves:
        raise SystemExit(f"Photo introuvable : {s}")
    ph = ImageOps.exif_transpose(Image.open(trouves[0])).convert("RGB")
    img = sp.plein_ecran(ph, 1) if fmt == "plein-ecran" else sp.cadre(ph, 1, 0)
    return img, fmt, f"{fmt}-{nom.strip('_')}"


def blocs(d, plats, descs, prix, f_p, f_d, f_x, larg):
    out = []
    for i, p in enumerate(plats):
        b = [(f_p, l) for l in sp_lignes(d, p.upper(), f_p, larg)]
        if i < len(descs) and descs[i]:
            b += [(f_d, l) for l in sp_lignes(d, descs[i], f_d, larg)]
        if i < len(prix) and prix[i]:
            b.append((f_x, prix[i]))
        out.append(b)
    return out


def sp_lignes(d, txt, f, larg):
    mots, res, cur = txt.split(), [], ""
    for m in mots:
        e = (cur + " " + m).strip()
        if d.textlength(e, font=f) <= larg or not cur:
            cur = e
        else:
            res.append(cur)
            cur = m
    return res + ([cur] if cur else [])


def remplir(img, fmt, plats, descs, prix):
    d0 = ImageDraw.Draw(img)
    for taille in (56, 50, 44, 38):
        f_p, f_d, f_x = sp.police("Lato-Bold.ttf", taille), sp.police("Lato-Regular.ttf", int(taille * 0.72)), sp.police("Lato-Bold.ttf", int(taille * 0.82))
        bl = blocs(d0, plats, descs, prix, f_p, f_d, f_x, 820)
        pas = lambda f: int(f.size * 1.25)
        h = sum(sum(pas(f) for f, _ in b) for b in bl) + 36 * (len(bl) - 1)
        zone = (1440, 1730) if fmt == "cadre" else (980, 1600)
        if h <= zone[1] - zone[0] - 40:
            break
    y = (zone[0] + zone[1] - h) / 2 + f_p.size * 0.8
    if fmt == "plein-ecran":  # encadré en verre fumé pour lire les plats sur la photo
        x0, x1, y0, y1 = 100, W - 100, int(y - f_p.size * 1.3), int(y - f_p.size * 0.5 + h + 50)
        z = img.crop((x0, y0, x1, y1)).filter(ImageFilter.GaussianBlur(20))
        z = Image.blend(z, Image.new("RGB", z.size, (18, 14, 12)), 0.4)
        m = Image.new("L", z.size, 0)
        ImageDraw.Draw(m).rounded_rectangle([0, 0, z.width - 1, z.height - 1], 30, fill=255)
        img.paste(z, (x0, y0), m)
        ImageDraw.Draw(img).rounded_rectangle([x0, y0, x1, y1], 30, outline=(255, 255, 255), width=2)
    d = ImageDraw.Draw(img)
    for i, b in enumerate(bl):
        for f, t in b:
            d.text((W / 2, y), t, font=f, fill=(255, 255, 255) if f is not f_d else (236, 230, 222), anchor="ms")
            y += pas(f)
        y += 36
    return img


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("story")
    ap.add_argument("plats")
    ap.add_argument("descriptions", nargs="?", default="")
    ap.add_argument("prix", nargs="?", default="")
    ap.add_argument("--format", default="cadre", choices=["cadre", "plein-ecran"])
    a = ap.parse_args()
    sep = lambda s: [x.strip() for x in s.split("|")] if s else []
    img, fmt, nom = base(a.story, a.format)
    out = R / f"stories/da-laura/plats-du-jour/{datetime.date.today()}-{nom}.jpg"
    out.parent.mkdir(parents=True, exist_ok=True)
    remplir(img, fmt, sep(a.plats), sep(a.descriptions), sep(a.prix)).save(out, quality=92)
    print(out.relative_to(R))
