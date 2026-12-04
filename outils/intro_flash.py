"""Réel « flash » comme le modèle Canva « Nomade » choisi par l'utilisatrice : photos du restaurant qui défilent
très vite (une toutes les 0,5 s), grain de pellicule, photos nettes (jamais floutées), « DA LAURA » écrit à la place de
« NOMADE » dans une capitale épaisse (Chango), « RESTAURANT ITALIEN » en dessous. Pas de logo.

    python3 outils/intro_flash.py            → reels/da-laura/intro-flash/da-laura-intro.mp4 (avec texte)
                                               + da-laura-intro-fond.mp4 (sans texte, pour Canva)
"""
import subprocess
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter, ImageFont, ImageOps

sys.path.insert(0, str(Path(__file__).resolve().parent))
from charte_photo import appliquer_charte  # noqa: E402

R = Path(__file__).resolve().parent.parent
W, H, FPS = 1080, 1920, 30
PHOTOS = [("table-assiettes-peintes", .5), ("facade-terrasse", .5), ("chef-dressage-4", .55), ("pates-ragu", .5), ("palourdes", .5),
          ("mur-rose-cadres", .5), ("risotto-safran-table", .5), ("gnocchi-roules", .5), ("poele-flamme-pates", .5), ("cappuccino-coeur", .5)]
PAS = 0.5
SOUS_TITRE = "LA CUCINA AUTENTICA"  # demandé par l'utilisatrice le 04/12/2026 (au lieu de « ITALIAN FOOD »)


def police(nom, t, poids=None):
    f = ImageFont.truetype(str(R / "outils/polices" / nom), t)
    if poids:
        f.set_variation_by_axes([poids])
    return f


def prepare(nom, cy):
    im = ImageOps.exif_transpose(Image.open(R / f"photos/da-laura/cannes/{nom}.jpg")).convert("RGB")
    # charte « Nomade » (le grain est ajouté image par image dans la vidéo, il bouge)
    return appliquer_charte(ImageOps.fit(im, (int(W * 1.06), int(H * 1.06)), Image.LANCZOS, centering=(0.5, cy)), "da-laura", grain=False)


def titre():
    cal = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(cal)
    t = 170
    while police("Chango-Regular.ttf", t).getlength("DA LAURA") > W * 0.82:
        t -= 4
    f1, f2 = police("Chango-Regular.ttf", t), police("Lato-Bold.ttf", 40)
    d.text((W / 2, 1000), "DA LAURA", font=f1, fill=(255, 255, 255, 255), anchor="ms")  # même place et même style que « NOMADE »
    s, e = SOUS_TITRE, 6
    lg = sum(d.textlength(c, font=f2) for c in s) + e * (len(s) - 1)
    x = (W - lg) / 2
    for c in s:
        d.text((x, 1075), c, font=f2, fill=(255, 255, 255, 255), anchor="ls")
        x += d.textlength(c, font=f2) + e
    # en bas : réservation
    f3 = police("Lato-Bold.ttf", 34)
    s3, e3 = "TABLE BOOKING  ·  04 93 38 40 51", 4
    lg = sum(d.textlength(c, font=f3) for c in s3) + e3 * (len(s3) - 1)
    x = (W - lg) / 2
    for c in s3:
        d.text((x, H - 150), c, font=f3, fill=(255, 255, 255, 255), anchor="ls")
        x += d.textlength(c, font=f3) + e3
    ombre = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ombre.putalpha(cal.split()[3].filter(ImageFilter.GaussianBlur(14)).point(lambda v: int(v * 0.3)))
    return Image.alpha_composite(ombre, cal)


def rendre(sortie, avec_texte):
    imgs = [prepare(n, cy) for n, cy in PHOTOS]
    t_cal = titre() if avec_texte else None
    rng = np.random.default_rng(3)
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
                          "-i", "-", "-f", "lavfi", "-i", "anullsrc=r=44100:cl=stereo", "-c:v", "libx264", "-crf", "19",
                          "-pix_fmt", "yuv420p", "-c:a", "aac", "-shortest", "-movflags", "+faststart", str(sortie)], stdin=subprocess.PIPE)
    n_img = int(PAS * FPS)
    for i, im in enumerate(imgs):
        for k in range(n_img):
            z = 1 + 0.03 * k / n_img                                    # léger zoom pendant chaque photo
            cw, ch = im.width / z, im.height / z
            fr = im.resize((W, H), Image.BILINEAR, box=((im.width - cw) / 2, (im.height - ch) / 2, (im.width + cw) / 2, (im.height + ch) / 2))
            a = np.asarray(fr).astype(np.int16)
            a += rng.normal(0, 11, (H // 2, W // 2, 1)).repeat(2, 0).repeat(2, 1).astype(np.int16)  # grain qui bouge
            fr = Image.fromarray(a.clip(0, 255).astype(np.uint8)).convert("RGBA")
            if t_cal:
                fr = Image.alpha_composite(fr, t_cal)
            p.stdin.write(fr.convert("RGB").tobytes())
    p.stdin.close()
    p.wait()
    print(sortie.relative_to(R))


if __name__ == "__main__":
    out = R / "reels/da-laura/intro-flash"
    out.mkdir(parents=True, exist_ok=True)
    rendre(out / "da-laura-intro.mp4", True)
    rendre(out / "da-laura-intro-fond.mp4", False)
    # les photos du réel, une par une, avec le titre (pour Drive)
    t_cal = titre()
    (out / "photos").mkdir(exist_ok=True)
    for i, (n, cy) in enumerate(PHOTOS, 1):
        im = prepare(n, cy)
        a = np.asarray(im).astype(np.int16) + np.random.default_rng(i).normal(0, 11, (im.height // 2 + 1, im.width // 2 + 1, 1)).repeat(2, 0).repeat(2, 1)[:im.height, :im.width].astype(np.int16)
        im = Image.fromarray(a.clip(0, 255).astype(np.uint8))
        im = im.crop(((im.width - W) // 2, (im.height - H) // 2, (im.width - W) // 2 + W, (im.height - H) // 2 + H)).convert("RGBA")
        Image.alpha_composite(im, t_cal).convert("RGB").save(out / "photos" / f"{i:02d}-{n}.jpg", quality=92)
