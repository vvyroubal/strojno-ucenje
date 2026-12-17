# Teme projektnog zadatka

Odaberite jednu od deset tema. Teme 1–9 imaju zadane javne podatke koji se preuzimaju skriptom iz paketa kolegija; tema 10 je vlastita tema uz odobrenje nastavnika.

Za svaku temu navedeni su inženjerski kontekst, podaci, zadatak, **minimalni zahtjevi** (bez njih projekt ne može dobiti prolazne bodove iz pripadnih kriterija [rubrike](rubrika.md)), prijedlozi **za odličnu ocjenu** i **zamke** koje su se pokazale najčešćima. Prijedlozi za odličnu ocjenu nisu obavezni popis: dovoljno je jedan ili dva provesti temeljito.

Podaci se preuzimaju jednom naredbom iz korijena repozitorija (funkcije `ucitaj_*` to rade i same, ali za teme 1 i 9, koje takve funkcije nemaju, skriptu treba pokrenuti prije učitavanja):

```bash
python podaci/skripte/dohvati.py plinska_turbina energija   # ili bez argumenata: svi skupovi
```

Sirovi podaci nalaze se u mapi `podaci/sirovi/<ključ>/`; put do nje daje `from strojno_ucenje import PODACI`. Izvori, licence i citati svih skupova su u [dodatku E](../book/dodaci/e-podaci.md).

## Zajednički minimalni zahtjevi za sve teme

- jasno definiran cilj, vrsta problema i metrika, uz obrazloženje zašto je metrika primjerena;
- eksploratorna analiza (razdioba cilja, nedostajuće i stršeće vrijednosti, odnosi značajki i cilja);
- podjela na skup za učenje i testni skup **prije** bilo kakve pripreme koja uči iz podataka; priprema unutar `Pipeline`;
- jednostavni osnovni model (`DummyRegressor`, `DummyClassifier`, pravilo ili linearni model);
- **barem tri vrste modela**, s pretraživanjem hiperparametara unakrsnom validacijom na skupu za učenje;
- testni skup korišten **jednom**, za konačnu procjenu odabranog modela;
- izvještaj o modelu prema [predlošku](predlozak-izvjestaja.md).

## Pregled tema

| Tema | Podaci | Vrsta problema | Glavna zamka |
|---|---|---|---|
| 1. Emisije CO i NOx plinske turbine | `plinska_turbina` | regresija | podjela po godinama |
| 2. Vrsta kvara ležaja iz vibracija | `cwru` | višerazredna klasifikacija | prozori iste snimke u učenju i testu |
| 3. Kvar stroja uz cijenu pogreške | `ai4i` | binarna klasifikacija, neuravnoteženi razredi | stupci `kvar_*` |
| 4. Greške čeličnih ploča | `celik` | višerazredna klasifikacija | točnost kod neuravnoteženih razreda |
| 5. Stanje hidrauličkog sustava | `hidraulika` | klasifikacija (više ciljeva) | izbor ciljeva i curenje kroz druge ciljeve |
| 6. Tlačna čvrstoća betona | `beton` | regresija | ista mješavina u učenju i testu |
| 7. Vizualna kontrola površina | `kolektor` | klasifikacija slika, prijenosno učenje | dijelovi istog komutatora u učenju i testu |
| 8. Rano otkrivanje kvara ležaja | `cwru` | detekcija anomalija | prag biran na testnim kvarovima |
| 9. Potrošnja energije zgrade | `energija` | regresija (dva cilja) | drugi cilj kao značajka |
| 10. Vlastita tema | po odobrenju | po dogovoru | — |

---

## Tema 1. Predviđanje emisija CO i NOx plinske turbine

**Inženjerski kontekst.** Emisije ugljikova monoksida (CO) i dušikovih oksida (NOx) iz plinskih turbina ograničene su propisima i mjere se sustavom za kontinuirano praćenje emisija (CEMS). Analizatori su skupi, traže redovito umjeravanje i povremeno ispadaju. Prediktivni sustav praćenja emisija (PEMS) procjenjuje emisije iz procesnih veličina koje se ionako mjere i služi kao zamjena ili provjera analizatora.

**Podaci.** *Gas Turbine CO and NOx Emission Data Set* (Kaya, Tüfekci i Uzun, 2019), UCI ML Repository, licenca **CC BY 4.0**. Ključ u katalogu: `plinska_turbina`. Sadrži 36 733 satna prosjeka mjerenja plinske turbine u Turskoj od 2011. do 2015., po jednu CSV datoteku za svaku godinu (`podaci/sirovi/plinska_turbina/gt_2011.csv` … `gt_2015.csv`). Nedostajućih vrijednosti nema.

| Stupac | Značenje | Raspon |
|---|---|---|
| `AT` | temperatura okoline [°C] | −6,2 do 37,1 |
| `AP` | tlak okoline [mbar] | 986 do 1037 |
| `AH` | relativna vlažnost okoline [%] | 24 do 100 |
| `AFDP` | pad tlaka na filtru zraka [mbar] | 2,1 do 7,6 |
| `GTEP` | tlak ispuha turbine [mbar] | 17,7 do 40,7 |
| `TIT` | temperatura na ulazu u turbinu [°C] | 1001 do 1101 |
| `TAT` | temperatura iza turbine [°C] | 511 do 551 |
| `TEY` | proizvedena energija turbine [MWh] | 100 do 180 |
| `CDP` | tlak na izlazu kompresora [mbar] | 9,9 do 15,2 |
| `CO` | emisija CO [mg/m³] (cilj) | 0 do 44,1, medijan 1,7 |
| `NOX` | emisija NOx [mg/m³] (cilj) | 25,9 do 119,9 |

