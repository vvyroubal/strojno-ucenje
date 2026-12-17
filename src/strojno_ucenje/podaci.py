"""Učitavanje skupova podataka s hrvatskim nazivima stupaca.

Ako podaci još nisu preuzeti, funkcije ih same preuzmu (jednom) u mapu
``podaci/sirovi/``. Izvori i licence: dodatak E udžbenika.

Primjer:
    from strojno_ucenje.podaci import ucitaj_ccpp
    podaci = ucitaj_ccpp()
"""

from __future__ import annotations

from pathlib import Path

import pandas as pd

from strojno_ucenje import PODACI
from strojno_ucenje.dohvat import dohvati
from strojno_ucenje.katalog import KATALOG

# Opisi stupaca (naziv: opis s jedinicom) za ispis i oznake osi.
OPIS_CCPP = {
    "temperatura": "temperatura okoline [°C]",
    "vakuum": "vakuum ispušnog sustava parne turbine [cm Hg]",
    "tlak": "tlak okoline [mbar]",
    "vlaznost": "relativna vlažnost zraka [%]",
    "snaga": "neto električna snaga elektrane [MW]",
}

OPIS_BETON = {
    "cement": "cement [kg/m³]",
    "zgura": "granulirana zgura visoke peći [kg/m³]",
    "leteci_pepeo": "leteći pepeo [kg/m³]",
    "voda": "voda [kg/m³]",
    "superplastifikator": "superplastifikator [kg/m³]",
    "krupni_agregat": "krupni agregat [kg/m³]",
    "sitni_agregat": "sitni agregat [kg/m³]",
    "starost": "starost betona [dani]",
    "cvrstoca": "tlačna čvrstoća [MPa]",
}


def _mapa(kljuc: str) -> Path:
    """Vraća mapu skupa podataka; preuzima ga ako još ne postoji."""
    mapa = PODACI / kljuc
    if not (mapa.exists() and any(mapa.iterdir())):
        dohvati(KATALOG[kljuc])
    return mapa


def ucitaj_ccpp() -> pd.DataFrame:
    """Combined Cycle Power Plant: 9568 satnih mjerenja elektrane s kombiniranim ciklusom.

    Stupci: temperatura, vakuum, tlak, vlaznost (ulazi) i snaga (cilj). Opisi i
    jedinice su u ``OPIS_CCPP``.
    """
    datoteka = _mapa("ccpp") / "CCPP" / "Folds5x2_pp.xlsx"
    podaci = pd.read_excel(datoteka, sheet_name=0, engine="calamine")
    return podaci.rename(columns={
        "AT": "temperatura", "V": "vakuum", "AP": "tlak", "RH": "vlaznost", "PE": "snaga",
    })


def ucitaj_beton() -> pd.DataFrame:
    """Concrete Compressive Strength: 1030 betonskih mješavina i njihova tlačna čvrstoća.

    Stupci: sastojci po m³ mješavine, starost betona u danima i cvrstoca (cilj).
    Opisi i jedinice su u ``OPIS_BETON``.
    """
    datoteka = _mapa("beton") / "Concrete_Data.xls"
    podaci = pd.read_excel(datoteka, engine="calamine")
    podaci.columns = list(OPIS_BETON)
    return podaci


OPIS_AI4I = {
    "kvaliteta": "razred kvalitete proizvoda (L, M, H)",
    "temp_zraka": "temperatura zraka [K]",
    "temp_procesa": "temperatura procesa [K]",
    "brzina_vrtnje": "brzina vrtnje [min⁻¹]",
    "moment": "zakretni moment [N·m]",
    "trosenje_alata": "trošenje alata [min]",
    "kvar": "kvar stroja (0 = ne, 1 = da)",
    "kvar_trosenje": "kvar zbog trošenja alata",
    "kvar_toplina": "kvar zbog odvođenja topline",
    "kvar_snaga": "kvar zbog snage",
    "kvar_preopterecenje": "kvar zbog preopterećenja",
    "kvar_slucajni": "slučajni kvar",
}


def ucitaj_ai4i() -> pd.DataFrame:
    """AI4I 2020 Predictive Maintenance: 10 000 sintetičkih zapisa rada alatnog stroja.

    Stupci: kvaliteta, pet mjernih veličina, ``kvar`` (cilj) i pet vrsta kvara.
    Identifikatori zapisa i proizvoda su izostavljeni. Opisi su u ``OPIS_AI4I``.
    """
    podaci = pd.read_csv(_mapa("ai4i") / "ai4i2020.csv")
    podaci = podaci.drop(columns=["UDI", "Product ID"])
    podaci.columns = list(OPIS_AI4I)
    return podaci


