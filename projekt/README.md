# Projektni zadatak

Projektni zadatak nosi **30 % ocjene** kolegija (30 bodova). U njemu na jednom stvarnom inženjerskom problemu provodite cijeli proces strojnog učenja: od razumijevanja problema i pripreme podataka, preko usporedbe više modela, do obrazložene odluke i inženjerskog zaključka. To je isti proces koji ste na vježbama prolazili korak po korak; sada ga vodite sami.

## Cilj

Na kraju projekta trebate imati model za koji znate i možete pokazati:

- **koliko je dobar** u usporedbi s jednostavnim osnovnim modelom i koliko je ta procjena pouzdana,
- **zašto je odabran** baš on, a ne neki od ostalih kandidata,
- **što znači za stroj, proces ili odluku** i kada ga ne treba koristiti.

Model s izvrsnim brojem koji nije pošteno vrednovan ili ga ne znate objasniti vrijedi manje od skromnijeg modela s jasnim i provjerljivim obrazloženjem.

## Ishodi učenja

Projekt provjerava tri ishoda kolegija:

| Ishod | Opis | Bodovi |
|---|---|---|
| I4 | vrednovati modele i usporediti ih odgovarajućim metrikama | 5 |
| I5 | odabrati prikladan algoritam za zadani problem i obrazložiti izbor | 10 |
| I6 | provesti cjelokupan proces strojnog učenja na inženjerskom problemu | 15 |

Raspodjela bodova po kriterijima i ishodima je u [rubrici](rubrika.md).

## Organizacija i rokovi

| Tjedan | Što se događa | Što predajete |
|---|---|---|
| 10. | zadavanje projekta; objava tema | do kraja tjedna: odabrana tema i sastav para |
| 11. | odobrenje vlastitih tema (tema 10) | prijedlog vlastite teme najkasnije do vježbi 11. tjedna |
| 12. | **kontrolna točka** (bez bodova) | kratki izvještaj o pripremi podataka i osnovnom modelu, 1–2 stranice, i bilježnica u trenutnom stanju |
| 14. | **predaja** | izvršena bilježnica i izvještaj od 4–6 stranica u PDF-u |
| 15. | **obrana** na vježbama | prezentacija od 5 minuta + 5 minuta pitanja |

Točne datume i način predaje (sustav za e-učenje) nastavnik objavljuje pri zadavanju projekta.