Za ovaj skup nema funkcije `ucitaj_*`; najprije ga preuzmite naredbom `python podaci/skripte/dohvati.py plinska_turbina`, a zatim ga učitajte pandasom i dodajte stupac s godinom:

```python
import pandas as pd
from strojno_ucenje import PODACI

dijelovi = []
for godina in range(2011, 2016):
    tablica = pd.read_csv(PODACI / "plinska_turbina" / f"gt_{godina}.csv")
    tablica["godina"] = godina
    dijelovi.append(tablica)
podaci = pd.concat(dijelovi, ignore_index=True)
```

**Zadatak.** Izgradite model koji iz devet procesnih veličina i uvjeta okoline predviđa emisiju NOx, CO ili obje (regresija). Odlučite i obrazložite koji ćete cilj modelirati kao glavni.

**Minimalni zahtjevi.** Zajednički zahtjevi; podjela po godinama kao u izvornom radu: učenje na 2011.–2013. (unutar toga validacija, npr. 2011.–2012. za učenje i 2013. za validaciju ili `GroupKFold` po godinama), test na 2014.–2015.; metrike MAE i RMSE u mg/m³ i *R*²; usporedba s osnovnim modelom (srednja vrijednost i linearna regresija).

**Za odličnu ocjenu.** Logaritamska transformacija cilja CO (`TransformedTargetRegressor`) i usporedba s modelom bez nje; analiza pogreške po godinama i po razredima opterećenja (`TEY`); permutacijska važnost i ovisnost emisija o `TIT` i `AT` s fizikalnim tumačenjem; procjena koliko se model „kvari” s vremenom (drift) i prijedlog kada ga ponovno učiti; usporedba s pragom propisane emisije.

**Zamke.**

- Slučajna podjela pomiješa susjedne sate iste godine; rezultat je preoptimističan i ne odgovara uporabi, u kojoj se model naučen na prošlosti primjenjuje na budućnost.
- Kad predviđate CO, ne koristite NOx kao značajku (i obrnuto): oba mjeri isti analizator, pa u trenutku kada PEMS treba zamijeniti analizator ni jedna od njih nije dostupna.
- Razdioba CO je jako asimetrična: nekoliko vrijednosti iznad 20 mg/m³ dominira u RMSE-u. Pogledajte ih prije uklanjanja; to mogu biti pokretanja turbine, a ne pogreške mjerenja.
- Značajke `GTEP`, `CDP`, `TEY` i `TIT` snažno su korelirane; to utječe na tumačenje koeficijenata linearnog modela i važnosti značajki.

**Poglavlja udžbenika:** [2](../book/poglavlja/02-priprema-podataka.md), [3](../book/poglavlja/03-linearna-regresija.md), [4](../book/poglavlja/04-generalizacija.md), [8](../book/poglavlja/08-ansambli.md), [10](../book/poglavlja/10-odabir-modela.md).

---

## Tema 2. Klasifikacija vrste kvara ležaja iz vibracijskog signala

**Inženjerski kontekst.** Kotrljajući ležajevi jedan su od najčešćih uzroka zastoja rotacijskih strojeva. Vibracijska dijagnostika ne pita samo „je li ležaj oštećen”, nego i „što je oštećeno”: unutarnji prsten, vanjski prsten ili kotrljajuće tijelo. O odgovoru ovise hitnost i opseg popravka.

**Podaci.** *CWRU Bearing Data* (Case Western Reserve University Bearing Data Center), ključ `cwru`. Licenca nije izričito navedena; podaci su javno objavljeni za istraživanje i **obavezno se citiraju**. Paket sadrži deset snimki akcelerometra na pogonskoj strani motora (12 kHz, ležaj SKF 6205): ispravan ležaj pri opterećenju 0–3 KS (snimke 97–100, 5–10 s; izvorno uzorkovane s 48 kHz, `ucitaj_cwru` ih preuzorkuje na 12 kHz) i kvarovi unutarnjeg prstena, kuglice i vanjskog prstena promjera 0,007 in (105, 118, 130) i 0,021 in (209, 222, 234) pri 0 KS (po oko 10 s). Popis snimki s oznakama je tablica `SNIMKE_CWRU`, a signal jedne snimke daje funkcija `ucitaj_cwru`:

```python
from strojno_ucenje.podaci import SNIMKE_CWRU, FREKVENCIJA_CWRU, ucitaj_cwru

signal = ucitaj_cwru(105)      # NumPy niz ubrzanja [g], 12 000 uzoraka u sekundi
SNIMKE_CWRU                    # snimka, stanje, promjer_ostecenja_in, opterecenje_hp, brzina_min
```

**Zadatak.** Signal izrežite u prozore, izdvojite značajke u vremenskoj i frekvencijskoj domeni i izgradite klasifikator s četiri razreda (`ispravan`, `unutarnji_prsten`, `vanjski_prsten`, `kuglica`).

