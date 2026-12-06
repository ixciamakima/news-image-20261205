"""Salin gambar berita final ke direktori output make.fun.

Program ini sengaja memakai stdlib saja: gambar sudah digambar
sebelumnya dan disimpan sebagai entry.png di direktori yang sama
dengan file ini. Tugas program hanya menyalin berkas itu ke
direktori output yang ditentukan MAKEFUN_OUTPUT_DIR (bawaan
/output bila variabel tidak diset).
"""

import os
import shutil


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(source, os.path.join(out_dir, "entry.png"))


if __name__ == "__main__":
    main()
