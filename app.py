import time

from flask import Flask, Response, render_template_string

from generators import generate_flower, generate_maze_png, generate_math_art

app = Flask(__name__)

PAGE_TEMPLATE = """
<!doctype html>
<html>
<head>
  <meta http-equiv="refresh" content="30;url={{ url }}">
  <style>
    body {
      margin: 0;
      display: flex;
      flex-direction: column;
      justify-content: center;
      align-items: center;
      min-height: 100vh;
      background-color: #000000;
    }
    nav {
      position: fixed;
      top: 12px;
      left: 12px;
      display: flex;
      gap: 12px;
      font-family: Arial, sans-serif;
    }
    nav a { color: #888; text-decoration: none; font-size: 14px; }
    nav a:hover { color: #fff; }
    img {
      max-width: 100vw;
      max-height: 100vh;
      width: auto;
      height: auto;
    }
  </style>
</head>
<body>
  <nav>
    <a href="/">math art</a>
    <a href="/flower">flower</a>
    <a href="/maze">maze</a>
  </nav>
  <img src="{{ image_url }}?v={{ v }}" alt="">
</body>
</html>
"""


def page(image_url, refresh_url):
    return render_template_string(
        PAGE_TEMPLATE,
        image_url=image_url,
        url=refresh_url,
        v=time.time(),
    )


def png_response(data):
    resp = Response(data, mimetype="image/png")
    resp.headers["Cache-Control"] = "public, max-age=15"
    return resp


@app.route("/")
def index():
    return page("/math-art.png", "/")


@app.route("/math-art.png")
def math_art():
    return png_response(generate_math_art())


@app.route("/flower")
def flower():
    return page("/flower.png", "/flower")


@app.route("/flower.png")
def flower_png():
    return png_response(generate_flower())


@app.route("/maze")
def maze():
    return page("/maze.png", "/maze")


@app.route("/maze.png")
def maze_png():
    return png_response(generate_maze_png())


@app.errorhandler(500)
def internal_error(e):
    return "Something went wrong while generating the image.", 500


if __name__ == "__main__":
    app.run()
