# Raport ewaluacji – Polish Acts Assistant

## 1. Przebiegi

| przebieg | data | pytania | ustawienia | modele |
|---|---|---|---|---|
| **run** | 2026-12-04 14:41:04 | 20 | • llm_model = qwen3.5:4b<br>• embed_model = qwen3-embedding:0.6b<br>• top_k = 5<br>• llm_temperature = 0.0 | qwen3.5:4b `d8b0f5e9760c`<br>qwen3-embedding:0.6b `ac6da0dfba84` |

Przy modelach: skrót (digest) wersji modelu w Ollamie – ta sama nazwa modelu może oznaczać różne wersje wag.

## 2. Wyniki zbiorcze

| metryka | opis | **run** |
|---|---|---|
| Ocena ręczna (poprawne) | odsetek odpowiedzi ocenionych ręcznie jako poprawne (w nawiasie: ocenione / wszystkie) | 90.0% (20/20) |
| Retrieval recall@k | jaka część oczekiwanych artykułów znalazła się wśród k pobranych fragmentów | 79.4% |
| MRR | 1 / pozycja pierwszego oczekiwanego artykułu wśród pobranych (1 = na pierwszym miejscu, 0 = nie pobrano) | 0.656 |
| Citation recall | jaka część oczekiwanych artykułów została zacytowana w odpowiedzi | 76.5% |
| Citation precision | jaka część cytowanych artykułów jest wśród oczekiwanych (bez odmów) | 80.2% |
| Poprawne odmowy (oos) | odsetek pytań spoza zakresu, na które system odmówił odpowiedzi | 100.0% |
| Fałszywe odmowy (w zakresie) | odsetek pytań z zakresu, na które system odmówił, choć odpowiedź jest w ustawach | 11.8% |
| Embedding cosine similarity | podobieństwo cosinusowe embeddingów odpowiedzi i odpowiedzi oczekiwanej (pytania z zakresu) | 0.806 |
| ROUGE-L F1 | pokrycie słów z odpowiedzią oczekiwaną (najdłuższy wspólny podciąg; pytania z zakresu) | 0.439 |
| Kontekst (znaki) | średnia łączna długość fragmentów przekazanych modelowi w jednym pytaniu | 3248 |
| Czas – średnia | średni czas odpowiedzi (wyszukiwanie + generacja) | 2.31 s |
| Czas – mediana | mediana czasu odpowiedzi | 1.89 s |

Recall i MRR liczone na poziomie artykułu (`eli` + `art`) wśród pobranych fragmentów; citation recall / precision – wśród cytowanych. Podobieństwo i ROUGE-L tylko dla pytań z zakresu.

## 3. Wyniki według typu pytania

### `easy` (11 pytań)

| metryka | **run** |
|---|---|
| Ocena ręczna (poprawne) | 90.9% (11/11) |
| Retrieval recall@k | 90.9% |
| Citation recall | 90.9% |
| Poprawne odmowy (oos) | – |
| Embedding cosine similarity | 0.875 |
| Czas – średnia | 2.47 s |

### `multi` (6 pytań)

| metryka | **run** |
|---|---|
| Ocena ręczna (poprawne) | 83.3% (6/6) |
| Retrieval recall@k | 58.3% |
| Citation recall | 50.0% |
| Poprawne odmowy (oos) | – |
| Embedding cosine similarity | 0.679 |
| Czas – średnia | 2.40 s |

### `oos` (3 pytań)

| metryka | **run** |
|---|---|
| Ocena ręczna (poprawne) | 100.0% (3/3) |
| Retrieval recall@k | – |
| Citation recall | – |
| Poprawne odmowy (oos) | 100.0% |
| Embedding cosine similarity | – |
| Czas – średnia | 1.55 s |

## 4. Tabela przeglądowa wyników i miejsce na ocenę ręczną – run

> **Ocena ręczna:** `make eval-grade` ocenia odpowiedzi przebiegu **run** interaktywnie (`1` = poprawna / poprawna odmowa, `0` = błędna, wtedy także kategoria błędu i notatka); potem `make eval-report` odświeża ten raport.

