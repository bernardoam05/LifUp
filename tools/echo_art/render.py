"""Render the hand-drawn Echoes and bosses.

    python3 tools/echo_art/render.py <output folder> [--from module] [id ...]
    python3 tools/echo_art/render.py --app          writes the app's sprites into drawable-nodpi

Every module here with a dict of id -> function (FIGURES, MARSHALS_*, ...) is picked up; --from limits it to one.
Each drawing is centred and scaled to fill its canvas. Needs Google Chrome and Pillow.
"""
import importlib
import json
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from PIL import Image, ImageChops

HERE, SIZE = Path(__file__).resolve().parent, 1024
MAIN = HERE.parent.parent / "app/src/main"
_ramp = Image.new("L", (SIZE, 1))
_ramp.putdata([min(255, min(x, SIZE - 1 - x) * 255 // 90) for x in range(SIZE)])
_ramp = _ramp.resize((SIZE, SIZE))
FADE = ImageChops.multiply(_ramp, _ramp.transpose(Image.ROTATE_90))


def load(only=None):
    figures = {}
    for m in [only] if only else sorted(p.stem for p in HERE.glob("*.py") if p.stem not in ("ink", "render")):
        for name, value in vars(importlib.import_module(m)).items():
            if name.isupper() and isinstance(value, dict):
                assert not set(value) & set(figures), f"{m} repeats an id"
                figures |= value
    return figures


def fit(cell):
    """Centre and scale by the inked figure; glow that reaches the canvas edge fades out before it."""
    box = cell.getchannel("A").point(lambda a: 255 if a > 190 else 0).getbbox()
    w, h = box[2] - box[0], box[3] - box[1]
    k = SIZE * .95 / max(w, h)
    cx, cy, r = (box[0] + box[2]) / 2, (box[1] + box[3]) / 2, SIZE / 2 / k
    image = cell.transform((SIZE, SIZE), Image.EXTENT, (cx - r, cy - r, cx + r, cy + r), Image.BICUBIC)
    alpha = image.getchannel("A")
    image.putalpha(Image.composite(alpha, ImageChops.multiply(alpha, FADE), alpha.point(lambda a: 255 if a > 150 else 0)))
    return image


def draw(figures, batch, edge):
    with tempfile.TemporaryDirectory(dir=Path.home()) as tmp:
        page, shot = Path(tmp) / "p.html", Path(tmp) / "p.png"
        page.write_text("<style>body{margin:0;width:2048px;display:flex;flex-wrap:wrap}svg{display:block}</style>"
                        + "".join(figures[i]().svg(i, edge) for i in batch))
        subprocess.run(["google-chrome", "--headless", "--disable-gpu", "--hide-scrollbars", "--force-device-scale-factor=2.5",
                        f"--user-data-dir={tmp}/c", "--default-background-color=00000000", f"--window-size=2048,{-(-len(batch) // 4) * 512}",
                        f"--screenshot={shot}", page.as_uri()], check=True, capture_output=True, timeout=180)
        sheet = Image.open(shot).convert("RGBA")
    return [(i, fit(sheet.crop((n % 4 * 1280, n // 4 * 1280, n % 4 * 1280 + 1280, n // 4 * 1280 + 1280)))) for n, i in enumerate(batch)]


def render(figures, ids, edge=15):
    """Yields (id, 1024 px image). `edge` is the weight of the outline round the whole figure."""
    with ThreadPoolExecutor(4) as pool:
        for done in pool.map(lambda s: draw(figures, ids[s:s + 8], edge), range(0, len(ids), 8)):
            yield from done


def export():
    """echo_<id> (640 px, for portraits), echo_<id>_icon (256 px, heavier outline, for tiles) and boss_<id> (512 px)."""
    figures, out = load(), MAIN / "res/drawable-nodpi"
    content = {k: json.loads((MAIN / f"assets/content/{k}.json").read_text()) for k in ("shadows", "bosses")}
    echoes, bosses = ([x["id"] for x in (v if isinstance(v, list) else next(iter(v.values())))] for v in content.values())
    assert set(figures) == {*echoes, *bosses}, set(figures) ^ {*echoes, *bosses}

    def save(image, name, px):
        image.resize((px, px), Image.LANCZOS).save(out / f"{name}.webp", quality=88, method=4)
    for i, image in render(figures, echoes):
        save(image, f"echo_{i}", 640)
    for i, image in render(figures, echoes, edge=19):
        save(image, f"echo_{i}_icon", 256)
    for i, image in render(figures, bosses):
        save(image, "boss_" + i.removeprefix("boss_"), 512)
    print(len(echoes), "echoes,", len(bosses), "bosses")


if __name__ == "__main__":
    args = sys.argv[1:]
    if args == ["--app"]:
        export()
        sys.exit()
    only = None
    if "--from" in args:
        n = args.index("--from")
        only = args[n + 1]
        del args[n:n + 2]
    figures, out = load(only), Path(args[0])
    out.mkdir(parents=True, exist_ok=True)
    for i, image in render(figures, args[1:] or list(figures)):
        image.save(out / f"{i}.png")
