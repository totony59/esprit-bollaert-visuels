"""Fond de duel 1080x700 (deux photos, rond « OU », 👍 à gauche, ❤️ à droite).

Usage : python3 bretagne/duel_fond.py gauche.jpg droite.jpg bretagne/fonds/duel-<sujet>.png [cx_gauche cx_droite]
cx_* (0-1, défaut 0.5) : centre horizontal du recadrage de chaque photo.
Puis : python3 bretagne/visuel.py bretagne/visuels/AAAA-MM-JJ_duel_<sujet>.png --rubrique "LE DUEL"
       --titre "… OU … ?" --texte "…" --fond bretagne/fonds/duel-<sujet>.png --couleur "#1E4E79"
Photos : vraies photos à licence vérifiée (CC0, DP, CC BY, CC BY-SA), crédit dans le texte du post.
"""
import sys
from PIL import Image, ImageDraw, ImageFont

W, H, G = 1080, 700, 10
NAVY = (22, 38, 74)
INTER = "bretagne/polices/InterDisplay-ExtraBold.otf"
EMOJI = "/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf"


def crop(path, w, h, cx=0.5):
    im = Image.open(path).convert("RGB")
    s = max(w / im.width, h / im.height)
    im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
    x = min(max(0, round(cx * im.width - w / 2)), im.width - w)
    y = (im.height - h) // 2
    return im.crop((x, y, x + w, y + h))


def emoji(ch, size):
    f = ImageFont.truetype(EMOJI, 109)
    im = Image.new("RGBA", (160, 160), (0, 0, 0, 0))
    ImageDraw.Draw(im).text((10, 10), ch, font=f, embedded_color=True)
    return im.crop(im.getbbox()).resize((size, size), Image.LANCZOS)


def main(a, b, out, ca=0.5, cb=0.5):
    hw = (W - G) // 2
    img = Image.new("RGB", (W, H), "white")
    img.paste(crop(a, hw, H, ca), (0, 0))
    img.paste(crop(b, W - hw - G, H, cb), (hw + G, 0))
    d = ImageDraw.Draw(img)
    r = 100
    d.ellipse([W / 2 - r, H / 2 - r, W / 2 + r, H / 2 + r], fill="white")
    r2 = r - 8
    d.ellipse([W / 2 - r2, H / 2 - r2, W / 2 + r2, H / 2 + r2], fill=NAVY)
    try:
        f = ImageFont.truetype(INTER, 92)
    except OSError:
        f = ImageFont.load_default()
    d.text((W / 2, H / 2 + 4), "OU", font=f, fill="white", anchor="mm")
    for cx, ch in ((hw * 0.5, "👍"), (hw + G + (W - hw - G) * 0.5, "❤️")):
        cy, rr = H - 130, 70
        d.ellipse([cx - rr, cy - rr, cx + rr, cy + rr], fill=NAVY)
        d.ellipse([cx - rr + 5, cy - rr + 5, cx + rr - 5, cy + rr - 5], fill="white")
        e = emoji(ch, 70)
        img.paste(e, (round(cx - 35), round(cy - 35)), e)
    img.save(out)
    print(out)


if __name__ == "__main__":
    x = sys.argv[1:]
    main(x[0], x[1], x[2], *(float(v) for v in x[3:5]))