**Minimalni zahtjevi.** Zajednički zahtjevi; prozori bez preklapanja (npr. 2048 uzoraka); podjela **po vremenu unutar svake snimke** (npr. prvih 70 % prozora svake snimke za učenje, ostatak za test); metrike: matrica zabune, makro-F1 i odziv po razredima; osnovni model (`DummyClassifier` i plitko stablo na RMS-u i kurtozi).

**Za odličnu ocjenu.** Značajke iz spektra ili ovojnice signala oko karakterističnih frekvencija kvara (u opisu tablice `SNIMKE_CWRU`) i usporedba s vremenskim značajkama; test **generalizacije na drugu veličinu oštećenja** (učenje na 0,007 in, test na 0,021 in) ili na drugo opterećenje; dodatne snimke s izvorne stranice (npr. oštećenja 0,014 in ili kvarovi pri 1–3 KS, učitavanje funkcijom `scipy.io.loadmat`); analiza utjecaja duljine prozora.

**Zamke.**

- Susjedni prozori iste snimke gotovo su jednaki. Slučajna podjela prozora daje točnost blizu 100 % koja ne govori ništa o novom ležaju.
- Za svaki kvar postoji samo jedna snimka po promjeru oštećenja, pa model lako nauči „prepoznati snimku” umjesto kvara. Recite to otvoreno u ograničenjima.
- Ispravnih prozora je gotovo dvostruko više nego prozora svakog kvara; točnost zato nije dobra metrika.
- Snimke ispravnog ležaja na izvornoj stranici uzorkovane su s 48 kHz, a snimke kvarova s 12 kHz. Ako dodatne snimke učitavate sami (`scipy.io.loadmat`), provjerite frekvenciju uzorkovanja i po potrebi preuzorkujte (`scipy.signal.resample_poly`); inače model razlikuje frekvencije uzorkovanja, a ne stanja ležaja.
- Tema se oslanja na primjer dijagnostike ležaja iz poglavlja 8; ponavljanje tog primjera nije dovoljno. Projekt mora odgovoriti na vlastito pitanje (npr. frekvencijske značajke, generalizacija na drugu veličinu oštećenja).
- Preklapajući prozori u učenju i testu (ako ih koristite) dijele uzorke signala.

**Poglavlja udžbenika:** [7](../book/poglavlja/07-stabla-odlucivanja.md), [8](../book/poglavlja/08-ansambli.md) (primjer dijagnostike ležaja), [9](../book/poglavlja/09-svm.md), [10](../book/poglavlja/10-odabir-modela.md), [15](../book/poglavlja/15-anomalije.md) (izdvajanje značajki; odjeljak „Značajke vibracijskog signala” pročitajte unaprijed, jer se poglavlje 15 po rasporedu obrađuje tek nakon predaje).

---

## Tema 3. Predviđanje kvara stroja uz cijenu pogreške

**Inženjerski kontekst.** Kod prediktivnog održavanja dvije pogreške nemaju istu cijenu: propušteni kvar znači neplanirani zastoj i oštećeni obradak, a lažni alarm nepotreban pregled. Dobar model zato nije onaj s najvećom točnošću, nego onaj koji uz zadane troškove daje najmanji očekivani trošak.

**Podaci.** *AI4I 2020 Predictive Maintenance Dataset* (UCI ML Repository), licenca **CC BY 4.0**, ključ `ai4i`. Sintetički skup od 10 000 zapisa rada alatnog stroja, od toga 339 kvarova (3,4 %). Učitava ga `ucitaj_ai4i()`; stupci su razred kvalitete (`kvaliteta`: L, M, H), pet mjernih veličina (`temp_zraka` i `temp_procesa` [K], `brzina_vrtnje` [min⁻¹], `moment` [N·m], `trosenje_alata` [min]), cilj `kvar` i pet stupaca vrste kvara `kvar_*`. Opisi su u rječniku `OPIS_AI4I`.

```python
from strojno_ucenje.podaci import ucitaj_ai4i, OPIS_AI4I

podaci = ucitaj_ai4i()
```

**Zadatak.** Binarna klasifikacija kvara uz zadanu matricu troškova. Pretpostavite (i obrazložite) cijene: npr. propušteni kvar 5000 €, lažni alarm 200 €, ispravno otkriven kvar 500 € (zamjena alata). Odaberite model **i prag odluke** koji minimiziraju očekivani trošak.

**Minimalni zahtjevi.** Zajednički zahtjevi; stratificirana podjela i `StratifiedKFold`; metrike prosječna preciznost (AP), F1, odziv i očekivani trošak na 1000 radnih ciklusa; osnovni modeli „nikad kvar” i „uvijek kvar” s njihovim troškom; prag odabran na skupu za učenje (unakrsnom validacijom ili izdvojenim validacijskim skupom), a ne na testnom skupu.

**Za odličnu ocjenu.** Krivulja očekivanog troška u ovisnosti o pragu i analiza osjetljivosti na omjer cijena (što ako je propušteni kvar 2000 € ili 20 000 €); izvedene značajke s fizikalnim smislom (snaga = moment · kutna brzina, razlika temperatura) i usporedba s modelom bez njih; `class_weight` naspram pomicanja praga; `TunedThresholdClassifierCV` s vlastitom funkcijom troška; analiza koje vrste kvara model propušta.

