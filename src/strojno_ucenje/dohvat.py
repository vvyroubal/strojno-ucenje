"""Dohvat skupova podataka u podaci/sirovi/<kljuc>/.

Uporaba (iz korijena repozitorija):
    python podaci/skripte/dohvati.py            # svi skupovi s automatskim preuzimanjem
    python podaci/skripte/dohvati.py ccpp ai4i  # samo navedeni skupovi
    python podaci/skripte/dohvati.py --popis    # popis skupova, licenci i načina preuzimanja

Podaci se ne spremaju u repozitorij. Svaka datoteka preuzima se najprije iz zrcala
kolegija (release "podaci-v1" javnog repozitorija), a ako ono nije dostupno, s izvorne
adrese. Sadržaj se provjerava zbrojem SHA-256 iz kataloga, pa se promijenjena ili oštećena
datoteka ne koristi. Arhive se raspakiraju sigurno: odbacuju se apsolutne putanje, putanje
izvan ciljne mape i simboličke poveznice.
"""

from __future__ import annotations

import argparse
import hashlib
import io
import sys
import zipfile
from pathlib import Path

import requests

from strojno_ucenje import PODACI as SIROVI
from strojno_ucenje.katalog import KATALOG, KONTROLNI_ZBROJEVI, ZRCALO, Skup, datoteke_skupa
ZAGLAVLJE = {"User-Agent": "strojno-ucenje-nastava/1.0"}


def sigurno_raspakiraj(arhiva: zipfile.ZipFile, cilj: Path) -> list[Path]:
    """Raspakira zip arhivu (i ugniježđene zip arhive) bez izlaska iz ciljne mape."""
    cilj = cilj.resolve()
    raspakirano: list[Path] = []
    for clan in arhiva.infolist():
        if clan.is_dir():
            continue
        if (clan.external_attr >> 16) & 0o170000 == 0o120000:  # simbolička poveznica
            continue
        odrediste = (cilj / clan.filename).resolve()
        if not odrediste.is_relative_to(cilj):
            continue
        odrediste.parent.mkdir(parents=True, exist_ok=True)
        sadrzaj = arhiva.read(clan)
        if clan.filename.lower().endswith(".zip"):
            with zipfile.ZipFile(io.BytesIO(sadrzaj)) as ugnijezdena:
                raspakirano += sigurno_raspakiraj(ugnijezdena, odrediste.parent)
        else:
            odrediste.write_bytes(sadrzaj)
            raspakirano.append(odrediste)
    return raspakirano


class NeispravanSadrzaj(Exception):
    """Preuzeta datoteka nema očekivani zbroj SHA-256."""


def preuzmi_datoteku(skup: Skup, ime: str, izvorni_url: str) -> bytes:
    """Preuzme datoteku iz zrcala ili s izvorne adrese i provjeri njezin SHA-256."""
    ocekivano = KONTROLNI_ZBROJEVI.get(ime)
    adrese = ([ZRCALO + ime] if skup.zrcaliti else []) + [izvorni_url]
    pogreske = []
    for url in adrese:
        print(f"  [{skup.kljuc}] preuzimam {url}")
        try:
            odgovor = requests.get(url, headers=ZAGLAVLJE, timeout=600)
            odgovor.raise_for_status()
        except requests.RequestException as greska:
            pogreske.append(f"{url}: {greska}")
            continue
        zbroj = hashlib.sha256(odgovor.content).hexdigest()
        if ocekivano and zbroj != ocekivano:
            pogreske.append(f"{url}: SHA-256 {zbroj[:12]}… umjesto {ocekivano[:12]}…")
            continue
        return odgovor.content
    raise NeispravanSadrzaj(f"{ime} nije dostupna s ispravnim sadržajem:\n      " + "\n      ".join(pogreske))


def dohvati(skup: Skup, prisilno: bool = False) -> bool:
    mapa = SIROVI / skup.kljuc
    if skup.url is None and not skup.zasebne:
        print(f"  [{skup.kljuc}] ručno preuzimanje: {skup.stranica}")
        if skup.napomena:
            print(f"      {skup.napomena}")
        return False
    if mapa.exists() and any(mapa.iterdir()) and not prisilno:
        print(f"  [{skup.kljuc}] već postoji u {mapa}")
        return True
    mapa.mkdir(parents=True, exist_ok=True)
    if skup.url:
        (ime, url), = datoteke_skupa(skup)
        with zipfile.ZipFile(io.BytesIO(preuzmi_datoteku(skup, ime, url))) as arhiva:
            datoteke = sigurno_raspakiraj(arhiva, mapa)
    else:
        # sve datoteke najprije u memoriju, kako neuspjeh ne bi ostavio djelomičan skup
        sadrzaji = [(Path(naziv).name, preuzmi_datoteku(skup, ime, url))
                    for (naziv, _), (ime, url) in zip(skup.zasebne, datoteke_skupa(skup))]
        datoteke = []
        for naziv, sadrzaj in sadrzaji:
            (mapa / naziv).write_bytes(sadrzaj)
            datoteke.append(mapa / naziv)
    (mapa / "IZVOR.txt").write_text(
        f"{skup.naziv}\nIzvor: {skup.stranica}\nLicenca: {skup.licenca}\nCitat: {skup.citat}\n",
        encoding="utf-8",
    )
    print(f"      {len(datoteke)} datoteka, licenca {skup.licenca}")
    return True


def popis() -> None:
    for s in KATALOG.values():
        nacin = s.nacin
        print(f"{s.kljuc:<14} {nacin:<15} {s.licenca:<45} tjedni: {s.tjedni}")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Dohvat skupova podataka za kolegij Strojno učenje")
    parser.add_argument("kljucevi", nargs="*", help=f"skupovi za preuzimanje: {', '.join(KATALOG)}")
    parser.add_argument("--popis", action="store_true", help="ispiši popis skupova")
    parser.add_argument("--prisilno", action="store_true", help="ponovno preuzmi i ako već postoji")
    args = parser.parse_args(argv)

    if args.popis:
        popis()
        return 0
    nepoznati = [k for k in args.kljucevi if k not in KATALOG]
    if nepoznati:
        parser.error(f"nepoznati skupovi: {', '.join(nepoznati)}")
    odabrani = [KATALOG[k] for k in args.kljucevi] or [s for s in KATALOG.values() if s.url or s.zasebne]
    neuspjeli = []
    for skup in odabrani:
        try:
            dohvati(skup, args.prisilno)
        except (requests.RequestException, zipfile.BadZipFile, NeispravanSadrzaj) as greska:
            print(f"  [{skup.kljuc}] POGREŠKA: {greska}", file=sys.stderr)
            neuspjeli.append(skup.kljuc)
    return 1 if neuspjeli else 0


if __name__ == "__main__":
    sys.exit(main())
