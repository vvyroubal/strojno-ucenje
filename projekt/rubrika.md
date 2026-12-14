# Rubrika za ocjenjivanje projektnog zadatka

Projekt nosi **30 bodova**. Ocjenjuje se šest kriterija; za svaki su opisane četiri razine. Bodovi unutar razine dodjeljuju se prema tome koliko rad odgovara opisu. Prvih pet kriterija (24 boda) ocjenjuje se iz bilježnice i izvještaja, a posljednji (6 bodova) na obrani.

## Pregled

| Kriterij | Bodovi | Ishod | Odlično (puni bodovi) |
|---|---|---|---|
| 1. Razumijevanje problema i priprema podataka | 4 | I6 | jasno definiran cilj, eksploratorna analiza, priprema bez curenja podataka |
| 2. Odabir modela i obrazloženje | 7 | I5 | barem 3 modela, obrazložen izbor s obzirom na podatke i zadatak |
| 3. Vrednovanje | 5 | I4 | primjerene metrike, unakrsna validacija, usporedba s jednostavnim osnovnim modelom |
| 4. Interpretacija i inženjerski zaključak | 5 | I6 | rezultati prevedeni u inženjersku odluku, navedena ograničenja |
| 5. Kvaliteta koda i ponovljivost | 3 | I6 | bilježnica se izvršava od početka do kraja, fiksirano sjeme slučajnosti |
| 6. Prezentacija i obrana | 6 | I5, I6 | student samostalno objašnjava svaki korak i odgovara na pitanja |
| **Ukupno** | **30** | | |

**Bodovi po ishodima:** I4 = 5; I5 = 7 + 3 = 10; I6 = 4 + 5 + 3 + 3 = 15. Bodovi za prezentaciju i obranu dijele se 3 + 3 između I5 (obrazloženje odabira modela) i I6 (cjelokupni proces i zaključak).

## Opisne razine

### 1. Razumijevanje problema i priprema podataka (4 boda, I6)

| Razina | Bodovi | Opis |
|---|---|---|
| Odlično | 4 | Cilj, vrsta problema i cijena pogrešaka jasno su definirani u inženjerskim pojmovima. Eksploratorna analiza pokazuje razdiobu cilja, nedostajuće i stršeće vrijednosti i odnose značajki s ciljem, a nalazi su iskorišteni u pripremi. Podjela odgovara primjeni (po vremenu, snimkama, komadima ili grupama gdje treba). Sva priprema koja uči iz podataka je u cjevovodu; značajke koje odaju cilj prepoznate su i uklonjene uz obrazloženje. |
| Dobro | 3 | Cilj i priprema su ispravni, ali eksploratorna analiza je površna ili nalazi nisu povezani s odlukama o pripremi; ili podjela je ispravna, ali nije obrazložena. |
| Dovoljno | 2 | Cilj je naveden, ali bez inženjerskog konteksta; analiza se svodi na `describe()` i nekoliko grafova bez tumačenja; priprema je djelomično izvan cjevovoda, ali bez stvarnog curenja podataka. |
| Nedovoljno | 0–1 | Cilj nije jasan ili postoji curenje podataka (priprema na cijelom skupu, značajke koje odaju cilj, ista snimka, komad ili mješavina u učenju i testu). |

### 2. Odabir modela i obrazloženje (7 bodova, I5)

| Razina | Bodovi | Opis |
|---|---|---|
| Odlično | 6–7 | Barem tri **različite vrste** modela odabrane s razlogom (npr. linearni, stablo ili ansambl, model temeljen na udaljenosti ili jezgri, neuronska mreža). Za svaki je mreža hiperparametara smislena i obrazložena. Konačni izbor obrazložen je prema rezultatu **i** rasipanju, interpretabilnosti, brzini, cijeni pogreške i jednostavnosti održavanja ([poglavlje 10](../book/poglavlja/10-odabir-modela.md)). |
| Dobro | 4–5 | Tri vrste modela s pretraživanjem hiperparametara, ali obrazloženje se oslanja samo na najbolji prosjek ili je mreža hiperparametara proizvoljna. |
| Dovoljno | 2–3 | Tri modela, ali s uglavnom zadanim hiperparametrima ili bez obrazloženja izbora; ili samo dvije vrste modela uz dobro obrazloženje. |
| Nedovoljno | 0–1 | Manje od tri modela ili tri inačice istog modela; izbor nije obrazložen ili je napravljen prema testnom skupu. |

