"""Builds every web image in assets/img from the original photos.

Originals are read from tools/originals/ if present, otherwise they are pulled
from the first upload in git history (commit fb8cbf0).
Output per photo: AVIF + WebP at several widths, one JPG fallback, EXIF stripped.
Also builds the light/dark logos, favicons, app icons and the social share image.

Run from the project root:  python tools/images.py
Needs: pip install pillow  (12+ for AVIF)
"""
import io, json, os, subprocess, sys, tarfile, tempfile
from PIL import Image, ImageOps, ImageDraw, ImageFont, ImageFilter

sys.path.insert(0, os.path.dirname(__file__))
import content as C

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "assets", "img")
BRAND = os.path.join(ROOT, "tools", "brand")
ORIG_DIR = os.path.join(ROOT, "tools", "originals")

STEPS = [480, 800, 1200]
HERO_STEPS = [640, 960, 1280, 1920, 2560]
# Start quality, lowest allowed quality and byte budget (bytes per pixel) per format.
# Busy site photos get stepped down until they fit; clean photos keep the start quality.
FMT = {
    "AVIF": dict(ext="avif", q=55, floor=36, bpp=0.055, opts=dict(speed=6)),
    "WEBP": dict(ext="webp", q=76, floor=52, bpp=0.085, opts=dict(method=6)),
    "JPEG": dict(ext="jpg", q=78, floor=56, bpp=0.13, opts=dict(optimize=True, progressive=True)),
}


def save_budget(im, path, fmt):
    f = FMT[fmt]
    budget = im.width * im.height * f["bpp"]
    q = f["q"]
    while True:
        buf = io.BytesIO()
        im.save(buf, fmt, quality=q, **f["opts"])
        if buf.tell() <= budget or q <= f["floor"]:
            break
        q -= 6
    with open(path, "wb") as out:
        out.write(buf.getvalue())


def originals():
    """Folder of original photos: git-history originals, overlaid with anything in tools/originals/."""
    tmp = tempfile.mkdtemp(prefix="fg-orig-")
    data = subprocess.run(["git", "archive", "fb8cbf0"], cwd=ROOT, capture_output=True, check=True).stdout
    with tarfile.open(fileobj=io.BytesIO(data)) as t:
        t.extractall(tmp, filter="data")
    if os.path.isdir(ORIG_DIR):
        for f in os.listdir(ORIG_DIR):
            with open(os.path.join(ORIG_DIR, f), "rb") as a, open(os.path.join(tmp, f), "wb") as b:
                b.write(a.read())
    return tmp


def widths_for(ow, steps):
    ws = [w for w in steps if w < ow * 0.92]
    ws.append(min(ow, steps[-1]))
    return sorted(set(ws))


def encode(src_path, slug, steps, manifest):
    im = ImageOps.exif_transpose(Image.open(src_path)).convert("RGB")
    ow, oh = im.size
    ws = widths_for(ow, steps)
    for w in ws:
        h = round(oh * w / ow)
        r = im if w == ow else im.resize((w, h), Image.LANCZOS)
        save_budget(r, os.path.join(OUT, f"{slug}-{w}.avif"), "AVIF")
        save_budget(r, os.path.join(OUT, f"{slug}-{w}.webp"), "WEBP")
    jw = min(ow, 1000)
    j = im if jw == ow else im.resize((jw, round(oh * jw / ow)), Image.LANCZOS)
    save_budget(j, os.path.join(OUT, f"{slug}.jpg"), "JPEG")
    manifest[slug] = {"w": ow, "h": oh, "widths": ws}
    print(f"  {slug}: {ow}x{oh} -> {ws}")


def recolor_logo(src):
    """Light version of the logo for dark backgrounds: navy -> white, slate -> pale slate."""
    im = src.convert("RGBA")
    px = im.load()
    for y in range(im.height):
        for x in range(im.width):
            r, g, b, a = px[x, y]
            if a == 0:
                continue
            if r > 150 and g < 110:          # brand red stays
                continue
            if b > 140 and r < 160:          # slate "construction ltd"
                px[x, y] = (196, 216, 222, a)
            else:                            # navy -> white
                px[x, y] = (255, 255, 255, a)
    return im


