# Predložak izvještaja o modelu

Izvještaj ima **4–6 stranica** (A4, font 11 pt, jednostruki prored; bez naslovne stranice, literature i priloga) i predaje se u PDF-u. Osam odjeljaka istovjetno je predlošku iz [poglavlja 10](../book/poglavlja/10-odabir-modela.md#izvještaj-o-modelu); ovdje su dodane upute što u koji odjeljak ide i okvirni opseg. Pišite tako da drugi inženjer može iz izvještaja i bilježnice **provjeriti i ponoviti** vaš odabir.

Izvještaj možete pisati u bilo kojem programu (Word, LibreOffice, Typst, LaTeX, Markdown s izvozom u PDF). Pravila:

- svi brojevi su iz izvršene bilježnice i podudaraju se s njezinim ispisima;
- decimalni zarez u tekstu (0,85), mjerne jedinice prema SI, s razmakom (25 °C);
- svaka tablica i slika ima broj, naslov i u tekstu se na nju poziva; grafovi imaju oznake osi s jedinicama;
- pojmove pišite hrvatski, uz engleski naziv u zagradi pri prvom spominjanju, kao u udžbeniku.

## Zaglavlje (nije dio opsega)

- naslov projekta i broj teme;
- ime i prezime, JMBAG; u paru oba člana i **tablica zaduženja** (tko je radio koji dio i pisao koji odjeljak);
- datum predaje i naziv datoteke bilježnice.

## 1. Problem i cilj (≈ 0,5 stranice)

Inženjerski problem, što model predviđa, kako će se predviđanje koristiti, cijena pogrešaka.

- Opišite stroj, proces ili proizvod i odluku koju model podržava (tko je donosi i kada).
- Navedite cilj (što se predviđa i u kojim jedinicama) i vrstu problema (regresija, binarna ili višerazredna klasifikacija, detekcija anomalija).
- Procijenite cijenu pogrešaka: koja je pogreška skuplja i otprilike koliko (npr. propušteni kvar prema lažnom alarmu). Iz toga izvedite izbor metrike.
- Navedite što bi u praksi značilo „dovoljno dobro” (npr. pogreška manja od 2 MPa, najviše jedan lažni alarm tjedno).

## 2. Podaci (≈ 0,5–0,75 stranice)

Izvor, broj primjera i značajki, razdioba cilja, uklonjene značajke (curenje!), podjela na skupove.

- Izvor s citatom i licencom (prema [dodatku E](../book/dodaci/e-podaci.md)); kako su podaci nastali (mjerenje, simulacija, pokus).
- Broj primjera i značajki; tablica značajki s jedinicama (ako ih je mnogo, sažeto po skupinama).
- Razdioba cilja (graf ili tablica); za klasifikaciju broj primjera po razredima.
- Uklonjene značajke i razlog: posebno značajke koje odaju cilj ili u uporabi nisu dostupne.
- Podjela na skup za učenje i testni skup: omjer, stratifikacija, grupe ili vrijeme i **zašto** baš tako.

## 3. Priprema (≈ 0,5 stranice)

Nedostajuće i stršeće vrijednosti, skaliranje, kodiranje, izvedene značajke; sve unutar cjevovoda.

- Glavni nalazi eksploratorne analize koji su utjecali na pripremu (jedan ili dva grafa).
- Postupanje s nedostajućim i stršećim vrijednostima, uz inženjersku provjeru (pogreška mjerenja ili stvarno stanje?).
- Skaliranje, kodiranje kategorija, transformacije cilja, izvedene značajke s fizikalnim smislom.
- Shema cjevovoda (npr. `ColumnTransformer` → `StandardScaler` → model). Napišite izričito da se priprema uči samo na skupu za učenje.

## 4. Osnovni model (≈ 0,25 stranice)

Najjednostavnije rješenje i njegov rezultat.

- Opišite osnovni model (`DummyRegressor`, `DummyClassifier`, jednostavno pravilo, linearni model na jednoj ili dvije značajke) i zašto je to razumna donja granica.
- Navedite njegov rezultat iz unakrsne validacije na skupu za učenje (prosjek i standardna devijacija). Svi ostali rezultati uspoređuju se s ovim.

## 5. Kandidati i odabir (≈ 1–1,5 stranica)

Barem tri vrste modela, mreže hiperparametara, metrika i način validacije, tablica i dijagram pravokutnika.

- Za svaki kandidat: zašto je uvršten (što očekujete s obzirom na podatke) i koja je mreža hiperparametara pretraživana.
- Metrika (`scoring`) i način validacije: vrsta unakrsne validacije, broj preklopa, grupe, sjeme; po mogućnosti ugniježđena unakrsna validacija.
- **Tablica** s prosjekom i standardnom devijacijom metrike po preklopima za sve kandidate i osnovni model, po potrebi i vrijeme učenja.
- **Dijagram pravokutnika** rezultata po preklopima za sve kandidate.
- Kratki komentar: koje su razlike veće od rasipanja, a koje nisu.

## 6. Odabrani model (≈ 0,5 stranice)

Obrazloženje izbora prema kriterijima iz prethodnog odjeljka, konačni hiperparametri.

- Obrazložite izbor prema rezultatu **i** prema rasipanju, interpretabilnosti, brzini, cijeni pogreške i jednostavnosti održavanja. Ako su dva modela jednako dobra, recite to i objasnite po čemu ste odlučili.
- Navedite konačne hiperparametre i, ako postoji, prag odluke te kako je odabran (na skupu za učenje, nikako na testnom).
- Primjer odjeljka 6 nalazi se u [poglavlju 10](../book/poglavlja/10-odabir-modela.md#izvještaj-o-modelu).

## 7. Konačna procjena (≈ 0,5–0,75 stranice)

Rezultat na testnom skupu (jednom), matrica zabune ili graf reziduala, usporedba s procjenom iz validacije.

- Rezultat odabranog modela na testnom skupu, izračunat **jednom**, i rezultat osnovnog modela na istom skupu.
- Za klasifikaciju matrica zabune (u brojevima primjera) i metrike po razredima; za regresiju graf predviđeno–stvarno ili graf reziduala.
- Usporedba s procjenom iz unakrsne validacije: je li testni rezultat unutar očekivanog rasipanja? Ako nije, zašto?
- Ako ste nakon pogleda na testni skup išta mijenjali, recite to; procjena tada više nije nepristrana.

## 8. Tumačenje i ograničenja (≈ 0,75–1 stranica)

Važnost značajki, inženjerski zaključak, kada model ne treba koristiti, prijedlozi poboljšanja.

- Važnost značajki (npr. permutacijska važnost na testnom skupu) i fizikalno tumačenje: slaže li se s poznavanjem procesa?
- Analiza pogrešaka: u kojim uvjetima ili za koje razrede model griješi.
- **Inženjerski zaključak**: rezultat preveden u odluku (npr. „uz prag 0,3 model na 1000 ciklusa otkriva oko 25 od 34 kvara uz 6 lažnih alarma, što uz pretpostavljene cijene smanjuje trošak za …”). Odgovara li to kriteriju „dovoljno dobro” iz odjeljka 1?
- Kada model **ne treba koristiti**: rasponi izvan podataka za učenje, drugi strojevi, uvjeti, materijali.
- Ograničenja podataka i postupka te dva ili tri konkretna prijedloga poboljšanja.

## Literatura i izjava o uporabi alata (nije dio opsega)

- Literatura prema APA stilu: skup podataka, udžbenik kolegija, članci, dokumentacija.
- **Izjava o uporabi alata umjetne inteligencije**: koji alat ste koristili i za što, ili izjava da ih niste koristili (vidi [upute](README.md#uporaba-alata-umjetne-inteligencije)).

## Kontrolna lista prije predaje

- [ ] Bilježnica se nakon *Restart Kernel and Run All* izvršava bez pogreške i daje iste brojeve kao izvještaj.
- [ ] Sva priprema koja uči iz podataka je u cjevovodu; podjela odgovara primjeni.
- [ ] Postoje osnovni model i barem tri vrste modela uspoređene unakrsnom validacijom.
- [ ] Testni skup korišten je jednom.
- [ ] Zaključak je inženjerski i navedena su ograničenja.
- [ ] Izvještaj ima 4–6 stranica, osam odjeljaka, zaglavlje, literaturu i izjavu o uporabi alata.
