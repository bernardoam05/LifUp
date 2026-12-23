"""Render the hand-drawn Echoes: python3 tools/echo_art/render.py <output folder> [id ...]. Needs Google Chrome and Pillow."""
import subprocess
import sys
import tempfile
from pathlib import Path

from PIL import Image

from figures import FIGURES

out = Path(sys.argv[1])
out.mkdir(parents=True, exist_ok=True)
ids = sys.argv[2:] or list(FIGURES)
with tempfile.TemporaryDirectory(dir=Path.home()) as tmp:
    page, shot = Path(tmp) / "p.html", Path(tmp) / "p.png"
    page.write_text("<style>body{margin:0;width:2048px;display:flex;flex-wrap:wrap}svg{display:block}</style>"
                    + "".join(FIGURES[i]().svg(i) for i in ids))
    rows = -(-len(ids) // 4)
    subprocess.run(["google-chrome", "--headless", "--disable-gpu", "--hide-scrollbars", "--force-device-scale-factor=2",
                    f"--user-data-dir={tmp}/c", "--default-background-color=00000000", f"--window-size=2048,{rows * 512}",
                    f"--screenshot={shot}", page.as_uri()], check=True, capture_output=True, timeout=90)
    sheet = Image.open(shot).convert("RGBA")
    for n, i in enumerate(ids):
        x, y = n % 4 * 1024, n // 4 * 1024
        cell = sheet.crop((x, y, x + 1024, y + 1024))
        box = cell.getbbox()
        if box[0] < 3 or box[1] < 3 or box[2] > 1021 or box[3] > 1021:
            print("touches the edge:", i, box)
        cell.save(out / f"{i}.png")