**Zamke.**

- Stupci `kvar_trosenje`, `kvar_toplina`, `kvar_snaga`, `kvar_preopterecenje` i `kvar_slucajni` opisuju kvar koji se već dogodio. Kao značajke daju gotovo savršen model koji je u uporabi beskoristan; uklonite ih (smijete ih koristiti samo za analizu pogrešaka).
- Točnost 96,6 % postiže i model koji nikada ne javlja kvar.
- Prag odabran na testnom skupu čini konačnu procjenu optimističnom.
- `kvaliteta` je poredana kategorija (L < M < H); kodirajte je svjesno i unutar cjevovoda.

**Poglavlja udžbenika:** [2](../book/poglavlja/02-priprema-podataka.md), [5](../book/poglavlja/05-logisticka-regresija.md), [8](../book/poglavlja/08-ansambli.md), [10](../book/poglavlja/10-odabir-modela.md), [13](../book/poglavlja/13-neuronske-mreze.md) (neobavezno; obrađuje se u 13. tjednu).

---

## Tema 4. Klasifikacija grešaka čeličnih ploča i analiza zabune među razredima

**Inženjerski kontekst.** Na liniji valjanja kamera snima površinu ploča, a sustav izdvaja područja s greškom i opisuje ih geometrijskim i svjetlosnim značajkama. Vrsta greške upućuje na uzrok u procesu (valjci, hlađenje, rukovanje), pa je za inženjera važno ne samo koliko je klasifikator točan, nego i **koje vrste međusobno brka** i zašto.

**Podaci.** *Steel Plates Faults* (Buscema, Terzi i Tastle, 2010), UCI ML Repository, licenca **CC BY 4.0**, ključ `celik`. Sadrži 1941 grešku s 27 značajki (koordinate i opseg greške, površina, svjetlina, vrsta čelika, debljina ploče, indeksi oblika) i cilj `greska` sa sedam razreda: `ostalo` (673), `izbocine` (402), `k_ogrebotina` (391), `z_ogrebotina` (190), `pastry` (158), `mrlje` (72), `oneciscenje` (55). Opisi su u `OPIS_CELIK`, nazivi razreda u `RAZREDI_CELIK`. Izvor ne opisuje fizikalno značenje svih značajki.

```python
from strojno_ucenje.podaci import ucitaj_celik, OPIS_CELIK

podaci = ucitaj_celik()
```

**Zadatak.** Višerazredna klasifikacija vrste greške i analiza matrice zabune.

**Minimalni zahtjevi.** Zajednički zahtjevi; stratificirana podjela i `StratifiedKFold`; metrike makro-F1, preciznost i odziv po razredima, normirana matrica zabune; osnovni model `DummyClassifier` i plitko stablo; tumačenje barem dvaju parova razreda koje model najčešće brka.

**Za odličnu ocjenu.** Usporedba modela sa i bez razreda `ostalo` (koji je skup različitih grešaka) ili hijerarhijski pristup (prvo „poznata greška ili ostalo”); permutacijska važnost po razredima; usporedba modela na svim značajkama i na podskupu s jasnim fizikalnim značenjem (oblik i svjetlina, bez koordinata); krivulje učenja za rijetke razrede (`mrlje`, `oneciscenje`).

**Zamke.**

- Točnost i mikro-prosjek skrivaju loš odziv rijetkih razreda; izvještavajte makro-prosjeke i rezultat po razredima.
- Značajke se razlikuju za nekoliko redova veličine (površina u pikselima i indeksi između 0 i 1); k-NN i SVM bez skaliranja u cjevovodu daju besmislene rezultate.
- Koordinate greške (`x_min`, `y_min` …) opisuju položaj na snimci, a ne samu grešku; ako model ovisi o njima, provjerite je li to fizikalno opravdano.
- Mnoge značajke su gotovo istovjetne (`povrsina`, `log_povrsine`, `sigmoid_povrsine`); važnost se tada dijeli među njima.

**Poglavlja udžbenika:** [5](../book/poglavlja/05-logisticka-regresija.md), [6](../book/poglavlja/06-knn-bayes.md), [7](../book/poglavlja/07-stabla-odlucivanja.md), [9](../book/poglavlja/09-svm.md), [10](../book/poglavlja/10-odabir-modela.md).

---

## Tema 5. Procjena stanja komponenti hidrauličkog sustava

**Inženjerski kontekst.** Hidraulički sustavi kvare se postupno: hladnjak gubi učinkovitost, ventil sve sporije prebacuje, pumpa počinje unutarnje propuštati, akumulator gubi tlak. Iz signala ugrađenih senzora tlaka, protoka, temperature i snage treba procijeniti stanje svake komponente prije nego što sustav otkaže.

**Podaci.** *Condition Monitoring of Hydraulic Systems* (Helwig, Pignanelli i Schütze, 2015), UCI ML Repository, licenca **CC BY 4.0**, ključ `hidraulika`. Sadrži 2205 radnih ciklusa od 60 s sa 17 senzora (tlak PS1–PS6 i snaga motora EPS1 na 100 Hz, protok FS1–FS2 na 10 Hz, temperature TS1–TS4, vibracije VS1 i virtualni senzori CE, CP, SE na 1 Hz). Funkcija `ucitaj_hidrauliku()` vraća `(znacajke, stanje)`: 34 značajke (srednja vrijednost i standardna devijacija svakog senzora u ciklusu) i tablicu stanja s pet stupaca:

| Stupac | Vrijednosti (broj ciklusa) |
|---|---|
| `hladnjak` | 3 blizu otkaza (732), 20 smanjena učinkovitost (732), 100 puna učinkovitost (741) |
| `ventil` | 100 optimalno (1125), 90, 80, 73 blizu otkaza (po 360) |
| `curenje_pumpe` | 0 nema (1221), 1 slabo (492), 2 jako (492) |
| `akumulator` | 130 optimalno (599), 115 (399), 100 (399), 90 blizu otkaza (808) |
| `stabilno` | 1 stabilni uvjeti (1449), 0 nestabilni (756) |

Sirovi signal jednog senzora (oblik: 2205 ciklusa × broj uzoraka) daje `ucitaj_hidrauliku_signal("PS1")`; datoteke su u `podaci/sirovi/hidraulika/` (`PS1.txt` … `SE.txt`, `profile.txt`).

```python
from strojno_ucenje.podaci import ucitaj_hidrauliku, ucitaj_hidrauliku_signal

znacajke, stanje = ucitaj_hidrauliku()
```

**Zadatak.** Klasifikacija stanja barem **dviju** komponenti (npr. ventil i akumulator), uz usporedbu koje se komponente mogu pouzdano dijagnosticirati, a koje ne.

**Minimalni zahtjevi.** Zajednički zahtjevi za svaku odabranu komponentu; stratificirana podjela; metrike makro-F1 i matrica zabune; osnovni model; obrazloženje koji su senzori važni za koju komponentu.

**Za odličnu ocjenu.** Vlastite značajke iz sirovih signala (npr. vrijednosti u pojedinim fazama ciklusa, nagib, spektar) i usporedba s 34 zadane značajke; PCA kao korak cjevovoda i njezin utjecaj na rezultat; procjena stanja kao regresija (npr. tlak akumulatora u bar) naspram klasifikacije; analiza utjecaja nestabilnih ciklusa (`stabilno` = 0) na točnost.

**Zamke.**

- Stanja su u pokusu mijenjana po unaprijed zadanom rasporedu, pa su ciklusi sa sličnim kombinacijama stanja skupljeni u vremenu. Uz slučajnu podjelu susjedni ciklusi završe u učenju i testu; usporedite rezultat s podjelom na blokove uzastopnih ciklusa i komentirajte razliku.
- Stanja drugih komponenti nisu značajke: u uporabi ih ne znate, a koreliraju s ciljem zbog rasporeda pokusa.
- Stanje hladnjaka u cijelom skupu mijenja se samo dvaput (tri uzastopna bloka ciklusa), a akumulatora jedanaest puta (dvanaest blokova). Hladnjak je zato gotovo savršeno odvojiv već po temperaturi, ali dio te razlike može potjecati od vremena snimanja (zagrijavanje, okolina), a ne od stanja komponente. Ne zaključujte iz toga da je zadatak lak za sve komponente.

**Poglavlja udžbenika:** [2](../book/poglavlja/02-priprema-podataka.md), [8](../book/poglavlja/08-ansambli.md), [10](../book/poglavlja/10-odabir-modela.md), [11](../book/poglavlja/11-grupiranje.md), [12](../book/poglavlja/12-pca.md).

---

## Tema 6. Predviđanje tlačne čvrstoće betona i analiza utjecaja sastojaka

**Inženjerski kontekst.** Tlačna čvrstoća betona provjerava se lomom kocki ili valjaka nakon 28 dana. Model koji iz sastava mješavine i starosti predviđa čvrstoću pomaže pri projektiranju mješavine i smanjuje broj probnih mješavina, ali samo ako inženjer razumije koji sastojci i kako utječu na rezultat.

**Podaci.** *Concrete Compressive Strength* (Yeh, 1998), UCI ML Repository, licenca **CC BY 4.0**, ključ `beton`. Sadrži 1030 ispitivanja: sedam sastojaka u kg/m³ (`cement`, `zgura`, `leteci_pepeo`, `voda`, `superplastifikator`, `krupni_agregat`, `sitni_agregat`), `starost` u danima (14 vrijednosti od 1 do 365) i cilj `cvrstoca` [MPa]. Ima samo 428 različitih mješavina: ista mješavina ispitana je u više starosti, a 25 redaka su potpuni duplikati. Opisi su u `OPIS_BETON`.

```python
from strojno_ucenje.podaci import ucitaj_beton, OPIS_BETON

podaci = ucitaj_beton()
```

**Zadatak.** Regresija tlačne čvrstoće i analiza utjecaja sastojaka i starosti.

**Minimalni zahtjevi.** Zajednički zahtjevi; podjela **po mješavinama** (`GroupShuffleSplit` i `GroupKFold`, grupa = jedinstvena kombinacija sedam sastojaka); metrike MAE i RMSE u MPa i *R*²; osnovni model (srednja vrijednost i linearna regresija); graf reziduala; tumačenje utjecaja barem triju sastojaka.

