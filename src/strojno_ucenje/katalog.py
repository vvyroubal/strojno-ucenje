"""Katalog skupova podataka korištenih u udžbeniku i vježbama.

Licence su provjerene na izvornim stranicama 13. 12. 2026. Za svaki skup
navodi se izvor koji treba citirati u poglavlju i u dodatku E.
"""

from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(frozen=True)
class Skup:
    kljuc: str
    naziv: str
    izvor: str
    stranica: str
    licenca: str
    citat: str
    tjedni: str
    url: str | None = None          # None = ručno preuzimanje
    datoteke: tuple[str, ...] = field(default_factory=tuple)  # očekivane datoteke nakon raspakiranja
    napomena: str = ""
    zasebne: tuple[tuple[str, str], ...] = ()  # (naziv datoteke, url) za skupove bez zip arhive
    zrcaliti: bool = True           # smije li se skup dijeliti u javnom zrcalu (licenca)

    @property
    def nacin(self) -> str:
        """Način preuzimanja za ispis u popisu i dodatku E."""
        if self.url or self.zasebne:
            return "automatski"
        if "keras.datasets" in self.izvor:
            return "keras.datasets"
        return "ručno"


UCI = "UCI Machine Learning Repository"

# Zrcalo: datoteke releasea "podaci-v1" u javnom repozitoriju. Dohvat najprije pokuša zrcalo,
# a zatim izvornu adresu; sadržaj se u oba slučaja provjerava zbrojem SHA-256.
ZRCALO = "https://github.com/vvyroubal/strojno-ucenje/releases/download/podaci-v1/"

