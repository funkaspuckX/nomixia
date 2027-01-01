import io
import random

import numpy as np
from PIL import Image

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

WIDTH, HEIGHT = 800, 800


def create_coordinate_grids(w, h):
    x = np.linspace(-1.0, 1.0, w)
    y = np.linspace(-1.0, 1.0, h)
    return np.meshgrid(x, y)


def build_random_formula(x, y, depth=0, max_depth=8):
    if depth >= max_depth or (depth > 2 and random.random() < 0.2):
        return random.choice([x, y, np.ones_like(x) * random.uniform(-1, 1)])

    op = random.choice(['sin', 'cos', 'add', 'mul', 'abs'])

    if op == 'sin':
        return np.sin(np.pi * build_random_formula(x, y, depth + 1, max_depth))
    elif op == 'cos':
        return np.cos(np.pi * build_random_formula(x, y, depth + 1, max_depth))
    elif op == 'abs':
        return np.abs(build_random_formula(x, y, depth + 1, max_depth))
    elif op == 'add':
        a = build_random_formula(x, y, depth + 1, max_depth)
        b = build_random_formula(x, y, depth + 1, max_depth)
        return (a + b) / 2.0
    elif op == 'mul':
        a = build_random_formula(x, y, depth + 1, max_depth)
        b = build_random_formula(x, y, depth + 1, max_depth)
        return a * b


def scale_to_rgb(channel_array):
    normalized = (channel_array - channel_array.min()) / (channel_array.max() - channel_array.min() + 1e-5)
    return (normalized * 255).astype(np.uint8)


def generate_math_art():
    x_grid, y_grid = create_coordinate_grids(WIDTH, HEIGHT)

    red_channel = build_random_formula(x_grid, y_grid)
    green_channel = build_random_formula(x_grid, y_grid)
    blue_channel = build_random_formula(x_grid, y_grid)

    rgb_image = np.stack((scale_to_rgb(red_channel),
                          scale_to_rgb(green_channel),
                          scale_to_rgb(blue_channel)), axis=-1)

    buf = io.BytesIO()
    Image.fromarray(rgb_image).save(buf, format="PNG")
    return buf.getvalue()


def generate_flower():
    fig, ax = plt.subplots(subplot_kw={'projection': 'polar'}, figsize=(8, 8))
    fig.patch.set_alpha(0.0)
    ax.patch.set_alpha(0.0)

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

    n, d = 8, 71
    maurer_theta = np.radians(np.arange(0, 361) * d)
    maurer_r = np.sin(n * maurer_theta)
    ax.plot(maurer_theta, np.abs(maurer_r), color='#ffffff', linewidth=0.6, alpha=0.45)

    ax.set_ylim(0, 1.05)
    ax.axis('off')

    buf = io.BytesIO()
    fig.savefig(buf, format="png", dpi=300, transparent=True,
                bbox_inches='tight', pad_inches=0.05)
    plt.close(fig)
    return buf.getvalue()


def generate_maze(width=21, height=21):
    width = width if width % 2 == 1 else width + 1
    height = height if height % 2 == 1 else height + 1

    maze = np.ones((height, width), dtype=int)

    def carve(x, y):
        maze[y, x] = 0
        directions = [(0, -2), (0, 2), (-2, 0), (2, 0)]
        random.shuffle(directions)

        for dx, dy in directions:
            nx, ny = x + dx, y + dy
            if 1 <= nx < width - 1 and 1 <= ny < height - 1 and maze[ny, nx] == 1:
                maze[y + dy // 2, x + dx // 2] = 0
                carve(nx, ny)

    carve(1, 1)
    maze[1, 0] = 0
    maze[height - 2, width - 1] = 0
    return maze


def render_maze_png(maze):
    fig, ax = plt.subplots(figsize=(8, 8))
    ax.imshow(maze, cmap="binary", interpolation="nearest")
    ax.axis("off")

    buf = io.BytesIO()
    fig.savefig(buf, format="png", bbox_inches="tight", pad_inches=0, dpi=300)
    plt.close(fig)
    return buf.getvalue()


def generate_maze_png():
    return render_maze_png(generate_maze())