**Za odličnu ocjenu.** Izvedene značajke s inženjerskim smislom (vodocementni omjer, omjer vode i veziva, udio dodataka) i usporedba s modelom bez njih; logaritam starosti; grafovi djelomične ovisnosti (`PartialDependenceDisplay`) i usporedba s poznatim pravilima (Abramsov zakon); procjena pogreške posebno za starost od 28 dana; usporedba slučajne podjele i podjele po mješavinama.

**Zamke.**

- Uz slučajnu podjelu ista mješavina u različitim starostima završi i u učenju i u testu, pa model „pamti” mješavinu. Procjena je preoptimistična za novu mješavinu, a upravo to je primjena.
- Duplikate uklonite ili ih zadržite u istoj grupi, nikako u oba skupa.
- Mnogo mješavina ima nula zgure, letećeg pepela ili superplastifikatora; to su stvarne nule, a ne nedostajuće vrijednosti.
- Važnost značajke nije uzročni utjecaj: sastojci su međusobno vezani (zbroj masa po m³ je približno stalan).

**Poglavlja udžbenika:** [3](../book/poglavlja/03-linearna-regresija.md), [4](../book/poglavlja/04-generalizacija.md), [7](../book/poglavlja/07-stabla-odlucivanja.md), [8](../book/poglavlja/08-ansambli.md), [10](../book/poglavlja/10-odabir-modela.md).

---

## Tema 7. Vizualna kontrola kvalitete površina prijenosnim učenjem

**Inženjerski kontekst.** Elektrokomutatori se nakon proizvodnje vizualno pregledavaju zbog pukotina na površini. Ljudski pregled je spor i zamoran, a slika s greškom je malo. Prijenosno učenje omogućuje da se mreža naučena na milijunu fotografija prilagodi i na nekoliko desetaka primjera industrijske greške.

**Podaci.** *Kolektor Surface-Defect Dataset* (Tabernik i sur., 2019), ViCoS, Univerza v Ljubljani, licenca **CC BY-NC-SA 4.0** (nekomercijalna uporaba; izvedeni materijali pod istom licencom), ključ `kolektor`. Sadrži 399 sivih slika površine 50 komutatora (po 8 dijelova, 7 za `kos21`), od kojih 52 imaju pukotinu. Sirove slike i maske greške su u `podaci/sirovi/kolektor/kosNN/` (`PartN.jpg`, `PartN_label.bmp`). Funkcija `ucitaj_kolektor()` vraća `(X, y, grupe)`: slike smanjene na 256 × 96 piksela, oznaku greške (1 = pukotina) i broj komutatora.

```python
from strojno_ucenje.podaci import ucitaj_kolektor

X, y, grupe = ucitaj_kolektor(visina=256, sirina=96)
```

**Zadatak.** Binarna klasifikacija slika (pukotina da ili ne) i izbor praga odluke za primjenu na liniji.

**Minimalni zahtjevi.** Zajednički zahtjevi, pri čemu se kao tri vrste modela mogu uzeti npr. klasični model na ručno izdvojenim značajkama slike, mala CNN učena od početka i prijenosno učenje (MobileNetV2 kao izdvajač značajki); podjela **po komutatorima** (`GroupShuffleSplit`, `StratifiedGroupKFold`); metrike prosječna preciznost, odziv i broj lažnih alarma uz odabrani prag; osnovni model `DummyClassifier`.

**Za odličnu ocjenu.** Unakrsna validacija po komutatorima umjesto jedne podjele (rasipanje rezultata kod 52 pozitivna primjera je veliko); povećanje skupa podataka (*data augmentation*) i fino podešavanje; utjecaj razlučivosti slike; prikaz pogrešno razvrstanih slika s tumačenjem; prag odabran za zadani najveći dopušteni udio propuštenih pukotina.

**Zamke.**

- Dijelovi istog komutatora međusobno su slični. Slučajna podjela slika daje preoptimističan rezultat; dijelite po komutatorima.
- Samo 13 % slika ima grešku; točnost i ROC AUC mogu zavarati, prosječna preciznost i odziv su informativniji.
- Normalizacija i povećanje skupa uče se ili primjenjuju samo na skupu za učenje; testne slike ne povećavate.
- Prvo pokretanje MobileNetV2 preuzima težine (oko 9 MB) s interneta; provjerite to prije predaje.
- Učenje neuronskih mreža na procesoru je sporo; ograničite broj epoha i razlučivost i navedite vrijeme učenja.

**Poglavlja udžbenika:** [10](../book/poglavlja/10-odabir-modela.md), [13](../book/poglavlja/13-neuronske-mreze.md), [14](../book/poglavlja/14-cnn.md) (primjer na skupu KolektorSDD).

**Raspored.** Tema se oslanja na poglavlja 13 i 14, koja se po rasporedu obrađuju u 13. i 14. tjednu, a projekt se predaje u 14. tjednu. Ako odaberete ovu temu, pročitajte oba poglavlja i riješite vježbe 13 i 14 unaprijed, odmah nakon odabira teme.

---

## Tema 8. Rano otkrivanje kvara ležaja detekcijom anomalija

**Inženjerski kontekst.** Kod novog stroja nema snimki kvarova, ali ima mnogo snimki ispravnog rada. Detektor anomalija uči samo „kako izgleda normalno” i diže alarm kad se vibracije od toga udalje. Cijena lažnog alarma (nepotrebno zaustavljanje) i propuštenog kvara (lom ležaja) određuje prag.