### 3. Vrednovanje (5 bodova, I4)

| Razina | Bodovi | Opis |
|---|---|---|
| Odlično | 5 | Metrika odgovara problemu i cijeni pogrešaka i obrazložena je. Hiperparametri i modeli uspoređeni su unakrsnom validacijom na skupu za učenje, uz prosjek i rasipanje po dijelovima (tablica i dijagram pravokutnika). Svi modeli uspoređeni su s osnovnim modelom. Testni skup korišten je jednom, a rezultat je uspoređen s procjenom iz validacije. |
| Dobro | 4 | Ispravan postupak, ali bez rasipanja po dijelovima ili bez usporedbe testnog rezultata s validacijom; ili metrika je primjerena, ali nije obrazložena. |
| Dovoljno | 2–3 | Jedna podjela na učenje i validaciju umjesto unakrsne validacije; ili osnovni model nedostaje; ili metrika je djelomično neprimjerena (npr. samo točnost uz neuravnotežene razrede, uz još jednu primjerenu metriku). |
| Nedovoljno | 0–1 | Neprimjerena metrika; testni skup korišten za odabir modela ili praga; rezultat na skupu za učenje izvješten kao procjena uspješnosti. |

### 4. Interpretacija i inženjerski zaključak (5 bodova, I6)

| Razina | Bodovi | Opis |
|---|---|---|
| Odlično | 5 | Rezultat je preveden u inženjerske pojmove (npr. broj propuštenih kvarova na 1000 ciklusa, pogreška u MPa prema zahtijevanom razredu betona, trošak). Važnost značajki ili analiza pogrešaka protumačena je fizikalno. Jasno je navedeno kada model ne treba koristiti, koja su ograničenja podataka i što bi se poboljšalo. |
| Dobro | 4 | Zaključak je inženjerski, ali ograničenja su općenita („treba više podataka”) ili tumačenje važnosti nije povezano s fizikom procesa. |
| Dovoljno | 2–3 | Zaključak ponavlja brojeve iz tablice bez prijevoda u odluku; ograničenja su samo nabrojana. |
| Nedovoljno | 0–1 | Nema zaključka ili je u suprotnosti s rezultatima; tvrdnje koje rezultati ne podupiru (npr. uzročnost iz važnosti značajki). |

### 5. Kvaliteta koda i ponovljivost (3 boda, I6)

| Razina | Bodovi | Opis |
|---|---|---|
| Odlično | 3 | Bilježnica se nakon ponovnog pokretanja izvršava od početka do kraja bez pogreške i daje iste brojeve kao u izvještaju. `SJEME = 42` prosljeđuje se svim funkcijama koje ga primaju. Kod je pregledan: kratke ćelije s jednom svrhom, smisleni nazivi varijabli, tekst s tumačenjem nakon važnih ćelija, grafovi s naslovom, oznakama osi i jedinicama. |
| Dobro | 2 | Bilježnica se izvršava, ali s manjim nedostacima (ponavljanje koda, nepregledne ćelije, grafovi bez jedinica) ili se brojevi neznatno razlikuju od izvještaja zbog nefiksiranog sjemena. |
| Dovoljno | 1 | Bilježnica se izvršava tek uz ručne ispravke ili ovisi o redoslijedu pokretanja ćelija. |
| Nedovoljno | 0 | Bilježnica se ne izvršava ili rezultati iz izvještaja ne mogu se dobiti iz nje. |

### 6. Prezentacija i obrana (6 bodova, I5 i I6)

