import os
import sys

INTERP = "/home/nomisxid/nomixia.nomisxid.xyz/venv/bin/python"
if sys.executable != INTERP:
    os.execl(INTERP, INTERP, *sys.argv)

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from app import app as application