def brand_assets(manifest, hero_src):
    logo = Image.open(os.path.join(BRAND, "logo-source.png")).convert("RGBA")
    light = recolor_logo(logo)
    for name, im in (("logo-dark", logo), ("logo-light", light)):
        im.save(os.path.join(OUT, f"{name}.png"), optimize=True)
        im.save(os.path.join(OUT, f"{name}.webp"), "WEBP", lossless=True, method=6)
    manifest["logo"] = {"w": logo.width, "h": logo.height}

    # The "TFG" mark is the part left of the first gap in the artwork
    mark = logo.crop((0, 0, 240, logo.height))
    mark = mark.crop(mark.getbbox())

    def icon(size, pad=0.16, radius=0.22, bg=(255, 255, 255, 255)):
        canvas = Image.new("RGBA", (size, size), (0, 0, 0, 0))
        mask = Image.new("L", (size, size), 0)
        ImageDraw.Draw(mask).rounded_rectangle([0, 0, size - 1, size - 1], radius=int(size * radius), fill=255)
        canvas.paste(Image.new("RGBA", (size, size), bg), (0, 0), mask)
        m = mark.copy()
        inner = int(size * (1 - 2 * pad))
        m.thumbnail((inner, inner), Image.LANCZOS)
        canvas.alpha_composite(m, ((size - m.width) // 2, (size - m.height) // 2))
        return canvas

    icon(180, radius=0).convert("RGB").save(os.path.join(OUT, "apple-touch-icon.png"), optimize=True)
    icon(192).save(os.path.join(OUT, "icon-192.png"), optimize=True)
    icon(512).save(os.path.join(OUT, "icon-512.png"), optimize=True)
    icon(512, pad=0.24, radius=0).save(os.path.join(OUT, "icon-maskable-512.png"), optimize=True)
    icon(96).save(os.path.join(OUT, "favicon-96.png"), optimize=True)
    icon(256).save(os.path.join(ROOT, "favicon.ico"), sizes=[(16, 16), (32, 32), (48, 48), (64, 64)])

    # Social share card 1200x630
    W, H = 1200, 630
    photo = ImageOps.exif_transpose(Image.open(hero_src)).convert("RGB")
    photo = ImageOps.fit(photo, (W, H), Image.LANCZOS, centering=(0.5, 0.55))
    shade = Image.new("RGBA", (W, H))
    d = ImageDraw.Draw(shade)
    for x in range(W):
        a = int(235 - 150 * (x / W))
        d.line([(x, 0), (x, H)], fill=(8, 28, 39, max(70, a)))
    card = Image.alpha_composite(photo.convert("RGBA"), shade)
    lg = light.copy()
    lg.thumbnail((560, 200), Image.LANCZOS)
    card.alpha_composite(lg, (80, 150))
    d = ImageDraw.Draw(card)
    d.rectangle([80, 150 + lg.height + 44, 140, 150 + lg.height + 48], fill=(218, 52, 56))
    try:
        f = ImageFont.truetype("C:/Windows/Fonts/segoeui.ttf", 30)
        f2 = ImageFont.truetype("C:/Windows/Fonts/segoeuisl.ttf", 26)
    except OSError:
        f = f2 = ImageFont.load_default()
    d.text((80, 150 + lg.height + 70), "Construction · Interior & Exterior Design", font=f, fill=(255, 255, 255))
    d.text((80, 150 + lg.height + 112), "Nairobi, Kenya  ·  +254 713 955 456", font=f2, fill=(196, 216, 222))
    card.convert("RGB").save(os.path.join(OUT, "og-image.jpg"), "JPEG", quality=84, optimize=True, progressive=True)


def main():
    src = originals()
    if os.path.isdir(OUT):
        for f in os.listdir(OUT):
            os.remove(os.path.join(OUT, f))
    os.makedirs(OUT, exist_ok=True)
    manifest = {}
    print("Photos:")
    for n, *_ in C.GALLERY:
        slug = C.g(n)
        encode(os.path.join(src, f"gallery {n}.jpg"), slug, HERO_STEPS if slug == C.HERO else STEPS, manifest)
    for fname, slug in C.EXTRA.items():
        encode(os.path.join(src, fname), slug, STEPS, manifest)
    print("Brand assets")
    brand_assets(manifest, os.path.join(src, "gallery 3.jpg"))
    with open(os.path.join(ROOT, "tools", "images.json"), "w") as f:
        json.dump(manifest, f, indent=1)
    total = sum(os.path.getsize(os.path.join(OUT, f)) for f in os.listdir(OUT))
    print(f"Done: {len(os.listdir(OUT))} files, {total / 1e6:.1f} MB")


if __name__ == "__main__":
    main()
