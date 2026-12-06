# news-image-20261205 v2 — stdlib-only copy program.
# The image is drawn locally (Pillow) and committed as entry.png;
# this program only copies it to /output/entry.png.
import os
import shutil

SRC = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
DST = "/output/entry.png"

os.makedirs(os.path.dirname(DST), exist_ok=True)
shutil.copyfile(SRC, DST)
print("copied", SRC, "->", DST)
