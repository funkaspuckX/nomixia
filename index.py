#!/usr/bin/env python3
"""CGI entrypoint that serves the Flask app via wsgiref.

DreamHost shared hosting runs .py files as CGI. Query params are mapped
to Flask routes: ?page=flower -> /flower, ?img=maze -> /maze.png.
"""
import os
import sys
from urllib.parse import parse_qsl, urlencode
from wsgiref.handlers import CGIHandler

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from app import app as flask_app


def application(environ, start_response):
    qs = dict(parse_qsl(environ.get("QUERY_STRING", "")))

    if "page" in qs:
        environ["PATH_INFO"] = "/" + qs.pop("page")
    elif "img" in qs:
        environ["PATH_INFO"] = "/" + qs.pop("img") + ".png"

    environ["PATH_INFO"] = environ.get("PATH_INFO") or "/"
    environ["QUERY_STRING"] = urlencode(qs)
    return flask_app(environ, start_response)


if __name__ == "__main__":
    CGIHandler().run(application)
