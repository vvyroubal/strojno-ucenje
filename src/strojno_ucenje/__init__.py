"""Pomoćne funkcije za kolegij Strojno učenje.

Primjer:
    from strojno_ucenje import SJEME
    from strojno_ucenje.podaci import ucitaj_ccpp
"""

import os
from pathlib import Path

SJEME = 42
"""Sjeme slučajnosti koje se koristi u cijelom udžbeniku i svim vježbama."""

KORIJEN = Path(__file__).resolve().parents[2]
"""Korijen repozitorija (paket se instalira u razvojnom načinu: pip install -e .)."""

_U_REPOZITORIJU = (KORIJEN / "pyproject.toml").exists()

PODACI = Path(os.environ.get(
    "SU_PODACI",
    KORIJEN / "podaci" / "sirovi" if _U_REPOZITORIJU else Path.cwd() / "podaci",
))
"""Mapa s preuzetim podacima; može se promijeniti varijablom okruženja SU_PODACI.

U repozitoriju je to ``podaci/sirovi``; kad je paket instaliran bez repozitorija
(npr. u Google Colabu), podaci se spremaju u mapu ``podaci`` u radnom direktoriju.
"""
