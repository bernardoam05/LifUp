"""Render the hand-drawn Echoes and bosses.

    python3 tools/echo_art/render.py <output folder> [--from module] [id ...]

Every module here with a dict named FIGURES (or MARSHALS_*, ...) of id -> function is picked up; --from limits it to one.
Each drawing is centred and scaled to fill its canvas. Needs Google Chrome and Pillow.
"""
import importlib
import subprocess
import sys
import tempfile
from pathlib import Path

from PIL import Image

HERE, SIZE = Path(__file__).resolve().parent, 1024
args = sys.argv[1:]
only = None
if "--from" in args:
    n = args.index("--from")
    only = args[n + 1]
    del args[n:n + 2]
figures = {}
for m in [only] if only else sorted(p.stem for p in HERE.glob("*.py") if p.stem not in ("ink", "render")):
    for name, value in vars(importlib.import_module(m)).items():
        if name.isupper() and isinstance(value, dict):
            assert not set(value) & set(figures), f"{m} repeats an id"
            figures |= value
out = Path(args[0])
out.mkdir(parents=True, exist_ok=True)
ids = args[1:] or list(figures)


def fit(cell):
    """Centre and scale by the inked figure; faint glow may run off the canvas."""
    box = cell.getchannel("A").point(lambda a: 255 if a > 190 else 0).getbbox()
    w, h = box[2] - box[0], box[3] - box[1]
    k = SIZE * .95 / max(w, h)
    cx, cy, r = (box[0] + box[2]) / 2, (box[1] + box[3]) / 2, SIZE / 2 / k
    return cell.transform((SIZE, SIZE), Image.EXTENT, (cx - r, cy - r, cx + r, cy + r), Image.BICUBIC)


with tempfile.TemporaryDirectory(dir=Path.home()) as tmp:
    for start in range(0, len(ids), 12):
        batch = ids[start:start + 12]
        page, shot = Path(tmp) / "p.html", Path(tmp) / "p.png"
        page.write_text("<style>body{margin:0;width:2048px;display:flex;flex-wrap:wrap}svg{display:block}</style>"
                        + "".join(figures[i]().svg(i) for i in batch))
        rows = -(-len(batch) // 4)
        subprocess.run(["google-chrome", "--headless", "--disable-gpu", "--hide-scrollbars", "--force-device-scale-factor=2.5",
                        f"--user-data-dir={tmp}/c", "--default-background-color=00000000", f"--window-size=2048,{rows * 512}",
                        f"--screenshot={shot}", page.as_uri()], check=True, capture_output=True, timeout=90)
        sheet = Image.open(shot).convert("RGBA")
        for n, i in enumerate(batch):
            x, y = n % 4 * 1280, n // 4 * 1280
            fit(sheet.crop((x, y, x + 1280, y + 1280))).save(out / f"{i}.png")
