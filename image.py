#!/home/nomixia/nomixia.funkaspuck.com/venv/bin/python3
import random
import numpy as np
from PIL import Image
from pathlib import Path
import matplotlib.pyplot as plt
import time

WIDTH, HEIGHT = 800, 800

def create_coordinate_grids(w, h):
    """Generates coordinate arrays scaled from -1.0 to 1.0."""
    x = np.linspace(-1.0, 1.0, w)
    y = np.linspace(-1.0, 1.0, h)
    # Create 2D grids for vectorized math operations
    x_grid, y_grid = np.meshgrid(x, y)
    return x_grid, y_grid

def build_random_formula(x, y, depth=0, max_depth=8):
    """Recursively builds a random mathematical formula using NumPy arrays."""
    # Base case: if we hit max depth, return a base coordinate or a constant
    if depth >= max_depth or (depth > 2 and random.random() < 0.2):
        return random.choice([x, y, np.ones_like(x) * random.uniform(-1, 1)])

    # Select a random mathematical operator/function
    operations = ['sin', 'cos', 'add', 'mul', 'abs']
    op = random.choice(operations)

    # Recursively generate nested arguments
    if op == 'sin':
        return np.sin(np.pi * build_random_formula(x, y, depth + 1, max_depth))
    elif op == 'cos':
        return np.cos(np.pi * build_random_formula(x, y, depth + 1, max_depth))
    elif op == 'abs':
        return np.abs(build_random_formula(x, y, depth + 1, max_depth))
    elif op == 'add':
        a = build_random_formula(x, y, depth + 1, max_depth)
        b = build_random_formula(x, y, depth + 1, max_depth)
        return (a + b) / 2.0  # Keep values scaled close to [-1, 1]
    elif op == 'mul':
        a = build_random_formula(x, y, depth + 1, max_depth)
        b = build_random_formula(x, y, depth + 1, max_depth)
        return a * b

def scale_to_rgb(channel_array):
    """Maps array values from [-1.0, 1.0] to standard [0, 255] RGB integers."""
    # Normalize values strictly between 0.0 and 1.0
    normalized = (channel_array - channel_array.min()) / (channel_array.max() - channel_array.min() + 1e-5)
    return (normalized * 255).astype(np.uint8)

def generate_math_art(filename="static/images/math_art.png"):
#    if __debug__:
#        print("Generating your mathematical masterpiece...")
    Path("static/images").mkdir(parents=True, exist_ok=True)

    x_grid, y_grid = create_coordinate_grids(WIDTH, HEIGHT)

    # Generate independent mathematical formulas for each color channel
    red_channel = build_random_formula(x_grid, y_grid)
    green_channel = build_random_formula(x_grid, y_grid)
    blue_channel = build_random_formula(x_grid, y_grid)

    # Scale channels to valid image byte values
    r = scale_to_rgb(red_channel)
    g = scale_to_rgb(green_channel)
    b = scale_to_rgb(blue_channel)

    # Stack channels into a 3D RGB array
    rgb_image = np.stack((r, g, b), axis=-1)

    # Save the array as an image
    img = Image.fromarray(rgb_image)
    img.save(filename)

    return filename

print("Content-type: text/html\n\n")
print('<meta http-equiv="refresh" content="30;url=https://nomixia.nomisxid.xyz/image.py" />')
#print('Cache-Control: no-cache, no-store, must-revalidate')
#print('Pragma: no-cache')
#print('Expires: 0')

CACHE_SECONDS = 300
filename = "static/images/math_art.png"
img_path = Path(filename)
fresh = img_path.exists() and time.time() - img_path.stat().st_mtime < CACHE_SECONDS
if not fresh:
    filename = generate_math_art()
print(f'<p><img src="{filename}?v={int(time.time())}"></p>')
