"""Dohvaća skupove podataka u podaci/sirovi/<kljuc>/.

Uporaba (iz korijena repozitorija):
    python podaci/skripte/dohvati.py            # svi skupovi s automatskim preuzimanjem
    python podaci/skripte/dohvati.py ccpp ai4i  # samo navedeni skupovi
    python podaci/skripte/dohvati.py --popis    # popis skupova, licenci i načina preuzimanja

Logika je u paketu strojno_ucenje (src/strojno_ucenje/dohvat.py).
"""

import sys

from strojno_ucenje.dohvat import main

if __name__ == "__main__":
    sys.exit(main())