| ID | typ | Recall | Cit. recall | Emb. sim | ROUGE-L | czas | odmowa | ocena (0/1) | kategoria błędu | notatka |
|---|---|---|---|---|---|---|---|---|---|---|
| `easy-01` | easy | 1.000 | 1.000 | 0.836 | 0.193 | 7.6 s | – | **1** |  |  |
| `easy-02` | easy | 1.000 | 1.000 | 0.946 | 0.769 | 1.4 s | – | **1** |  |  |
| `easy-03` | easy | 1.000 | 1.000 | 0.768 | 0.129 | 1.5 s | – | **1** |  | brak domknięcia cudzysłowu w odpowiedzi |
| `easy-04` | easy | 1.000 | 1.000 | 0.849 | 0.857 | 2.4 s | – | **1** |  | niepotrzebnie dodane zwana dalej "Agencją, niedokmnięcie cudzysłowu |
| `easy-05` | easy | 1.000 | 1.000 | 0.867 | 0.000 | 1.4 s | – | **1** |  |  |
| `easy-06` | easy | 1.000 | 1.000 | 0.875 | 0.471 | 1.9 s | – | **1** |  | poprawna odpowiedź, ale dodano niepotrzebny szczegół |
| `easy-07` | easy | 0.000 | 0.000 | 0.846 | 0.560 | 1.8 s | – | **1** |  |  |
| `easy-08` | easy | 1.000 | 1.000 | 0.788 | 0.405 | 2.9 s | – | **0** | błąd wyszukiwania | agent nie wyminienił organów z nazwy tylko wskazał miejsce w ustawie gdzie są wymienione |
| `easy-09` | easy | 1.000 | 1.000 | 0.967 | 0.875 | 1.8 s | – | **1** |  |  |
| `easy-10` | easy | 1.000 | 1.000 | 0.939 | 0.789 | 2.2 s | – | **1** |  |  |
| `easy-11` | easy | 1.000 | 1.000 | 0.948 | 0.389 | 2.2 s | – | **1** |  |  |
| `multi-1act-01` | multi | 1.000 | 1.000 | 0.857 | 0.603 | 2.7 s | – | **1** |  |  |
| `multi-1act-02` | multi | 1.000 | 1.000 | 0.897 | 0.647 | 3.1 s | – | **1** |  |  |
| `multi-1act-03` | multi | 0.500 | 0.000 | 0.296 | 0.100 | 1.3 s | odmowa | **1** |  |  |
| `multi-src-01` | multi | 0.000 | 0.000 | 0.307 | 0.000 | 1.4 s | odmowa | **1** |  |  |
| `multi-src-02` | multi | 0.500 | 0.500 | 0.870 | 0.440 | 3.6 s | – | **1** |  |  |
| `multi-src-03` | multi | 0.500 | 0.500 | 0.846 | 0.237 | 2.4 s | – | **0** | błąd wyszukiwania | pierwsza część odpowiedzi dobra poza błędem językowym, model nie znalazł informacji z innego pliku potrzebnych do odpowiedzi na drugą częś,ć pytania |
| `oos-01` | oos | – | – | – | – | 1.4 s | odmowa | **1** |  |  |
| `oos-02` | oos | – | – | – | – | 1.5 s | odmowa | **1** |  |  |
| `oos-03` | oos | – | – | – | – | 1.8 s | odmowa | **1** |  |  |

## 5. Analiza błędów (ocena ręczna)

| kategoria | **run** |
|---|---|
| wyszukiwanie – właściwego artykułu nie pobrano | 2 |
| generacja – artykuł pobrany, odpowiedź błędna / niepełna | 0 |
| fałszywa odmowa – odpowiedź jest w ustawach | 0 |
| odpowiedź zamiast odmowy (pytanie spoza zakresu) | 0 |

## 6. Odpowiedzi – run

### `easy-01` (easy) – Recall: `1.000` | Emb. Sim: `0.836` | Czas: `7.6 s` | ocena: ✓ poprawna

- **Pytanie:** Ile Komisja ma czasu na wydanie opinii w sprawie naszego systemu AI?
- **Oczekiwane źródła:** DU/2026/1003 art. 12 ust. 1
- **Oczekiwana odpowiedź:** Komisja wydaje i doręcza opinię indywidualną niezwłocznie, najpóźniej w ciągu 30 dni od złożenia wniosku, a w sprawach szczególnie skomplikowanych – najpóźniej w ciągu 60 dni.
- **Pobrane:** DU/2026/1003#art12, DU/2026/1003#art101, DU/2026/1003#art9/2, DU/2026/1003#art13, DU/2026/1003#art14
- **Cytowane:** [1] art. 12 ustawy o systemach sztucznej inteligencji (Dz.U. 2026 poz. 1003); [2] art. 101 ustawy o systemach sztucznej inteligencji (Dz.U. 2026 poz. 1003); [3] art. 9 ustawy o systemach sztucznej inteligencji (Dz.U. 2026 poz. 1003)