**Podaci.** *CWRU Bearing Data*, ključ `cwru`, isti kao u temi 2 (licenca nije izričito navedena; obavezno citiranje). Za učenje detektora na raspolaganju su četiri snimke ispravnog ležaja pri opterećenju 0–3 KS (97–100), a šest snimki s kvarom (105, 118, 130, 209, 222, 234) služi **samo za vrednovanje**.

```python
from strojno_ucenje.podaci import SNIMKE_CWRU, FREKVENCIJA_CWRU, ucitaj_cwru

ispravne = SNIMKE_CWRU[SNIMKE_CWRU["stanje"] == "ispravan"]
signal = ucitaj_cwru(97)
```

**Zadatak.** Izgradite detektor anomalija naučen samo na ispravnom radu i odaberite prag i pravilo potvrde alarma.

**Minimalni zahtjevi.** Zajednički zahtjevi, pri čemu su tri vrste modela npr. statističko pravilo (3*σ* ili Mahalanobisova udaljenost), Isolation Forest i autoenkoder ili One-Class SVM; podjela **po snimkama** (učenje na dijelu ispravnih snimki, test na preostalim ispravnim snimkama i svim snimkama s kvarom) ili po vremenu; metrike stopa lažnih alarma i stopa otkrivanja; prag određen **samo iz ispravnih podataka za učenje** (npr. percentil).

**Za odličnu ocjenu.** Ispitivanje generalizacije na neviđeno opterećenje (učenje na 0 i 1 KS, test na 2 i 3 KS i obrnuto) i objašnjenje razlike; pravilo potvrde alarma (npr. *k* od *n* uzastopnih prozora) i procjena vremena do otkrivanja; usporedba značajki u vremenskoj i frekvencijskoj domeni; dodatne snimke s izvorne stranice (npr. kvarovi promjera 0,014 in ili kvarovi pri 1–3 KS) uz `scipy.io.loadmat`; procjena očekivanog troška uz pretpostavljene cijene.

**Zamke.**

- Prag odabran tako da „najbolje razdvaja” testne kvarove znači da ste kvarove koristili za učenje; to više nije detekcija anomalija.
- Skaler i detektor uče se samo na ispravnim prozorima iz skupa za učenje.
- Slučajna podjela prozora ispravnih snimki daje nerealno malo lažnih alarma.
- Svi kvarovi u paketu snimljeni su pri 0 KS; rezultat otkrivanja zato ne govori ništa o drugim opterećenjima. Navedite to u ograničenjima.
- Ova tema se oslanja na primjer iz poglavlja 15; ponavljanje tog primjera nije dovoljno. Projekt mora odgovoriti na vlastito pitanje (npr. generalizacija, pravilo potvrde, cijena pogreške).

**Poglavlja udžbenika:** [8](../book/poglavlja/08-ansambli.md), [10](../book/poglavlja/10-odabir-modela.md), [12](../book/poglavlja/12-pca.md), [13](../book/poglavlja/13-neuronske-mreze.md), [15](../book/poglavlja/15-anomalije.md).

**Raspored.** Tema se oslanja na poglavlje 15, koje se po rasporedu obrađuje u 15. tjednu, nakon predaje projekta, te na poglavlje 13 (Keras i učenje mreže, potrebni za autoenkoder). Ako odaberete ovu temu, poglavlje 15 i vježbu 15 pročitajte i riješite unaprijed, odmah nakon odabira teme.

---

## Tema 9. Predviđanje potrošnje energije zgrade

**Inženjerski kontekst.** U ranoj fazi projektiranja zgrade arhitekt i inženjer strojarskih instalacija uspoređuju desetke varijanti oblika i ostakljenja. Detaljna energetska simulacija svake varijante traje dugo; zamjenski model (*surrogate model*) naučen na simulacijama daje procjenu toplinskog i rashladnog opterećenja u djeliću sekunde.

**Podaci.** *Energy Efficiency* (Tsanas i Xifara, 2012), UCI ML Repository, licenca **CC BY 4.0**, ključ `energija`. Sadrži 768 simuliranih stambenih zgrada (program Ecotect): 12 oblika zgrade, svaki u 4 orijentacije i s 16 kombinacija ostakljenja. Datoteka je `podaci/sirovi/energija/ENB2012_data.xlsx`:

| Stupac | Značenje | Vrijednosti |
|---|---|---|
| `X1` | relativna kompaktnost | 0,62 do 0,98 (12 vrijednosti) |
| `X2` | površina oplošja [m²] | 514,5 do 808,5 |
| `X3` | površina zidova [m²] | 245 do 416,5 |
| `X4` | površina krova [m²] | 110,25 do 220,5 |
| `X5` | ukupna visina [m] | 3,5 ili 7 |
| `X6` | orijentacija (četiri strane svijeta, kodirane brojevima) | 2 do 5 |
| `X7` | udio ostakljenja u površini poda | 0; 0,10; 0,25; 0,40 |
| `X8` | raspodjela ostakljenja po pročeljima | 0 do 5 (kategorija) |
| `Y1` | toplinsko opterećenje [kWh/m²] (cilj) | 6,0 do 43,1 |
| `Y2` | rashladno opterećenje [kWh/m²] (cilj) | 10,9 do 48,0 |

