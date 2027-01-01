#!/home/nomixia/nomixia.funkaspuck.com/venv/bin/python3
import random
import numpy as np
from PIL import Image
from pathlib import Path
import matplotlib.pyplot as plt
import time

def generate_maze(width=21, height=21):
    # Ensure odd dimensions so walls and paths align cleanly
    width = width if width % 2 == 1 else width + 1
    height = height if height % 2 == 1 else height + 1

    # 1 represents a wall, 0 represents an open path
    maze = np.ones((height, width), dtype=int)

    def carve(x, y):
        maze[y, x] = 0
        directions = [(0, -2), (0, 2), (-2, 0), (2, 0)]
        random.shuffle(directions)

        for dx, dy in directions:
            nx, ny = x + dx, y + dy
            if 1 <= nx < width - 1 and 1 <= ny < height - 1 and maze[ny, nx] == 1:
                # Knock down the wall between the current cell and the neighbor
                maze[y + dy // 2, x + dx // 2] = 0
                carve(nx, ny)

    # Start carving from (1, 1)
    carve(1, 1)

    # Create entrance (top-left) and exit (bottom-right)
    maze[1, 0] = 0
    maze[height - 2, width - 1] = 0
    return maze

def save_maze_graphic(maze, filename="static/images/maze.png"):
    Path("static/images").mkdir(parents=True, exist_ok=True)
    fig, ax = plt.subplots(figsize=(8, 8))
    ax.imshow(maze, cmap="binary", interpolation="nearest")
    ax.axis("off")  # Hide coordinate axes
    plt.savefig(filename, bbox_inches="tight", pad_inches=0, dpi=300)
    plt.close()


print("Content-type: text/html\n\n")
print('<meta http-equiv="refresh" content="30;url=https://nomixia.nomisxid.xyz/maze.py" />')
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

#print('Cache-Control: no-cache, no-store, must-revalidate')
#print('Pragma: no-cache')
#print('Expires: 0')
CACHE_SECONDS = 300
filename = "static/images/maze.png"
img_path = Path(filename)
fresh = img_path.exists() and time.time() - img_path.stat().st_mtime < CACHE_SECONDS
if not fresh:
    maze = generate_maze()
    save_maze_graphic(maze)
print(f'<p><img src="{filename}?v={int(time.time())}"></p>')