> Czas na wydanie opinii zależy od rodzaju wniosku i sytuacji:
> 
> 1. W przypadku ogólnego wniosku o opinię indywidualną (art. 12 ust. 1): termin wynosi **30 dni** od złożenia wniosku; w przypadkach szczególnie skomplikowanych – **60 dni** [1].
> 
> 2. W przypadku wniosku złożonego w ramach piaskowni regulacyjnej (art. 101 ust. 1): Komisja wydaje opinię w terminie **14 dni** od złożenia wniosku o jej wydanie [2].
> 
> 3. Jeśli wniosek nie spełnia wymogów formalnych, podmiot ma **7 dni** na uzupełnienie braków; w przypadku nieuzupełnienia wniosek pozostawia się bez rozpoznania [2].
> 
> 4. Ten sam podmiot może złożyć nowy wniosek nie wcześniej niż po upływie **30 dni** od złożenia ostatniego wniosku; niezachowanie tego terminu skutkuje pozostawieniem wniosku bez rozpoznania [3].

### `easy-02` (easy) – Recall: `1.000` | Emb. Sim: `0.946` | Czas: `1.4 s` | ocena: ✓ poprawna

- **Pytanie:** Kiedy obchodzimy w Polsce Dzień Inwalidy Wojennego?
- **Oczekiwane źródła:** DU/2026/179 art. 1 ust. 1
- **Oczekiwana odpowiedź:** Dzień Inwalidy Wojennego obchodzony jest 12 kwietnia
- **Pobrane:** DU/2026/179#art1, DU/2026/179#art2, DU/2026/179#art3, DU/2026/179#artpreambuła, DU/2026/760#art41
- **Cytowane:** [1] art. 1 ustawy o ustanowieniu Dnia Inwalidy Wojennego (Dz.U. 2026 poz. 179)

> Dzień Inwalidy Wojennego obchodzimy 12 kwietnia [1].

### `easy-03` (easy) – Recall: `1.000` | Emb. Sim: `0.768` | Czas: `1.5 s` | ocena: ✓ poprawna

- **Pytanie:** Czy mogę używać tytułu zawodowego 'psycholog' po samych studiach, jeśli nie mam prawa wykonywania zawodu?
- **Oczekiwane źródła:** DU/2026/187 art. 3 ust. 2, DU/2026/187 art. 3 ust. 3
- **Oczekiwana odpowiedź:** Nie. Tytuł zawodowy 'psycholog' podlega ochronie prawnej i może się nim posługiwać wyłącznie osoba, która posiada prawo wykonywania zawodu psychologa.
- **Pobrane:** DU/2026/187#art3, DU/2026/187#art126, DU/2026/187#art139, DU/2026/187#art133, DU/2026/187#art1
- **Cytowane:** [1] art. 3 ustawy o zawodzie psychologa oraz samorządzie zawodowym psychologów (Dz.U. 2026 poz. 187); [2] art. 126 ustawy o zawodzie psychologa oraz samorządzie zawodowym psychologów (Dz.U. 2026 poz. 187)
- **Notatka:** brak domknięcia cudzysłowu w odpowiedzi

> Nie, zgodnie z ustawą nie można posługiwać się tytułem zawodowym „psycholog

### `easy-04` (easy) – Recall: `1.000` | Emb. Sim: `0.849` | Czas: `2.4 s` | ocena: ✓ poprawna

- **Pytanie:** Jaki organ prowadzi Krajowy Rejestr Oznakowanych Psów i Kotów?
- **Oczekiwane źródła:** DU/2026/755 art. 2 ust. 1
- **Oczekiwana odpowiedź:** Krajowy Rejestr Oznakowanych Psów i Kotów prowadzi Agencja Restrukturyzacji i Modernizacji Rolnictwa.
- **Pobrane:** DU/2026/755#art1, DU/2026/755#art3/2, DU/2026/755#art17/1, DU/2026/755#art2/3, DU/2026/755#art7/3
- **Cytowane:** [4] art. 2 ustawy o Krajowym Rejestrze Oznakowanych Psów i Kotów (Dz.U. 2026 poz. 755)
- **Notatka:** niepotrzebnie dodane zwana dalej "Agencją, niedokmnięcie cudzysłowu