OPIS_CELIK = {
    "x_min": "najmanja x-koordinata greške [piksel]",
    "x_max": "najveća x-koordinata greške [piksel]",
    "y_min": "najmanja y-koordinata greške [piksel]",
    "y_max": "najveća y-koordinata greške [piksel]",
    "povrsina": "površina greške [broj piksela]",
    "opseg_x": "opseg greške u smjeru x [piksel]",
    "opseg_y": "opseg greške u smjeru y [piksel]",
    "zbroj_svjetline": "zbroj svjetline piksela greške",
    "min_svjetlina": "najmanja svjetlina piksela greške",
    "max_svjetlina": "najveća svjetlina piksela greške",
    "duljina_transportera": "duljina transportera",
    "celik_a300": "vrsta čelika A300 (0/1)",
    "celik_a400": "vrsta čelika A400 (0/1)",
    "debljina": "debljina ploče",
    "indeks_rubova": "indeks rubova",
    "indeks_praznine": "indeks praznine",
    "indeks_kvadratnosti": "indeks kvadratnosti",
    "indeks_izvan_x": "indeks izvan x",
    "indeks_rubova_x": "indeks rubova x",
    "indeks_rubova_y": "indeks rubova y",
    "indeks_izvan_globalni": "globalni indeks izvan",
    "log_povrsine": "logaritam površine",
    "log_x": "logaritamski indeks x",
    "log_y": "logaritamski indeks y",
    "indeks_orijentacije": "indeks orijentacije",
    "indeks_svjetline": "indeks svjetline",
    "sigmoid_povrsine": "sigmoida površine",
    "greska": "vrsta greške (7 razreda)",
}

RAZREDI_CELIK = {
    "Pastry": "pastry",
    "Z_Scratch": "z_ogrebotina",
    "K_Scatch": "k_ogrebotina",
    "Stains": "mrlje",
    "Dirtiness": "oneciscenje",
    "Bumps": "izbocine",
    "Other_Faults": "ostalo",
}
"""Izvorni nazivi razreda greške i njihovi nazivi u ovom paketu.

Izvor ne opisuje fizikalno značenje pojedinih značajki i razreda; "pastry" se
zadržava jer nema ustaljenog hrvatskog naziva.
"""


def ucitaj_celik() -> pd.DataFrame:
    """Steel Plates Faults: 1941 greška na čeličnim pločama, 27 značajki, 7 vrsta grešaka.

    Izvorni podaci imaju sedam stupaca 0/1 (po jedan za svaku vrstu greške);
    ovdje su spojeni u jedan kategorijski stupac ``greska``. Opisi su u
    ``OPIS_CELIK``, a nazivi razreda u ``RAZREDI_CELIK``.
    """
    mapa = _mapa("celik")
    podaci = pd.read_csv(mapa / "Faults.NNA", sep=r"\s+", header=None)
    znacajke = podaci.iloc[:, :27]
    znacajke.columns = [k for k in OPIS_CELIK if k != "greska"]
    razredi = podaci.iloc[:, 27:]
    razredi.columns = list(RAZREDI_CELIK.values())
    znacajke = znacajke.copy()
    znacajke["greska"] = razredi.idxmax(axis=1)
    return znacajke


# --- Hidraulički sustav (poglavlja 11 i 12) ---------------------------------

SENZORI_HIDRAULIKA = {
    "PS1": "tlak 1 [bar]", "PS2": "tlak 2 [bar]", "PS3": "tlak 3 [bar]",
    "PS4": "tlak 4 [bar]", "PS5": "tlak 5 [bar]", "PS6": "tlak 6 [bar]",
    "EPS1": "snaga motora [W]", "FS1": "protok 1 [l/min]", "FS2": "protok 2 [l/min]",
    "TS1": "temperatura 1 [°C]", "TS2": "temperatura 2 [°C]", "TS3": "temperatura 3 [°C]",
    "TS4": "temperatura 4 [°C]", "VS1": "vibracije [mm/s]",
    "CE": "učinkovitost hlađenja [%]", "CP": "snaga hlađenja [kW]", "SE": "faktor učinkovitosti [%]",
}
"""Senzori hidrauličkog sustava (PS 100 Hz, EPS 100 Hz, FS 10 Hz, ostali 1 Hz)."""

