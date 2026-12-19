"""Visuel « Avant / Maintenant » 1080x1350 : photo ancienne en haut, photo actuelle en bas.

Usage : python3 bretagne/avant_maintenant.py sortie.png --avant ancienne.jpg --apres actuelle.jpg
        --titre "La Grand'Porte de Saint-Malo" --label-avant "VERS 1910"
        --cadre-avant "cx,cy,largeur" --cadre-apres "cx,cy,largeur"   (fractions de l'image source)
        --credits "Haut : … · Bas : …"
Même charte que visuel.py (bandeau noir, hermines, Gwenn-ha-du).
"""
import argparse
import pathlib
import sys

from PIL import Image, ImageDraw, ImageOps

ICI = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(ICI))
import symboles  # noqa: E402
import visuel as v  # noqa: E402

W, H, S = v.W, v.H, v.S
ACC = (163, 59, 42)


def recadre(chemin, cadre, lw, lh, nb=False):
    im = ImageOps.exif_transpose(Image.open(chemin)).convert("RGB")
    if nb:
        im = ImageOps.grayscale(im).convert("RGB")
    cx, cy, fl = cadre
    cw = im.width * fl
    ch = cw * lh / lw
    x0 = min(max(cx * im.width - cw / 2, 0), im.width - cw)
    y0 = min(max(cy * im.height - ch / 2, 0), im.height - ch)
    return im.crop((int(x0), int(y0), int(x0 + cw), int(y0 + ch))).resize((lw, lh), Image.LANCZOS)


def creer(sortie, avant, apres, titre, label_avant, label_apres, cadre_avant, cadre_apres, credits):
    img = Image.new("RGBA", (W * S, H * S), v.CREME + (255,))
    d = ImageDraw.Draw(img, "RGBA")
    d.rectangle([0, 0, W * S, v.HAUT_BANDEAU * S], fill=v.NOIR)
    v.boussole(d, v.MARGE + 30, v.HAUT_BANDEAU / 2, 44, v.BLANC, v.NOIR)
    d.text(((v.MARGE + 86) * S, (v.HAUT_BANDEAU / 2 - 22) * S), "CAP SUR LA BRETAGNE",
           font=v.police("ExtraBold", 34), fill=v.BLANC)
    for x in (W - v.MARGE - 112, W - v.MARGE - 56, W - v.MARGE):
        symboles.hermine(d, x * S, (v.HAUT_BANDEAU / 2 + 4) * S, 50 * S, v.BLANC)
    d.rectangle([0, v.HAUT_BANDEAU * S, W * S, (v.HAUT_BANDEAU + 10) * S], fill=ACC)
    symboles.gwenn_ha_du(d, 0, (H - v.HAUT_PIED) * S, W * S, H * S, v.NOIR)

    haut = v.HAUT_BANDEAU + 10
    bas = H - v.HAUT_PIED - 40  # ligne de crédits
    bande = 76
    ph = int((bas - haut - bande) / 2)
    y1, y2 = haut, haut + ph + bande
    for y, chemin, cadre, lab in ((y1, avant, cadre_avant, label_avant), (y2, apres, cadre_apres, label_apres)):
        p = recadre(chemin, cadre, W * S, ph * S)
        img.paste(p, (0, y * S))
        f = v.police("ExtraBold", 30)
        lt = d.textlength(lab, font=f) / S + 44
        d.rounded_rectangle([28 * S, (y + 22) * S, (28 + lt) * S, (y + 74) * S], radius=26 * S, fill=ACC)
        d.text(((28 + 22) * S, (y + 31) * S), lab, font=f, fill=v.BLANC)

    ft = v.police("ExtraBold", 42)
    d.text(((W * S - d.textlength(titre, font=ft)) / 2, (y1 + ph + (bande - 46) / 2) * S), titre, font=ft, fill=v.NOIR)
    fc = v.police("Medium", 17)
    d.text(((W * S - d.textlength(credits, font=fc)) / 2, (bas + 11) * S), credits, font=fc, fill=(70, 70, 70))
    img.convert("RGB").resize((W, H), Image.LANCZOS).save(sortie)


if __name__ == "__main__":
    a = argparse.ArgumentParser()
    a.add_argument("sortie")
    a.add_argument("--avant", required=True)
    a.add_argument("--apres", required=True)
    a.add_argument("--titre", required=True)
    a.add_argument("--label-avant", default="VERS 1900")
    a.add_argument("--label-apres", default="AUJOURD'HUI")
    a.add_argument("--cadre-avant", default="0.5,0.5,1")
    a.add_argument("--cadre-apres", default="0.5,0.5,1")
    a.add_argument("--credits", required=True)
    g = a.parse_args()
    f = lambda s: tuple(float(x) for x in s.split(","))  # noqa: E731
    creer(g.sortie, g.avant, g.apres, g.titre, g.label_avant, g.label_apres,
          f(g.cadre_avant), f(g.cadre_apres), g.credits)