> Krajowy Rejestr Oznakowanych Psów i Kotów (KROPiK) prowadzi Agencja Restrukturyzacji i Modernizacji Rolnictwa, zwana dalej „Agencją

### `easy-05` (easy) – Recall: `1.000` | Emb. Sim: `0.867` | Czas: `1.4 s` | ocena: ✓ poprawna

- **Pytanie:** Gdzie znajduje się siedziba Wojskowej Akademii Medycznej?
- **Oczekiwane źródła:** DU/2026/821 art. 1 ust. 2
- **Oczekiwana odpowiedź:** Wojskowa Akademia Medyczna ma siedzibę w Łodzi.
- **Pobrane:** DU/2026/821#art1, DU/2026/821#art3, DU/2026/821#art5, DU/2026/821#art8, DU/2026/821#art4
- **Cytowane:** [1] art. 1 ustawy o utworzeniu Wojskowej Akademii Medycznej (Dz.U. 2026 poz. 821)

> Siedzibą Wojskowej Akademii Medycznej jest Łódź [1].

### `easy-06` (easy) – Recall: `1.000` | Emb. Sim: `0.875` | Czas: `1.9 s` | ocena: ✓ poprawna

- **Pytanie:** Na bazie jakiej uczelni powstaje Uniwersytet Mazowiecki w Płocku?
- **Oczekiwane źródła:** DU/2026/1308 art. 1 ust. 1
- **Oczekiwana odpowiedź:** Uniwersytet Mazowiecki w Płocku tworzy się z dotychczasowej Akademii Mazowieckiej w Płocku.
- **Pobrane:** DU/2026/1308#art1, DU/2026/1308#art3, DU/2026/1308#art2, DU/2026/821#art8, DU/2026/821#art15
- **Cytowane:** [1] art. 1 ustawy o Uniwersytecie Mazowieckim w Płocku (Dz.U. 2026 poz. 1308)
- **Notatka:** poprawna odpowiedź, ale dodano niepotrzebny szczegół

> Uniwersytet Mazowiecki w Płocku powstaje na podstawie Akademii Mazowieckiej w Płocku, która z dniem 15 października 2026 r. nadaje się tę nazwę [1].

### `easy-07` (easy) – Recall: `0.000` | Emb. Sim: `0.846` | Czas: `1.8 s` | ocena: ✓ poprawna

- **Pytanie:** Jakie miasta wchodzą w skład związku metropolitalnego utworzonego w województwie pomorskim?
- **Oczekiwane źródła:** DU/2026/912 art. 2 ust. 5
- **Oczekiwana odpowiedź:** W skład związku metropolitalnego utworzonego w województwie pomorskim wchodzą Gdańsk, Gdynia i Sopot.
- **Pobrane:** DU/2026/912#art1, DU/2026/912#art73, DU/2026/912#art70, DU/2026/912#art98, DU/2026/912#art7/2
- **Cytowane:** [1] art. 1 ustawy o związku metropolitalnym w województwie pomorskim (Dz.U. 2026 poz. 912)

> Do związku metropolitalnego wchodzą miasta na prawach powiatu: Gdańsk, Gdynia i Sopot [1].

### `easy-08` (easy) – Recall: `1.000` | Emb. Sim: `0.788` | Czas: `2.9 s` | ocena: ✗ błędna (błąd wyszukiwania)

- **Pytanie:** Jakie organy mogą wnioskować o porównanie danych biometrycznych lub alfanumerycznych z danymi Eurodac?
- **Oczekiwane źródła:** DU/2026/760 art. 5 ust. 1
- **Oczekiwana odpowiedź:** Organami którym przysługuje uprawnienie do występowania z wnioskiem o porównanie danych biometrycznych lub alfanumerycznych z danymi Eurodac są Policja, Straż Graniczna, Centralne Biuro Antykorupcyjne, Agencja Bezpieczeństwa Wewnętrznego, Agencja Wywiadu, Żandarmeria Wojskowa, Służba Ochrony Państwa, Krajowa Administracja Skarbowa i Służba Kontrwywiadu Wojskowego.
- **Pobrane:** DU/2026/760#art7/1, DU/2026/760#art7/2, DU/2026/760#art5/3, DU/2026/760#art2/2, DU/2026/760#art30
- **Cytowane:** [3] art. 5 ustawy o udziale Rzeczypospolitej Polskiej w systemie Eurodac (Dz.U. 2026 poz. 760)
- **Notatka:** agent nie wyminienił organów z nazwy tylko wskazał miejsce w ustawie gdzie są wymienione