| Razina | Bodovi | Opis |
|---|---|---|
| Odlično | 6 | Prezentacija u 5 minuta jasno prenosi problem, postupak, odabrani model i zaključak. Student samostalno objašnjava svaki korak (zašto ta podjela, metrika, model, prag) i točno odgovara na pitanja, uključujući pitanja o dijelu koji je radio drugi član para. |
| Dobro | 4–5 | Prezentacija je jasna, a odgovori uglavnom točni; pojedine odluke student obrazlaže tek uz potpitanja. |
| Dovoljno | 2–3 | Prezentacija prekoračuje vrijeme ili čita tekst; student opisuje što je napravio, ali ne zna obrazložiti zašto. |
| Nedovoljno | 0–1 | Student ne može objasniti ključne korake vlastitog projekta. |

Bodovi za obranu raspodjeljuju se na I5 (3 boda: obrazloženje odabira modela, metrike i praga) i I6 (3 boda: cjelokupni proces, inženjerski zaključak i ograničenja). Ako na obrani postane jasno da student ne razumije dio projekta, nastavnik može smanjiti i bodove pripadnog kriterija iz izvještaja.

## Česti razlozi gubitka bodova

- priprema (skaliranje, imputacija, kodiranje, odabir značajki) naučena na cijelom skupu prije podjele;
- slučajna podjela vremenskih podataka ili podataka s grupama (snimke, komutatori, mješavine, godine);
- točnost kao jedina metrika uz neuravnotežene razrede;
- prag ili hiperparametri odabrani prema testnom skupu;
- izvještavanje `best_score_` kao očekivanog rezultata modela;
- zaključak bez inženjerskog značenja („model postiže *R*² = 0,93”) i bez ograničenja.

## Obrazac za kontrolnu točku (12. tjedan)

Kontrolna točka **ne nosi bodove**. Svrha joj je da na vrijeme otkrijete pogreške u pripremi podataka i postavljanju zadatka. Predajete kratki izvještaj od 1–2 stranice (odjeljci 1–4 [predloška izvještaja](predlozak-izvjestaja.md) u skraćenom obliku) i bilježnicu u trenutnom stanju. Nastavnik vraća ovaj obrazac s povratnom informacijom do 13. tjedna.

**Student(i) / par:** ______________________ **Tema:** ______________________

**Zaduženja u paru:** ______________________

### Dio A: popunjava student

1. U jednoj rečenici: koju inženjersku odluku podržava vaš model?
2. Što je cilj, koja je vrsta problema i koju ste metriku odabrali? Zašto baš nju?
3. Koliko primjera i značajki imate? Kakva je razdioba cilja?
4. Kako dijelite podatke na skup za učenje i testni skup i zašto tako? Postoje li grupe (snimke, komadi, mješavine, godine)?
5. Koje ste značajke uklonili ili namjeravate ukloniti i zašto (posebno zbog curenja podataka)?
6. Koji je vaš osnovni model i kakav rezultat postiže (unakrsnom validacijom na skupu za učenje)?
7. Koja tri modela planirate usporediti i zašto baš njih?
8. Što vam je trenutno najveća nejasnoća ili prepreka?

### Dio B: popunjava nastavnik

| Pitanje za povratnu informaciju | Da | Djelomično | Ne | Napomena |
|---|:---:|:---:|:---:|---|
| Je li cilj definiran u inženjerskim pojmovima, uz cijenu pogrešaka? | | | | |
| Je li metrika primjerena problemu i razdiobi cilja? | | | | |
| Odgovara li podjela podataka primjeni (vrijeme, grupe)? | | | | |
| Je li sva priprema koja uči iz podataka unutar cjevovoda? | | | | |
| Jesu li uklonjene značajke koje odaju cilj ili u uporabi nisu dostupne? | | | | |
| Postoji li osnovni model s rezultatom iz unakrsne validacije? | | | | |
| Jesu li planirana barem tri različita modela uz razlog izbora? | | | | |
| Izvršava li se bilježnica od početka do kraja uz `SJEME = 42`? | | | | |
| Je li u paru podjela zaduženja jasna i ravnomjerna? | | | | |

**Što je dobro:**

**Što obavezno ispraviti prije predaje:**

**Prijedlog za odličnu ocjenu:**

**Procjena napretka:** ☐ na dobrom putu ☐ potrebne manje ispravke ☐ potrebne veće izmjene (preporučen razgovor s nastavnikom)