**Kontrolna točka u 12. tjednu ne nosi bodove**, ali je obavezna. Na njoj dobivate pisanu povratnu informaciju prema [obrascu iz rubrike](rubrika.md#obrazac-za-kontrolnu-točku-12-tjedan). Najčešće pogreške (curenje podataka, pogrešna podjela, neprimjerena metrika) mnogo je lakše ispraviti u 12. nego u 14. tjednu.

Teme su opisane u datoteci [teme.md](teme.md). Jednu temu može odabrati više studenata ili parova; rade je samostalno.

## Rad pojedinačno ili u paru

Projekt možete raditi sami ili u paru. Par radi jednu bilježnicu i jedan izvještaj, a ocjenjuje se prema istoj rubrici kao pojedinac. Za rad u paru vrijedi:

- **Zaduženja su jasno razdvojena** i navedena na početku izvještaja i bilježnice, na primjer: jedan član priprema podatke, osnovni model i dva kandidata, a drugi preostale kandidate, konačnu procjenu i tumačenje. Svaki član piše odjeljke izvještaja za svoj dio.
- Bodovi za bilježnicu i izvještaj (24 boda) su zajednički, osim ako je iz zaduženja jasno da je neki dio izostao zbog jednog člana.
- **Obrana je pojedinačna** (6 bodova): svaki član prezentira svoj dio, ali mora moći objasniti **cijeli** projekt, uključujući dio koji je radio drugi član.

## Što se predaje

1. **Bilježnica** (`.ipynb`) izrađena iz [predloška bilježnice](predlozak-biljeznice.ipynb). Bilježnica se mora izvršiti od početka do kraja (*Restart Kernel and Run All*) bez pogreške, sa sjemenom slučajnosti `SJEME = 42`. Predajete je **izvršenu**, s vidljivim ispisima i grafovima. Podatke ne prilažete: bilježnica ih učitava funkcijama iz paketa kolegija ili iz mape `podaci/sirovi/`. Ako ste podatke sami preuzeli ili obradili, navedite izvor i priložite skriptu koja ih priprema.
2. **Izvještaj o modelu** od 4–6 stranica (bez naslovne stranice i literature) u PDF-u, prema [predlošku izvještaja](predlozak-izvjestaja.md). Odjeljci su isti kao u [poglavlju 10](../book/poglavlja/10-odabir-modela.md#izvještaj-o-modelu) udžbenika.
3. **Prezentacija** za obranu (PDF, najviše 6 slajdova), predaje se zajedno s izvještajem.

Brojevi u izvještaju moraju se podudarati s ispisima u bilježnici. Kod obrane nastavnik može pokrenuti bilježnicu i usporediti rezultate.

## Akademska čestitost

- Projekt je vaš samostalni rad (odnosno rad para). Možete razgovarati s kolegama o idejama, ali kod, tablice, grafove i tekst izrađujete sami.
- Svaki preuzeti izvor (udžbenik, članak, dokumentacija, primjer koda s interneta) navodite u izvještaju. Kod iz udžbenika i vježbi kolegija smijete koristiti i prilagođavati uz kratku napomenu u komentaru (npr. `# prema poglavlju 15, funkcija izdvoji_znacajke`).
- Skupovi podataka citiraju se prema [dodatku E](../book/dodaci/e-podaci.md), uz poštovanje licence (za KolektorSDD: CC BY-NC-SA 4.0).
- Prepisivanje tuđeg projekta, predaja istog rada na drugom kolegiju ili izmišljanje rezultata smatra se povredom akademske čestitosti i rješava se prema pravilnicima Veleučilišta.

## Uporaba alata umjetne inteligencije

Alate umjetne inteligencije (jezične modele, pomoćnike za programiranje) **smijete koristiti**, uz sljedeća pravila:

- **Navedite uporabu.** U posljednjem odjeljku bilježnice i u izvještaju napišite koji ste alat koristili i za što (npr. „pomoć pri crtanju dijagrama pravokutnika”, „objašnjenje poruke o pogrešci”, „jezična provjera teksta”). Neprijavljena uporaba smatra se povredom akademske čestitosti.
- **Odgovorni ste za svaki redak.** Alati često predlažu kod koji radi, ali je metodološki pogrešan: skaliranje prije podjele, izbor praga na testnom skupu, slučajnu podjelu vremenskih podataka. Takve pogreške ocjenjuju se jednako kao da ste ih sami napravili.
- **Na obrani morate moći objasniti svaki korak**: zašto je napisan, što radi i što bi se dogodilo da ga nema. Dio koji ne znate objasniti ne donosi bodove, bez obzira na to tko ga je napisao.
- Inženjerski zaključak i obrazloženje odabira modela moraju biti vaši. Oni se temelje na **vašim** rezultatima, koje alat ne poznaje.

## Kako se ocjenjuje

Projekt se ocjenjuje prema [rubrici](rubrika.md) sa šest kriterija:

| Kriterij | Bodovi | Ishod |
|---|---|---|
| Razumijevanje problema i priprema podataka | 4 | I6 |
| Odabir modela i obrazloženje | 7 | I5 |
| Vrednovanje | 5 | I4 |
| Interpretacija i inženjerski zaključak | 5 | I6 |
| Kvaliteta koda i ponovljivost | 3 | I6 |
| Prezentacija i obrana | 6 | I5, I6 |
| **Ukupno** | **30** | |

Rubrika za svaki kriterij opisuje razine odlično, dobro, dovoljno i nedovoljno. Pročitajte je **prije** početka rada i ponovno prije predaje.

## Datoteke u ovoj mapi

| Datoteka | Sadržaj |
|---|---|
| [teme.md](teme.md) | deset tema s podacima, zadatkom, minimalnim zahtjevima i čestim zamkama |
| [rubrika.md](rubrika.md) | rubrika za ocjenjivanje (30 bodova) i obrazac za kontrolnu točku |
| [predlozak-izvjestaja.md](predlozak-izvjestaja.md) | predložak izvještaja o modelu s uputama za svaki odjeljak |
| [predlozak-biljeznice.ipynb](predlozak-biljeznice.ipynb) | početna bilježnica s odjeljcima koji prate izvještaj |

Prije početka ponovite [poglavlje 10](../book/poglavlja/10-odabir-modela.md) (odabir modela i izvještaj o modelu) i [kontrolnu listu projekta](../book/dodaci/f-pregled-metoda.md#kontrolna-lista-projekta) u dodatku F. Ista lista, primijenjena na primjeru, zatvara [poglavlje 15](../book/poglavlja/15-anomalije.md#cjelokupni-proces-kontrolna-lista).