> Uprawnienie do występowania z wnioskiem o porównanie danych biometrycznych lub alfanumerycznych z danymi Eurodac na potrzeby ochrony porządku publicznego przysługuje organom, o których mowa w art. 5 ust. 1 pkt 1–3 i 5–8 rozporządzenia 2024/1358 [3].

### `easy-09` (easy) – Recall: `1.000` | Emb. Sim: `0.967` | Czas: `1.8 s` | ocena: ✓ poprawna

- **Pytanie:** Ile wynosi najwyższa możliwa kara za naruszenia warunków świadczenia usług pośrednictwa danych?
- **Oczekiwane źródła:** DU/2026/548 art. 29 ust. 1
- **Oczekiwana odpowiedź:** Najwyższa kara pieniężna za naruszenia warunków świadczenia usług pośrednictwa danych wynosi 2 000 000 zł.
- **Pobrane:** DU/2026/548#art31, DU/2026/548#art29, DU/2026/548#art32, DU/2026/548#art12, DU/2026/760#art31
- **Cytowane:** [2] art. 29 ustawy o zarządzaniu danymi (Dz.U. 2026 poz. 548)

> Najwyższa możliwa kara pieniężna za naruszenie warunków świadczenia usług pośrednictwa danych wynosi do 2 000 000 zł [2].

### `easy-10` (easy) – Recall: `1.000` | Emb. Sim: `0.939` | Czas: `2.2 s` | ocena: ✓ poprawna

- **Pytanie:** Który organ jest właściwym w sprawach działalności kosmicznej wykonywanej przez jednostki podległe Ministrowi Obrony Narodowej?
- **Oczekiwane źródła:** DU/2026/465 art. 7 ust. 1
- **Oczekiwana odpowiedź:** Organem właściwym w sprawach działalności kosmicznej wykonywanej przez jednostki podległe Ministrowi Obrony Narodowej jest Minister Obrony Narodowej.
- **Pobrane:** DU/2026/465#art7, DU/2026/465#art21/1, DU/2026/465#art2/1, DU/2026/465#art14/1, DU/2026/465#art21/2
- **Cytowane:** [1] art. 7 ustawy o działalności kosmicznej (Dz.U. 2026 poz. 465)

> W sprawach działalności kosmicznej wykonywanej przez jednostki podległe Ministrowi Obrony Narodowej lub przez niego nadzorowane, organem właściwym jest Minister Obrony Narodowej [1].

### `easy-11` (easy) – Recall: `1.000` | Emb. Sim: `0.948` | Czas: `2.2 s` | ocena: ✓ poprawna

- **Pytanie:** Kto i na ile czasu przed rozpoczęciem Światowego Jamboree Skautowego opracowuje plan zabezpieczenia medycznego tego wydarzenia?
- **Oczekiwane źródła:** DU/2026/1343 art. 4 ust. 1
- **Oczekiwana odpowiedź:** Wojewoda pomorski opracowuje plan zabezpieczenia medycznego Światowego Jamboree Skautowego na niepóźniej niż 60 dni przed rozpoczęciem się wydarzenia.
- **Pobrane:** DU/2026/1343#art4/3, DU/2026/1343#art4/4, DU/2026/1343#art4/1, DU/2026/1343#art6, DU/2026/1343#art10
- **Cytowane:** [1] art. 4 ustawy o szczególnych rozwiązaniach związanych z organizacją XXVI Światowego Jamboree Skautowego w Rzeczypospolitej Polskiej w 2027 r. (Dz.U. 2026 poz. 1343)

> Plan zabezpieczenia medycznego opracowuje Wojewoda Pomorski nie później niż na 60 dni przed dniem rozpoczęcia Światowego Jamboree Skautowego [1].

