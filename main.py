# News-image entry: Python 3.13, standard library only.
# draw.py renders entry.png (1024x1024) and it ships in this repository;
# this program only copies that file to the output directory, so every
# run writes the same bytes and needs no network.
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"

os.makedirs(OUT, exist_ok=True)
shutil.copyfile(os.path.join(HERE, "entry.png"),
                os.path.join(OUT, "entry.png"))
