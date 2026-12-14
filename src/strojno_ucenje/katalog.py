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

    @property
    def nacin(self) -> str:
        """Način preuzimanja za ispis u popisu i dodatku E."""
        if self.url or self.zasebne:
            return "automatski"
        if "keras.datasets" in self.izvor:
            return "keras.datasets"
        return "ručno"


UCI = "UCI Machine Learning Repository"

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
        tjedni="3, 4, 9",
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
        napomena="Zamjena za NASA C-MAPSS (S3 vraća 403): satna mjerenja plinske turbine 2011.–2015. i emisije CO i NOx.",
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
        napomena="Preuzima se s istog mjesta kao keras.datasets.fashion_mnist. Koristi se umjesto MNIST-a jer je licenca (MIT) jasno navedena.",
    ),
    Skup(
        kljuc="cwru",
        naziv="CWRU Bearing Data",
        izvor="Case Western Reserve University Bearing Data Center",
        stranica="https://engineering.case.edu/bearingdatacenter",
        licenca="nije izričito navedena (javno dostupno)",
        citat="Case Western Reserve University Bearing Data Center. Seeded Fault Test Data. https://engineering.case.edu/bearingdatacenter",
        tjedni="8, 15",
        zasebne=tuple((f"{n}.mat", f"https://engineering.case.edu/sites/default/files/{n}.mat")
                      for n in (97, 98, 99, 100, 105, 118, 130, 209, 222, 234)),
        napomena="Odabrane datoteke pogonske strane (12 kHz): ispravan ležaj pri opterećenju 0–3 HP (97–100) i kvarovi unutarnjeg prstena, kuglice i vanjskog prstena promjera 0,007 in (105, 118, 130) i 0,021 in (209, 222, 234) pri 0 HP. Licenca nije izričito navedena; podaci su javno objavljeni za istraživanje i obavezno se citiraju.",
    ),
    Skup(
        kljuc="nasa_ims",
        naziv="IMS Bearing Data Set",
        izvor="NASA Prognostics Data Repository (podatke dao IMS, University of Cincinnati)",
        stranica="https://www.nasa.gov/intelligent-systems-division/discovery-and-systems-health/pcoe/pcoe-data-set-repository/",
        licenca="nije izričito navedena (javno dostupno, obavezno citiranje)",
        citat="Lee, J., Qiu, H., Yu, G., Lin, J. & Rexnord Technical Services (2007). IMS, University of Cincinnati. \"Bearing Data Set\", NASA Prognostics Data Repository, NASA Ames Research Center, Moffett Field, CA",
        tjedni="ne koristi se (u pogl. 15 zamijenjen CWRU skupom)",
        napomena="Poveznica phm-datasets.s3.amazonaws.com/NASA/4.+Bearings.zip 13. 12. 2026. vraća 403 Forbidden, pa je u poglavlju 15 zamijenjen CWRU skupom.",
    ),
    Skup(
        kljuc="nasa_cmapss",
        naziv="Turbofan Engine Degradation Simulation (C-MAPSS)",
        izvor="NASA Prognostics Data Repository",
        stranica="https://www.nasa.gov/intelligent-systems-division/discovery-and-systems-health/pcoe/pcoe-data-set-repository/",
        licenca="nije izričito navedena (javno dostupno, obavezno citiranje)",
        citat="Saxena, A. & Goebel, K. (2008). \"Turbofan Engine Degradation Simulation Data Set\", NASA Prognostics Data Repository, NASA Ames Research Center, Moffett Field, CA",
        tjedni="ne koristi se (projektna tema 1 zamijenjena skupom plinska_turbina)",
        napomena="Poveznica na S3 13. 12. 2026. vraća 403 Forbidden, pa je projektna tema 1 zamijenjena.",
    ),
    Skup(
        kljuc="neu",
        naziv="NEU Surface Defect Database",
        izvor="Northeastern University (Kina)",
        stranica="http://faculty.neu.edu.cn/songkechen/zh_CN/zdylm/263270/list/index.htm",
        licenca="nije utvrđena",
        citat="Song, K. & Yan, Y. (2013). A noise robust method based on completed local binary patterns for hot-rolled steel strip surface defects. Applied Surface Science, 285, 858–864.",
        tjedni="ne koristi se (zamijenjen KolektorSDD skupom)",
        napomena="Licenca nije pronađena na izvornoj stranici. Ako se ne potvrdi dopuštenje za nastavu, koristiti Kolektor SDD.",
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
        napomena="Nekomercijalna uporaba u nastavi je dopuštena; izvedeni materijali dijele se pod istom licencom. Koristi se umjesto NEU skupa, čija licenca nije utvrđena.",
    ),
]}