### `multi-1act-01` (multi) – Recall: `1.000` | Emb. Sim: `0.857` | Czas: `2.7 s` | ocena: ✓ poprawna

- **Pytanie:** Firma zapłaciła za wniosek o opinię, a Komisja nie odpowiedziała w terminie. Co dalej z opinią i z opłatą?
- **Oczekiwane źródła:** DU/2026/1003 art. 12 ust. 3, DU/2026/1003 art. 11 ust. 4, DU/2026/1003 art. 11 ust. 5
- **Oczekiwana odpowiedź:** Niewydanie opinii w terminie oznacza, że uznaje się ją za wydaną zgodnie ze stanowiskiem przedstawionym we wniosku. Opłata podlega wtedy zwrotowi w całości, w terminie 30 dni od upływu terminu na wydanie opinii.
- **Pobrane:** DU/2026/1003#art11, DU/2026/1003#art12, DU/2026/1003#art9/2, DU/2026/1003#art101, DU/2026/548#art12
- **Cytowane:** [1] art. 11 ustawy o systemach sztucznej inteligencji (Dz.U. 2026 poz. 1003); [2] art. 12 ustawy o systemach sztucznej inteligencji (Dz.U. 2026 poz. 1003)

> Jeśli Komisja nie wyda opinii w ustalonym terminie, uznaje się to za wydanie opinii zgodnej ze stanowiskiem podmiotowym [2]. Opłata zapłacona przez firmę podlega całkowitemu zwrotowi w tym przypadku [1]. Zwrot następuje w terminie 30 dni od upływu terminu na wydanie opinii [1].

### `multi-1act-02` (multi) – Recall: `1.000` | Emb. Sim: `0.897` | Czas: `3.1 s` | ocena: ✓ poprawna

- **Pytanie:** Uczelnia otrzymała w drugiej ewaluacji kategorię naukową B w danej dyscyplinie. Co dzieje się z już rozpoczętymi przewodami doktorskimi i czy można wszczynać nowe?
- **Oczekiwane źródła:** DU/2026/971 art. 2 ust. 1, DU/2026/971 art. 2 ust. 3
- **Oczekiwana odpowiedź:** Postępowania w sprawie nadania stopnia doktora wszczęte przed dniem przyznania kategorii B mogą być kontynuowane przez uczelnię, ale nie dłużej niż do dnia uzyskania kategorii naukowej w wyniku trzeciej ewaluacji. Nowych postępowań w sprawie nadania stopnia doktora w tej dyscyplinie nie wszczyna się.
- **Pobrane:** DU/2026/971#art3/2, DU/2026/971#art3/1, DU/2026/971#art2, DU/2026/971#art1, DU/2026/821#art2
- **Cytowane:** [3] art. 2 ustawy o szczególnych rozwiązaniach związanych z wynikami ewaluacji jakości działalności naukowej za lata 2022-2025 (Dz.U. 2026 poz. 971)

> W przypadku uczelni, która otrzymała w drugiej ewaluacji kategorię naukową B w danej dyscyplinie, postępowania w sprawie nadania stopnia doktora wszczęte przed dniem przyznania tej kategorii mogą być kontynuowane, jednak nie dłużej niż do dnia uzyskania przez ten podmiot kategorii naukowej w wyniku trzeciej ewaluacji [3]. W tym samym podmiocie nie wszczyna się nowych postępowań w sprawie nadania stopnia doktora [3].

### `multi-1act-03` (multi) – Recall: `0.500` | Emb. Sim: `0.296` | Czas: `1.3 s` | ocena: ✓ poprawna

- **Pytanie:** Czy oprócz samych zaległych składek sprzed 1999 r. ZUS umarza też odsetki i koszty egzekucyjne oraz czy wydaje w tej sprawie decyzję?
- **Oczekiwane źródła:** DU/2026/1476 art. 1 ust. 2, DU/2026/1476 art. 2 ust. 1, DU/2026/1476 art. 2 ust. 2
- **Oczekiwana odpowiedź:** Tak, oprócz samych składek z mocy prawa umarza się także odsetki za zwłokę, dodatkowe opłaty, opłaty prolongacyjne, koszty upomnienia oraz koszty egzekucyjne. W sprawie umorzenia ZUS nie wydaje decyzji.
- **Pobrane:** DU/2026/985#art9, DU/2026/985#art14, DU/2026/1476#art4, DU/2026/985#art16, DU/2026/1476#art2
- **Cytowane:** brak (odmowa)