KATALOG: dict[str, Skup] = {s.kljuc: s for s in [
    Skup(
        kljuc="ccpp",
        naziv="Combined Cycle Power Plant",
        izvor=UCI,
        stranica="https://archive.ics.uci.edu/dataset/294/combined+cycle+power+plant",
        licenca="CC BY 4.0",
        citat="Tüfekci, P. & Kaya, H. (2014). Combined Cycle Power Plant [Dataset]. UCI Machine Learning Repository. https://doi.org/10.24432/C5002N",
        tjedni="1, 2, 3",
        url="https://archive.ics.uci.edu/static/public/294/combined+cycle+power+plant.zip",
    ),
    Skup(
        kljuc="beton",
        naziv="Concrete Compressive Strength",
        izvor=UCI,
        stranica="https://archive.ics.uci.edu/dataset/165/concrete+compressive+strength",
        licenca="CC BY 4.0",
        citat="Yeh, I. (1998). Concrete Compressive Strength [Dataset]. UCI Machine Learning Repository. https://doi.org/10.24432/C5PK67",
        tjedni="3, 4, 9, 10",
        url="https://archive.ics.uci.edu/static/public/165/concrete+compressive+strength.zip",
    ),
    Skup(
        kljuc="ai4i",
        naziv="AI4I 2020 Predictive Maintenance Dataset",
        izvor=UCI,
        stranica="https://archive.ics.uci.edu/dataset/601/ai4i+2020+predictive+maintenance+dataset",
        licenca="CC BY 4.0",
        citat="AI4I 2020 Predictive Maintenance Dataset [Dataset]. (2020). UCI Machine Learning Repository. https://doi.org/10.24432/C5HS5C",
        tjedni="1, 2, 5, 6, 7, 8, 10, 13",
        url="https://archive.ics.uci.edu/static/public/601/ai4i+2020+predictive+maintenance+dataset.zip",
    ),
    Skup(
        kljuc="celik",
        naziv="Steel Plates Faults",
        izvor=UCI,
        stranica="https://archive.ics.uci.edu/dataset/198/steel+plates+faults",
        licenca="CC BY 4.0",
        citat="Buscema, M., Terzi, S. & Tastle, W. (2010). Steel Plates Faults [Dataset]. UCI Machine Learning Repository. https://doi.org/10.24432/C5J88N",
        tjedni="6, 7, 9",
        url="https://archive.ics.uci.edu/static/public/198/steel+plates+faults.zip",
    ),
    Skup(
        kljuc="hidraulika",
        naziv="Condition Monitoring of Hydraulic Systems",
        izvor=UCI,
        stranica="https://archive.ics.uci.edu/dataset/447/condition+monitoring+of+hydraulic+systems",
        licenca="CC BY 4.0",
        citat="Helwig, N., Pignanelli, E. & Schütze, A. (2015). Condition Monitoring of Hydraulic Systems [Dataset]. UCI Machine Learning Repository. https://doi.org/10.24432/C5CW21",
        tjedni="11, 12",
        url="https://archive.ics.uci.edu/static/public/447/condition+monitoring+of+hydraulic+systems.zip",
    ),
    Skup(
        kljuc="energija",
        naziv="Energy Efficiency",
        izvor=UCI,
        stranica="https://archive.ics.uci.edu/dataset/242/energy+efficiency",
        licenca="CC BY 4.0",
        citat="Tsanas, A. & Xifara, A. (2012). Energy Efficiency [Dataset]. UCI Machine Learning Repository. https://doi.org/10.24432/C51307",
        tjedni="projektna tema 9",
        url="https://archive.ics.uci.edu/static/public/242/energy+efficiency.zip",
    ),
    Skup(
        kljuc="plinska_turbina",
        naziv="Gas Turbine CO and NOx Emission Data Set",
        izvor=UCI,
        stranica="https://archive.ics.uci.edu/dataset/551/gas+turbine+co+and+nox+emission+data+set",
        licenca="CC BY 4.0",
        citat="Kaya, H., Tüfekci, P. & Uzun, E. (2019). Gas Turbine CO and NOx Emission Data Set [Dataset]. UCI Machine Learning Repository. https://doi.org/10.24432/C5WC95",
        tjedni="projektna tema 1",
        url="https://archive.ics.uci.edu/static/public/551/gas+turbine+co+and+nox+emission+data+set.zip",
        napomena="Satna mjerenja plinske turbine od 2011. do 2015. s emisijama CO i NOx.",
    ),
    Skup(
        kljuc="fashion_mnist",
        naziv="Fashion-MNIST",
        izvor="Zalando Research",
        stranica="https://github.com/zalandoresearch/fashion-mnist",
        licenca="MIT",
        citat="Xiao, H., Rasul, K. & Vollgraf, R. (2017). Fashion-MNIST: a Novel Image Dataset for Benchmarking Machine Learning Algorithms. arXiv:1708.07747",
        tjedni="13, 14",
        zasebne=tuple((f, "https://storage.googleapis.com/tensorflow/tf-keras-datasets/" + f) for f in (
            "train-images-idx3-ubyte.gz", "train-labels-idx1-ubyte.gz",
            "t10k-images-idx3-ubyte.gz", "t10k-labels-idx1-ubyte.gz")),
        napomena="Preuzima se s istog mjesta kao keras.datasets.fashion_mnist.",
    ),
    Skup(
        kljuc="cwru",
        naziv="CWRU Bearing Data",
        izvor="Case Western Reserve University Bearing Data Center",
        stranica="https://engineering.case.edu/bearingdatacenter",
        licenca="nije izričito navedena (javno objavljeno za istraživanje, obavezno citiranje)",
        citat="Case Western Reserve University Bearing Data Center. Seeded Fault Test Data. https://engineering.case.edu/bearingdatacenter",
        tjedni="8, 14, 15",
        zrcaliti=False,
        zasebne=tuple((f"{n}.mat", f"https://engineering.case.edu/sites/default/files/{n}.mat")
                      for n in (97, 98, 99, 100, 105, 118, 130, 209, 222, 234)),
        napomena="Odabrane datoteke pogonske strane: ispravan ležaj pri opterećenju 0–3 KS (97–100, uzorkovano s 48 kHz; `ucitaj_cwru` preuzorkuje na 12 kHz) i kvarovi unutarnjeg prstena, kuglice i vanjskog prstena promjera 0,007 in (105, 118, 130) i 0,021 in (209, 222, 234) pri 0 KS.",
    ),
    Skup(
        kljuc="kolektor",
        naziv="Kolektor Surface-Defect Dataset (KolektorSDD)",
        izvor="ViCoS, Fakultet za računalništvo in informatiko, Univerza v Ljubljani",
        stranica="https://www.vicos.si/resources/kolektorsdd/",
        licenca="CC BY-NC-SA 4.0",
        citat="Tabernik, D., Šela, S., Skvarč, J. & Skočaj, D. (2019). Segmentation-based deep-learning approach for surface-defect detection. Journal of Intelligent Manufacturing, 31, 759–776.",
        tjedni="14, projektna tema 7",
        url="https://data.vicos.si/datasets/KSDD/KolektorSDD.zip",
        napomena="Nekomercijalna uporaba u nastavi je dopuštena; izvedeni materijali dijele se pod istom licencom.",
    ),
]}


