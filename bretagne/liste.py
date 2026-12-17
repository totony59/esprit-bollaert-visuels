"""Visuel « liste » 1080x1350 (ex. « Tu sais que tu viens de Bretagne quand… »).

Usage : python3 bretagne/liste.py sortie.png --rubrique "100 % BRETON" --titre "Tu sais que tu viens de Bretagne quand…"
        --items "point 1|point 2|…" [--pied "Ajoutez la vôtre en commentaire"] (pas d emoji : police sans emoji) [--couleur "#A33B2A"]
Même charte que visuel.py (bandeau noir, hermines, Gwenn-ha-du). 6 à 10 points courts.
"""
import argparse
import pathlib
import sys

from PIL import Image, ImageDraw

ICI = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(ICI))
import symboles  # noqa: E402
import visuel as v  # noqa: E402

W, H, S = v.W, v.H, v.S


def creer(sortie, rubrique, titre, items, pied=None, acc=(163, 59, 42)):
    img = Image.new("RGBA", (W * S, H * S), v.CREME + (255,))
    v.semis_hermines(img)
    d = ImageDraw.Draw(img, "RGBA")
    d.rectangle([0, 0, W * S, v.HAUT_BANDEAU * S], fill=v.NOIR)
    v.boussole(d, v.MARGE + 30, v.HAUT_BANDEAU / 2, 44, v.BLANC, v.NOIR)
    d.text(((v.MARGE + 86) * S, (v.HAUT_BANDEAU / 2 - 22) * S), "CAP SUR LA BRETAGNE",
           font=v.police("ExtraBold", 34), fill=v.BLANC)
    for x in (W - v.MARGE - 112, W - v.MARGE - 56, W - v.MARGE):
        symboles.hermine(d, x * S, (v.HAUT_BANDEAU / 2 + 4) * S, 50 * S, v.BLANC)
    d.rectangle([0, v.HAUT_BANDEAU * S, W * S, (v.HAUT_BANDEAU + 10) * S], fill=acc)
    symboles.gwenn_ha_du(d, 0, (H - v.HAUT_PIED) * S, W * S, H * S, v.NOIR)

    def centre(t, f, y, c):
        d.text(((W * S - d.textlength(t, font=f)) / 2, y * S), t, font=f, fill=c)

    y = v.HAUT_BANDEAU + 44
    fr = v.police("Bold", 28)
    lt = d.textlength(rubrique, font=fr) / S + 52
    x0 = (W - lt) / 2
    d.rounded_rectangle([x0 * S, y * S, (x0 + lt) * S, (y + 54) * S], radius=27 * S, fill=acc)
    centre(rubrique, fr, y + 12, v.BLANC)
    y += 54 + 26
    larg = W - 2 * v.MARGE
    ft, lignes, tt = v.ajuster(titre, "ExtraBold", 64, 40, larg, 150, d, 1.06)
    for l in lignes:
        centre(l, ft, y, v.NOIR)
        y += tt * 1.06
    y += 26

    bas = H - v.HAUT_PIED - (86 if pied else 30)
    dispo = bas - y
    pas = dispo / len(items)
    t_item = int(min(36, pas * 0.42))
    for i, it in enumerate(items):
        yy = y + i * pas
        r = min(26, pas * 0.32)
        cx, cy = v.MARGE + r, yy + pas / 2
        d.ellipse([(cx - r) * S, (cy - r) * S, (cx + r) * S, (cy + r) * S], fill=acc)
        fn = v.police("ExtraBold", r * 1.05)
        n = str(i + 1)
        d.text(((cx - d.textlength(n, font=fn) / S / 2) * S, (cy - r * 0.62) * S), n, font=fn, fill=v.BLANC)
        fi, li, ti = v.ajuster(it, "SemiBold", t_item, 22, larg - 2 * r - 24, pas - 10, d, 1.12)
        hb = len(li) * ti * 1.12
        ty = cy - hb / 2 - ti * 0.08
        for l in li:
            d.text(((v.MARGE + 2 * r + 24) * S, ty * S), l, font=fi, fill=v.NOIR)
            ty += ti * 1.12
    if pied:
        centre(pied, v.police("Bold", 34), bas + 18, acc)
    img.convert("RGB").resize((W, H), Image.LANCZOS).save(sortie, optimize=True)
    return sortie


if __name__ == "__main__":
    a = argparse.ArgumentParser()
    a.add_argument("sortie")
    a.add_argument("--rubrique", required=True)
    a.add_argument("--titre", required=True)
    a.add_argument("--items", required=True)
    a.add_argument("--pied")
    a.add_argument("--couleur")
    x = a.parse_args()
    col = tuple(int(x.couleur.lstrip("#")[i:i + 2], 16) for i in (0, 2, 4)) if x.couleur else (163, 59, 42)
    print(creer(x.sortie, x.rubrique, x.titre, x.items.split("|"), x.pied, col))