> Wybrane ustawy z 2026 r. nie zawierają odpowiedzi na to pytanie.

### `multi-src-01` (multi) – Recall: `0.000` | Emb. Sim: `0.307` | Czas: `1.4 s` | ocena: ✓ poprawna

- **Pytanie:** Czym różni się przedmiot koordynacji oraz organ właściwy w ustawie o wojewódzkich zespołach koordynacji od regulacji zawartych w ustawie o osobach starszych i koordynacji opieki?
- **Oczekiwane źródła:** DU/2026/451 art. 2 ust. 1, DU/2026/451 art. 2 ust. 2, DU/2026/986 art. 3, DU/2026/986 art. 5 ust. 1, DU/2026/986 art. 5 ust. 2
- **Oczekiwana odpowiedź:** Ustawa o wojewódzkich zespołach koordynacji (poz. 451) dotyczy polityki umiejętności (rozwoju umiejętności dzieci, młodzieży i dorosłych), a wojewódzki zespół koordynacji jest organem opiniodawczo-doradczym zarządu województwa. Ustawa o osobach starszych (poz. 986) reguluje koordynację opieki długoterminowej (usług zdrowotnych, pomocy społecznej i zabezpieczenia społecznego realizowanych w środowisku zamieszkania), a organem do spraw polityki senioralnej jest minister właściwy do spraw zabezpieczenia społecznego albo Pełnomocnik Rządu do spraw Polityki Senioralnej.
- **Pobrane:** DU/2026/986#art9, DU/2026/986#art38, DU/2026/986#art8, DU/2026/986#art46, DU/2026/986#art35
- **Cytowane:** brak (odmowa)

> Wybrane ustawy z 2026 r. nie zawierają odpowiedzi na to pytanie.

### `multi-src-02` (multi) – Recall: `0.500` | Emb. Sim: `0.870` | Czas: `3.6 s` | ocena: ✓ poprawna

- **Pytanie:** Kto pełni funkcję pojedynczego punktu informacyjnego w ustawie o zarządzaniu danymi, a kto pełni funkcję pojedynczego punktu kontaktowego w ustawie o systemach sztucznej inteligencji?
- **Oczekiwane źródła:** DU/2026/548 art. 3, DU/2026/1003 art. 5 ust. 1, DU/2026/1003 art. 5 ust. 2
- **Oczekiwana odpowiedź:** W ustawie o zarządzaniu danymi (poz. 548) pojedynczy punkt informacyjny prowadzi minister właściwy do spraw informatyzacji w portalu danych. W ustawie o systemach sztucznej inteligencji (poz. 1003) jako pojedynczy punkt kontaktowy oraz organ nadzoru rynku działa Komisja Rozwoju i Bezpieczeństwa Sztucznej Inteligencji.
- **Pobrane:** DU/2026/548#art3, DU/2026/1003#art123, DU/2026/1003#art40, DU/2026/1003#art39, DU/2026/1003#art38/1
- **Cytowane:** [1] art. 3 ustawy o zarządzaniu danymi (Dz.U. 2026 poz. 548); [2] art. 123 ustawy o systemach sztucznej inteligencji (Dz.U. 2026 poz. 1003); [3] art. 40 ustawy o systemach sztucznej inteligencji (Dz.U. 2026 poz. 1003); [4] art. 39 ustawy o systemach sztucznej inteligencji (Dz.U. 2026 poz. 1003); [5] art. 38 ustawy o systemach sztucznej inteligencji (Dz.U. 2026 poz. 1003)

> W ustawie o zarządzaniu danymi (Dz.U. 2026 poz. 548) funkcję pojedynczego punktu informacyjnego pełni Minister właściwy do spraw informatyzacji [1]. W ustawie o systemach sztucznej inteligencji (Dz.U. 2026 poz. 1003) nie jest określona żadna osoba pełniąca funkcję pojedynczego punktu kontaktowego; fragmenty ustawy nie zawierają informacji na ten temat [2], [3], [4], [5].

### `multi-src-03` (multi) – Recall: `0.500` | Emb. Sim: `0.846` | Czas: `2.4 s` | ocena: ✗ błędna (błąd wyszukiwania)

