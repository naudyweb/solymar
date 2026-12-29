"""Generate responsive WebP variants for the site's photos.

For every source image listed in SOURCES, writes img/w/<name>-<width>.webp at
each width in WIDTHS (never upscaling; the original width is always included),
plus img/og/<name>.jpg, the preview shown when a link is shared (og:image).
Pages reference them through `srcset` (see generate_pages.py `img_attrs` and the
hand-written pages). Re-run after adding or replacing a photo:

    python3 optimize_images.py
"""
import os
from PIL import Image, ImageOps

WIDTHS = (480, 680, 960, 1264, 1600)
QUALITY = 68
OUT_DIR = "img/w"
OG_DIR = "img/og"
OG_SIZE = (1200, 630)
OG_MAX_BYTES = 300_000  # WhatsApp drops the preview when the image is too heavy
SOURCES = [
    "img/atv-gokart.jpg", "img/ballestas-y-reserva-full-day.jpg",
    "img/bicicleta-reserva-paracas.jpg", "img/buceo.jpg", "img/caminata-paracas.jpg",
    "img/huacachina.jpg", "img/islas-ballestas.jpg", "img/kayak-paddle.jpg",
    "img/parapente.jpg", "img/reserva-nacional-paracas.jpg", "img/ruta-del-pisco.jpg",
    "img/scooter-reserva-paracas.png", "img/tambo-colorado.jpg", "img/trekking.jpg",
    "img/trekking-2.jpg", "img/trekking-3.jpg", "img/trekking-4.jpg",
    "img/trekking-5.jpg", "img/trekking-6.jpg",
    "img/yakupark.jpg", "img/snorkel.jpg", "img/gokarts.webp", "img/Atv-GoKart-Paracas.webp",
    "img/desierto-california-4x4.webp", "img/desierto-california-tablas.webp", "img/desierto-california-atardecer.webp", "img/desierto-california-dunas.webp",
    "img/oasis-costa-rica-laguna.webp", "img/oasis-costa-rica-totoras.webp", "img/oasis-costa-rica-paddle.webp",
    "img/oasis-moron-valle.webp", "img/oasis-moron-duna.webp", "img/oasis-moron-orilla.webp",
    "img/oasis-moron-kayak.webp", "img/trekking-oasis-caminantes.webp", "img/trekking-oasis-cresta.webp",
    "img/sunset-desierto-montaje.webp", "img/sunset-desierto-siluetas.webp", "img/sunset-desierto-brindis.webp",
    "img/cena-desierto-mesas.webp", "img/cena-desierto-laguna.webp", "img/cena-desierto-noche.webp",
]


def variant_widths(original_width):
    widths = sorted({w for w in WIDTHS if w < original_width} | {min(original_width, max(WIDTHS))})
    return widths


def save_og(im, out):
    og = ImageOps.fit(im, OG_SIZE, Image.LANCZOS)
    for quality in (82, 72, 62, 52):
        og.save(out, "JPEG", quality=quality, optimize=True, progressive=True)
        if os.path.getsize(out) <= OG_MAX_BYTES:
            break
    print(f"{out}  {os.path.getsize(out) // 1024} KB")


def main():
    os.makedirs(OUT_DIR, exist_ok=True)
    os.makedirs(OG_DIR, exist_ok=True)
    script_mtime = os.path.getmtime(__file__)
    for src in SOURCES:
        name = os.path.splitext(os.path.basename(src))[0]
        src_mtime = max(os.path.getmtime(src), script_mtime)
        with Image.open(src) as im:
            im = im.convert("RGB")
            og = os.path.join(OG_DIR, f"{name}.jpg")
            if not os.path.exists(og) or os.path.getmtime(og) < src_mtime:
                save_og(im, og)
            for w in variant_widths(im.width):
                out = os.path.join(OUT_DIR, f"{name}-{w}.webp")
                if os.path.exists(out) and os.path.getmtime(out) >= src_mtime:
                    continue
                h = round(im.height * w / im.width)
                im.resize((w, h), Image.LANCZOS).save(out, "WEBP", quality=QUALITY, method=6)
                print(f"{out}  {os.path.getsize(out) // 1024} KB")


if __name__ == "__main__":
    main()