OPIS_STANJE_HIDRAULIKA = {
    "hladnjak": "stanje hladnjaka [%]: 3 blizu otkaza, 20 smanjena učinkovitost, 100 puna učinkovitost",
    "ventil": "stanje ventila [%]: 100 optimalno, 90 malo kašnjenje, 80 veliko kašnjenje, 73 blizu otkaza",
    "curenje_pumpe": "unutarnje curenje pumpe: 0 nema, 1 slabo, 2 jako",
    "akumulator": "tlak akumulatora [bar]: 130 optimalno, 115 malo smanjen, 100 jako smanjen, 90 blizu otkaza",
    "stabilno": "stabilni uvjeti rada u ciklusu (1 = da, 0 = ne)",
}


def ucitaj_hidrauliku_signal(senzor: str):
    """Sirovi signal jednog senzora: NumPy niz oblika (2205 ciklusa, broj uzoraka u 60 s)."""
    import numpy as np

    if senzor not in SENZORI_HIDRAULIKA:
        raise ValueError(f"nepoznat senzor {senzor!r}; dostupni: {', '.join(SENZORI_HIDRAULIKA)}")
    return np.loadtxt(_mapa("hidraulika") / f"{senzor}.txt")


def ucitaj_hidrauliku() -> tuple[pd.DataFrame, pd.DataFrame]:
    """Condition Monitoring of Hydraulic Systems: 2205 radnih ciklusa od 60 s.

    Vraća ``(znacajke, stanje)``. ``znacajke`` ima za svaki od 17 senzora
    srednju vrijednost i standardnu devijaciju signala u ciklusu (stupci
    ``PS1_sred``, ``PS1_std``, ...; 34 stupca). ``stanje`` ima stupce iz
    ``OPIS_STANJE_HIDRAULIKA``. Rezultat se sprema u ``znacajke.csv``
    pokraj sirovih podataka jer je čitanje svih signala sporo (~30 s).
    """
    mapa = _mapa("hidraulika")
    predmemorija = mapa / "znacajke.csv"
    if predmemorija.exists():
        znacajke = pd.read_csv(predmemorija)
    else:
        stupci = {}
        for senzor in SENZORI_HIDRAULIKA:
            signal = ucitaj_hidrauliku_signal(senzor)
            stupci[f"{senzor}_sred"] = signal.mean(axis=1)
            stupci[f"{senzor}_std"] = signal.std(axis=1)
        znacajke = pd.DataFrame(stupci)
        znacajke.to_csv(predmemorija, index=False)
    stanje = pd.read_csv(mapa / "profile.txt", sep="\t", header=None, names=list(OPIS_STANJE_HIDRAULIKA))
    stanje["stabilno"] = 1 - stanje["stabilno"]  # izvor: 0 = stabilno, 1 = nestabilno
    return znacajke, stanje


# --- Fashion-MNIST (poglavlje 13) ------------------------------------------

RAZREDI_FASHION = ["majica", "hlače", "pulover", "haljina", "kaput",
                   "sandala", "košulja", "tenisica", "torba", "gležnjača"]
"""Nazivi 10 razreda Fashion-MNIST-a (oznake 0–9)."""


def ucitaj_fashion_mnist():
    """Fashion-MNIST: 60 000 + 10 000 sivih slika 28 × 28 odjevnih predmeta u 10 razreda.

    Vraća ``(X_ucenje, y_ucenje), (X_test, y_test)`` kao ``keras.datasets``
    (uint8 slike 0–255, oznake 0–9), ali bez uvoza Kerasa. Nazivi razreda su
    u ``RAZREDI_FASHION``.
    """
    import gzip

    import numpy as np

    mapa = _mapa("fashion_mnist")

    def citaj(naziv, pomak):
        with gzip.open(mapa / naziv, "rb") as f:
            return np.frombuffer(f.read(), np.uint8, offset=pomak)

    X_ucenje = citaj("train-images-idx3-ubyte.gz", 16).reshape(-1, 28, 28)
    y_ucenje = citaj("train-labels-idx1-ubyte.gz", 8)
    X_test = citaj("t10k-images-idx3-ubyte.gz", 16).reshape(-1, 28, 28)
    y_test = citaj("t10k-labels-idx1-ubyte.gz", 8)
    return (X_ucenje, y_ucenje), (X_test, y_test)


# --- KolektorSDD (poglavlje 14) --------------------------------------------