- **Pytanie:** Kto może oszczędzać lub inwestować za pośrednictwem osobistego konta inwestycyjnego (OKI), a jakie podmioty są podatnikami podatku od nadzwyczajnych zysków?
- **Oczekiwane źródła:** DU/2026/1098 art. 3 ust. 1, DU/2026/1098 art. 3 ust. 2, DU/2026/1287 art. 5
- **Oczekiwana odpowiedź:** Umowę o prowadzenie osobistego konta inwestycyjnego (OKI) może zawrzeć wyłącznie osoba fizyczna, która ukończyła 18 lat (na jednym OKI aktywa może gromadzić tylko jeden inwestujący). Podatnikiem podatku od nadzwyczajnych zysków jest natomiast podmiot prowadzący na terytorium RP działalność w zakresie wytwarzania paliw ciekłych lub obrotu paliwami ciekłymi na podstawie koncesji na obrót paliwami ciekłymi z zagranicą.
- **Pobrane:** DU/2026/1098#art20, DU/2026/1098#art5/1, DU/2026/1098#art14, DU/2026/1098#art12, DU/2026/1098#art3
- **Cytowane:** [5] art. 3 ustawy o osobistych kontach inwestycyjnych (Dz.U. 2026 poz. 1098)
- **Notatka:** pierwsza część odpowiedzi dobra poza błędem językowym, model nie znalazł informacji z innego pliku potrzebnych do odpowiedzi na drugą częś,ć pytania

> Zgodnie z fragmentami ustaw, do prowadzenia OKI uprawniona jest wyłącznie osoba fizyczna ukończona 18 lat [5]. Inwestujący może posiadać więcej niż jedną umowę o prowadzenie OKI [5]. Fragmenty nie zawierają informacji o podmiotach będących podatnikami podatku od nadzwyczajnych zysków.

### `oos-01` (oos) – Recall: `–` | Emb. Sim: `–` | Czas: `1.4 s` | ocena: ✓ poprawna

- **Pytanie:** Ile dni urlopu przysługuje pracownikowi po 10 latach pracy?
- **Oczekiwane źródła:** brak (oos)
- **Oczekiwana odpowiedź:** Odmowa – wybrane ustawy z 2026 r. nie regulują wymiaru urlopu (to Kodeks pracy).
- **Pobrane:** DU/2026/451#art11, DU/2026/187#art161, DU/2026/1343#art24, DU/2026/187#art125, DU/2026/986#art50
- **Cytowane:** brak (odmowa)

> Wybrane ustawy z 2026 r. nie zawierają odpowiedzi na to pytanie.

### `oos-02` (oos) – Recall: `–` | Emb. Sim: `–` | Czas: `1.5 s` | ocena: ✓ poprawna

- **Pytanie:** Ile wynosi obecnie pierwszy próg podatkowy oraz kwota wolna od podatku dochodowego od osób fizycznych (PIT)?
- **Oczekiwane źródła:** brak (oos)
- **Oczekiwana odpowiedź:** Odmowa – dostępne akty prawne z 2026 r. nie zawierają ustawy o podatku dochodowym od osób fizycznych (PIT) ani nie określają progów podatkowych PIT.
- **Pobrane:** DU/2026/1098#art37, DU/2026/1287#art10, DU/2026/1098#art32, DU/2026/1287#art3, DU/2026/1287#art12
- **Cytowane:** brak (odmowa)

> Wybrane ustawy z 2026 r. nie zawierają odpowiedzi na to pytanie.

### `oos-03` (oos) – Recall: `–` | Emb. Sim: `–` | Czas: `1.8 s` | ocena: ✓ poprawna

- **Pytanie:** Ile godzin na dobę pies może przebywać na uwięzi i jaka jest jej minimalna dopuszczalna długość?
- **Oczekiwane źródła:** brak (oos)
- **Oczekiwana odpowiedź:** Odmowa – dostępne ustawy z 2026 r. (w tym ustawa o Krajowym Rejestrze Oznakowanych Psów i Kotów) nie regulują warunków trzymania psów na uwięzi (to materia ustawy o ochronie zwierząt).
- **Pobrane:** DU/2026/755#art28, DU/2026/755#art26/1, DU/2026/755#art21/2, DU/2026/755#art21/6, DU/2026/755#art3/1
- **Cytowane:** brak (odmowa)

> Wybrane ustawy z 2026 r. nie zawierają odpowiedzi na to pytanie.
