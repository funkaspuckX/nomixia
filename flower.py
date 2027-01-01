#!/home/nomixia/nomixia.funkaspuck.com/venv/bin/python3
import random
from PIL import Image
from pathlib import Path
import time

import numpy as np
import matplotlib.pyplot as plt

FILENAME = "static/images/geometric_flower.png"
CACHE_SECONDS = 300

# Headers must be the very first output or DreamHost reports
# "end of script output before headers" and may rate-limit (429).
print("Content-type: text/html\n\n")
print('<meta http-equiv="refresh" content="30;url=https://nomixia.nomisxid.xyz/flower.py" />')
print("""
      <style>
body {
  margin: 0;
  display: flex;
  justify-content: center;
  align-items: center;
  min-height: 100vh;
  background-color:#000000;background-repeat:no-repeat;background-position.top-left}
h1{text-align:center;font-family:Arial, sans-serif;color:$ffffff;background-color:#000000}
p{text-align:center;font-family:Georgia, serif;font-size:48px;font-style:normal}
img {
  position: fixed;
  inset: 0;
  margin: auto;
  max-width: 100vw;
  max-height: 100vh;
  width: auto;
  height: auto;
}
</style>
      """)

img_path = Path(FILENAME)
fresh = img_path.exists() and time.time() - img_path.stat().st_mtime < CACHE_SECONDS

if not fresh:
    Path("static/images").mkdir(parents=True, exist_ok=True)

    # 1. Configure figure with a transparent background for web use
    fig, ax = plt.subplots(subplot_kw={'projection': 'polar'}, figsize=(8, 8))
    fig.patch.set_alpha(0.0)
    ax.patch.set_alpha(0.0)

    # 2. Generate layered geometric petals
    theta = np.linspace(0, 2 * np.pi, 2000)

    layers = [
        {'k': 8, 'scale': 1.00, 'fill': '#ff4d6d', 'edge': '#ff758f', 'alpha': 0.35},
        {'k': 8, 'scale': 0.80, 'fill': '#ff8fa3', 'edge': '#ffb3c1', 'alpha': 0.45},
        {'k': 16, 'scale': 0.55, 'fill': '#ffd166', 'edge': '#ffe599', 'alpha': 0.50},
    ]

    for layer in layers:
        r = layer['scale'] * np.abs(np.cos(layer['k'] * theta / 2))
        ax.fill(theta, r, color=layer['fill'], alpha=layer['alpha'])
        ax.plot(theta, r, color=layer['edge'], linewidth=1.8, alpha=0.9)

    # 3. Add fine geometric web lines (Maurer rose overlay)
    n, d = 8, 71  # Petal count and angular step in degrees
    maurer_theta = np.radians(np.arange(0, 361) * d)
    maurer_r = np.sin(n * maurer_theta)
    ax.plot(maurer_theta, np.abs(maurer_r), color='#ffffff', linewidth=0.6, alpha=0.45)

    # 4. Strip away all axes, borders, and whitespace
    ax.set_ylim(0, 1.05)
    ax.axis('off')

    # 5. Export optimized PNG for web display
    plt.savefig(
        FILENAME,
        dpi=300,               # High resolution (approx. 2400x2400 px before cropping)
        transparent=True,      # Preserves alpha transparency
        bbox_inches='tight',   # Crops excess padding around the flower
        pad_inches=0.05        # Adds a tiny buffer so outer strokes aren't clipped
    )
    plt.close(fig)             # Frees memory immediately without opening a window

print(f'<p><img src="{FILENAME}?v={int(time.time())}"></p>')