def ucitaj_kolektor(visina: int = 256, sirina: int = 96):
    """KolektorSDD: 399 sivih slika površine elektrokomutatora, 52 s pukotinom.

    Slike (izvorno oko 500 × 1250 piksela, uspravne) smanjuju se na
    ``visina × sirina``. Vraća ``(X, y, grupe)``: ``X`` uint8 niz oblika
    (399, visina, sirina), ``y`` 1 = greška, 0 = ispravno (iz maske greške),
    ``grupe`` broj komutatora (1–50). Svaki komutator snimljen je u 8 dijelova
    (7 za kos21), pa se podaci dijele **po komutatorima** (npr.
    ``GroupShuffleSplit``), inače slike istog komada završe u učenju i testu.
    """
    import numpy as np
    from PIL import Image

    mapa = _mapa("kolektor")
    X, y, grupe = [], [], []
    for slika in sorted(mapa.glob("kos*/Part*.jpg")):
        maska = np.array(Image.open(slika.with_name(slika.stem + "_label.bmp")))
        X.append(np.array(Image.open(slika).convert("L").resize((sirina, visina), Image.BILINEAR)))
        y.append(int(maska.max() > 0))
        grupe.append(int(slika.parent.name[3:]))
    return np.stack(X), np.array(y), np.array(grupe)


# --- CWRU ležajevi (vježba 8, poglavlje 15) ---------------------------------

FREKVENCIJA_CWRU = 12_000
"""Frekvencija uzorkovanja signala koje vraća ``ucitaj_cwru`` [Hz].

Snimke kvarova izvorno su uzorkovane s 12 kHz, a snimke ispravnog ležaja
(97–100) s 48 kHz. ``ucitaj_cwru`` ispravne snimke preuzorkuje na 12 kHz, pa svi
signali imaju istu frekvenciju uzorkovanja.
"""

_IZVORNA_FREKVENCIJA_ISPRAVNIH = 48_000

SNIMKE_CWRU = pd.DataFrame(
    [
        (97, "ispravan", 0.0, 0, 1796), (98, "ispravan", 0.0, 1, 1772),
        (99, "ispravan", 0.0, 2, 1750), (100, "ispravan", 0.0, 3, 1725),
        (105, "unutarnji_prsten", 0.007, 0, 1797), (118, "kuglica", 0.007, 0, 1796),
        (130, "vanjski_prsten", 0.007, 0, 1796), (209, "unutarnji_prsten", 0.021, 0, 1797),
        (222, "kuglica", 0.021, 0, 1796), (234, "vanjski_prsten", 0.021, 0, 1796),
    ],
    columns=["snimka", "stanje", "promjer_ostecenja_in", "opterecenje_hp", "brzina_min"],
)
"""Popis preuzetih snimki: stanje ležaja, promjer oštećenja [in], opterećenje [HP], brzina [min⁻¹].

Brzine su iz datoteka (za 98 i 99, koje je nemaju, iz tablice izvora).

Ležaj SKF 6205 na pogonskoj strani motora; frekvencija vrtnje vratila je
brzina/60 (≈ 29,95 Hz pri 1797 min⁻¹). Karakteristične frekvencije kvara
(višekratnici frekvencije vratila): unutarnji prsten 5,4152, vanjski prsten
3,5848, kuglica 4,7135.
"""


def ucitaj_cwru(snimka: int):
    """Vibracijski signal akcelerometra na pogonskoj strani (DE) za jednu CWRU snimku.

    ``snimka`` je broj iz ``SNIMKE_CWRU`` (npr. 97 = ispravan ležaj, 105 =
    kvar unutarnjeg prstena). Vraća NumPy niz ubrzanja [g] uzorkovan s
    ``FREKVENCIJA_CWRU`` Hz (oko 10 s, za snimku 97 oko 5 s). Snimke ispravnog
    ležaja izvorno su uzorkovane s 48 kHz i ovdje se preuzorkuju na 12 kHz
    (``scipy.signal.resample_poly`` s antialiasing filtrom).
    """
    from scipy.io import loadmat
    from scipy.signal import resample_poly

    if snimka not in set(SNIMKE_CWRU["snimka"]):
        raise ValueError(f"snimka {snimka} nije preuzeta; dostupne: {list(SNIMKE_CWRU['snimka'])}")
    sadrzaj = loadmat(_mapa("cwru") / f"{snimka}.mat")
    signal = sadrzaj[f"X{snimka:03d}_DE_time"].ravel()
    if snimka in (97, 98, 99, 100):
        signal = resample_poly(signal, FREKVENCIJA_CWRU, _IZVORNA_FREKVENCIJA_ISPRAVNIH)
    return signal