def datoteke_skupa(skup: Skup) -> list[tuple[str, str]]:
    """(ime u zrcalu, izvorna adresa) za svaku datoteku koju dohvat preuzima."""
    if skup.url:
        return [(f"{skup.kljuc}.zip", skup.url)]
    return [(f"{skup.kljuc}__{naziv}", url) for naziv, url in skup.zasebne]


# SHA-256 izvornih datoteka (izračunano 15. 12. 2026. skriptom alati/zrcalo_podataka.py --preuzmi).
KONTROLNI_ZBROJEVI: dict[str, str] = {
    "ccpp.zip": "cc7b2a4977c0a44e8221c91d9a7e5746b3c68186cff7e5c61c70af6432b98c7a",
    "beton.zip": "dad85d14de8aee4e07479daa774e6b569a313715b71a3b92c95a07cf91c2c9a7",
    "ai4i.zip": "f601f14294bcf190f9d720676b7f0aea46a26cde9ab8ebc7b4f8174d9d26b252",
    "celik.zip": "cb8eb9859198b63f053e443513036b401746fa517ef58bd17c846c6741c93919",
    "hidraulika.zip": "24128aad2ee45eea7e6b63ebbd9992cdf25d0483a2cebefbfc13bc69079af1f2",
    "energija.zip": "499441eee27929a4b00417f58fd8c63c9cc14b8a71520cd0dd27fcb626738351",
    "plinska_turbina.zip": "55fdb1acc25f05bd9c77aac285c424e9154ffb0dbf1bbadb56b69a1142231295",
    "fashion_mnist__train-images-idx3-ubyte.gz": "3aede38d61863908ad78613f6a32ed271626dd12800ba2636569512369268a84",
    "fashion_mnist__train-labels-idx1-ubyte.gz": "a04f17134ac03560a47e3764e11b92fc97de4d1bfaf8ba1a3aa29af54cc90845",
    "fashion_mnist__t10k-images-idx3-ubyte.gz": "346e55b948d973a97e58d2351dde16a484bd415d4595297633bb08f03db6a073",
    "fashion_mnist__t10k-labels-idx1-ubyte.gz": "67da17c76eaffca5446c3361aaab5c3cd6d1c2608764d35dfb1850b086bf8dd5",
    "cwru__97.mat": "16bf48babcf1c7ac224bc1a81cd9eafdb27e42d5cf559761907e067e8eeadf3c",
    "cwru__98.mat": "37e6612c05e65c415dcfa2ab27a3fda648a5863160fa898b884a14743044e045",
    "cwru__99.mat": "4b97e6b5361f45efb6951dc3b1aebcdb3b89cb69d0f96d6f5c297dd9f45eee75",
    "cwru__100.mat": "88a5990cb541320e91505a1d72139e1993500ffe6e292a451011667f4138ca78",
    "cwru__105.mat": "f80b0ea04fd06b372a0eaec7c056543ea37e4bb4727a5b173d2a5bacd2aa9cab",
    "cwru__118.mat": "b00628f8dd8d1d930af77fa465d1e5cdb385fe259489053f91f3680bda7f640e",
    "cwru__130.mat": "35a095307d0971477049b343a1b5981dde465a58fb7f233ad89b035068c1717d",
    "cwru__209.mat": "9f723d6d9d2eba714c6dc50f99321dffa73d8b1e4d3605675b2c2251511eff80",
    "cwru__222.mat": "fcc0ee740fa123b1f4683f555458891719efb2857afd9fdee63e8fde0ed14469",
    "cwru__234.mat": "ebcbdb96612e8085bbdbf81f0e5e8e8a8d1a693d1ec559c4894f7792771aa9b2",
    "kolektor.zip": "65dc621693418585de9c4467d1340ea7958a6181816f0dc2883a1e8b61f9d4dc",
}