Za ovaj skup nema funkcije `ucitaj_*`; najprije ga preuzmite naredbom `python podaci/skripte/dohvati.py energija`, a zatim ga učitajte pandasom (čitač `calamine` je već instaliran) i preimenujte stupce:

```python
import pandas as pd
from strojno_ucenje import PODACI

podaci = pd.read_excel(PODACI / "energija" / "ENB2012_data.xlsx", engine="calamine")
podaci.columns = ["kompaktnost", "povrsina_oplosja", "povrsina_zidova", "povrsina_krova",
                  "visina", "orijentacija", "udio_ostakljenja", "raspodjela_ostakljenja",
                  "toplinsko", "rashladno"]
```

**Zadatak.** Regresija toplinskog i rashladnog opterećenja (dva odvojena modela ili jedan model s dva izlaza, uz obrazloženje).

**Minimalni zahtjevi.** Zajednički zahtjevi za oba cilja; metrike MAE i RMSE u kWh/m² i *R*²; osnovni model (srednja vrijednost i linearna regresija); testni skup i unakrsna validacija **po oblicima zgrade** (`GroupShuffleSplit`, npr. 2–3 oblika za test, i `GroupKFold`; grupa = jedinstvena kombinacija `X1`–`X5`), jer model treba procijeniti zgradu novog oblika (vidi zamke); tumačenje utjecaja oblika i ostakljenja.

**Za odličnu ocjenu.** Usporedba sa slučajnom podjelom i rasprava što svaka od njih mjeri; kodiranje `X6` i `X8` kao kategorija naspram brojeva; grafovi djelomične ovisnosti s fizikalnim tumačenjem (zašto kompaktnija zgrada troši manje); procjena je li za ovaj zadatak ansambl uopće potreban ili je dovoljan jednostavniji model.

**Zamke.**

- `Y1` i `Y2` su jako korelirani (*r* = 0,98). Kad predviđate jedan, drugi **nije** značajka: oba su izlaz iste simulacije.
- Ima samo 12 oblika zgrade, a `X1`–`X5` su potpuno određeni oblikom. Slučajna podjela provjerava „novu orijentaciju i ostakljenje poznatog oblika”, a ne novu zgradu.
- `X6` i `X8` su oznake kategorija; „orijentacija 4” nije dvostruko veća od „orijentacije 2”.
- Podaci su simulirani; model ne može biti bolji od simulacije i ne vrijedi za oblike i klimu izvan raspona skupa.

**Poglavlja udžbenika:** [2](../book/poglavlja/02-priprema-podataka.md), [3](../book/poglavlja/03-linearna-regresija.md), [4](../book/poglavlja/04-generalizacija.md), [8](../book/poglavlja/08-ansambli.md), [10](../book/poglavlja/10-odabir-modela.md).

---

## Tema 10. Vlastita tema s javnim podacima

Možete predložiti vlastiti problem, npr. iz stručne prakse, završnog rada ili poduzeća u kojem radite. Prijedlog (najviše jedna stranica) predajete **najkasnije na vježbama 11. tjedna**; nastavnik ga odobrava, traži dopunu ili odbija do kraja 11. tjedna. Bez odobrenja birate jednu od tema 1–9.

**Prijedlog sadrži:** naslov; inženjerski problem i odluku koju model podržava; izvor podataka s poveznicom i licencom; broj primjera i značajki te opis cilja; vrstu problema i predloženu metriku; moguće izvore curenja podataka i predloženi način podjele; tri predviđena modela.

**Kriteriji za odobrenje.**

| Kriterij | Zahtjev |
|---|---|
| Inženjerski problem | problem iz mehatronike, automatizacije, strojarstva, energetike, proizvodnje, održavanja, materijala ili srodnog područja; jasna odluka koju model podržava |
| Javni podaci | podaci su javno dostupni (ili ih nastavnik može dobiti) i smiju se koristiti u nastavi; licenca ili uvjeti uporabe su navedeni |
| Povjerljivost | podaci iz poduzeća samo uz pisano dopuštenje i bez povjerljivih podataka; po potrebi anonimizirani |
| Opseg | barem oko 300 primjera i nekoliko značajki; zadatak se može riješiti na prijenosnom računalu u razumnom vremenu |
| Nadzirano učenje ili detekcija anomalija | postoji cilj (ili oznake za vrednovanje detektora) na kojem se može pošteno usporediti barem tri vrste modela |
| Usporedivost s rubrikom | mogu se ispuniti svi kriteriji rubrike; tema nije ponavljanje primjera iz udžbenika ili vježbi |
| Izvedivost | podaci su već preuzeti i otvoreni u Pythonu prije predaje prijedloga |

Dobri izvori javnih podataka: UCI Machine Learning Repository, NASA i PHM Society (prognostika), Zenodo, Kaggle (pazite na licencu i porijeklo podataka), otvoreni podaci operatora prijenosnog sustava i proizvođača opreme.

**Poglavlja udžbenika:** [1](../book/poglavlja/01-uvod.md) (proces strojnog učenja), [10](../book/poglavlja/10-odabir-modela.md), [F](../book/dodaci/f-pregled-metoda.md#kontrolna-lista-projekta) (kontrolna lista projekta).
