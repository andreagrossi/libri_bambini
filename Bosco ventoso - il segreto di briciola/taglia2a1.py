#!/usr/bin/env python3
"""Porta una tavola 16:9 a 2:1 esatto togliendo altezza.

Non taglia simmetrico: cerca la finestra verticale che conserva piu' disegno,
cosi' se la scena sta in basso si sacrifica il cielo e viceversa.
"""
import sys, numpy as np
from PIL import Image

def taglia(path, out=None):
    im = Image.open(path)
    w, h = im.size
    hn = round(w / 2)                       # altezza per avere 2:1
    if hn >= h:
        print(f"{path}: gia' {w}x{h}, niente da togliere"); return
    a = np.asarray(im.convert('L'), dtype=float)
    inchiostro = (a < 235).sum(axis=1)      # quanto disegno c'e' su ogni riga
    cum = np.concatenate([[0], np.cumsum(inchiostro)])
    # finestra alta hn che contiene piu' inchiostro
    y = int(np.argmax(cum[hn:] - cum[:-hn]))
    tenuto = (cum[y+hn] - cum[y]) / max(cum[-1], 1) * 100
    im.crop((0, y, w, y + hn)).save(out or path)
    print(f"{path}: {w}x{h} -> {w}x{hn}   taglio {y}px sopra / {h-y-hn}px sotto   "
          f"disegno conservato {tenuto:.1f}%")

for p in sys.argv[1:]:
    taglia(p, p.replace('.png', '-2a1.png'))
