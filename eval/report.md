# Raport ewaluacji – Polish Acts Assistant

## Spis treści

- [1. Przebiegi](#1-przebiegi)
- [2. Wyniki zbiorcze](#2-wyniki-zbiorcze)
- [3. Wyniki według typu pytania](#3-wyniki-według-typu-pytania)
- [4. Tabela przeglądowa wyników i miejsce na ocenę ręczną](#4-tabela-przeglądowa-wyników-i-miejsce-na-ocenę-ręczną)
- [5. Analiza błędów (ocena ręczna)](#5-analiza-błędów-ocena-ręczna)
- [6. Zmienione pytania](#6-zmienione-pytania)
- [7. Odpowiedzi – stage_1](#7-odpowiedzi--stage_1)
- [8. Odpowiedzi – stage_2](#8-odpowiedzi--stage_2)
- [9. Odpowiedzi – stage_3](#9-odpowiedzi--stage_3)

## 1. Przebiegi

| przebieg | data | pytania | ustawienia | modele |
|---|---|---|---|---|
| **stage_1** | 2026-12-06 01:45:04 | 157 | • llm_model = qwen3.5:4b<br>• embed_model = qwen3-embedding:0.6b<br>• top_k = 5<br>• llm_temperature = 0.0 | qwen3.5:4b `d8b0f5e9760c`<br>qwen3-embedding:0.6b `ac6da0dfba84` |
| **stage_2** | 2026-12-06 22:59:23 | 157 | • llm_model = qwen3.5:4b<br>• embed_model = qwen3-embedding:0.6b<br>• top_k = 5<br>• llm_temperature = 0.0 | qwen3.5:4b `d8b0f5e9760c`<br>qwen3-embedding:0.6b `ac6da0dfba84` |
| **stage_3** | 2026-12-21 01:50:38 | 157 | • llm_model = qwen3.5:4b<br>• embed_model = qwen3-embedding:0.6b<br>• top_k = 5<br>• llm_temperature = 0.0 | qwen3.5:4b `d8b0f5e9760c`<br>qwen3-embedding:0.6b `ac6da0dfba84` |

Przy modelach: skrót (digest) wersji modelu w Ollamie – ta sama nazwa modelu może oznaczać różne wersje wag.

## 2. Wyniki zbiorcze

W nawiasach: różnica względem poprzedniego przebiegu (kolumna na lewo).

| metryka | opis | **stage_1** | **stage_2** | **stage_3** |
|---|---|---|---|---|
| Ocena ręczna (poprawne) | odsetek odpowiedzi ocenionych ręcznie jako poprawne (w nawiasie: ocenione / wszystkie) | **73.2% (157/157)** ✓ | 70.7% (-2.6 p.p.) (157/157) | 72.6% (+1.9 p.p.) (157/157) |
| Retrieval recall@k | jaka część oczekiwanych artykułów znalazła się wśród k pobranych fragmentów | 76.7% | 77.1% (+0.4 p.p.) | **78.9% (+1.8 p.p.)** ✓ |
| MRR | 1 / pozycja pierwszego oczekiwanego artykułu wśród pobranych (1 = na pierwszym miejscu, 0 = nie pobrano) | 0.660 | 0.688 (+0.027) | **0.689 (+0.001)** ✓ |
| Citation recall | jaka część oczekiwanych artykułów została zacytowana w odpowiedzi | 72.1% | 73.3% (+1.2 p.p.) | **75.1% (+1.8 p.p.)** ✓ |
| Citation precision | jaka część cytowanych artykułów jest wśród oczekiwanych (bez odmów) | **82.1%** ✓ | 77.9% (-4.3 p.p.) | 78.4% (+0.6 p.p.) |
| Poprawne odmowy (oos) | odsetek pytań spoza zakresu, na które system odmówił odpowiedzi | 100.0% | 100.0% (+0.0 p.p.) | 100.0% (+0.0 p.p.) |
| Fałszywe odmowy (w zakresie) | odsetek pytań z zakresu, na które system odmówił, choć odpowiedź jest w ustawach | 12.1% | 7.9% (-4.3 p.p.) | **6.4% (-1.4 p.p.)** ✓ |
| Embedding cosine similarity | podobieństwo cosinusowe embeddingów odpowiedzi i odpowiedzi oczekiwanej (pytania z zakresu) | 0.700 | 0.716 (+0.016) | **0.728 (+0.012)** ✓ |
| ROUGE-L F1 | pokrycie słów z odpowiedzią oczekiwaną (najdłuższy wspólny podciąg; pytania z zakresu) | 0.396 | 0.395 (-0.002) | **0.402 (+0.007)** ✓ |
| Kontekst (znaki) | średnia łączna długość fragmentów przekazanych modelowi w jednym pytaniu | 3389 | 3254 | 3531 |
| Krok wyboru narzędzia | odsetek pytań, w których model decydował o narzędziu (pytanie złożone lub odmowa; E3) | – | – | 48.4% |
| Użycie narzędzia | odsetek kroków wyboru, w których narzędzie zwróciło nowe fragmenty (E3) | – | – | 39.5% |
| Czas – średnia | średni czas odpowiedzi (wyszukiwanie + generacja) | 3.87 s | **2.97 s (-0.90)** ✓ | 4.16 s (+1.19) |
| Czas – mediana | mediana czasu odpowiedzi | 2.99 s | **2.47 s (-0.52)** ✓ | 3.71 s (+1.24) |

**Pogrubienie i ✓** – lepsza wartość w wierszu (wyższa; dla fałszywych odmów i czasu – niższa). Długość kontekstu nie jest oceniana.

Recall i MRR liczone na poziomie artykułu (`eli` + `art`) wśród pobranych fragmentów; citation recall / precision – wśród cytowanych. Podobieństwo i ROUGE-L tylko dla pytań z zakresu.

## 3. Wyniki według typu pytania

### `easy` (101 pytań)

| metryka | **stage_1** | **stage_2** | **stage_3** |
|---|---|---|---|
| Ocena ręczna (poprawne) | **82.2% (101/101)** ✓ | 80.2% (-2.0 p.p.) (101/101) | 81.2% (+1.0 p.p.) (101/101) |
| Retrieval recall@k | **85.2%** ✓ | 83.2% (-2.0 p.p.) | 84.2% (+1.0 p.p.) |
| Citation recall | **82.2%** ✓ | 81.2% (-1.0 p.p.) | **82.2% (+1.0 p.p.)** ✓ |
| Poprawne odmowy (oos) | – | – | – |
| Embedding cosine similarity | **0.710** ✓ | 0.697 (-0.014) | 0.703 (+0.007) |
| Czas – średnia | 3.47 s | **2.57 s (-0.90)** ✓ | 3.10 s (+0.53) |

### `multi` (39 pytań)

| metryka | **stage_1** | **stage_2** | **stage_3** |
|---|---|---|---|
| Ocena ręczna (poprawne) | **38.5% (39/39)** ✓ | 33.3% (-5.1 p.p.) (39/39) | **38.5% (+5.1 p.p.) (39/39)** ✓ |
| Retrieval recall@k | 54.9% | 61.3% (+6.4 p.p.) | **65.2% (+3.8 p.p.)** ✓ |
| Citation recall | 45.9% | 53.0% (+7.1 p.p.) | **56.8% (+3.8 p.p.)** ✓ |
| Poprawne odmowy (oos) | – | – | – |
| Embedding cosine similarity | 0.674 | 0.766 (+0.091) | **0.791 (+0.025)** ✓ |
| Czas – średnia | 5.20 s | **4.52 s (-0.68)** ✓ | 6.74 s (+2.22) |

### `oos` (17 pytań)

| metryka | **stage_1** | **stage_2** | **stage_3** |
|---|---|---|---|
| Ocena ręczna (poprawne) | 100.0% (17/17) | 100.0% (+0.0 p.p.) (17/17) | 100.0% (+0.0 p.p.) (17/17) |
| Retrieval recall@k | – | – | – |
| Citation recall | – | – | – |
| Poprawne odmowy (oos) | 100.0% | 100.0% (+0.0 p.p.) | 100.0% (+0.0 p.p.) |
| Embedding cosine similarity | – | – | – |
| Czas – średnia | 3.26 s | **1.80 s (-1.46)** ✓ | 4.60 s (+2.80) |

## 4. Tabela przeglądowa wyników i miejsce na ocenę ręczną

> **Ocena ręczna:** `make eval-grade` ocenia interaktywnie odpowiedzi ostatniego przebiegu, a `make eval-grade RUN=eval/results/….json` – wskazanego (`1` = poprawna / poprawna odmowa, `0` = błędna, wtedy także kategoria błędu i notatka); potem `make eval-report` odświeża ten raport.

### stage_1

| ID | typ | Recall | Cit. recall | Emb. sim | ROUGE-L | czas | odmowa | ocena (0/1) | kategoria błędu | notatka |
|---|---|---|---|---|---|---|---|---|---|---|
| `easy-01` | easy | 1.000 | 1.000 | 0.836 | 0.193 | 7.8 s | – | **1** |  |  |
| `easy-02` | easy | 1.000 | 1.000 | 0.946 | 0.769 | 1.3 s | – | **1** |  |  |
| `easy-03` | easy | 1.000 | 1.000 | 0.768 | 0.129 | 1.4 s | – | **1** |  | brak domknięcia cudzysłowu w odpowiedzi |
| `easy-04` | easy | 1.000 | 1.000 | 0.849 | 0.857 | 2.2 s | – | **1** |  | niepotrzebnie dodane zwana dalej "Agencją, niedokmnięcie cudzysłowu |
| `easy-05` | easy | 1.000 | 1.000 | 0.867 | 0.000 | 1.4 s | – | **1** |  |  |
| `easy-06` | easy | 1.000 | 1.000 | 0.875 | 0.471 | 2.0 s | – | **1** |  | poprawna odpowiedź, ale dodano niepotrzebny szczegół |
| `easy-07` | easy | 0.000 | 0.000 | 0.846 | 0.560 | 1.8 s | – | **1** |  |  |
| `easy-08` | easy | 1.000 | 1.000 | 0.788 | 0.405 | 2.9 s | – | **0** | błąd wyszukiwania | agent nie wyminienił organów z nazwy tylko wskazał miejsce w ustawie gdzie są wymienione |
| `easy-09` | easy | 1.000 | 1.000 | 0.967 | 0.875 | 1.8 s | – | **1** |  |  |
| `easy-10` | easy | 1.000 | 1.000 | 0.939 | 0.789 | 2.1 s | – | **1** |  |  |
| `easy-11` | easy | 1.000 | 1.000 | 0.948 | 0.389 | 2.0 s | – | **1** |  |  |
| `multi-1act-01` | multi | 1.000 | 1.000 | 0.857 | 0.603 | 2.8 s | – | **1** |  |  |
| `multi-1act-02` | multi | 1.000 | 1.000 | 0.897 | 0.647 | 3.1 s | – | **1** |  |  |
| `multi-1act-03` | multi | 0.500 | 0.000 | 0.296 | 0.100 | 1.3 s | odmowa | **1** |  |  |
| `multi-src-01` | multi | 0.000 | 0.000 | 0.307 | 0.000 | 1.4 s | odmowa | **1** |  |  |
| `multi-src-02` | multi | 0.500 | 0.500 | 0.870 | 0.440 | 3.5 s | – | **1** |  |  |
| `multi-src-03` | multi | 0.500 | 0.500 | 0.846 | 0.237 | 2.4 s | – | **0** | błąd wyszukiwania | pierwsza część odpowiedzi dobra poza błędem językowym, model nie znalazł informacji z innego pliku potrzebnych do odpowiedzi na drugą część pytania |
| `oos-01` | oos | – | – | – | – | 1.4 s | odmowa | **1** |  |  |
| `oos-02` | oos | – | – | – | – | 1.5 s | odmowa | **1** |  |  |
| `oos-03` | oos | – | – | – | – | 1.7 s | odmowa | **1** |  |  |
| `easy-12` | easy | 1.000 | 1.000 | 0.906 | 0.875 | 1.1 s | – | **1** |  |  |
| `easy-13` | easy | 1.000 | 1.000 | 0.130 | 0.000 | 1.4 s | – | **0** | błąd generacji |  |
| `easy-14` | easy | 1.000 | 1.000 | 0.702 | 0.431 | 2.0 s | – | **1** |  |  |
| `easy-15` | easy | 1.000 | 1.000 | 0.855 | 0.581 | 2.8 s | – | **1** |  |  |
| `easy-16` | easy | 1.000 | 1.000 | 0.760 | 0.500 | 3.5 s | – | **1** |  |  |
| `easy-17` | easy | 1.000 | 1.000 | 0.821 | 0.547 | 3.2 s | – | **1** |  |  |
| `easy-18` | easy | 1.000 | 1.000 | 0.805 | 0.606 | 2.2 s | – | **1** |  |  |
| `easy-19` | easy | 1.000 | 1.000 | 0.995 | 0.929 | 1.9 s | – | **1** |  |  |
| `easy-20` | easy | 1.000 | 1.000 | 0.738 | 0.667 | 2.9 s | – | **1** |  |  |
| `easy-21` | easy | 1.000 | 1.000 | 0.946 | 0.829 | 1.8 s | – | **0** | błąd generacji |  |
| `multi-1act-04` | multi | 1.000 | 0.500 | 0.712 | 0.388 | 4.7 s | – | **1** |  |  |
| `multi-1act-05` | multi | 1.000 | 1.000 | 0.875 | 0.481 | 4.6 s | – | **1** |  |  |
| `easy-22` | easy | 1.000 | 1.000 | 0.731 | 0.276 | 3.1 s | – | **0** | błąd generacji |  |
| `easy-23` | easy | 0.000 | 0.000 | 0.695 | 0.132 | 2.4 s | – | **0** | błąd wyszukiwania |  |
| `easy-24` | easy | 1.000 | 1.000 | 0.506 | 0.615 | 1.4 s | – | **1** |  |  |
| `easy-25` | easy | 1.000 | 1.000 | 0.947 | 0.686 | 2.1 s | – | **1** |  |  |
| `easy-26` | easy | 1.000 | 1.000 | 0.835 | 0.741 | 1.6 s | – | **1** |  |  |
| `easy-27` | easy | 1.000 | 1.000 | 0.825 | 0.808 | 2.0 s | – | **1** |  |  |
| `multi-1act-06` | multi | 0.500 | 0.500 | 0.648 | 0.113 | 5.7 s | – | **0** | błąd wyszukiwania |  |
| `multi-1act-07` | multi | 0.000 | 0.000 | 0.318 | 0.085 | 1.3 s | odmowa | **0** | fałszywa odmowa |  |
| `easy-28` | easy | 1.000 | 1.000 | 0.665 | 0.118 | 3.5 s | – | **1** |  |  |
| `easy-29` | easy | 1.000 | 1.000 | 0.670 | 0.769 | 1.8 s | – | **1** |  |  |
| `easy-30` | easy | 0.000 | 0.000 | 0.271 | 0.061 | 1.3 s | odmowa | **0** | fałszywa odmowa |  |
| `easy-31` | easy | 1.000 | 0.000 | 0.815 | 0.586 | 2.7 s | – | **1** |  |  |
| `easy-32` | easy | 1.000 | 1.000 | 0.771 | 0.667 | 1.5 s | – | **1** |  |  |
| `multi-1act-08` | multi | 1.000 | 1.000 | 0.810 | 0.447 | 3.4 s | – | **1** |  |  |
| `multi-1act-09` | multi | 0.500 | 0.500 | 0.766 | 0.323 | 2.8 s | – | **0** | błąd wyszukiwania |  |
| `easy-33` | easy | 1.000 | 1.000 | 0.695 | 0.639 | 3.1 s | – | **1** |  |  |
| `easy-34` | easy | 1.000 | 1.000 | 0.926 | 0.719 | 2.5 s | – | **1** |  |  |
| `easy-35` | easy | 1.000 | 1.000 | 0.614 | 0.143 | 2.7 s | – | **1** |  |  |
| `easy-36` | easy | 1.000 | 1.000 | 0.774 | 0.400 | 2.4 s | – | **1** |  |  |
| `multi-1act-10` | multi | 0.500 | 0.500 | 0.834 | 0.357 | 4.5 s | – | **0** | błąd wyszukiwania |  |
| `easy-37` | easy | 0.000 | 0.000 | 0.285 | 0.000 | 1.4 s | odmowa | **0** | fałszywa odmowa |  |
| `easy-38` | easy | 1.000 | 1.000 | 0.876 | 0.475 | 2.5 s | – | **1** |  |  |
| `easy-39` | easy | 1.000 | 1.000 | 0.691 | 0.578 | 1.9 s | – | **1** |  |  |
| `easy-40` | easy | 1.000 | 1.000 | 0.662 | 0.160 | 1.6 s | – | **1** |  |  |
| `easy-41` | easy | 1.000 | 1.000 | 0.581 | 0.438 | 2.0 s | – | **1** |  |  |
| `easy-42` | easy | 0.000 | 0.000 | 0.154 | 0.061 | 1.4 s | odmowa | **0** | fałszywa odmowa |  |
| `multi-1act-11` | multi | 1.000 | 1.000 | 0.832 | 0.390 | 2.8 s | – | **1** |  |  |
| `multi-1act-12` | multi | 0.500 | 0.500 | 0.655 | 0.260 | 3.2 s | – | **0** | błąd wyszukiwania |  |
| `easy-43` | easy | 1.000 | 1.000 | 0.424 | 0.615 | 2.1 s | – | **1** |  |  |
| `easy-44` | easy | 1.000 | 1.000 | 0.920 | 0.800 | 1.8 s | – | **1** |  |  |
| `easy-45` | easy | 1.000 | 1.000 | 0.863 | 0.621 | 2.2 s | – | **1** |  |  |
| `easy-46` | easy | 1.000 | 1.000 | 0.864 | 0.575 | 2.7 s | – | **1** |  |  |
| `easy-47` | easy | 1.000 | 1.000 | 0.747 | 0.185 | 9.6 s | – | **1** |  |  |
| `easy-48` | easy | 1.000 | 1.000 | 0.645 | 0.276 | 2.3 s | – | **1** |  |  |
| `multi-1act-13` | multi | 1.000 | 1.000 | 0.850 | 0.642 | 3.3 s | – | **1** |  |  |
| `easy-49` | easy | 1.000 | 1.000 | 0.700 | 0.762 | 1.6 s | – | **1** |  |  |
| `easy-50` | easy | 1.000 | 1.000 | 0.832 | 0.875 | 1.9 s | – | **1** |  |  |
| `easy-51` | easy | 1.000 | 1.000 | 0.794 | 0.462 | 3.3 s | – | **1** |  |  |
| `easy-52` | easy | 1.000 | 1.000 | 0.860 | 0.621 | 2.1 s | – | **1** |  |  |
| `easy-53` | easy | 0.500 | 0.500 | 0.874 | 0.636 | 2.1 s | – | **1** |  |  |
| `multi-1act-14` | multi | 1.000 | 0.500 | 0.759 | 0.345 | 3.0 s | – | **1** |  |  |
| `easy-54` | easy | 0.500 | 0.500 | 0.564 | 0.179 | 2.8 s | – | **0** | błąd wyszukiwania |  |
| `easy-55` | easy | 1.000 | 1.000 | 0.830 | 0.600 | 3.0 s | – | **1** |  |  |
| `easy-56` | easy | 1.000 | 1.000 | 0.665 | 0.333 | 1.9 s | – | **1** |  |  |
| `easy-57` | easy | 1.000 | 0.000 | 0.760 | 0.213 | 2.1 s | – | **1** |  |  |
| `easy-58` | easy | 1.000 | 1.000 | 0.674 | 0.273 | 2.8 s | – | **1** |  |  |
| `easy-59` | easy | 0.000 | 0.000 | 0.150 | 0.000 | 1.8 s | odmowa | **0** | fałszywa odmowa |  |
| `multi-1act-15` | multi | 0.500 | 0.500 | 0.760 | 0.330 | 3.1 s | – | **0** | błąd wyszukiwania |  |
| `easy-60` | easy | 1.000 | 1.000 | 0.940 | 0.636 | 2.1 s | – | **1** |  |  |
| `easy-61` | easy | 1.000 | 1.000 | 0.795 | 0.667 | 2.6 s | – | **1** |  |  |
| `easy-62` | easy | 1.000 | 1.000 | 0.883 | 0.551 | 2.9 s | – | **1** |  |  |
| `easy-63` | easy | 1.000 | 1.000 | 0.540 | 0.000 | 1.6 s | – | **1** |  |  |
| `easy-64` | easy | 1.000 | 1.000 | 0.518 | 0.148 | 1.5 s | – | **1** |  |  |
| `easy-65` | easy | 1.000 | 1.000 | 0.616 | 0.365 | 5.8 s | – | **1** |  |  |
| `easy-66` | easy | 1.000 | 1.000 | 0.653 | 0.203 | 2.6 s | – | **1** |  |  |
| `multi-1act-16` | multi | 1.000 | 0.500 | 0.830 | 0.270 | 2.9 s | – | **1** |  |  |
| `multi-1act-17` | multi | 0.250 | 0.250 | 0.610 | 0.100 | 3.2 s | – | **0** | błąd wyszukiwania |  |
| `easy-67` | easy | 1.000 | 1.000 | 0.632 | 0.375 | 1.5 s | – | **1** |  |  |
| `easy-68` | easy | 0.000 | 0.000 | 0.606 | 0.125 | 3.1 s | – | **0** | błąd wyszukiwania |  |
| `easy-69` | easy | 1.000 | 1.000 | 0.689 | 0.542 | 2.8 s | – | **1** |  |  |
| `easy-70` | easy | 1.000 | 1.000 | 0.711 | 0.603 | 3.3 s | – | **1** |  |  |
| `easy-71` | easy | 0.000 | 0.000 | 0.698 | 0.132 | 3.1 s | – | **1** |  |  |
| `multi-1act-18` | multi | 0.000 | 0.000 | 0.170 | 0.041 | 1.3 s | odmowa | **0** | fałszywa odmowa |  |
| `easy-72` | easy | 1.000 | 1.000 | 0.781 | 0.256 | 3.8 s | – | **1** |  |  |
| `easy-73` | easy | 1.000 | 1.000 | 0.659 | 0.264 | 2.9 s | – | **1** |  |  |
| `easy-74` | easy | 1.000 | 1.000 | 0.833 | 0.565 | 2.0 s | – | **1** |  |  |
| `easy-75` | easy | 1.000 | 1.000 | 0.638 | 0.389 | 2.1 s | – | **1** |  |  |
| `easy-76` | easy | 0.000 | 0.000 | 0.245 | 0.000 | 2.0 s | odmowa | **0** | fałszywa odmowa |  |
| `multi-1act-19` | multi | 1.000 | 1.000 | 0.783 | 0.308 | 4.0 s | – | **1** |  |  |
| `easy-77` | easy | 1.000 | 1.000 | 0.665 | 0.273 | 1.9 s | – | **1** |  |  |
| `easy-78` | easy | 0.000 | 0.000 | 0.278 | 0.080 | 1.9 s | odmowa | **0** | fałszywa odmowa |  |
| `easy-79` | easy | 1.000 | 1.000 | 0.860 | 0.407 | 5.8 s | – | **1** |  |  |
| `easy-80` | easy | 1.000 | 0.000 | 0.343 | 0.286 | 4.2 s | – | **1** |  |  |
| `easy-81` | easy | 1.000 | 1.000 | 0.773 | 0.897 | 5.4 s | – | **1** |  |  |
| `multi-1act-20` | multi | 0.500 | 0.500 | 0.787 | 0.294 | 12.9 s | – | **0** | błąd wyszukiwania |  |
| `easy-82` | easy | 1.000 | 1.000 | 0.857 | 0.318 | 5.0 s | – | **1** |  |  |
| `easy-83` | easy | 0.000 | 0.000 | 0.272 | 0.000 | 4.3 s | odmowa | **0** | fałszywa odmowa |  |
| `easy-84` | easy | 1.000 | 1.000 | 0.792 | 0.591 | 6.0 s | – | **1** |  |  |
| `easy-85` | easy | 1.000 | 1.000 | 0.550 | 0.783 | 5.3 s | – | **1** |  |  |
| `easy-86` | easy | 1.000 | 1.000 | 0.763 | 0.170 | 11.0 s | – | **1** |  |  |
| `multi-1act-21` | multi | 0.000 | 0.000 | 0.290 | 0.070 | 4.3 s | odmowa | **0** | fałszywa odmowa |  |
| `easy-87` | easy | 0.000 | 0.000 | 0.514 | 0.118 | 8.1 s | – | **0** | błąd wyszukiwania |  |
| `easy-88` | easy | 0.000 | 0.000 | 0.530 | 0.165 | 9.3 s | – | **0** | błąd wyszukiwania |  |
| `easy-89` | easy | 1.000 | 1.000 | 0.807 | 0.444 | 7.6 s | – | **1** |  |  |
| `easy-90` | easy | 1.000 | 1.000 | 0.826 | 0.380 | 7.9 s | – | **1** |  |  |
| `easy-91` | easy | 1.000 | 1.000 | 0.693 | 0.514 | 10.9 s | – | **1** |  |  |
| `multi-1act-22` | multi | 0.500 | 0.500 | 0.859 | 0.217 | 12.0 s | – | **0** | błąd wyszukiwania |  |
| `multi-1act-23` | multi | 0.000 | 0.000 | 0.716 | 0.123 | 16.6 s | – | **0** | błąd wyszukiwania |  |
| `easy-92` | easy | 1.000 | 1.000 | 0.654 | 0.278 | 4.0 s | – | **1** |  |  |
| `easy-93` | easy | 1.000 | 1.000 | 0.836 | 0.204 | 16.6 s | – | **1** |  |  |
| `easy-94` | easy | 1.000 | 1.000 | 0.764 | 0.761 | 8.6 s | – | **1** |  |  |
| `easy-95` | easy | 1.000 | 1.000 | 0.858 | 0.595 | 5.0 s | – | **1** |  |  |
| `easy-96` | easy | 1.000 | 1.000 | 0.853 | 0.760 | 5.2 s | – | **0** | błąd generacji |  |
| `easy-97` | easy | 1.000 | 1.000 | 0.729 | 0.350 | 5.9 s | – | **1** |  |  |
| `multi-1act-24` | multi | 1.000 | 0.500 | 0.751 | 0.235 | 4.6 s | – | **1** |  |  |
| `easy-98` | easy | 0.000 | 0.000 | 0.237 | 0.000 | 3.6 s | odmowa | **0** | fałszywa odmowa |  |
| `easy-99` | easy | 1.000 | 1.000 | 0.801 | 0.418 | 6.9 s | – | **1** |  |  |
| `easy-100` | easy | 1.000 | 1.000 | 0.873 | 0.667 | 7.7 s | – | **1** |  |  |
| `easy-101` | easy | 1.000 | 1.000 | 0.720 | 0.622 | 5.4 s | – | **1** |  |  |
| `multi-src-04` | multi | 0.333 | 0.333 | 0.836 | 0.290 | 11.2 s | – | **0** | błąd wyszukiwania |  |
| `multi-src-05` | multi | 0.500 | 0.500 | 0.832 | 0.256 | 8.9 s | – | **0** | błąd wyszukiwania |  |
| `multi-src-06` | multi | 1.000 | 1.000 | 0.965 | 0.739 | 5.2 s | – | **0** | błąd generacji |  |
| `multi-src-07` | multi | 0.500 | 0.500 | 0.881 | 0.286 | 6.5 s | – | **0** | błąd wyszukiwania |  |
| `multi-src-08` | multi | 0.500 | 0.500 | 0.579 | 0.364 | 9.2 s | – | **0** | błąd wyszukiwania |  |
| `multi-src-09` | multi | 0.000 | 0.000 | 0.238 | 0.043 | 3.6 s | odmowa | **0** | fałszywa odmowa |  |
| `multi-src-10` | multi | 0.333 | 0.333 | 0.791 | 0.444 | 6.6 s | – | **0** | błąd wyszukiwania |  |
| `multi-src-11` | multi | 0.500 | 0.000 | 0.328 | 0.118 | 3.6 s | odmowa | **0** | fałszywa odmowa |  |
| `multi-src-12` | multi | 0.000 | 0.000 | 0.191 | 0.000 | 3.8 s | odmowa | **0** | fałszywa odmowa |  |
| `multi-src-13` | multi | 1.000 | 1.000 | 0.911 | 0.274 | 16.1 s | – | **1** |  |  |
| `multi-src-14` | multi | 0.500 | 0.000 | 0.815 | 0.429 | 5.7 s | – | **0** | błąd wyszukiwania |  |
| `multi-src-15` | multi | 0.000 | 0.000 | 0.247 | 0.000 | 3.8 s | odmowa | **0** | fałszywa odmowa |  |
| `oos-04` | oos | – | – | – | – | 3.6 s | odmowa | **1** |  |  |
| `oos-05` | oos | – | – | – | – | 4.1 s | odmowa | **1** |  |  |
| `oos-06` | oos | – | – | – | – | 4.5 s | odmowa | **1** |  |  |
| `oos-07` | oos | – | – | – | – | 2.9 s | odmowa | **1** |  |  |
| `oos-08` | oos | – | – | – | – | 4.1 s | odmowa | **1** |  |  |
| `oos-09` | oos | – | – | – | – | 3.7 s | odmowa | **1** |  |  |
| `oos-10` | oos | – | – | – | – | 3.0 s | odmowa | **1** |  |  |
| `oos-11` | oos | – | – | – | – | 4.2 s | odmowa | **1** |  |  |
| `oos-12` | oos | – | – | – | – | 3.8 s | odmowa | **1** |  |  |
| `oos-13` | oos | – | – | – | – | 3.4 s | odmowa | **1** |  |  |
| `oos-14` | oos | – | – | – | – | 3.3 s | odmowa | **1** |  |  |
| `oos-15` | oos | – | – | – | – | 3.5 s | odmowa | **1** |  |  |
| `oos-16` | oos | – | – | – | – | 3.8 s | odmowa | **1** |  |  |
| `oos-17` | oos | – | – | – | – | 3.0 s | odmowa | **1** |  |  |

### stage_2

| ID | typ | Recall | Cit. recall | Emb. sim | ROUGE-L | czas | odmowa | ocena (0/1) | kategoria błędu | notatka |
|---|---|---|---|---|---|---|---|---|---|---|
| `easy-01` | easy | 1.000 | 1.000 | 0.854 | 0.258 | 7.3 s | – | **1** |  |  |
| `easy-02` | easy | 1.000 | 1.000 | 0.946 | 0.769 | 1.4 s | – | **1** |  |  |
| `easy-03` | easy | 1.000 | 1.000 | 0.719 | 0.148 | 1.3 s | – | **1** |  |  |
| `easy-04` | easy | 0.000 | 0.000 | 0.723 | 0.258 | 3.2 s | – | **0** | błąd wyszukiwania |  |
| `easy-05` | easy | 1.000 | 1.000 | 0.732 | 0.000 | 1.4 s | – | **1** |  |  |
| `easy-06` | easy | 1.000 | 1.000 | 0.937 | 0.696 | 1.7 s | – | **1** |  |  |
| `easy-07` | easy | 0.000 | 0.000 | 0.846 | 0.560 | 1.8 s | – | **1** |  |  |
| `easy-08` | easy | 1.000 | 1.000 | 0.916 | 0.488 | 3.8 s | – | **1** |  |  |
| `easy-09` | easy | 1.000 | 1.000 | 0.967 | 0.875 | 1.9 s | – | **1** |  |  |
| `easy-10` | easy | 1.000 | 1.000 | 0.939 | 0.789 | 2.0 s | – | **1** |  |  |
| `easy-11` | easy | 1.000 | 1.000 | 0.948 | 0.389 | 2.0 s | – | **1** |  |  |
| `multi-1act-01` | multi | 1.000 | 0.500 | 0.880 | 0.649 | 4.6 s | – | **1** |  |  |
| `multi-1act-02` | multi | 1.000 | 1.000 | 0.881 | 0.298 | 8.3 s | – | **0** | błąd generacji |  |
| `multi-1act-03` | multi | 0.500 | 0.500 | 0.727 | 0.486 | 4.9 s | – | **0** | błąd wyszukiwania |  |
| `multi-src-01` | multi | 0.000 | 0.000 | 0.307 | 0.000 | 3.0 s | odmowa | **1** |  |  |
| `multi-src-02` | multi | 0.500 | 0.500 | 0.859 | 0.395 | 4.0 s | – | **0** | błąd wyszukiwania |  |
| `multi-src-03` | multi | 0.500 | 0.500 | 0.899 | 0.218 | 4.6 s | – | **0** | błąd wyszukiwania |  |
| `oos-01` | oos | – | – | – | – | 1.7 s | odmowa | **1** |  |  |
| `oos-02` | oos | – | – | – | – | 2.9 s | odmowa | **1** |  |  |
| `oos-03` | oos | – | – | – | – | 1.8 s | odmowa | **1** |  |  |
| `easy-12` | easy | 1.000 | 1.000 | 0.906 | 0.875 | 1.2 s | – | **1** |  |  |
| `easy-13` | easy | 1.000 | 1.000 | 0.141 | 0.000 | 1.7 s | – | **0** | błąd generacji |  |
| `easy-14` | easy | 1.000 | 1.000 | 0.702 | 0.431 | 2.0 s | – | **1** |  |  |
| `easy-15` | easy | 1.000 | 1.000 | 0.855 | 0.581 | 2.9 s | – | **1** |  |  |
| `easy-16` | easy | 1.000 | 1.000 | 0.886 | 0.414 | 4.0 s | – | **1** |  |  |
| `easy-17` | easy | 1.000 | 1.000 | 0.827 | 0.477 | 3.5 s | – | **1** |  |  |
| `easy-18` | easy | 1.000 | 1.000 | 0.605 | 0.222 | 3.4 s | – | **1** |  |  |
| `easy-19` | easy | 1.000 | 1.000 | 0.995 | 0.929 | 1.8 s | – | **1** |  |  |
| `easy-20` | easy | 1.000 | 1.000 | 0.739 | 0.667 | 3.0 s | – | **1** |  |  |
| `easy-21` | easy | 1.000 | 1.000 | 0.950 | 0.878 | 1.7 s | – | **1** |  |  |
| `multi-1act-04` | multi | 0.500 | 0.500 | 0.582 | 0.168 | 3.6 s | – | **0** | błąd wyszukiwania |  |
| `multi-1act-05` | multi | 1.000 | 1.000 | 0.885 | 0.316 | 8.2 s | – | **1** |  |  |
| `easy-22` | easy | 1.000 | 1.000 | 0.772 | 0.235 | 2.7 s | – | **0** | błąd generacji |  |
| `easy-23` | easy | 1.000 | 1.000 | 0.662 | 0.217 | 2.5 s | – | **0** | błąd generacji |  |
| `easy-24` | easy | 1.000 | 1.000 | 0.506 | 0.615 | 1.6 s | – | **1** |  |  |
| `easy-25` | easy | 0.000 | 0.000 | 0.290 | 0.087 | 1.4 s | odmowa | **0** | fałszywa odmowa |  |
| `easy-26` | easy | 1.000 | 1.000 | 0.614 | 0.455 | 2.2 s | – | **1** |  |  |
| `easy-27` | easy | 1.000 | 1.000 | 0.825 | 0.808 | 2.2 s | – | **1** |  |  |
| `multi-1act-06` | multi | 0.500 | 0.500 | 0.628 | 0.192 | 4.3 s | – | **1** |  |  |
| `multi-1act-07` | multi | 0.000 | 0.000 | 0.649 | 0.214 | 2.1 s | – | **0** | błąd wyszukiwania |  |
| `easy-28` | easy | 1.000 | 1.000 | 0.744 | 0.533 | 1.7 s | – | **1** |  |  |
| `easy-29` | easy | 1.000 | 1.000 | 0.670 | 0.769 | 1.7 s | – | **1** |  |  |
| `easy-30` | easy | 0.000 | 0.000 | 0.271 | 0.061 | 1.4 s | odmowa | **0** | fałszywa odmowa |  |
| `easy-31` | easy | 1.000 | 1.000 | 0.815 | 0.586 | 2.8 s | – | **1** |  |  |
| `easy-32` | easy | 1.000 | 1.000 | 0.771 | 0.667 | 1.6 s | – | **1** |  |  |
| `multi-1act-08` | multi | 0.500 | 0.500 | 0.721 | 0.343 | 2.2 s | – | **0** | błąd wyszukiwania |  |
| `multi-1act-09` | multi | 0.500 | 0.500 | 0.768 | 0.323 | 4.6 s | – | **0** | błąd wyszukiwania |  |
| `easy-33` | easy | 1.000 | 1.000 | 0.704 | 0.535 | 3.6 s | – | **1** |  |  |
| `easy-34` | easy | 1.000 | 1.000 | 0.938 | 0.754 | 2.4 s | – | **1** |  |  |
| `easy-35` | easy | 1.000 | 1.000 | 0.615 | 0.140 | 2.8 s | – | **1** |  |  |
| `easy-36` | easy | 1.000 | 1.000 | 0.774 | 0.400 | 2.5 s | – | **1** |  |  |
| `multi-1act-10` | multi | 1.000 | 0.500 | 0.898 | 0.273 | 6.6 s | – | **1** |  |  |
| `easy-37` | easy | 0.000 | 0.000 | 0.285 | 0.000 | 1.5 s | odmowa | **0** | fałszywa odmowa |  |
| `easy-38` | easy | 1.000 | 1.000 | 0.876 | 0.475 | 2.7 s | – | **1** |  |  |
| `easy-39` | easy | 1.000 | 1.000 | 0.537 | 0.368 | 1.8 s | – | **1** |  |  |
| `easy-40` | easy | 1.000 | 1.000 | 0.692 | 0.414 | 1.9 s | – | **1** |  |  |
| `easy-41` | easy | 1.000 | 1.000 | 0.581 | 0.438 | 1.9 s | – | **1** |  |  |
| `easy-42` | easy | 0.000 | 0.000 | 0.154 | 0.061 | 1.5 s | odmowa | **0** | fałszywa odmowa |  |
| `multi-1act-11` | multi | 1.000 | 1.000 | 0.756 | 0.464 | 2.1 s | – | **1** |  |  |
| `multi-1act-12` | multi | 1.000 | 1.000 | 0.818 | 0.609 | 4.6 s | – | **1** |  |  |
| `easy-43` | easy | 1.000 | 1.000 | 0.424 | 0.615 | 2.0 s | – | **1** |  |  |
| `easy-44` | easy | 1.000 | 1.000 | 0.920 | 0.800 | 1.9 s | – | **1** |  |  |
| `easy-45` | easy | 1.000 | 1.000 | 0.922 | 0.690 | 2.5 s | – | **1** |  |  |
| `easy-46` | easy | 1.000 | 1.000 | 0.864 | 0.575 | 2.8 s | – | **1** |  |  |
| `easy-47` | easy | 1.000 | 1.000 | 0.595 | 0.205 | 7.9 s | – | **1** |  |  |
| `easy-48` | easy | 1.000 | 1.000 | 0.785 | 0.382 | 2.7 s | – | **1** |  |  |
| `multi-1act-13` | multi | 1.000 | 1.000 | 0.822 | 0.538 | 3.2 s | – | **1** |  |  |
| `easy-49` | easy | 1.000 | 1.000 | 0.691 | 0.762 | 1.8 s | – | **1** |  |  |
| `easy-50` | easy | 1.000 | 1.000 | 0.832 | 0.875 | 1.9 s | – | **1** |  |  |
| `easy-51` | easy | 1.000 | 1.000 | 0.811 | 0.459 | 3.2 s | – | **1** |  |  |
| `easy-52` | easy | 1.000 | 1.000 | 0.865 | 0.667 | 2.2 s | – | **1** |  |  |
| `easy-53` | easy | 0.500 | 0.500 | 0.928 | 0.651 | 2.1 s | – | **1** |  |  |
| `multi-1act-14` | multi | 1.000 | 0.500 | 0.759 | 0.345 | 3.1 s | – | **1** |  |  |
| `easy-54` | easy | 0.500 | 0.500 | 0.564 | 0.179 | 2.9 s | – | **0** | błąd wyszukiwania |  |
| `easy-55` | easy | 1.000 | 1.000 | 0.945 | 0.714 | 2.5 s | – | **1** |  |  |
| `easy-56` | easy | 1.000 | 1.000 | 0.636 | 0.255 | 2.3 s | – | **1** |  |  |
| `easy-57` | easy | 1.000 | 1.000 | 0.760 | 0.213 | 1.9 s | – | **1** |  |  |
| `easy-58` | easy | 1.000 | 1.000 | 0.673 | 0.364 | 2.5 s | – | **1** |  |  |
| `easy-59` | easy | 0.000 | 0.000 | 0.150 | 0.000 | 1.9 s | odmowa | **0** | fałszywa odmowa |  |
| `multi-1act-15` | multi | 0.500 | 0.500 | 0.751 | 0.311 | 5.7 s | – | **0** | błąd wyszukiwania |  |
| `easy-60` | easy | 1.000 | 1.000 | 0.930 | 0.636 | 2.3 s | – | **1** |  |  |
| `easy-61` | easy | 1.000 | 1.000 | 0.857 | 0.611 | 3.0 s | – | **1** |  |  |
| `easy-62` | easy | 1.000 | 1.000 | 0.778 | 0.301 | 3.1 s | – | **0** | błąd generacji |  |
| `easy-63` | easy | 1.000 | 1.000 | 0.540 | 0.000 | 1.6 s | – | **1** |  |  |
| `easy-64` | easy | 1.000 | 1.000 | 0.518 | 0.148 | 1.6 s | – | **1** |  |  |
| `easy-65` | easy | 1.000 | 1.000 | 0.616 | 0.365 | 5.7 s | – | **1** |  |  |
| `easy-66` | easy | 1.000 | 1.000 | 0.650 | 0.200 | 4.2 s | – | **1** |  |  |
| `multi-1act-16` | multi | 0.500 | 0.500 | 0.896 | 0.167 | 2.9 s | – | **1** |  |  |
| `multi-1act-17` | multi | 0.750 | 0.500 | 0.728 | 0.194 | 4.0 s | – | **0** | błąd wyszukiwania |  |
| `easy-67` | easy | 1.000 | 1.000 | 0.629 | 0.375 | 1.6 s | – | **1** |  |  |
| `easy-68` | easy | 0.000 | 0.000 | 0.608 | 0.125 | 3.0 s | – | **0** | błąd wyszukiwania |  |
| `easy-69` | easy | 1.000 | 1.000 | 0.679 | 0.500 | 2.7 s | – | **1** |  |  |
| `easy-70` | easy | 1.000 | 1.000 | 0.660 | 0.571 | 3.2 s | – | **1** |  |  |
| `easy-71` | easy | 0.000 | 0.000 | 0.692 | 0.135 | 3.0 s | – | **1** |  |  |
| `multi-1act-18` | multi | 0.000 | 0.000 | 0.170 | 0.041 | 1.4 s | odmowa | **0** | fałszywa odmowa |  |
| `easy-72` | easy | 1.000 | 1.000 | 0.772 | 0.450 | 2.4 s | – | **1** |  |  |
| `easy-73` | easy | 1.000 | 1.000 | 0.732 | 0.356 | 4.4 s | – | **1** |  |  |
| `easy-74` | easy | 1.000 | 1.000 | 0.833 | 0.565 | 2.1 s | – | **1** |  |  |
| `easy-75` | easy | 1.000 | 1.000 | 0.638 | 0.389 | 1.9 s | – | **1** |  |  |
| `easy-76` | easy | 0.000 | 0.000 | 0.245 | 0.000 | 1.7 s | odmowa | **0** | fałszywa odmowa |  |
| `multi-1act-19` | multi | 0.500 | 0.500 | 0.699 | 0.213 | 6.5 s | – | **0** | błąd wyszukiwania |  |
| `easy-77` | easy | 1.000 | 1.000 | 0.665 | 0.273 | 2.0 s | – | **1** |  |  |
| `easy-78` | easy | 0.000 | 0.000 | 0.278 | 0.080 | 1.6 s | odmowa | **0** | fałszywa odmowa |  |
| `easy-79` | easy | 1.000 | 1.000 | 0.846 | 0.257 | 4.3 s | – | **1** |  |  |
| `easy-80` | easy | 1.000 | 0.000 | 0.391 | 0.286 | 2.2 s | – | **1** |  |  |
| `easy-81` | easy | 1.000 | 1.000 | 0.773 | 0.897 | 2.3 s | – | **1** |  |  |
| `multi-1act-20` | multi | 0.500 | 0.500 | 0.734 | 0.309 | 5.6 s | – | **0** | błąd wyszukiwania |  |
| `easy-82` | easy | 1.000 | 0.000 | 0.923 | 0.424 | 1.6 s | – | **1** |  |  |
| `easy-83` | easy | 0.000 | 0.000 | 0.272 | 0.000 | 1.6 s | odmowa | **0** | fałszywa odmowa |  |
| `easy-84` | easy | 1.000 | 1.000 | 0.792 | 0.591 | 2.2 s | – | **1** |  |  |
| `easy-85` | easy | 1.000 | 1.000 | 0.472 | 0.643 | 2.1 s | – | **1** |  |  |
| `easy-86` | easy | 1.000 | 1.000 | 0.756 | 0.259 | 3.5 s | – | **1** |  |  |
| `multi-1act-21` | multi | 0.333 | 0.333 | 0.669 | 0.252 | 4.6 s | – | **0** | błąd wyszukiwania |  |
| `easy-87` | easy | 0.000 | 0.000 | 0.514 | 0.132 | 3.3 s | – | **0** | błąd wyszukiwania |  |
| `easy-88` | easy | 0.000 | 0.000 | 0.543 | 0.168 | 4.0 s | – | **0** | błąd wyszukiwania |  |
| `easy-89` | easy | 1.000 | 1.000 | 0.807 | 0.444 | 2.9 s | – | **1** |  |  |
| `easy-90` | easy | 1.000 | 1.000 | 0.841 | 0.384 | 3.3 s | – | **1** |  |  |
| `easy-91` | easy | 1.000 | 1.000 | 0.682 | 0.452 | 4.5 s | – | **1** |  |  |
| `multi-1act-22` | multi | 0.500 | 0.500 | 0.858 | 0.208 | 3.8 s | – | **0** | błąd wyszukiwania |  |
| `multi-1act-23` | multi | 0.000 | 0.000 | 0.671 | 0.101 | 3.7 s | – | **0** | błąd wyszukiwania |  |
| `easy-92` | easy | 1.000 | 1.000 | 0.648 | 0.263 | 1.6 s | – | **1** |  |  |
| `easy-93` | easy | 1.000 | 1.000 | 0.803 | 0.232 | 5.1 s | – | **1** |  |  |
| `easy-94` | easy | 1.000 | 1.000 | 0.764 | 0.761 | 3.4 s | – | **1** |  |  |
| `easy-95` | easy | 1.000 | 1.000 | 0.843 | 0.500 | 2.2 s | – | **1** |  |  |
| `easy-96` | easy | 1.000 | 1.000 | 0.794 | 0.571 | 2.2 s | – | **0** | błąd generacji |  |
| `easy-97` | easy | 1.000 | 1.000 | 0.729 | 0.350 | 2.7 s | – | **1** |  |  |
| `multi-1act-24` | multi | 1.000 | 0.500 | 0.846 | 0.360 | 4.7 s | – | **1** |  |  |
| `easy-98` | easy | 0.000 | 0.000 | 0.237 | 0.000 | 1.7 s | odmowa | **0** | fałszywa odmowa |  |
| `easy-99` | easy | 1.000 | 1.000 | 0.801 | 0.418 | 4.6 s | – | **1** |  |  |
| `easy-100` | easy | 1.000 | 1.000 | 0.874 | 0.657 | 3.0 s | – | **1** |  |  |
| `easy-101` | easy | 0.000 | 0.000 | 0.353 | 0.056 | 2.1 s | – | **0** | błąd wyszukiwania |  |
| `multi-src-04` | multi | 0.333 | 0.333 | 0.828 | 0.330 | 5.9 s | – | **0** | błąd wyszukiwania |  |
| `multi-src-05` | multi | 0.500 | 0.500 | 0.847 | 0.286 | 5.0 s | – | **0** | błąd wyszukiwania |  |
| `multi-src-06` | multi | 1.000 | 1.000 | 0.965 | 0.739 | 3.5 s | – | **0** | błąd generacji |  |
| `multi-src-07` | multi | 1.000 | 1.000 | 0.923 | 0.361 | 4.5 s | – | **0** | błąd generacji |  |
| `multi-src-08` | multi | 0.500 | 0.500 | 0.616 | 0.295 | 4.2 s | – | **0** | błąd wyszukiwania |  |
| `multi-src-09` | multi | 0.000 | 0.000 | 0.693 | 0.302 | 4.8 s | – | **0** | błąd wyszukiwania |  |
| `multi-src-10` | multi | 1.000 | 1.000 | 0.857 | 0.469 | 6.3 s | – | **1** |  |  |
| `multi-src-11` | multi | 0.500 | 0.500 | 0.806 | 0.229 | 7.1 s | – | **0** | błąd wyszukiwania |  |
| `multi-src-12` | multi | 0.500 | 0.500 | 0.915 | 0.318 | 3.7 s | – | **0** | błąd wyszukiwania |  |
| `multi-src-13` | multi | 1.000 | 0.500 | 0.826 | 0.289 | 6.3 s | – | **0** | błąd generacji |  |
| `multi-src-14` | multi | 1.000 | 0.500 | 0.860 | 0.698 | 3.4 s | – | **1** |  |  |
| `multi-src-15` | multi | 0.500 | 0.500 | 0.870 | 0.396 | 4.9 s | – | **0** | błąd wyszukiwania |  |
| `oos-04` | oos | – | – | – | – | 1.8 s | odmowa | **1** |  |  |
| `oos-05` | oos | – | – | – | – | 1.9 s | odmowa | **1** |  |  |
| `oos-06` | oos | – | – | – | – | 1.9 s | odmowa | **1** |  |  |
| `oos-07` | oos | – | – | – | – | 1.4 s | odmowa | **1** |  |  |
| `oos-08` | oos | – | – | – | – | 2.1 s | odmowa | **1** |  |  |
| `oos-09` | oos | – | – | – | – | 1.6 s | odmowa | **1** |  |  |
| `oos-10` | oos | – | – | – | – | 1.6 s | odmowa | **1** |  |  |
| `oos-11` | oos | – | – | – | – | 2.0 s | odmowa | **1** |  |  |
| `oos-12` | oos | – | – | – | – | 1.8 s | odmowa | **1** |  |  |
| `oos-13` | oos | – | – | – | – | 1.5 s | odmowa | **1** |  |  |
| `oos-14` | oos | – | – | – | – | 1.8 s | odmowa | **1** |  |  |
| `oos-15` | oos | – | – | – | – | 1.6 s | odmowa | **1** |  |  |
| `oos-16` | oos | – | – | – | – | 1.6 s | odmowa | **1** |  |  |
| `oos-17` | oos | – | – | – | – | 1.5 s | odmowa | **1** |  |  |

### stage_3

| ID | typ | Recall | Cit. recall | Emb. sim | ROUGE-L | czas | odmowa | ocena (0/1) | kategoria błędu | notatka |
|---|---|---|---|---|---|---|---|---|---|---|
| `easy-01` | easy | 1.000 | 1.000 | 0.854 | 0.258 | 7.3 s | – | **1** |  |  |
| `easy-02` | easy | 1.000 | 1.000 | 0.946 | 0.769 | 1.3 s | – | **1** |  |  |
| `easy-03` | easy | 1.000 | 1.000 | 0.719 | 0.148 | 1.2 s | – | **1** |  |  |
| `easy-04` | easy | 0.000 | 0.000 | 0.723 | 0.258 | 3.2 s | – | **0** | błąd wyszukiwania |  |
| `easy-05` | easy | 1.000 | 1.000 | 0.732 | 0.000 | 1.3 s | – | **1** |  |  |
| `easy-06` | easy | 1.000 | 1.000 | 0.937 | 0.696 | 1.6 s | – | **1** |  |  |
| `easy-07` | easy | 0.000 | 0.000 | 0.846 | 0.560 | 1.7 s | – | **1** |  |  |
| `easy-08` | easy | 1.000 | 1.000 | 0.916 | 0.488 | 3.7 s | – | **1** |  |  |
| `easy-09` | easy | 1.000 | 1.000 | 0.967 | 0.875 | 1.9 s | – | **1** |  |  |
| `easy-10` | easy | 1.000 | 1.000 | 0.939 | 0.789 | 1.9 s | – | **1** |  |  |
| `easy-11` | easy | 1.000 | 1.000 | 0.948 | 0.389 | 3.7 s | – | **1** |  |  |
| `multi-1act-01` | multi | 1.000 | 0.500 | 0.880 | 0.649 | 6.2 s | – | **1** |  |  |
| `multi-1act-02` | multi | 1.000 | 1.000 | 0.881 | 0.298 | 10.2 s | – | **0** | błąd generacji |  |
| `multi-1act-03` | multi | 0.500 | 0.500 | 0.727 | 0.486 | 6.8 s | – | **0** | błąd wyszukiwania |  |
| `multi-src-01` | multi | 0.000 | 0.000 | 0.893 | 0.235 | 9.8 s | – | **0** | błąd wyszukiwania |  |
| `multi-src-02` | multi | 0.500 | 0.500 | 0.849 | 0.434 | 5.8 s | – | **0** | błąd wyszukiwania |  |
| `multi-src-03` | multi | 0.500 | 0.500 | 0.860 | 0.192 | 8.4 s | – | **0** | błąd wyszukiwania |  |
| `oos-01` | oos | – | – | – | – | 4.2 s | odmowa | **1** |  |  |
| `oos-02` | oos | – | – | – | – | 5.4 s | odmowa | **1** |  |  |
| `oos-03` | oos | – | – | – | – | 3.8 s | odmowa | **1** |  |  |
| `easy-12` | easy | 1.000 | 1.000 | 0.906 | 0.875 | 1.2 s | – | **1** |  |  |
| `easy-13` | easy | 1.000 | 1.000 | 0.141 | 0.000 | 1.7 s | – | **0** | błąd generacji |  |
| `easy-14` | easy | 1.000 | 1.000 | 0.702 | 0.431 | 2.0 s | – | **1** |  |  |
| `easy-15` | easy | 1.000 | 1.000 | 0.855 | 0.581 | 2.9 s | – | **1** |  |  |
| `easy-16` | easy | 1.000 | 1.000 | 0.886 | 0.414 | 4.0 s | – | **1** |  |  |
| `easy-17` | easy | 1.000 | 1.000 | 0.827 | 0.477 | 5.4 s | – | **1** |  |  |
| `easy-18` | easy | 1.000 | 1.000 | 0.605 | 0.222 | 3.5 s | – | **1** |  |  |
| `easy-19` | easy | 1.000 | 1.000 | 0.995 | 0.929 | 1.9 s | – | **1** |  |  |
| `easy-20` | easy | 1.000 | 1.000 | 0.739 | 0.667 | 3.1 s | – | **1** |  |  |
| `easy-21` | easy | 1.000 | 1.000 | 0.950 | 0.878 | 1.8 s | – | **1** |  |  |
| `multi-1act-04` | multi | 1.000 | 1.000 | 0.782 | 0.368 | 6.2 s | – | **1** |  |  |
| `multi-1act-05` | multi | 1.000 | 1.000 | 0.885 | 0.316 | 10.2 s | – | **1** |  |  |
| `easy-22` | easy | 1.000 | 1.000 | 0.772 | 0.235 | 2.7 s | – | **0** | błąd generacji |  |
| `easy-23` | easy | 1.000 | 1.000 | 0.662 | 0.217 | 2.6 s | – | **0** | błąd generacji |  |
| `easy-24` | easy | 1.000 | 1.000 | 0.506 | 0.615 | 1.6 s | – | **1** |  |  |
| `easy-25` | easy | 1.000 | 1.000 | 0.946 | 0.714 | 5.9 s | – | **1** |  |  |
| `easy-26` | easy | 1.000 | 1.000 | 0.614 | 0.455 | 2.2 s | – | **1** |  |  |
| `easy-27` | easy | 1.000 | 1.000 | 0.825 | 0.808 | 2.2 s | – | **1** |  |  |
| `multi-1act-06` | multi | 0.500 | 0.500 | 0.628 | 0.192 | 6.4 s | – | **1** |  |  |
| `multi-1act-07` | multi | 0.000 | 0.000 | 0.649 | 0.214 | 3.8 s | – | **0** | błąd wyszukiwania |  |
| `easy-28` | easy | 1.000 | 1.000 | 0.744 | 0.533 | 1.8 s | – | **1** |  |  |
| `easy-29` | easy | 1.000 | 1.000 | 0.670 | 0.769 | 1.7 s | – | **1** |  |  |
| `easy-30` | easy | 0.000 | 0.000 | 0.271 | 0.061 | 4.5 s | odmowa | **0** | fałszywa odmowa |  |
| `easy-31` | easy | 1.000 | 1.000 | 0.815 | 0.586 | 2.8 s | – | **1** |  |  |
| `easy-32` | easy | 1.000 | 1.000 | 0.771 | 0.667 | 1.6 s | – | **1** |  |  |
| `multi-1act-08` | multi | 0.500 | 0.500 | 0.721 | 0.343 | 3.9 s | – | **0** | błąd wyszukiwania |  |
| `multi-1act-09` | multi | 0.500 | 0.500 | 0.768 | 0.323 | 6.2 s | – | **0** | błąd wyszukiwania |  |
| `easy-33` | easy | 1.000 | 1.000 | 0.704 | 0.535 | 3.6 s | – | **1** |  |  |
| `easy-34` | easy | 1.000 | 1.000 | 0.938 | 0.754 | 2.4 s | – | **1** |  |  |
| `easy-35` | easy | 1.000 | 1.000 | 0.615 | 0.140 | 2.9 s | – | **1** |  |  |
| `easy-36` | easy | 1.000 | 1.000 | 0.774 | 0.400 | 2.5 s | – | **1** |  |  |
| `multi-1act-10` | multi | 1.000 | 0.500 | 0.898 | 0.273 | 8.6 s | – | **1** |  |  |
| `easy-37` | easy | 0.000 | 0.000 | 0.285 | 0.000 | 4.8 s | odmowa | **0** | fałszywa odmowa |  |
| `easy-38` | easy | 1.000 | 1.000 | 0.876 | 0.475 | 4.4 s | – | **1** |  |  |
| `easy-39` | easy | 1.000 | 1.000 | 0.537 | 0.368 | 1.8 s | – | **1** |  |  |
| `easy-40` | easy | 1.000 | 1.000 | 0.692 | 0.414 | 1.9 s | – | **1** |  |  |
| `easy-41` | easy | 1.000 | 1.000 | 0.581 | 0.438 | 1.9 s | – | **1** |  |  |
| `easy-42` | easy | 0.000 | 0.000 | 0.154 | 0.061 | 4.8 s | odmowa | **0** | fałszywa odmowa |  |
| `multi-1act-11` | multi | 1.000 | 1.000 | 0.756 | 0.464 | 3.7 s | – | **1** |  |  |
| `multi-1act-12` | multi | 1.000 | 1.000 | 0.818 | 0.609 | 12.8 s | – | **1** |  |  |
| `easy-43` | easy | 1.000 | 1.000 | 0.424 | 0.615 | 2.0 s | – | **1** |  |  |
| `easy-44` | easy | 1.000 | 1.000 | 0.920 | 0.800 | 1.8 s | – | **1** |  |  |
| `easy-45` | easy | 1.000 | 1.000 | 0.922 | 0.690 | 2.5 s | – | **1** |  |  |
| `easy-46` | easy | 1.000 | 1.000 | 0.864 | 0.575 | 2.8 s | – | **1** |  |  |
| `easy-47` | easy | 1.000 | 1.000 | 0.595 | 0.205 | 8.0 s | – | **1** |  |  |
| `easy-48` | easy | 1.000 | 1.000 | 0.785 | 0.382 | 2.7 s | – | **1** |  |  |
| `multi-1act-13` | multi | 1.000 | 1.000 | 0.822 | 0.538 | 4.7 s | – | **1** |  |  |
| `easy-49` | easy | 1.000 | 1.000 | 0.691 | 0.762 | 1.8 s | – | **1** |  |  |
| `easy-50` | easy | 1.000 | 1.000 | 0.832 | 0.875 | 3.2 s | – | **1** |  |  |
| `easy-51` | easy | 1.000 | 1.000 | 0.811 | 0.459 | 3.2 s | – | **1** |  |  |
| `easy-52` | easy | 1.000 | 1.000 | 0.865 | 0.667 | 2.2 s | – | **1** |  |  |
| `easy-53` | easy | 0.500 | 0.500 | 0.928 | 0.651 | 2.1 s | – | **1** |  |  |
| `multi-1act-14` | multi | 1.000 | 0.500 | 0.759 | 0.345 | 3.1 s | – | **1** |  |  |
| `easy-54` | easy | 0.500 | 0.500 | 0.564 | 0.179 | 4.5 s | – | **0** | błąd wyszukiwania |  |
| `easy-55` | easy | 1.000 | 1.000 | 0.945 | 0.714 | 4.3 s | – | **1** |  |  |
| `easy-56` | easy | 1.000 | 1.000 | 0.636 | 0.255 | 2.3 s | – | **1** |  |  |
| `easy-57` | easy | 1.000 | 1.000 | 0.760 | 0.213 | 2.0 s | – | **1** |  |  |
| `easy-58` | easy | 1.000 | 1.000 | 0.673 | 0.364 | 2.5 s | – | **1** |  |  |
| `easy-59` | easy | 0.000 | 0.000 | 0.150 | 0.000 | 5.2 s | odmowa | **0** | fałszywa odmowa |  |
| `multi-1act-15` | multi | 0.500 | 0.500 | 0.751 | 0.311 | 7.6 s | – | **0** | błąd wyszukiwania |  |
| `easy-60` | easy | 1.000 | 1.000 | 0.930 | 0.636 | 3.9 s | – | **1** |  |  |
| `easy-61` | easy | 1.000 | 1.000 | 0.857 | 0.611 | 4.9 s | – | **1** |  |  |
| `easy-62` | easy | 1.000 | 1.000 | 0.778 | 0.301 | 3.1 s | – | **0** | błąd generacji |  |
| `easy-63` | easy | 1.000 | 1.000 | 0.540 | 0.000 | 1.7 s | – | **1** |  |  |
| `easy-64` | easy | 1.000 | 1.000 | 0.518 | 0.148 | 1.7 s | – | **1** |  |  |
| `easy-65` | easy | 1.000 | 1.000 | 0.616 | 0.365 | 5.8 s | – | **1** |  |  |
| `easy-66` | easy | 1.000 | 1.000 | 0.650 | 0.200 | 6.0 s | – | **1** |  |  |
| `multi-1act-16` | multi | 0.500 | 0.500 | 0.896 | 0.167 | 3.0 s | – | **1** |  |  |
| `multi-1act-17` | multi | 0.750 | 0.500 | 0.755 | 0.191 | 9.1 s | – | **0** | błąd wyszukiwania |  |
| `easy-67` | easy | 1.000 | 1.000 | 0.629 | 0.375 | 1.6 s | – | **1** |  |  |
| `easy-68` | easy | 0.000 | 0.000 | 0.608 | 0.125 | 3.1 s | – | **0** | błąd wyszukiwania |  |
| `easy-69` | easy | 1.000 | 1.000 | 0.679 | 0.500 | 2.8 s | – | **1** |  |  |
| `easy-70` | easy | 1.000 | 1.000 | 0.660 | 0.571 | 3.2 s | – | **1** |  |  |
| `easy-71` | easy | 0.000 | 0.000 | 0.692 | 0.135 | 3.1 s | – | **1** |  |  |
| `multi-1act-18` | multi | 0.000 | 0.000 | 0.170 | 0.041 | 3.2 s | odmowa | **0** | fałszywa odmowa |  |
| `easy-72` | easy | 1.000 | 1.000 | 0.772 | 0.450 | 4.1 s | – | **1** |  |  |
| `easy-73` | easy | 1.000 | 1.000 | 0.732 | 0.356 | 4.5 s | – | **1** |  |  |
| `easy-74` | easy | 1.000 | 1.000 | 0.833 | 0.565 | 2.1 s | – | **1** |  |  |
| `easy-75` | easy | 1.000 | 1.000 | 0.638 | 0.389 | 1.8 s | – | **1** |  |  |
| `easy-76` | easy | 0.000 | 0.000 | 0.245 | 0.000 | 5.7 s | odmowa | **0** | fałszywa odmowa |  |
| `multi-1act-19` | multi | 1.000 | 1.000 | 0.771 | 0.263 | 6.7 s | – | **1** |  |  |
| `easy-77` | easy | 1.000 | 1.000 | 0.665 | 0.273 | 2.1 s | – | **1** |  |  |
| `easy-78` | easy | 0.000 | 0.000 | 0.278 | 0.080 | 3.4 s | odmowa | **0** | fałszywa odmowa |  |
| `easy-79` | easy | 1.000 | 1.000 | 0.846 | 0.257 | 4.3 s | – | **1** |  |  |
| `easy-80` | easy | 1.000 | 0.000 | 0.391 | 0.286 | 2.3 s | – | **1** |  |  |
| `easy-81` | easy | 1.000 | 1.000 | 0.773 | 0.897 | 2.3 s | – | **1** |  |  |
| `multi-1act-20` | multi | 0.500 | 0.500 | 0.734 | 0.309 | 8.0 s | – | **0** | błąd wyszukiwania |  |
| `easy-82` | easy | 1.000 | 0.000 | 0.923 | 0.424 | 1.6 s | – | **1** |  |  |
| `easy-83` | easy | 0.000 | 0.000 | 0.272 | 0.000 | 4.9 s | odmowa | **0** | fałszywa odmowa |  |
| `easy-84` | easy | 1.000 | 1.000 | 0.792 | 0.591 | 2.2 s | – | **1** |  |  |
| `easy-85` | easy | 1.000 | 1.000 | 0.472 | 0.643 | 2.1 s | – | **1** |  |  |
| `easy-86` | easy | 1.000 | 1.000 | 0.756 | 0.259 | 3.6 s | – | **1** |  |  |
| `multi-1act-21` | multi | 0.333 | 0.333 | 0.669 | 0.252 | 6.3 s | – | **0** | błąd wyszukiwania |  |
| `easy-87` | easy | 0.000 | 0.000 | 0.514 | 0.132 | 3.4 s | – | **0** | błąd wyszukiwania |  |
| `easy-88` | easy | 0.000 | 0.000 | 0.543 | 0.168 | 4.1 s | – | **0** | błąd wyszukiwania |  |
| `easy-89` | easy | 1.000 | 1.000 | 0.807 | 0.444 | 3.0 s | – | **1** |  |  |
| `easy-90` | easy | 1.000 | 1.000 | 0.841 | 0.384 | 3.3 s | – | **1** |  |  |
| `easy-91` | easy | 1.000 | 1.000 | 0.682 | 0.452 | 4.6 s | – | **1** |  |  |
| `multi-1act-22` | multi | 0.500 | 0.500 | 0.858 | 0.208 | 5.4 s | – | **0** | błąd wyszukiwania |  |
| `multi-1act-23` | multi | 0.000 | 0.000 | 0.662 | 0.096 | 5.9 s | – | **0** | błąd wyszukiwania |  |
| `easy-92` | easy | 1.000 | 1.000 | 0.648 | 0.263 | 1.7 s | – | **1** |  |  |
| `easy-93` | easy | 1.000 | 1.000 | 0.803 | 0.232 | 7.0 s | – | **1** |  |  |
| `easy-94` | easy | 1.000 | 1.000 | 0.764 | 0.761 | 3.4 s | – | **1** |  |  |
| `easy-95` | easy | 1.000 | 1.000 | 0.843 | 0.500 | 2.3 s | – | **1** |  |  |
| `easy-96` | easy | 1.000 | 1.000 | 0.794 | 0.571 | 2.2 s | – | **0** | błąd generacji |  |
| `easy-97` | easy | 1.000 | 1.000 | 0.729 | 0.350 | 2.7 s | – | **1** |  |  |
| `multi-1act-24` | multi | 1.000 | 0.500 | 0.846 | 0.360 | 6.5 s | – | **1** |  |  |
| `easy-98` | easy | 0.000 | 0.000 | 0.237 | 0.000 | 4.0 s | odmowa | **0** | fałszywa odmowa |  |
| `easy-99` | easy | 1.000 | 1.000 | 0.801 | 0.418 | 6.4 s | – | **1** |  |  |
| `easy-100` | easy | 1.000 | 1.000 | 0.874 | 0.657 | 4.7 s | – | **1** |  |  |
| `easy-101` | easy | 0.000 | 0.000 | 0.353 | 0.056 | 2.0 s | – | **0** | błąd wyszukiwania |  |
| `multi-src-04` | multi | 0.333 | 0.333 | 0.817 | 0.319 | 8.4 s | – | **0** | błąd wyszukiwania |  |
| `multi-src-05` | multi | 0.500 | 0.500 | 0.847 | 0.286 | 6.4 s | – | **0** | błąd wyszukiwania |  |
| `multi-src-06` | multi | 1.000 | 1.000 | 0.965 | 0.739 | 4.7 s | – | **0** | błąd generacji |  |
| `multi-src-07` | multi | 1.000 | 1.000 | 0.923 | 0.361 | 6.2 s | – | **0** | błąd generacji |  |
| `multi-src-08` | multi | 1.000 | 1.000 | 0.730 | 0.175 | 7.5 s | – | **1** |  |  |
| `multi-src-09` | multi | 0.000 | 0.000 | 0.763 | 0.305 | 8.4 s | – | **0** | błąd wyszukiwania |  |
| `multi-src-10` | multi | 1.000 | 1.000 | 0.857 | 0.469 | 7.7 s | – | **1** |  |  |
| `multi-src-11` | multi | 0.500 | 0.500 | 0.806 | 0.229 | 8.8 s | – | **0** | błąd wyszukiwania |  |
| `multi-src-12` | multi | 0.500 | 0.500 | 0.915 | 0.318 | 5.3 s | – | **0** | błąd wyszukiwania |  |
| `multi-src-13` | multi | 1.000 | 0.500 | 0.826 | 0.289 | 7.9 s | – | **0** | błąd generacji |  |
| `multi-src-14` | multi | 1.000 | 0.500 | 0.860 | 0.698 | 4.8 s | – | **1** |  |  |
| `multi-src-15` | multi | 0.500 | 0.500 | 0.849 | 0.396 | 8.2 s | – | **0** | błąd wyszukiwania |  |
| `oos-04` | oos | – | – | – | – | 4.1 s | odmowa | **1** |  |  |
| `oos-05` | oos | – | – | – | – | 4.2 s | odmowa | **1** |  |  |
| `oos-06` | oos | – | – | – | – | 5.8 s | odmowa | **1** |  |  |
| `oos-07` | oos | – | – | – | – | 4.5 s | odmowa | **1** |  |  |
| `oos-08` | oos | – | – | – | – | 4.2 s | odmowa | **1** |  |  |
| `oos-09` | oos | – | – | – | – | 5.0 s | odmowa | **1** |  |  |
| `oos-10` | oos | – | – | – | – | 4.7 s | odmowa | **1** |  |  |
| `oos-11` | oos | – | – | – | – | 4.7 s | odmowa | **1** |  |  |
| `oos-12` | oos | – | – | – | – | 5.9 s | odmowa | **1** |  |  |
| `oos-13` | oos | – | – | – | – | 4.8 s | odmowa | **1** |  |  |
| `oos-14` | oos | – | – | – | – | 4.2 s | odmowa | **1** |  |  |
| `oos-15` | oos | – | – | – | – | 4.9 s | odmowa | **1** |  |  |
| `oos-16` | oos | – | – | – | – | 4.2 s | odmowa | **1** |  |  |
| `oos-17` | oos | – | – | – | – | 3.5 s | odmowa | **1** |  |  |

## 5. Analiza błędów (ocena ręczna)

| kategoria | **stage_1** | **stage_2** | **stage_3** |
|---|---|---|---|
| wyszukiwanie – właściwego artykułu nie pobrano | 22 | 27 | 25 |
| generacja – artykuł pobrany, odpowiedź błędna / niepełna | 5 | 9 | 9 |
| fałszywa odmowa – odpowiedź jest w ustawach | 15 | 10 | 9 |
| odpowiedź zamiast odmowy (pytanie spoza zakresu) | 0 | 0 | 0 |

## 6. Zmienione pytania

### stage_1 → stage_2 (32 pytań)

#### `easy-04` (easy) – gorzej

- **Pytanie:** Jaki organ prowadzi Krajowy Rejestr Oznakowanych Psów i Kotów?
- **Oczekiwane źródła:** DU/2026/755 art. 2 ust. 1
- **Recall:** 100.0% → 0.0%, **ocena:** ✓ poprawna → ✗ błędna (błąd wyszukiwania)

**stage_1:**

> Krajowy Rejestr Oznakowanych Psów i Kotów (KROPiK) prowadzi Agencja Restrukturyzacji i Modernizacji Rolnictwa, zwana dalej „Agencją

**stage_2:**

> Krajowy Rejestr Oznakowanych Psów i Kotów (KROPiK) nie jest prowadzony przez organ podany w fragmentach ustaw. Fragmenty zawierają informacje jedynie o tym, że Agencja przyjmuje zgłoszenia do rejestracji [2], oraz kto ma uprawnienia do kontroli oznakowania i rejestracji (organy Inspekcji Weterynaryjnej, funkcjonariusze Policji, strażnicy straży gminnej lub wójt/burmistrz/prezydent miasta) [5].

#### `easy-08` (easy) – lepiej

- **Pytanie:** Jakie organy mogą wnioskować o porównanie danych biometrycznych lub alfanumerycznych z danymi Eurodac?
- **Oczekiwane źródła:** DU/2026/760 art. 5 ust. 1
- **Recall:** 100.0% → 100.0%, **ocena:** ✗ błędna (błąd wyszukiwania) → ✓ poprawna

**stage_1:**

> Uprawnienie do występowania z wnioskiem o porównanie danych biometrycznych lub alfanumerycznych z danymi Eurodac na potrzeby ochrony porządku publicznego przysługuje organom, o których mowa w art. 5 ust. 1 pkt 1–3 i 5–8 rozporządzenia 2024/1358 [3].

**stage_2:**

> Uprawnienie do występowania z wnioskiem o porównanie danych biometrycznych lub alfanumerycznych z danymi Eurodac na potrzeby ochrony porządku publicznego przysługuje następującym organom: Policji, Straży Granicznej, Centralnemu Biuru Antykorupcyjnemu, Agencji Bezpieczeństwa Wewnętrznego, Agencji Wywiadu, Żandarmerii Wojskowej, Służbie Ochrony Państwa, Krajowej Administracji Skarbowej oraz Służbie Kontrwywiadu Wojskowego [4].

#### `multi-1act-01` (multi) – zmiana

- **Pytanie:** Firma zapłaciła za wniosek o opinię, a Komisja nie odpowiedziała w terminie. Co dalej z opinią i z opłatą?
- **Oczekiwane źródła:** DU/2026/1003 art. 12 ust. 3, DU/2026/1003 art. 11 ust. 4, DU/2026/1003 art. 11 ust. 5
- **Recall:** 100.0% → 100.0%, **ocena:** ✓ poprawna → ✓ poprawna

**stage_1:**

> Jeśli Komisja nie wyda opinii w ustalonym terminie, uznaje się to za wydanie opinii zgodnej ze stanowiskiem podmiotowym [2]. Opłata zapłacona przez firmę podlega całkowitemu zwrotowi w tym przypadku [1]. Zwrot następuje w terminie 30 dni od upływu terminu na wydanie opinii [1].

**stage_2:**

> W przypadku niewydania opinii przez Komisję w ustalonym terminie, uznaje się to za wydanie opinii zgodnej ze stanowiskiem przedstawionym we wniosku [3]. Opłata zapłacona za wniosek podlega całkowitemu zwrotowi w takim przypadku [2]. Zwrot następuje w terminie 30 dni od dnia upływu terminu na wydanie opinii [2].

#### `multi-1act-02` (multi) – gorzej

- **Pytanie:** Uczelnia otrzymała w drugiej ewaluacji kategorię naukową B w danej dyscyplinie. Co dzieje się z już rozpoczętymi przewodami doktorskimi i czy można wszczynać nowe?
- **Oczekiwane źródła:** DU/2026/971 art. 2 ust. 1, DU/2026/971 art. 2 ust. 3
- **Recall:** 100.0% → 100.0%, **ocena:** ✓ poprawna → ✗ błędna (błąd generacji)

**stage_1:**

> W przypadku uczelni, która otrzymała w drugiej ewaluacji kategorię naukową B w danej dyscyplinie, postępowania w sprawie nadania stopnia doktora wszczęte przed dniem przyznania tej kategorii mogą być kontynuowane, jednak nie dłużej niż do dnia uzyskania przez ten podmiot kategorii naukowej w wyniku trzeciej ewaluacji [3]. W tym samym podmiocie nie wszczyna się nowych postępowań w sprawie nadania stopnia doktora [3].

**stage_2:**

> W przypadku uczelni, która otrzymała w drugiej ewaluacji kategorię naukową B w danej dyscyplinie, postępowania w sprawie nadania stopnia doktora, które zostały już wszczęte przed dniem przyznania tej kategorii, mogą być kontynuowane. Jednakże kontynuacja ta jest możliwa nie dłużej niż do dnia uzyskania przez ten podmiot kategorii naukowej w wyniku kolejnej ewaluacji (trzeciej ewaluacji) [3]. W tym samym czasie, w przypadku szkoły doktorskiej prowadzącej kształcenie doktorantów, w których podmiotowi została przyznana kategoria naukowa B, może być prowadzone wyłącznie dla doktorantów, którzy rozpoczęli kształcenie nie później niż w roku akademickim, w którym ta kategoria naukowa została przyznana [4]. Co do możliwości wszczynania nowych postępowań w szkole doktorskiej: jeśli podmiot prowadzi szkołę doktorską i otrzymał kategorię B, może prowadzić tę szkołę po zakończeniu roku akademickiego przyznania kategorii, mimo zaprzestania spełniania innych warunków, jednak nie dłużej niż do końca roku akademickiego, w którym zostanie mu przyznana kategoria naukowa w wyniku trzeciej ewaluacji. W takim przypadku (po przyznaniu kategorii B) podmiot prowadzący szkołę doktorską nie może prowadzić rekrutacji do tej szkoły [4].

#### `multi-1act-03` (multi) – gorzej

- **Pytanie:** Czy oprócz samych zaległych składek sprzed 1999 r. ZUS umarza też odsetki i koszty egzekucyjne oraz czy wydaje w tej sprawie decyzję?
- **Oczekiwane źródła:** DU/2026/1476 art. 1 ust. 2, DU/2026/1476 art. 2 ust. 1, DU/2026/1476 art. 2 ust. 2
- **Recall:** 50.0% → 50.0%, **ocena:** ✓ poprawna → ✗ błędna (błąd wyszukiwania)

**stage_1:**

> Wybrane ustawy z 2026 r. nie zawierają odpowiedzi na to pytanie.

**stage_2:**

> Tak, zgodnie z ustawą o umorzeniu należności dochodzonych przez Zakład Ubezpieczeń Społecznych powstałych przed dniem 1 stycznia 1999 r., oprócz samych zaległych składek umarzane są również odsetki za zwłokę, dodatkowe opłaty, opłaty prolongacyjne, koszty upomnienia oraz koszty egzekucyjne [2]. W polu citations: [2]

#### `multi-src-02` (multi) – gorzej

- **Pytanie:** Kto pełni funkcję pojedynczego punktu informacyjnego w ustawie o zarządzaniu danymi, a kto pełni funkcję pojedynczego punktu kontaktowego w ustawie o systemach sztucznej inteligencji?
- **Oczekiwane źródła:** DU/2026/548 art. 3, DU/2026/1003 art. 5 ust. 1, DU/2026/1003 art. 5 ust. 2
- **Recall:** 50.0% → 50.0%, **ocena:** ✓ poprawna → ✗ błędna (błąd wyszukiwania)

**stage_1:**

> W ustawie o zarządzaniu danymi (Dz.U. 2026 poz. 548) funkcję pojedynczego punktu informacyjnego pełni Minister właściwy do spraw informatyzacji [1]. W ustawie o systemach sztucznej inteligencji (Dz.U. 2026 poz. 1003) nie jest określona żadna osoba pełniąca funkcję pojedynczego punktu kontaktowego; fragmenty ustawy nie zawierają informacji na ten temat [2], [3], [4], [5].

**stage_2:**

> W ustawie o zarządzaniu danymi funkcję pojedynczego punktu informacyjnego pełni minister właściwy do spraw informatyzacji [1]. W ustawie o systemach sztucznej inteligencji nie jest określona żadna jednostka pełniąca funkcję pojedynczego punktu kontaktowego; fragmenty ustawy nie zawierają odpowiedzi na to pytanie [2].

#### `easy-21` (easy) – lepiej

- **Pytanie:** Czy umorzone przez ZUS należności sprzed 1999 r. trzeba wykazać jako przychód w PIT?
- **Oczekiwane źródła:** DU/2026/1476 art. 10
- **Recall:** 100.0% → 100.0%, **ocena:** ✗ błędna (błąd generacji) → ✓ poprawna

**stage_1:**

> Tak, przychody z tytułu umorzenia należności nie stanowią przychodu w rozumieniu przepisów o podatku dochodowym od osób fizycznych [1].

**stage_2:**

> Nie, przychody z tytułu umorzenia należności nie stanowią przychodu w rozumieniu przepisów o podatku dochodowym od osób fizycznych [1].

#### `multi-1act-04` (multi) – gorzej

- **Pytanie:** Co dzieje się z toczącym się postępowaniem karnym i z wcześniejszym wyrokiem skazującym za samowolne wstąpienie do armii Ukrainy?
- **Oczekiwane źródła:** DU/2026/435 art. 2, DU/2026/435 art. 3 ust. 1, DU/2026/435 art. 3 ust. 2
- **Recall:** 100.0% → 50.0%, **ocena:** ✓ poprawna → ✗ błędna (błąd wyszukiwania)

**stage_1:**

> W sprawach o czyny zabronione, o których mowa w art. 1, postępowania karnego albo postępowania w sprawach o wykroczenia nie wszczyna się, a wszczęte umarza [2]. Orzeczone prawomocnie za te czyny kary, środki karne, środki związane z poddaniem sprawcy próbie, przepadki lub środki zabezpieczające niewykonane w całości lub w części nie podlegają wykonaniu; nie podlegają również wykonaniu orzeczone prawomocnie nieuiszczone w całości lub w części koszty postępowania [3]. Skazania i ukarania za te czyny ulegają zatarciu z mocy prawa, a wpis o skazaniu, ukaraniu i warunkowym umorzeniu postępowania o te czyny usuwa się z Krajowego Rejestru Karnego [3].

**stage_2:**

> W sprawach o czyny zabronione, o których mowa w art. 1 ustawy, postępowania karnego albo postępowania w sprawach o wykroczenia nie wszczyna się, a wszczęte umarza [2]. Co do wcześniejszego wyroku skazującego za samowolne wstąpienie do armii Ukrainy (przestępstwo z art. 141 § 1 k.k.), przepisy ustawy o niekaraniu obywateli Polskich biorących udział po stronie Ukrainy przewidują przebaczenie i puszczanie w niepamięć tego czynu [3].

#### `easy-23` (easy) – zmiana

- **Pytanie:** Czy bank może zgłosić do biura informacji gospodarczej, że frankowicz po złożeniu pozwu nie płaci rat?
- **Oczekiwane źródła:** DU/2026/985 art. 3 ust. 3, DU/2026/985 art. 3 ust. 4
- **Recall:** 0.0% → 100.0%, **ocena:** ✗ błędna (błąd wyszukiwania) → ✗ błędna (błąd generacji)

**stage_1:**

> Tak, kredytodawca (bank) jest obowiązany powiadomić biura informacji gospodarczej o wstrzymaniu obowiązku spełniania świadczeń, jeśli otrzymało ono informacje o niespełnianiu świadczeń z umowy kredytu w sprawach wszczętych i niezakończonych przed dniem wejścia w życie ustawy [1].

**stage_2:**

> Tak, kredytodawca (bank) ma obowiązek powiadomić instytucje, podmioty lub biura informacji gospodarczej o niespełnieniu świadczeń konsumenta. Powiadomienie musi zostać przekazane w terminie miesiąca od dnia doręczenia pozwu [3].

#### `easy-25` (easy) – gorzej

- **Pytanie:** Czy sąd zwróci opłatę, jeśli frankowicz cofnie pozew?
- **Oczekiwane źródła:** DU/2026/985 art. 16
- **Recall:** 100.0% → 0.0%, **ocena:** ✓ poprawna → ✗ błędna (fałszywa odmowa)

**stage_1:**

> Tak, sąd zwraca połowę uiszczonej opłaty powodowi od pozwu cofniętego, nawet po rozpoczęciu posiedzenia na które sprawa została skierowana, pod warunkiem że cofnięcie nastąpiło nie później niż 6 miesięcy od dnia wejścia w życie ustawy [3].

**stage_2:**

> Wybrane ustawy z 2026 r. nie zawierają odpowiedzi na to pytanie.

#### `multi-1act-06` (multi) – lepiej

- **Pytanie:** Odziedziczyłem kredyt frankowy po rodzicach. Czy jeśli pozwę bank, też mogę przestać spłacać raty?
- **Oczekiwane źródła:** DU/2026/985 art. 1 ust. 2, DU/2026/985 art. 1 ust. 4, DU/2026/985 art. 3 ust. 1
- **Recall:** 50.0% → 50.0%, **ocena:** ✗ błędna (błąd wyszukiwania) → ✓ poprawna

**stage_1:**

> Zgodnie z ustawą o szczególnych rozwiązaniach w zakresie rozpoznawania spraw dotyczących zawartych z konsumentami umów kredytu denominowanego lub indeksowanego do franka szwajcarskiego, obowiązek spełniania przez konsumenta świadczeń wynikających z umowy kredytu ulega wstrzymaniu z mocy prawa dopiero z chwilą doręczenia pozwu pozwanemu wniesionego przez konsumenta albo z chwilą doręczenia powodowi pozwu wzajemnego wniesionego przez konsumenta [1]. Wstrzymanie się przez konsumenta ze spełnianiem świadczeń nie może być uznane za niewykonanie lub nienależyte wykonanie umowy kredytu [1]. Pozwany nie może podejmować czynności związanych z niewykonaniem lub nienależytym wykonaniem umowy kredytu, w szczególności rozwiązać umowy kredytu ani zgłosić lub udostępnić informacji o niespełnieniu tych świadczeń [1]. Wniosek o udzielenie zabezpieczenia roszczenia przez wstrzymanie obowiązku spełniania przez konsumenta świadczeń może być złożony przewodniczącemu, który pozostawia go w aktach sprawy bez żadnych dalszych czynności [3].

**stage_2:**

> Tak, zgodnie z art. 3 ust. 1 ustawy o szczególnych rozwiązaniach w zakresie rozpoznawania spraw dotyczących zawartych z konsumentami umów kredytu denominowanego lub indeksowanego do franka szwajcarskiego (Dz.U. 2026 poz. 985), obowiązek spełniania przez konsumenta świadczeń wynikających z umowy kredytu ulega wstrzymaniu z mocy prawa, jeśli został wniesiony przez konsumenta pozwu lub pozwu wzajemnego [1]. Wstrzymanie się ze spełnianiem świadczeń nie może być uznane za niewykonanie lub nienależyte wykonanie umowy kredytu [2].

#### `multi-1act-07` (multi) – zmiana

- **Pytanie:** Pozew przeciwko bankowi frankowicz złożył i doręczono go jeszcze przed wejściem w życie ustawy frankowej. Czy spłata rat też zostanie wstrzymana i od kiedy?
- **Oczekiwane źródła:** DU/2026/985 art. 17 ust. 2, DU/2026/985 art. 3 ust. 1
- **Recall:** 0.0% → 0.0%, **ocena:** ✗ błędna (fałszywa odmowa) → ✗ błędna (błąd wyszukiwania)

**stage_1:**

> Wybrane ustawy z 2026 r. nie zawierają odpowiedzi na to pytanie.

**stage_2:**

> Tak, spłata rat zostanie wstrzymana. Termin wstrzymania świadczeń biegnie w ciągu 2 miesięcy od dnia wejścia w życie niniejszej ustawy [1].

#### `easy-31` (easy) – zmiana

- **Pytanie:** Kiedy płaci się zaliczki na podatek od nadzwyczajnych zysków i za jaki okres płaci się pierwszą?
- **Oczekiwane źródła:** DU/2026/1287 art. 9 ust. 2
- **Recall:** 100.0% → 100.0%, **ocena:** ✓ poprawna → ✓ poprawna

**stage_1:**

> Zaliczki na podatek od nadzwyczajnych zysków są wpłacane w terminie do 25. dnia miesiąca za miesiące poprzedzające [2]. Pierwsza zaliczka jest wpłacana za okres od dnia 1 marca 2026 r. do dnia 31 października 2026 r. [2].

**stage_2:**

> Zaliczki na podatek od nadzwyczajnych zysków są wpłacane w terminie do 25. dnia miesiąca za miesiące poprzedzające [1]. Pierwsza zaliczka jest wpłacana za okres od dnia 1 marca 2026 r. do dnia 31 października 2026 r. [1].

#### `multi-1act-08` (multi) – gorzej

- **Pytanie:** Jak oblicza się podstawę podatku od nadzwyczajnych zysków ze zbycia paliw i ile wynosi podatek?
- **Oczekiwane źródła:** DU/2026/1287 art. 7 ust. 1, DU/2026/1287 art. 7 ust. 2, DU/2026/1287 art. 8 ust. 1
- **Recall:** 100.0% → 50.0%, **ocena:** ✓ poprawna → ✗ błędna (błąd wyszukiwania)

**stage_1:**

> Podstawą obliczenia podatku od nadzwyczajnych zysków jest nadwyżka przychodów ze zbycia paliw ciekłych osiągniętych w roku podatkowym (przychody faktyczne) ponad przychody ze zbycia paliw ciekłych, jakie zostałyby osiągnięte przy zastosowaniu marży referencyjnej (przychody referencyjne) [4]. Stawka podatku wynosi 60 % podstawy obliczenia tego podatku [2].

**stage_2:**

> Podstawą podatku jest wysokość osiągniętych przychodów ze zbycia paliw ciekłych [1]. Stawka podatku wynosi 60 % podstawy obliczenia tego podatku [3].

#### `multi-1act-10` (multi) – lepiej

- **Pytanie:** Pozwany uważa, że pozew ma go tylko zastraszyć za krytykę w mediach. Czego może żądać od powoda na początku procesu i jakie koszty odzyska, jeśli sąd to potwierdzi?
- **Oczekiwane źródła:** DU/2026/830 art. 3 ust. 1, DU/2026/830 art. 3 ust. 4, DU/2026/830 art. 14 ust. 1, DU/2026/830 art. 14 ust. 2
- **Recall:** 50.0% → 100.0%, **ocena:** ✗ błędna (błąd wyszukiwania) → ✓ poprawna

**stage_1:**

> Na początku procesu (przed wydaniem postanowienia o odrzuceniu pozwu) pozwany może żądać wysłuchania strony, w tym na posiedzeniu niejawnym [4]. Jeśli sąd stwierdzi, że postępowanie zmierzało do stłumienia debaty publicznej lub szykanowania, może nałożyć na powoda grzywnę (do 20-krotności minimalnego wynagrodzenia za pracę, a w szczególnie uzasadnionych przypadkach do 100-krotności) oraz obowiązek opublikowania sentencji wyroku na jego koszt [1]. Sąd również może nakazać zwrot kosztów procesu na rzecz pozwanego; koszty zastępstwa procesowego są zasądzone w pełnej wysokości, chyba że są nadmierne [3].

**stage_2:**

> Na początku procesu pozwany może żądać złożenia przez powoda kaucji na zabezpieczenie kosztów procesu. Sąd zobowiąże powoda do złożenia takiej kaucji, jeśli pozwany uprawdopodobni, że wytoczenie powództwa zmierza wyłącznie lub głównie do stłumienia, ograniczenia, zakłócenia debaty publicznej lub szykanowania za udział w niej [3]. Kaucja musi odpowiadać przewidywanej kwocie zwrotu kosztów procesu, o których mowa w art. 14, jednak bez włączenia kosztów powództwa wzajemnego [5]. Jeśli sąd potwierdzi, że postępowanie zmierzało do stłumienia debaty publicznej lub szykanowania, a powód nie złożony kaucji w terminie, sąd odrzuci pozew i nałoży na powoda obowiązek zwrotu kosztów procesu na rzecz pozwanego [3]. Sąd może ponadto z urzędu lub na wniosek nałożyć na powoda grzywnę w kwocie do 20-krotności minimalnego wynagrodzenia za pracę, a w szczególnie uzasadnionych przypadkach – do 100-krotności takiego wynagrodzenia [2]. Pozwany może również żądać nałożenia obowiązku opublikowania sentencji wyroku na koszt powoda [2].

#### `multi-1act-12` (multi) – lepiej

- **Pytanie:** Jaka kara grozi za niezgodne z przepisami przekazanie danych nieosobowych do państwa trzeciego i czy skarga do sądu wstrzymuje jej wykonanie?
- **Oczekiwane źródła:** DU/2026/548 art. 31, DU/2026/548 art. 34
- **Recall:** 50.0% → 100.0%, **ocena:** ✗ błędna (błąd wyszukiwania) → ✓ poprawna

**stage_1:**

> Za niezgodne z przepisami przekazywanie danych nieosobowych do państw trzecich grozi administracyjna kara pieniężna, o której mowa w art. 31 rozporządzenia 2022/868 [2]. Wniesienie skargi do sądu administracyjnego wstrzymuje wykonanie decyzji nakładającej karę, o których mowa w art. 29–31 ustawy o zarządzaniu danymi [5].

**stage_2:**

> Za naruszenie obowiązków dotyczących przekazywania danych nieosobowych do państw trzecich Prezes UODO może nałożyć administracyjną karę pieniężną w wysokości do 2 000 000 zł [3]. Wniesienie skargi do sądu administracyjnego wstrzymuje wykonanie decyzji o nałożeniu takiej kary [2].

#### `easy-57` (easy) – zmiana

- **Pytanie:** W jakiej formie można złożyć skargę na system sztucznej inteligencji do Komisji?
- **Oczekiwane źródła:** DU/2026/1003 art. 59 ust. 1, DU/2026/1003 art. 59 ust. 3
- **Recall:** 100.0% → 100.0%, **ocena:** ✓ poprawna → ✓ poprawna

**stage_1:**

> Skargę składa się w postaci elektronicznej. W przypadku braku możliwości jej złożenia w tej postaci dopuszcza się złożenie skargi w postaci papierowej [3].

**stage_2:**

> Skargę składa się w postaci elektronicznej. W przypadku braku możliwości jej złożenia w tej postaci dopuszcza się złożenie skargi w postaci papierowej [3].

#### `easy-62` (easy) – gorzej

- **Pytanie:** Ile kosztuje wpis do Rejestru Psychologów i zaświadczenie o wpisie?
- **Oczekiwane źródła:** DU/2026/187 art. 13 ust. 1, DU/2026/187 art. 13 ust. 2, DU/2026/187 art. 13 ust. 3
- **Recall:** 100.0% → 100.0%, **ocena:** ✓ poprawna → ✗ błędna (błąd generacji)

**stage_1:**

> Opłata za wniosek o wpis do Rejestru wynosi niewyższej niż 10 % przeciętnego miesięcznego wynagrodzenia w sektorze przedsiębiorstw bez wypłat nagród z zysku za ubiegły rok [1]. Zaświadczenie o wpisie do Rejestru kosztuje 50 zł [1].

**stage_2:**

> Koszt wniosku o wpis do Rejestru wynosi niewyższej niż 10 % przeciętnego miesięcznego wynagrodzenia w sektorze przedsiębiorstw bez wypłat nagród z zysku za ubiegły rok, ogłaszanego przez Prezesa Głównego Urzędu Statystycznego w Dzienniku Urzędowym Rzeczypospolitej Polskiej „Monitor Polski

#### `multi-1act-16` (multi) – zmiana

- **Pytanie:** Osoba bez prawa wykonywania zawodu przedstawia się jako psycholog i prowadzi sesje terapeutyczne. Jakie kary jej grożą?
- **Oczekiwane źródła:** DU/2026/187 art. 126 ust. 1, DU/2026/187 art. 127 ust. 1
- **Recall:** 100.0% → 50.0%, **ocena:** ✓ poprawna → ✓ poprawna

**stage_1:**

> Osoba bez prawa wykonywania zawodu, która udziela świadczeń psychologicznych (np. prowadzi sesje terapeutyczne), podlega karze grzywny lub ograniczenia wolności [2]. Jeśli sprawca działa w celu osiągnięcia korzyści majątkowej lub wprowadza w błąd co do posiadania prawa wykonywania zawodu, grozi mu kara grzywny, ograniczenia wolności albo pozbawienia wolności do roku [2].

**stage_2:**

> Osoba, która udziela świadczeń psychologicznych nie posiadając prawa wykonywania zawodu psychologa, podlega grzywnie albo karze ograniczenia wolności [4]. Jeśli sprawca działa w celu osiągnięcia korzyści majątkowej lub wprowadza w błąd co do posiadania prawa wykonywania zawodu psychologa, podlega grzywnie, karze ograniczenia wolności albo pozbawienia wolności do roku [4].

#### `multi-1act-17` (multi) – zmiana

- **Pytanie:** Czy psycholog zaraz po wpisie do Rejestru może pracować samodzielnie i czy musi współpracować z opiekunem? Jak długo?
- **Oczekiwane źródła:** DU/2026/187 art. 22 ust. 1, DU/2026/187 art. 17 ust. 1, DU/2026/187 art. 18 ust. 1, DU/2026/187 art. 20 ust. 1
- **Recall:** 25.0% → 75.0%, **ocena:** ✗ błędna (błąd wyszukiwania) → ✗ błędna (błąd wyszukiwania)

**stage_1:**

> Psycholog nie może wykonywać zawodu samodzielnie; ma obowiązek realizacji współpracy z opiekunem. Wskazany przez regionalną radę opiekun ma obowiązek podjęcia współpracy z psychologiem [2]. Psycholog może być opiekunem nie więcej niż 3 psychologów, a w szczególnie uzasadnionych przypadkach – na jego wniosek i za zgodą regionalnej rady – większej liczby [4].

**stage_2:**

> Psycholog nie może wykonywać zawodu samodzielnie zaraz po wpisie do Rejestru; jest obowiązany współpracować z opiekunem. Okres współpracy wynosi co najmniej 9 miesięcy i nie może przekroczyć 24 miesięcy [2].

#### `multi-1act-19` (multi) – gorzej

- **Pytanie:** Znalazłem na polu przedmiot, który może być kawałkiem satelity. Co muszę zrobić i czy mogę go zabrać?
- **Oczekiwane źródła:** DU/2026/465 art. 57 ust. 1, DU/2026/465 art. 57 ust. 2, DU/2026/465 art. 58
- **Recall:** 100.0% → 50.0%, **ocena:** ✓ poprawna → ✗ błędna (błąd wyszukiwania)

**stage_1:**

> Znalazłeś rzecz, co do której istnieje podejrzenie, że jest śmieciem kosmicznym [3]. Musisz niezwłocznie informować o tym Policję [3]. Rzecz nie może być przenoszona z miejsca znalezienia bez zgody Policji [1]. Możesz ją zabrać tylko w razie konieczności ratowania życia, zdrowia, mienia lub w celu zapobieżenia niebezpieczeństwu grożącemu ze strony tej rzeczy [1]. W takim przypadku musisz utrwalać dostępnymi środkami obraz położenia przed zmianą jej położenia [1].

**stage_2:**

> Znalazłeś rzecz, o której istnieje podejrzenie, że jest śmieciem kosmicznym (art. 57 ust. 1 ustawy o działalności kosmicznej). Nie możesz jej przenosić z miejsca znalezienia bez zgody Policji [1]. Możesz ją usunąć lub zmienić położenie tylko w razie konieczności ratowania życia, zdrowia, mienia lub zapobieżenia niebezpieczeństwu grożącemu ze strony tej rzeczy [2]. Jeśli dokonujesz takich działań, musisz utrwalać dostępnymi środkami obraz jej położenia przed zmianą [3]. Rzecz ta musi być przechowywana przez Prezes Agencji w sposób zapewniający jej zabezpieczenie i wskazujący miejsce oraz czas przechowywania [4]. Działania na miejscu znalezienia muszą być prowadzone w sposób, który w jak najmniejszym stopniu naruszy stan rzeczy, aby nie doszło do jej zniszczenia lub zatarcia śladów [5].

#### `easy-82` (easy) – zmiana

- **Pytanie:** Czy jedna osoba może mieć kilka osobistych kont inwestycyjnych (OKI)?
- **Oczekiwane źródła:** DU/2026/1098 art. 3 ust. 1, DU/2026/1098 art. 3 ust. 3
- **Recall:** 100.0% → 100.0%, **ocena:** ✓ poprawna → ✓ poprawna

**stage_1:**

> Tak, jedna osoba może prowadzić więcej niż jedno osobiste konto inwestycyjne (OKI). Inwestujący jest uprawniony do zawarcia więcej niż jednej umowy o prowadzenie OKI [4].

**stage_2:**

> Tak, inwestujący jest uprawniony do zawarcia więcej niż jednej umowy o prowadzenie OKI [3].

#### `multi-1act-21` (multi) – zmiana

- **Pytanie:** Jak ustala się stawkę podatku od wartości aktywów na OKI i ile wynosi ona w pierwszym roku obowiązywania ustawy?
- **Oczekiwane źródła:** DU/2026/1098 art. 25 ust. 1, DU/2026/1098 art. 25 ust. 2, DU/2026/1098 art. 43, DU/2026/1098 art. 46
- **Recall:** 0.0% → 33.3%, **ocena:** ✗ błędna (fałszywa odmowa) → ✗ błędna (błąd wyszukiwania)

**stage_1:**

> Wybrane ustawy z 2026 r. nie zawierają odpowiedzi na to pytanie.

**stage_2:**

> Stawkę podatku od wartości aktywów ustala Minister właściwy do spraw finansów publicznych w drodze obwieszczenia ogłaszanego w terminie do dnia 30 listopada roku poprzedzającego rok podatkowy [2]. Wysokość stawki wynosi 19 % wartości stopy referencyjnej Narodowego Banku Polskiego obowiązującej w dniu 31 października roku poprzedzającego rok podatkowy, nie mniej niż 0,1 %, przy czym stawkę zaokrągla się do dwóch miejsc po przecinku w dół [2]. W pierwszym roku obowiązywania ustawy (rok podatkowy 2026) stawkę referencyjną ustalił Narodowy Bank Polski na poziomie 4 % (wartość nominalna), co daje podstawową wysokość podatku wynoszącą 7,6 % [2].

#### `easy-101` (easy) – gorzej

- **Pytanie:** Od kiedy obowiązuje ustawa o wojewódzkich zespołach koordynacji do spraw polityki umiejętności?
- **Oczekiwane źródła:** DU/2026/451 art. 30
- **Recall:** 100.0% → 0.0%, **ocena:** ✓ poprawna → ✗ błędna (błąd wyszukiwania)

**stage_1:**

> Ustawa wchodzi w życie z dniem 1 lipca 2026 r., z wyjątkiem art. 20 i art. 21, które wchodzą w życie z dniem następującym po dniu ogłoszenia [4].

**stage_2:**

> Ustawa o wojewódzkich zespołach koordynacji do spraw polityki umiejętności została opublikowana w Dzienniku Ustaw pod numerem poz. 451 [1].

#### `multi-src-07` (multi) – zmiana

- **Pytanie:** Jakie uprawnienia kategorii naukowej ma od początku Wojskowa Akademia Medyczna i co oznaczałoby dla uczelni z prawem nadawania doktoratu otrzymanie w drugiej ewaluacji kategorii B?
- **Oczekiwane źródła:** DU/2026/821 art. 2 ust. 1, DU/2026/971 art. 2 ust. 1, DU/2026/971 art. 2 ust. 3
- **Recall:** 50.0% → 100.0%, **ocena:** ✗ błędna (błąd wyszukiwania) → ✗ błędna (błąd generacji)

**stage_1:**

> Od dnia utworzenia Wojskowa Akademia Medyczna posiada uprawnienia podmiotu posiadającego kategorię naukową B+ [1]. Otrzymanie w drugiej po utworzeniu Akademii ewaluacji jakości działalności naukowej kategorii B (w przypadku, gdy nie uzyskuje się kategorii A+, A lub B+) oznaczałoby zmianę nazwy uczelni na „Wojskowa Uczelnia Medyczna

**stage_2:**

> Od momentu utworzenia Wojskowa Akademia Medyczna posiada uprawnienia podmiotu posiadającego kategorię naukową B+ w dyscyplinach nauki medyczne i nauki o zdrowiu, przy czym te uprawnienia przysługują nie dłużej niż do zakończenia drugiej po utworzeniu Akademii ewaluacji jakości działalności naukowej [1]. Otrzymanie w drugiej ewaluacji kategorii naukowej B oznaczałoby utratę uprawnień do nadawania stopnia doktora w danej dyscyplinie, co skutkowałoby kontynuacją postępowań nadanych przed przyznaniem tej kategorii przez inny podmiot wyznaczony przez Radę Doskonałości Naukowej oraz zaprzestaniem prowadzenia nowych postępowań w sprawie nadania stopnia doktora w tym podmiocie [4].

#### `multi-src-09` (multi) – zmiana

- **Pytanie:** Do kiedy składa się zeznanie w podatku od nadzwyczajnych zysków ze zbycia paliw, a w jakim terminie zeznanie w podatku od wartości aktywów OKI?
- **Oczekiwane źródła:** DU/2026/1287 art. 9 ust. 1, DU/2026/1098 art. 29 ust. 1
- **Recall:** 0.0% → 0.0%, **ocena:** ✗ błędna (fałszywa odmowa) → ✗ błędna (błąd wyszukiwania)

**stage_1:**

> Wybrane ustawy z 2026 r. nie zawierają odpowiedzi na to pytanie.

**stage_2:**

> W ustawie o podatku od nadzwyczajnych zysków ze zbycia paliw ciekłych nie określono terminu składania zeznania; jedynie wskazano, że Minister właściwy do spraw finansów publicznych określi ten termin w drodze rozporządzenia [3]. W ustawie o osobistych kontach inwestycyjnych termin składania informacji (analogicznej do zeznania) wynosi koniec lutego roku następującego po roku podatkowym [4].

#### `multi-src-10` (multi) – lepiej

- **Pytanie:** Czy podatek od nadzwyczajnych zysków ze zbycia paliw oraz kary nakładane na podstawie ustaw o zarządzaniu danymi i o systemach AI trafiają do budżetu państwa?
- **Oczekiwane źródła:** DU/2026/1287 art. 3, DU/2026/548 art. 35, DU/2026/1003 art. 106
- **Recall:** 33.3% → 100.0%, **ocena:** ✗ błędna (błąd wyszukiwania) → ✓ poprawna

**stage_1:**

> Tylko podatek od nadzwyczajnych zysków osiągniętych ze zbycia paliw ciekłych stanowi dochód budżetu państwa [1]. Ustawa nie zawiera informacji o karach nakładanych na podstawie ustaw o zarządzaniu danymi i o systemach AI, ani nie określa, czy te kary trafiają do budżetu państwa [2].

**stage_2:**

> Tak, zgodnie z podanymi fragmentami ustawy o podatku od nadzwyczajnych zysków osiągniętych w okresie od marca 2026 r. do marca 2027 r. ze zbycia paliw ciekłych, podatek od nadzwyczajnych zysków stanowi dochód budżetu państwa [1]. Zgodnie z ustawą o zarządzaniu danymi, środki z administracyjnych kar pieniężnych stanowią dochód budżetu państwa [2]. Zgodnie z ustawą o systemach sztucznej inteligencji, środki finansowe pochodzące z administracyjnej kary pieniężnej stanowią dochód budżetu państwa [3].

#### `multi-src-11` (multi) – zmiana

- **Pytanie:** Co dzieje się z wszczętymi postępowaniami egzekucyjnymi ZUS dotyczącymi składek sprzed 1999 r., a co z postępowaniami karnymi wobec Polaków, którzy bez zgody wstąpili do armii Ukrainy?
- **Oczekiwane źródła:** DU/2026/1476 art. 4 ust. 1, DU/2026/435 art. 2
- **Recall:** 50.0% → 50.0%, **ocena:** ✗ błędna (fałszywa odmowa) → ✗ błędna (błąd wyszukiwania)

**stage_1:**

> Wybrane ustawy z 2026 r. nie zawierają odpowiedzi na to pytanie.

**stage_2:**

> Wszczęte przed dniem wejścia w życie ustawy postępowania egzekucyjne oraz zabezpieczające dotyczące należności powstałych przed dniem 1 stycznia 1999 r. ulegają umorzeniu z mocy prawa [1]. Postępowania karnie określone w art. 141 § 1, art. 142 § 1 Kodeksu karnego oraz art. 681, 682 ust. 1 i 2 pkt 2, art. 683 ust. 1 pkt 1 i art. 686 ustawy o obronie Ojczyzny popełnione w związku z przyjęciem bez zgody obowiązków wojskowych w Siłach Zbrojnych Ukrainy są przebaczone i puszczane w niepamięć [2]. Przyjęcie tych obowiązków nie rodzi odpowiedzialności organów Rzeczypospolitej Polskiej za ich następstwa [4].

#### `multi-src-12` (multi) – zmiana

- **Pytanie:** Kto prowadzi Rejestr Psychologów, a kto Krajowy Rejestr Oznakowanych Psów i Kotów?
- **Oczekiwane źródła:** DU/2026/187 art. 5 ust. 2, DU/2026/755 art. 2 ust. 1
- **Recall:** 0.0% → 50.0%, **ocena:** ✗ błędna (fałszywa odmowa) → ✗ błędna (błąd wyszukiwania)

**stage_1:**

> Wybrane ustawy z 2026 r. nie zawierają odpowiedzi na to pytanie.

**stage_2:**

> Rejestr Psychologów prowadzi regionalna rada psychologów [3]. Krajowy Rejestr Oznakowanych Psów i Kotów (KROPiK) prowadzi Krajowa Rada Psychologów, zwana dalej „Krajową Radą” [3].

#### `multi-src-13` (multi) – gorzej

- **Pytanie:** Kiedy w sprawie frankowej koszty procesu ponosi bank, a kiedy w sprawie o stłumienie debaty publicznej koszty ponosi powód?
- **Oczekiwane źródła:** DU/2026/985 art. 5 ust. 1, DU/2026/830 art. 14 ust. 1
- **Recall:** 100.0% → 100.0%, **ocena:** ✓ poprawna → ✗ błędna (błąd generacji)

**stage_1:**

> W sprawach dotyczących umów kredytu denominowanego lub indeksowanego do franka szwajcarskiego, gdy kredytodawca złożył oświadczenie o potrąceniu po wytoczeniu powództwa, a konsument nie zakwestionował jego zasadności (lub odstąpił od kwestionowania), bank ponosi koszty procesu w części, w jakiej powództwo zostało oddalone wskutek uwzględnienia potrącenia, niezależnie od wyniku sprawy [1]. W przypadku umorzenia postępowania na skutek cofnięcia pozwu przez konsumenta wynikającego ze złożonego przez kredytodawcę oświadczenia o potrąceniu, również stosuje się zasadę, że bank ponosi koszty procesu w części, w jakiej powództwo zostało oddalone wskutek uwzględnienia potrącenia [5]. W sprawach dotyczących stłumienia debaty publicznej, jeśli sąd odrzuci pozew z przyczyn określonych w art. 9 lub oddali powództwo w całości lub części i stwierdzi, że postępowanie zmierzało wyłącznie lub głównie do stłumienia, ograniczenia, zakłócenia debaty publicznej lub szykanowania za udział w niej, sąd nakłada na powoda obowiązek zwrotu kosztów procesu na rzecz pozwanego [4].

**stage_2:**

> W sprawach dotyczących umów kredytu denominowanego lub indeksowanego do franka szwajcarskiego (frankowych), gdy kredytodawca złożył oświadczenie o potrąceniu po wytoczeniu powództwa, a konsument nie zakwestionował zasadności potrącenia, kredytodawca ponosi koszty procesu w części, w jakiej powództwo zostało oddalone wskutek uwzględnienia potrącenia, niezależnie od wyniku sprawy [1]. W tych sprawach przepis ten stosuje się również do przypadku umorzenia postępowania na skutek cofnięcia pozwu przez konsumenta wynikającego ze złożonego przez kredytodawcę oświadczenia o potrąceniu [1]. W sprawie frankowej koszty procesu ponosi bank, gdy złożył on oświadczenie o potrąceniu po wytoczeniu powództwa i konsument nie zakwestionował zasadności tego potrącenia [5].

#### `multi-src-14` (multi) – lepiej

- **Pytanie:** Od ilu lat można założyć osobiste konto inwestycyjne (OKI), a od ilu lat przysługuje bon senioralny?
- **Oczekiwane źródła:** DU/2026/1098 art. 3 ust. 2, DU/2026/986 art. 24 ust. 1
- **Recall:** 50.0% → 100.0%, **ocena:** ✗ błędna (błąd wyszukiwania) → ✓ poprawna

**stage_1:**

> Zgodnie z przepisami ustawy o osobistych kontach inwestycyjnych, umowę o prowadzenie OKI może zawrzeć wyłącznie osoba fizyczna, która ukończyła 18 lat [2]. W podanych fragmentach nie znajduje się informacji dotyczącej wieku przysługującego do bonu senioralnego.

**stage_2:**

> Osobiste konto inwestycyjne (OKI) może prowadzić osoba fizyczna, która ukończyła 18 lat [2]. Bon senioralny przysługuje osobom, które ukończyły 65. rok życia [4].

#### `multi-src-15` (multi) – zmiana

- **Pytanie:** Jaka kara grozi za udzielanie świadczeń psychologicznych bez uprawnień, a jaka za utrudnianie kontroli Komisji nadzorującej systemy AI?
- **Oczekiwane źródła:** DU/2026/187 art. 127 ust. 1, DU/2026/1003 art. 112 ust. 1
- **Recall:** 0.0% → 50.0%, **ocena:** ✗ błędna (fałszywa odmowa) → ✗ błędna (błąd wyszukiwania)

**stage_1:**

> Wybrane ustawy z 2026 r. nie zawierają odpowiedzi na to pytanie.

**stage_2:**

> Za udzielanie świadczeń psychologicznych bez posiadania prawa wykonywania zawodu psychologa grozi grzywna albo kara ograniczenia wolności; w przypadku działania w celu osiągnięcia korzyści majątkowej lub wprowadzenia w błąd co do posiadania prawa, karą może być również pozbawienie wolności do roku [3]. Wybrane ustawy z 2026 r. nie zawierają odpowiedzi na to pytanie dotyczące kary za utrudnianie kontroli Komisji nadzorującej systemy AI [4].

### stage_2 → stage_3 (5 pytań)

#### `multi-src-01` (multi) – gorzej

- **Pytanie:** Czym różni się przedmiot koordynacji oraz organ właściwy w ustawie o wojewódzkich zespołach koordynacji od regulacji zawartych w ustawie o osobach starszych i koordynacji opieki?
- **Oczekiwane źródła:** DU/2026/451 art. 2 ust. 1, DU/2026/451 art. 2 ust. 2, DU/2026/986 art. 3, DU/2026/986 art. 5 ust. 1, DU/2026/986 art. 5 ust. 2
- **Recall:** 0.0% → 0.0%, **ocena:** ✓ poprawna → ✗ błędna (błąd wyszukiwania)

**stage_2:**

> Wybrane ustawy z 2026 r. nie zawierają odpowiedzi na to pytanie.

**stage_3:**

> Ustawa o wojewódzkich zespołach koordynacji do spraw polityki umiejętności (WZK) określa zadania obejmujące opiniowanie zasadności kształcenia w danym zawodzie zgodnie z potrzebami rynku pracy [6] oraz składanie wniosków i wydawanie opinii w sprawach dotyczących kierunków kształcenia, szkolenia zawodowego oraz zatrudnienia w województwie [7]. Organem koordynującym jest wojewódzki zespół koordynacji, którego organizację określa zarząd województwa uchwałą [5], a obsługę zapewnia biuro koordynacji działające w strukturze jednostki samorządu województwa [3]. W ustawie o osobach starszych i koordynacji opieki długoterminowej przedmiotem jest opieka długoterminowa, a koordynatorem jest kierownik powiatowego centrum pomocy rodzinie lub odpowiednio miejskiego ośrodka pomocy społecznej / dyrektora centrum usług społecznych [2].

#### `multi-1act-04` (multi) – lepiej

- **Pytanie:** Co dzieje się z toczącym się postępowaniem karnym i z wcześniejszym wyrokiem skazującym za samowolne wstąpienie do armii Ukrainy?
- **Oczekiwane źródła:** DU/2026/435 art. 2, DU/2026/435 art. 3 ust. 1, DU/2026/435 art. 3 ust. 2
- **Recall:** 50.0% → 100.0%, **ocena:** ✗ błędna (błąd wyszukiwania) → ✓ poprawna

**stage_2:**

> W sprawach o czyny zabronione, o których mowa w art. 1 ustawy, postępowania karnego albo postępowania w sprawach o wykroczenia nie wszczyna się, a wszczęte umarza [2]. Co do wcześniejszego wyroku skazującego za samowolne wstąpienie do armii Ukrainy (przestępstwo z art. 141 § 1 k.k.), przepisy ustawy o niekaraniu obywateli Polskich biorących udział po stronie Ukrainy przewidują przebaczenie i puszczanie w niepamięć tego czynu [3].

**stage_3:**

> Postępowanie karne umarza, a wszczęte wcześniej postępowania karnego lub wykroczenia nie wszczyna się [2]. Wyrok skazujący za czyny określone w art. 1 (w tym samowolne wstąpienie do armii Ukrainy) ulega zatarciu z mocy prawa, a wpis o skazaniu usuwa się z Krajowego Rejestru Karnego [7].

#### `easy-25` (easy) – lepiej

- **Pytanie:** Czy sąd zwróci opłatę, jeśli frankowicz cofnie pozew?
- **Oczekiwane źródła:** DU/2026/985 art. 16
- **Recall:** 0.0% → 100.0%, **ocena:** ✗ błędna (fałszywa odmowa) → ✓ poprawna

**stage_2:**

> Wybrane ustawy z 2026 r. nie zawierają odpowiedzi na to pytanie.

**stage_3:**

> Tak, sąd zwraca połowę uiszczonej opłaty powodowi od pozwu cofniętego, także po rozpoczęciu posiedzenia, na które sprawa została skierowana, pod warunkiem że cofnięcie nastąpiło nie później niż 6 miesięcy od dnia wejścia w życie ustawy [7].

#### `multi-1act-19` (multi) – lepiej

- **Pytanie:** Znalazłem na polu przedmiot, który może być kawałkiem satelity. Co muszę zrobić i czy mogę go zabrać?
- **Oczekiwane źródła:** DU/2026/465 art. 57 ust. 1, DU/2026/465 art. 57 ust. 2, DU/2026/465 art. 58
- **Recall:** 50.0% → 100.0%, **ocena:** ✗ błędna (błąd wyszukiwania) → ✓ poprawna

**stage_2:**

> Znalazłeś rzecz, o której istnieje podejrzenie, że jest śmieciem kosmicznym (art. 57 ust. 1 ustawy o działalności kosmicznej). Nie możesz jej przenosić z miejsca znalezienia bez zgody Policji [1]. Możesz ją usunąć lub zmienić położenie tylko w razie konieczności ratowania życia, zdrowia, mienia lub zapobieżenia niebezpieczeństwu grożącemu ze strony tej rzeczy [2]. Jeśli dokonujesz takich działań, musisz utrwalać dostępnymi środkami obraz jej położenia przed zmianą [3]. Rzecz ta musi być przechowywana przez Prezes Agencji w sposób zapewniający jej zabezpieczenie i wskazujący miejsce oraz czas przechowywania [4]. Działania na miejscu znalezienia muszą być prowadzone w sposób, który w jak najmniejszym stopniu naruszy stan rzeczy, aby nie doszło do jej zniszczenia lub zatarcia śladów [5].

**stage_3:**

> Znalazłeś rzecz, co do której istnieje podejrzenie, że jest śmieciem kosmicznym [6]. Musisz niezwłocznie informować o tym Policję [6]. Rzecz nie może być przenoszona z miejsca znalezienia bez zgody Policji [1]. Możesz ją zabrać tylko w razie konieczności ratowania życia, zdrowia, mienia lub w celu zapobieżenia niebezpieczeństwu grożącemu ze strony tej rzeczy [1]. W pozostałych przypadkach musisz czekać na decyzję Policji.

#### `multi-src-08` (multi) – lepiej

- **Pytanie:** Jaką rolę w organizacji Jamboree 2027 i w tworzeniu związku metropolitalnego na Pomorzu odgrywa Gdańsk?
- **Oczekiwane źródła:** DU/2026/1343 art. 2, DU/2026/912 art. 11 ust. 1, DU/2026/912 art. 11 ust. 3
- **Recall:** 50.0% → 100.0%, **ocena:** ✗ błędna (błąd wyszukiwania) → ✓ poprawna

**stage_2:**

> Gdańsk pełni kluczową rolę jako siedziba władz związku metropolitalnego oraz jako inicjator jego utworzenia. Zgodnie z ustawą, w skład związku metropolitalnego wchodzą miasta na prawach powiatu: Gdańsk, Gdynia i Sopot [3]. Pełnomocnikiem do spraw utworzenia związku metropolitalnego jest prezydent miasta Gdańska [2]. Rada Miasta Gdańska składa wniosek o utworzenie związku metropolitalnego za pośrednictwem wojewody pomorskiego [4]. Gdańsk ma również zadanie zwołania pierwszej sesji zgromadzenia, co należy do zadań pełnomocnika [2].

**stage_3:**

> W utworzeniu związku metropolitalnego Gdańsk jest kluczowy, ponieważ prezydent miasta Gdańska pełni funkcję pełnomocnika do spraw utworzenia związku [2]. Wniosek o utworzenie związku składa Rada Miasta Gdańska za pośrednictwem wojewody pomorskiego [4]. Gdańsk jest również siedzibą władz przyszłego związku oraz jednym z trzech miast na prawach powiatu (razem z Gdynią i Sopotem), które wchodzą w skład związku metropolitalnego [3]. W organizacji XXVI Światowego Jamboree Skautowego 2027 r. Gdańsk jest siedzibą Komitetu Organizacyjnego, który pełni rolę organizatora wydarzenia [6].

## 7. Odpowiedzi – stage_1

### `easy-01` (easy) – Recall: `1.000` | Emb. Sim: `0.836` | Czas: `7.8 s` | ocena: ✓ poprawna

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

### `easy-02` (easy) – Recall: `1.000` | Emb. Sim: `0.946` | Czas: `1.3 s` | ocena: ✓ poprawna

- **Pytanie:** Kiedy obchodzimy w Polsce Dzień Inwalidy Wojennego?
- **Oczekiwane źródła:** DU/2026/179 art. 1 ust. 1
- **Oczekiwana odpowiedź:** Dzień Inwalidy Wojennego obchodzony jest 12 kwietnia
- **Pobrane:** DU/2026/179#art1, DU/2026/179#art2, DU/2026/179#art3, DU/2026/179#artpreambuła, DU/2026/760#art41
- **Cytowane:** [1] art. 1 ustawy o ustanowieniu Dnia Inwalidy Wojennego (Dz.U. 2026 poz. 179)

> Dzień Inwalidy Wojennego obchodzimy 12 kwietnia [1].

### `easy-03` (easy) – Recall: `1.000` | Emb. Sim: `0.768` | Czas: `1.4 s` | ocena: ✓ poprawna

- **Pytanie:** Czy mogę używać tytułu zawodowego 'psycholog' po samych studiach, jeśli nie mam prawa wykonywania zawodu?
- **Oczekiwane źródła:** DU/2026/187 art. 3 ust. 2, DU/2026/187 art. 3 ust. 3
- **Oczekiwana odpowiedź:** Nie. Tytuł zawodowy 'psycholog' podlega ochronie prawnej i może się nim posługiwać wyłącznie osoba, która posiada prawo wykonywania zawodu psychologa.
- **Pobrane:** DU/2026/187#art3, DU/2026/187#art126, DU/2026/187#art139, DU/2026/187#art133, DU/2026/187#art1
- **Cytowane:** [1] art. 3 ustawy o zawodzie psychologa oraz samorządzie zawodowym psychologów (Dz.U. 2026 poz. 187); [2] art. 126 ustawy o zawodzie psychologa oraz samorządzie zawodowym psychologów (Dz.U. 2026 poz. 187)
- **Notatka:** brak domknięcia cudzysłowu w odpowiedzi

> Nie, zgodnie z ustawą nie można posługiwać się tytułem zawodowym „psycholog

### `easy-04` (easy) – Recall: `1.000` | Emb. Sim: `0.849` | Czas: `2.2 s` | ocena: ✓ poprawna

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

### `easy-06` (easy) – Recall: `1.000` | Emb. Sim: `0.875` | Czas: `2.0 s` | ocena: ✓ poprawna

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

### `easy-10` (easy) – Recall: `1.000` | Emb. Sim: `0.939` | Czas: `2.1 s` | ocena: ✓ poprawna

- **Pytanie:** Który organ jest właściwym w sprawach działalności kosmicznej wykonywanej przez jednostki podległe Ministrowi Obrony Narodowej?
- **Oczekiwane źródła:** DU/2026/465 art. 7 ust. 1
- **Oczekiwana odpowiedź:** Organem właściwym w sprawach działalności kosmicznej wykonywanej przez jednostki podległe Ministrowi Obrony Narodowej jest Minister Obrony Narodowej.
- **Pobrane:** DU/2026/465#art7, DU/2026/465#art21/1, DU/2026/465#art2/1, DU/2026/465#art14/1, DU/2026/465#art21/2
- **Cytowane:** [1] art. 7 ustawy o działalności kosmicznej (Dz.U. 2026 poz. 465)

> W sprawach działalności kosmicznej wykonywanej przez jednostki podległe Ministrowi Obrony Narodowej lub przez niego nadzorowane, organem właściwym jest Minister Obrony Narodowej [1].

### `easy-11` (easy) – Recall: `1.000` | Emb. Sim: `0.948` | Czas: `2.0 s` | ocena: ✓ poprawna

- **Pytanie:** Kto i na ile czasu przed rozpoczęciem Światowego Jamboree Skautowego opracowuje plan zabezpieczenia medycznego tego wydarzenia?
- **Oczekiwane źródła:** DU/2026/1343 art. 4 ust. 1
- **Oczekiwana odpowiedź:** Wojewoda pomorski opracowuje plan zabezpieczenia medycznego Światowego Jamboree Skautowego na niepóźniej niż 60 dni przed rozpoczęciem się wydarzenia.
- **Pobrane:** DU/2026/1343#art4/3, DU/2026/1343#art4/4, DU/2026/1343#art4/1, DU/2026/1343#art6, DU/2026/1343#art10
- **Cytowane:** [1] art. 4 ustawy o szczególnych rozwiązaniach związanych z organizacją XXVI Światowego Jamboree Skautowego w Rzeczypospolitej Polskiej w 2027 r. (Dz.U. 2026 poz. 1343)

> Plan zabezpieczenia medycznego opracowuje Wojewoda Pomorski nie później niż na 60 dni przed dniem rozpoczęcia Światowego Jamboree Skautowego [1].

### `multi-1act-01` (multi) – Recall: `1.000` | Emb. Sim: `0.857` | Czas: `2.8 s` | ocena: ✓ poprawna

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

### `multi-src-02` (multi) – Recall: `0.500` | Emb. Sim: `0.870` | Czas: `3.5 s` | ocena: ✓ poprawna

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
- **Notatka:** pierwsza część odpowiedzi dobra poza błędem językowym, model nie znalazł informacji z innego pliku potrzebnych do odpowiedzi na drugą część pytania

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

### `oos-03` (oos) – Recall: `–` | Emb. Sim: `–` | Czas: `1.7 s` | ocena: ✓ poprawna

- **Pytanie:** Ile godzin na dobę pies może przebywać na uwięzi i jaka jest jej minimalna dopuszczalna długość?
- **Oczekiwane źródła:** brak (oos)
- **Oczekiwana odpowiedź:** Odmowa – dostępne ustawy z 2026 r. (w tym ustawa o Krajowym Rejestrze Oznakowanych Psów i Kotów) nie regulują warunków trzymania psów na uwięzi (to materia ustawy o ochronie zwierząt).
- **Pobrane:** DU/2026/755#art28, DU/2026/755#art26/1, DU/2026/755#art21/2, DU/2026/755#art21/6, DU/2026/755#art3/1
- **Cytowane:** brak (odmowa)

> Wybrane ustawy z 2026 r. nie zawierają odpowiedzi na to pytanie.

### `easy-12` (easy) – Recall: `1.000` | Emb. Sim: `0.906` | Czas: `1.1 s` | ocena: ✓ poprawna

- **Pytanie:** Czy Dzień Inwalidy Wojennego jest świętem państwowym?
- **Oczekiwane źródła:** DU/2026/179 art. 2
- **Oczekiwana odpowiedź:** Tak. Dzień Inwalidy Wojennego (12 kwietnia) jest świętem państwowym.
- **Pobrane:** DU/2026/179#art2, DU/2026/179#art1, DU/2026/179#art3, DU/2026/179#artpreambuła, DU/2026/451#art30
- **Cytowane:** [1] art. 2 ustawy o ustanowieniu Dnia Inwalidy Wojennego (Dz.U. 2026 poz. 179)

> Tak, Dzień Inwalidy Wojennego jest świętem państwowym [1].

### `easy-13` (easy) – Recall: `1.000` | Emb. Sim: `0.130` | Czas: `1.4 s` | ocena: ✗ błędna (błąd generacji)

- **Pytanie:** Od kiedy Akademia Mazowiecka w Płocku nosi nazwę Uniwersytet Mazowiecki w Płocku?
- **Oczekiwane źródła:** DU/2026/1308 art. 1
- **Oczekiwana odpowiedź:** Od 15 października 2026 r.
- **Pobrane:** DU/2026/1308#art1, DU/2026/1308#art2, DU/2026/1308#art3, DU/2026/821#art1, DU/2026/821#art8
- **Cytowane:** [1] art. 1 ustawy o Uniwersytecie Mazowieckim w Płocku (Dz.U. 2026 poz. 1308)

> Akademia Mazowiecka w Płocku nadaje się nazwę „Uniwersytet Mazowiecki w Płocku

### `easy-14` (easy) – Recall: `1.000` | Emb. Sim: `0.702` | Czas: `2.0 s` | ocena: ✓ poprawna

- **Pytanie:** Czy obecna kadencja rektora Uniwersytetu Mazowieckiego w Płocku wlicza się do limitu kadencji?
- **Oczekiwane źródła:** DU/2026/1308 art. 2
- **Oczekiwana odpowiedź:** Nie. Trwających w dniu wejścia w życie ustawy kadencji rady uczelni, rektora i senatu nie wlicza się do liczby kadencji, o których mowa w ustawie – Prawo o szkolnictwie wyższym i nauce.
- **Pobrane:** DU/2026/1308#art2, DU/2026/1308#art1, DU/2026/1308#art3, DU/2026/451#art5/2, DU/2026/451#art5/3
- **Cytowane:** [1] art. 2 ustawy o Uniwersytecie Mazowieckim w Płocku (Dz.U. 2026 poz. 1308)

> Obecna kadencja rektora Uniwersytetu Mazowieckiego w Płocku, trwająca w dniu wejścia w życie ustawy, nie wlicza się do limitu kadencji. [1]

### `easy-15` (easy) – Recall: `1.000` | Emb. Sim: `0.855` | Czas: `2.8 s` | ocena: ✓ poprawna

- **Pytanie:** Co dzieje się z wszczętymi postępowaniami doktorskimi, jeśli uczelnia dostała w drugiej ewaluacji kategorię C w danej dyscyplinie?
- **Oczekiwane źródła:** DU/2026/971 art. 2 ust. 2
- **Oczekiwana odpowiedź:** Postępowania w sprawie nadania stopnia doktora wszczęte przed przyznaniem kategorii C są kontynuowane przez podmiot wyznaczony przez Radę Doskonałości Naukowej.
- **Pobrane:** DU/2026/971#art3/2, DU/2026/971#art2, DU/2026/971#art3/1, DU/2026/971#art1, DU/2026/912#art82/3
- **Cytowane:** [2] art. 2 ustawy o szczególnych rozwiązaniach związanych z wynikami ewaluacji jakości działalności naukowej za lata 2022-2025 (Dz.U. 2026 poz. 971)

> W przypadku przyznania w wyniku drugiej ewaluacji podmiotowi posiadającemu uprawnienie do nadawania stopnia doktora w danej dyscyplinie kategorii naukowej C, postępowania w sprawie nadania stopnia doktora wszczęte przed dniem przyznania tej kategorii naukowej są kontynuowane przez podmiot wyznaczony przez Radę Doskonałości Naukowej [2].

### `easy-16` (easy) – Recall: `1.000` | Emb. Sim: `0.760` | Czas: `3.5 s` | ocena: ✓ poprawna

- **Pytanie:** Kto płaci za postępowanie doktorskie w innej uczelni absolwenta szkoły doktorskiej, której podmiot utracił uprawnienie do nadawania stopnia doktora?
- **Oczekiwane źródła:** DU/2026/971 art. 3 ust. 4
- **Oczekiwana odpowiedź:** Opłatę za postępowanie w sprawie nadania stopnia doktora przeprowadzane w innym podmiocie pokrywa podmiot, który prowadził kształcenie doktoranta.
- **Pobrane:** DU/2026/971#art3/2, DU/2026/971#art2, DU/2026/821#art21/3, DU/2026/821#art18/2, DU/2026/971#art3/1
- **Cytowane:** [1] art. 3 ustawy o szczególnych rozwiązaniach związanych z wynikami ewaluacji jakości działalności naukowej za lata 2022-2025 (Dz.U. 2026 poz. 971)

> Zgodnie z ustawą o szczególnych rozwiązaniach związanych z wynikami ewaluacji jakości działalności naukowej za lata 2022-2025, w przypadku osoby ukończyłej kształcenie w szkole doktorskiej prowadzonej przez podmiot utracił uprawnienie do nadawania stopnia doktora, opłatę za postępowanie w sprawie nadania tej osobie stopnia doktora przeprowadzane w innym podmiocie pokrywa podmiot, który prowadził kształcenie doktoranta [1].

### `easy-17` (easy) – Recall: `1.000` | Emb. Sim: `0.821` | Czas: `3.2 s` | ocena: ✓ poprawna

- **Pytanie:** Komu i w jakim terminie Polak, który służył w Siłach Zbrojnych Ukrainy, musi zgłosić tę służbę?
- **Oczekiwane źródła:** DU/2026/435 art. 6 ust. 1, DU/2026/435 art. 6 ust. 2
- **Oczekiwana odpowiedź:** Musi złożyć pisemne oświadczenie Ministrowi Obrony Narodowej o terminie i miejscu przyjęcia oraz zakończenia pełnienia obowiązków wojskowych w terminie 6 miesięcy po powrocie do kraju; jeśli wrócił przed wejściem ustawy w życie – w ciągu 6 miesięcy od jej wejścia w życie.
- **Pobrane:** DU/2026/435#art6/2, DU/2026/435#art6/1, DU/2026/435#art7, DU/2026/435#art5, DU/2026/435#art4
- **Cytowane:** [2] art. 6 ustawy o niekaraniu obywateli Rzeczypospolitej Polskiej biorących udział po stronie Ukrainy w konflikcie zbrojnym wywołanym agresją Federacji Rosyjskiej na Ukrainę (Dz.U. 2026 poz. 435)

> Osoba, która bez zgody właściwego organu przyjęła obowiązki wojskowe w Siłach Zbrojnych Ukrainy, ma obowiązek zawiadomić Ministra Obrony Narodowej o terminie i miejscu przyjęcia oraz terminie i miejscu zakończenia pełnienia tych obowiązków. Termin składania oświadczenia wynosi 6 miesięcy po powrocie do kraju; jeśli osoba wróciła do kraju przed dniem wejścia w życie ustawy, składa oświadczenie w terminie 6 miesięcy od dnia jej wejścia w życie [2].

### `easy-18` (easy) – Recall: `1.000` | Emb. Sim: `0.805` | Czas: `2.2 s` | ocena: ✓ poprawna

- **Pytanie:** Jaka kara grozi za niezłożenie oświadczenia o służbie w Siłach Zbrojnych Ukrainy?
- **Oczekiwane źródła:** DU/2026/435 art. 7
- **Oczekiwana odpowiedź:** Grzywna, kara ograniczenia wolności albo pozbawienia wolności do lat 2 (także za złożenie niepełnego oświadczenia).
- **Pobrane:** DU/2026/435#art6/1, DU/2026/435#art6/2, DU/2026/435#art7, DU/2026/435#art5, DU/2026/435#art1/1
- **Cytowane:** [3] art. 7 ustawy o niekaraniu obywateli Rzeczypospolitej Polskiej biorących udział po stronie Ukrainy w konflikcie zbrojnym wywołanym agresją Federacji Rosyjskiej na Ukrainę (Dz.U. 2026 poz. 435)

> Za niezłożenie oświadczenia lub złożenie niepełnego oświadczenia grozi grzywna, kara ograniczenia wolności albo pozbawienia wolności do lat 2 [3].

### `easy-19` (easy) – Recall: `1.000` | Emb. Sim: `0.995` | Czas: `1.9 s` | ocena: ✓ poprawna

- **Pytanie:** Kto ponosi koszty postępowania o zastosowanie amnestii wobec osób walczących po stronie Ukrainy?
- **Oczekiwane źródła:** DU/2026/435 art. 8 ust. 1
- **Oczekiwana odpowiedź:** Koszty i opłaty związane z postępowaniem o zastosowaniu amnestii i abolicji ponosi Skarb Państwa.
- **Pobrane:** DU/2026/435#art8, DU/2026/435#art3, DU/2026/435#art1/2, DU/2026/435#art2, DU/2026/435#art1/1
- **Cytowane:** [1] art. 8 ustawy o niekaraniu obywateli Rzeczypospolitej Polskiej biorących udział po stronie Ukrainy w konflikcie zbrojnym wywołanym agresją Federacji Rosyjskiej na Ukrainę (Dz.U. 2026 poz. 435)

> Koszty i opłaty związane z postępowaniem o zastosowanie amnestii i abolicji ponosi Skarb Państwa [1].

### `easy-20` (easy) – Recall: `1.000` | Emb. Sim: `0.738` | Czas: `2.9 s` | ocena: ✓ poprawna

- **Pytanie:** Czy przedsiębiorca może zrezygnować z umorzenia przez ZUS jego składek sprzed 1999 r.?
- **Oczekiwane źródła:** DU/2026/1476 art. 3 ust. 3, DU/2026/1476 art. 3 ust. 4, DU/2026/1476 art. 3 ust. 5
- **Oczekiwana odpowiedź:** Tak. Odstąpienie następuje przez złożenie oświadczenia do ZUS w terminie 30 dni od doręczenia zawiadomienia; termin nie podlega przywróceniu, oświadczenie dotyczy całości należności i nie może być odwołane ani zmienione.
- **Pobrane:** DU/2026/1476#art3, DU/2026/1476#art8, DU/2026/1476#art2, DU/2026/1476#art5, DU/2026/1476#art6
- **Cytowane:** [1] art. 3 ustawy o umorzeniu należności dochodzonych przez Zakład Ubezpieczeń Społecznych powstałych przed dniem 1 stycznia 1999 r. (Dz.U. 2026 poz. 1476)

> Tak, przedsiębiorca może odstąpić od umorzenia należności. Odstąpienie następuje przez złożenie oświadczenia do Zakładu Ubezpieczeń Społecznych w terminie 30 dni od dnia doręczenia zawiadomienia [1]. Oświadczenie może dotyczyć wyłącznie całości należności objętej umorzeniem i nie może zostać odwołane ani zmienione [1].

### `easy-21` (easy) – Recall: `1.000` | Emb. Sim: `0.946` | Czas: `1.8 s` | ocena: ✗ błędna (błąd generacji)

- **Pytanie:** Czy umorzone przez ZUS należności sprzed 1999 r. trzeba wykazać jako przychód w PIT?
- **Oczekiwane źródła:** DU/2026/1476 art. 10
- **Oczekiwana odpowiedź:** Nie. Przychody z tytułu umorzenia tych należności nie stanowią przychodu w rozumieniu przepisów o podatku dochodowym od osób fizycznych ani od osób prawnych.
- **Pobrane:** DU/2026/1476#art10, DU/2026/1476#art2, DU/2026/1476#art9, DU/2026/1476#art11, DU/2026/1476#art1/2
- **Cytowane:** [1] art. 10 ustawy o umorzeniu należności dochodzonych przez Zakład Ubezpieczeń Społecznych powstałych przed dniem 1 stycznia 1999 r. (Dz.U. 2026 poz. 1476)

> Tak, przychody z tytułu umorzenia należności nie stanowią przychodu w rozumieniu przepisów o podatku dochodowym od osób fizycznych [1].

### `multi-1act-04` (multi) – Recall: `1.000` | Emb. Sim: `0.712` | Czas: `4.7 s` | ocena: ✓ poprawna

- **Pytanie:** Co dzieje się z toczącym się postępowaniem karnym i z wcześniejszym wyrokiem skazującym za samowolne wstąpienie do armii Ukrainy?
- **Oczekiwane źródła:** DU/2026/435 art. 2, DU/2026/435 art. 3 ust. 1, DU/2026/435 art. 3 ust. 2
- **Oczekiwana odpowiedź:** Postępowania nie wszczyna się, a wszczęte umarza. Orzeczone kary i środki nie podlegają wykonaniu, skazania ulegają zatarciu z mocy prawa, a wpis usuwa się z Krajowego Rejestru Karnego; okoliczności te ustala sąd, który wydał wyrok w pierwszej instancji, z urzędu albo na wniosek prokuratora.
- **Pobrane:** DU/2026/435#art2, DU/2026/435#art1/1, DU/2026/435#art3, DU/2026/435#art1/2, DU/2026/435#art7
- **Cytowane:** [2] art. 1 ustawy o niekaraniu obywateli Rzeczypospolitej Polskiej biorących udział po stronie Ukrainy w konflikcie zbrojnym wywołanym agresją Federacji Rosyjskiej na Ukrainę (Dz.U. 2026 poz. 435); [3] art. 3 ustawy o niekaraniu obywateli Rzeczypospolitej Polskiej biorących udział po stronie Ukrainy w konflikcie zbrojnym wywołanym agresją Federacji Rosyjskiej na Ukrainę (Dz.U. 2026 poz. 435)

> W sprawach o czyny zabronione, o których mowa w art. 1, postępowania karnego albo postępowania w sprawach o wykroczenia nie wszczyna się, a wszczęte umarza [2]. Orzeczone prawomocnie za te czyny kary, środki karne, środki związane z poddaniem sprawcy próbie, przepadki lub środki zabezpieczające niewykonane w całości lub w części nie podlegają wykonaniu; nie podlegają również wykonaniu orzeczone prawomocnie nieuiszczone w całości lub w części koszty postępowania [3]. Skazania i ukarania za te czyny ulegają zatarciu z mocy prawa, a wpis o skazaniu, ukaraniu i warunkowym umorzeniu postępowania o te czyny usuwa się z Krajowego Rejestru Karnego [3].

### `multi-1act-05` (multi) – Recall: `1.000` | Emb. Sim: `0.875` | Czas: `4.6 s` | ocena: ✓ poprawna

- **Pytanie:** Jak umorzenie składek sprzed 1999 r. wpłynie na emeryturę osoby, która prowadziła działalność gospodarczą, a jak na emeryturę zwykłego pracownika?
- **Oczekiwane źródła:** DU/2026/1476 art. 6 ust. 1, DU/2026/1476 art. 7
- **Oczekiwana odpowiedź:** U osoby prowadzącej działalność (opłacającej składki za siebie) okres umorzonych składek nie jest uwzględniany przy ustalaniu kapitału początkowego ani prawa i wysokości emerytury, a umorzone składki nie wchodzą do podstawy emerytury. Dla innych ubezpieczonych, np. pracowników, umorzenie nie ma wpływu na prawo do świadczeń ani ich wysokość.
- **Pobrane:** DU/2026/1476#art6, DU/2026/1476#art8, DU/2026/1476#art1/2, DU/2026/1476#art1/1, DU/2026/1476#art7
- **Cytowane:** [1] art. 6 ustawy o umorzeniu należności dochodzonych przez Zakład Ubezpieczeń Społecznych powstałych przed dniem 1 stycznia 1999 r. (Dz.U. 2026 poz. 1476); [2] art. 8 ustawy o umorzeniu należności dochodzonych przez Zakład Ubezpieczeń Społecznych powstałych przed dniem 1 stycznia 1999 r. (Dz.U. 2026 poz. 1476); [5] art. 7 ustawy o umorzeniu należności dochodzonych przez Zakład Ubezpieczeń Społecznych powstałych przed dniem 1 stycznia 1999 r. (Dz.U. 2026 poz. 1476)

> W przypadku osoby prowadzącej działalność gospodarczą umorzenie składek oznacza, że okres, za który składki zostały umorzone, nie podlega uwzględnieniu przy ustalaniu kapitału początkowego oraz prawa i wysokości emerytur z ubezpieczeń społecznych [1]. Umorzone składki również nie podlegają wliczeniu do podstawy obliczenia emerytury [1]. W przypadku osoby prowadzącej działalność gospodarczą przepisy te stosuje się odpowiednio dla osób urodzonych przed dniem 1 stycznia 1949 r. [2]. Dla ubezpieczonych innych niż osoba prowadząca działalność gospodarczą (w tym zwykłych pracowników) umorzenie należności nie ma wpływu na prawo do świadczeń ani na ich wysokość [5].

### `easy-22` (easy) – Recall: `1.000` | Emb. Sim: `0.731` | Czas: `3.1 s` | ocena: ✗ błędna (błąd generacji)

- **Pytanie:** Czy po pozwaniu banku frankowicz musi dalej spłacać raty kredytu?
- **Oczekiwane źródła:** DU/2026/985 art. 3 ust. 1, DU/2026/985 art. 3 ust. 2
- **Oczekiwana odpowiedź:** Nie. Z chwilą doręczenia bankowi pozwu konsumenta obowiązek spełniania świadczeń z umowy kredytu ulega wstrzymaniu z mocy prawa do czasu prawomocnego zakończenia postępowania; nie jest to uznawane za niewykonanie umowy.
- **Pobrane:** DU/2026/985#art9, DU/2026/985#art13, DU/2026/985#art7, DU/2026/985#art21, DU/2026/985#art3/3
- **Cytowane:** [5] art. 3 ustawy o szczególnych rozwiązaniach w zakresie rozpoznawania spraw dotyczących zawartych z konsumentami umów kredytu denominowanego lub indeksowanego do franka szwajcarskiego (Dz.U. 2026 poz. 985)

> Tak, zgodnie z art. 3 ust. 1 ustawy obowiązek spełniania świadczeń ulega wstrzymaniu tylko do czasu prawomocnego zakończenia postępowania [5]. Jednakże, jeśli łączna wysokość już spełnionych świadczeń jest niższa od kwoty kredytu udostępnionej, kredytodawca nie może odmówić przyjęcia tych świadczeń (art. 3 ust. 6) [5], co oznacza, że spłata raty kontynuuje się w zakresie, który nie został już pokryty.

### `easy-23` (easy) – Recall: `0.000` | Emb. Sim: `0.695` | Czas: `2.4 s` | ocena: ✗ błędna (błąd wyszukiwania)

- **Pytanie:** Czy bank może zgłosić do biura informacji gospodarczej, że frankowicz po złożeniu pozwu nie płaci rat?
- **Oczekiwane źródła:** DU/2026/985 art. 3 ust. 3, DU/2026/985 art. 3 ust. 4
- **Oczekiwana odpowiedź:** Nie. Bank nie może z tego powodu podejmować czynności związanych z niewykonaniem umowy, w szczególności rozwiązać umowy ani zgłosić informacji m.in. do biur informacji gospodarczej i instytucji z art. 105 ust. 4 Prawa bankowego. Jeśli zgłosił je wcześniej, musi w ciągu miesiąca od doręczenia pozwu powiadomić te podmioty, a one w ciągu miesiąca wykreślają dane.
- **Pobrane:** DU/2026/985#art18, DU/2026/985#art7, DU/2026/985#art9, DU/2026/985#art12, DU/2026/985#art13
- **Cytowane:** [1] art. 18 ustawy o szczególnych rozwiązaniach w zakresie rozpoznawania spraw dotyczących zawartych z konsumentami umów kredytu denominowanego lub indeksowanego do franka szwajcarskiego (Dz.U. 2026 poz. 985)

> Tak, kredytodawca (bank) jest obowiązany powiadomić biura informacji gospodarczej o wstrzymaniu obowiązku spełniania świadczeń, jeśli otrzymało ono informacje o niespełnianiu świadczeń z umowy kredytu w sprawach wszczętych i niezakończonych przed dniem wejścia w życie ustawy [1].

### `easy-24` (easy) – Recall: `1.000` | Emb. Sim: `0.506` | Czas: `1.4 s` | ocena: ✓ poprawna

- **Pytanie:** W jakim składzie sąd drugiej instancji rozpoznaje sprawy frankowe?
- **Oczekiwane źródła:** DU/2026/985 art. 11 ust. 1
- **Oczekiwana odpowiedź:** W składzie jednego sędziego.
- **Pobrane:** DU/2026/985#art11, DU/2026/985#art12, DU/2026/985#art13, DU/2026/985#art7, DU/2026/985#art8
- **Cytowane:** [1] art. 11 ustawy o szczególnych rozwiązaniach w zakresie rozpoznawania spraw dotyczących zawartych z konsumentami umów kredytu denominowanego lub indeksowanego do franka szwajcarskiego (Dz.U. 2026 poz. 985)

> Sąd drugiej instancji rozpoznaje sprawę w składzie jednego sędziego [1].

### `easy-25` (easy) – Recall: `1.000` | Emb. Sim: `0.947` | Czas: `2.1 s` | ocena: ✓ poprawna

- **Pytanie:** Czy sąd zwróci opłatę, jeśli frankowicz cofnie pozew?
- **Oczekiwane źródła:** DU/2026/985 art. 16
- **Oczekiwana odpowiedź:** Tak – sąd z urzędu zwraca połowę uiszczonej opłaty od pozwu cofniętego także po rozpoczęciu posiedzenia, jeżeli cofnięcie nastąpiło nie później niż 6 miesięcy od wejścia w życie ustawy (podobnie przy cofnięciu apelacji lub skargi kasacyjnej).
- **Pobrane:** DU/2026/985#art9, DU/2026/985#art14, DU/2026/985#art16, DU/2026/985#art7, DU/2026/985#art12
- **Cytowane:** [3] art. 16 ustawy o szczególnych rozwiązaniach w zakresie rozpoznawania spraw dotyczących zawartych z konsumentami umów kredytu denominowanego lub indeksowanego do franka szwajcarskiego (Dz.U. 2026 poz. 985)

> Tak, sąd zwraca połowę uiszczonej opłaty powodowi od pozwu cofniętego, nawet po rozpoczęciu posiedzenia na które sprawa została skierowana, pod warunkiem że cofnięcie nastąpiło nie później niż 6 miesięcy od dnia wejścia w życie ustawy [3].

### `easy-26` (easy) – Recall: `1.000` | Emb. Sim: `0.835` | Czas: `1.6 s` | ocena: ✓ poprawna

- **Pytanie:** Czy przepisy ustawy frankowej stosuje się do postępowania grupowego?
- **Oczekiwane źródła:** DU/2026/985 art. 2 ust. 3
- **Oczekiwana odpowiedź:** Nie. Ustawy nie stosuje się do roszczeń dochodzonych w postępowaniu grupowym, upadłościowym ani restrukturyzacyjnym.
- **Pobrane:** DU/2026/985#art13, DU/2026/985#art7, DU/2026/985#art2, DU/2026/985#art9, DU/2026/985#art14
- **Cytowane:** [3] art. 2 ustawy o szczególnych rozwiązaniach w zakresie rozpoznawania spraw dotyczących zawartych z konsumentami umów kredytu denominowanego lub indeksowanego do franka szwajcarskiego (Dz.U. 2026 poz. 985)

> Nie, przepisy niniejszej ustawy nie stosują się do roszczeń dochodzonych w postępowaniu grupowym [3].

### `easy-27` (easy) – Recall: `1.000` | Emb. Sim: `0.825` | Czas: `2.0 s` | ocena: ✓ poprawna

- **Pytanie:** Do kiedy w sprawie frankowej można wytoczyć powództwo wzajemne?
- **Oczekiwane źródła:** DU/2026/985 art. 8 ust. 1
- **Oczekiwana odpowiedź:** Aż do zamknięcia rozprawy przed sądem pierwszej instancji, a jeśli sprawa jest rozpoznawana na posiedzeniu niejawnym – aż do wydania wyroku przez sąd pierwszej instancji.
- **Pobrane:** DU/2026/985#art8, DU/2026/985#art15, DU/2026/985#art9, DU/2026/985#art12, DU/2026/985#art7
- **Cytowane:** [1] art. 8 ustawy o szczególnych rozwiązaniach w zakresie rozpoznawania spraw dotyczących zawartych z konsumentami umów kredytu denominowanego lub indeksowanego do franka szwajcarskiego (Dz.U. 2026 poz. 985)

> Powództwo wzajemne można wytoczyć aż do zamknięcia rozprawy przed sądem pierwszej instancji, a jeżeli sprawa podlega rozpoznaniu na posiedzeniu niejawnym, aż do wydania wyroku przez sąd pierwszej instancji [1].

### `multi-1act-06` (multi) – Recall: `0.500` | Emb. Sim: `0.648` | Czas: `5.7 s` | ocena: ✗ błędna (błąd wyszukiwania)

- **Pytanie:** Odziedziczyłem kredyt frankowy po rodzicach. Czy jeśli pozwę bank, też mogę przestać spłacać raty?
- **Oczekiwane źródła:** DU/2026/985 art. 1 ust. 2, DU/2026/985 art. 1 ust. 4, DU/2026/985 art. 3 ust. 1
- **Oczekiwana odpowiedź:** Tak. Ustawa stosuje się także do spraw z udziałem spadkobiercy konsumenta, który jest wtedy traktowany jak konsument. Z chwilą doręczenia pozwu obowiązek spłaty rat ulega wstrzymaniu z mocy prawa do prawomocnego zakończenia postępowania.
- **Pobrane:** DU/2026/985#art3/1, DU/2026/985#art3/3, DU/2026/985#art3/2, DU/2026/985#art9, DU/2026/985#art18
- **Cytowane:** [1] art. 3 ustawy o szczególnych rozwiązaniach w zakresie rozpoznawania spraw dotyczących zawartych z konsumentami umów kredytu denominowanego lub indeksowanego do franka szwajcarskiego (Dz.U. 2026 poz. 985); [3] art. 3 ustawy o szczególnych rozwiązaniach w zakresie rozpoznawania spraw dotyczących zawartych z konsumentami umów kredytu denominowanego lub indeksowanego do franka szwajcarskiego (Dz.U. 2026 poz. 985)

> Zgodnie z ustawą o szczególnych rozwiązaniach w zakresie rozpoznawania spraw dotyczących zawartych z konsumentami umów kredytu denominowanego lub indeksowanego do franka szwajcarskiego, obowiązek spełniania przez konsumenta świadczeń wynikających z umowy kredytu ulega wstrzymaniu z mocy prawa dopiero z chwilą doręczenia pozwu pozwanemu wniesionego przez konsumenta albo z chwilą doręczenia powodowi pozwu wzajemnego wniesionego przez konsumenta [1]. Wstrzymanie się przez konsumenta ze spełnianiem świadczeń nie może być uznane za niewykonanie lub nienależyte wykonanie umowy kredytu [1]. Pozwany nie może podejmować czynności związanych z niewykonaniem lub nienależytym wykonaniem umowy kredytu, w szczególności rozwiązać umowy kredytu ani zgłosić lub udostępnić informacji o niespełnieniu tych świadczeń [1]. Wniosek o udzielenie zabezpieczenia roszczenia przez wstrzymanie obowiązku spełniania przez konsumenta świadczeń może być złożony przewodniczącemu, który pozostawia go w aktach sprawy bez żadnych dalszych czynności [3].

### `multi-1act-07` (multi) – Recall: `0.000` | Emb. Sim: `0.318` | Czas: `1.3 s` | ocena: ✗ błędna (fałszywa odmowa)

- **Pytanie:** Pozew przeciwko bankowi frankowicz złożył i doręczono go jeszcze przed wejściem w życie ustawy frankowej. Czy spłata rat też zostanie wstrzymana i od kiedy?
- **Oczekiwane źródła:** DU/2026/985 art. 17 ust. 2, DU/2026/985 art. 3 ust. 1
- **Oczekiwana odpowiedź:** Tak. W sprawach, w których pozew doręczono przed wejściem ustawy w życie, skutek wstrzymania obowiązku spłaty (i zakaz działań banku z powodu niespłacania) następuje z dniem wejścia w życie ustawy i trwa do prawomocnego zakończenia postępowania.
- **Pobrane:** DU/2026/985#art9, DU/2026/985#art13, DU/2026/985#art14, DU/2026/985#art16, DU/2026/985#art21
- **Cytowane:** brak (odmowa)

> Wybrane ustawy z 2026 r. nie zawierają odpowiedzi na to pytanie.

### `easy-28` (easy) – Recall: `1.000` | Emb. Sim: `0.665` | Czas: `3.5 s` | ocena: ✓ poprawna

- **Pytanie:** Ile wynosi stawka podatku od nadzwyczajnych zysków ze sprzedaży paliw?
- **Oczekiwane źródła:** DU/2026/1287 art. 8 ust. 1
- **Oczekiwana odpowiedź:** 60% podstawy obliczenia podatku.
- **Pobrane:** DU/2026/1287#art1, DU/2026/1287#art6, DU/2026/1287#art8, DU/2026/1287#art10, DU/2026/1287#art5
- **Cytowane:** [3] art. 8 ustawy o podatku od nadzwyczajnych zysków osiągniętych w okresie od marca 2026 r. do marca 2027 r. ze zbycia paliw ciekłych (Dz.U. 2026 poz. 1287)

> Stawka podatku od nadzwyczajnych zysków wynosi 60 % podstawy obliczenia tego podatku [3]. W przypadku podatnika nieprowadzącego działalności, o której mowa w art. 5 pkt 1, należny podatek nie może przekroczyć 50 % wysokości osiągniętego przez tego podatnika i przypadającego proporcjonalnie na rok podatkowy dochodu z pozarolniczej działalności gospodarczej, dochodu ze źródeł przychodów innych niż zyski kapitałowe lub zysku netto obliczonego bez uwzględnienia podatku od nadzwyczajnych zysków [3].

### `easy-29` (easy) – Recall: `1.000` | Emb. Sim: `0.670` | Czas: `1.8 s` | ocena: ✓ poprawna

- **Pytanie:** Jaki okres obejmuje rok podatkowy w podatku od nadzwyczajnych zysków ze zbycia paliw ciekłych?
- **Oczekiwane źródła:** DU/2026/1287 art. 4
- **Oczekiwana odpowiedź:** Od 1 marca 2026 r. do 31 marca 2027 r.
- **Pobrane:** DU/2026/1287#art6, DU/2026/1287#art1, DU/2026/1287#art4, DU/2026/1287#art5, DU/2026/1287#art12
- **Cytowane:** [3] art. 4 ustawy o podatku od nadzwyczajnych zysków osiągniętych w okresie od marca 2026 r. do marca 2027 r. ze zbycia paliw ciekłych (Dz.U. 2026 poz. 1287)

> Rokiem podatkowym jest okres od dnia 1 marca 2026 r. do dnia 31 marca 2027 r. [3].

### `easy-30` (easy) – Recall: `0.000` | Emb. Sim: `0.271` | Czas: `1.3 s` | ocena: ✗ błędna (fałszywa odmowa)

- **Pytanie:** Do kiedy trzeba złożyć zeznanie o podatku od nadzwyczajnych zysków ze zbycia paliw?
- **Oczekiwane źródła:** DU/2026/1287 art. 9 ust. 1
- **Oczekiwana odpowiedź:** Do 31 grudnia 2027 r., elektronicznie, właściwemu naczelnikowi urzędu skarbowego; w tym samym terminie trzeba wpłacić podatek (lub różnicę ponad zapłacone zaliczki).
- **Pobrane:** DU/2026/1287#art10, DU/2026/1287#art6, DU/2026/1287#art1, DU/2026/1287#art5, DU/2026/1287#art13
- **Cytowane:** brak (odmowa)

> Wybrane ustawy z 2026 r. nie zawierają odpowiedzi na to pytanie.

### `easy-31` (easy) – Recall: `1.000` | Emb. Sim: `0.815` | Czas: `2.7 s` | ocena: ✓ poprawna

- **Pytanie:** Kiedy płaci się zaliczki na podatek od nadzwyczajnych zysków i za jaki okres płaci się pierwszą?
- **Oczekiwane źródła:** DU/2026/1287 art. 9 ust. 2
- **Oczekiwana odpowiedź:** Zaliczki miesięczne wpłaca się do 25. dnia miesiąca za miesiąc poprzedni; pierwsza zaliczka obejmuje okres od 1 marca do 31 października 2026 r.
- **Pobrane:** DU/2026/1287#art9/1, DU/2026/1287#art10, DU/2026/1287#art9/2, DU/2026/1287#art3, DU/2026/1287#art1
- **Cytowane:** [2] art. 10 ustawy o podatku od nadzwyczajnych zysków osiągniętych w okresie od marca 2026 r. do marca 2027 r. ze zbycia paliw ciekłych (Dz.U. 2026 poz. 1287)

> Zaliczki na podatek od nadzwyczajnych zysków są wpłacane w terminie do 25. dnia miesiąca za miesiące poprzedzające [2]. Pierwsza zaliczka jest wpłacana za okres od dnia 1 marca 2026 r. do dnia 31 października 2026 r. [2].

### `easy-32` (easy) – Recall: `1.000` | Emb. Sim: `0.771` | Czas: `1.5 s` | ocena: ✓ poprawna

- **Pytanie:** Czy podatek od nadzwyczajnych zysków ze zbycia paliw trafia do budżetu państwa czy do samorządów?
- **Oczekiwane źródła:** DU/2026/1287 art. 3
- **Oczekiwana odpowiedź:** Stanowi dochód budżetu państwa.
- **Pobrane:** DU/2026/1287#art3, DU/2026/1287#art6, DU/2026/1287#art1, DU/2026/1287#art5, DU/2026/1287#art13
- **Cytowane:** [1] art. 3 ustawy o podatku od nadzwyczajnych zysków osiągniętych w okresie od marca 2026 r. do marca 2027 r. ze zbycia paliw ciekłych (Dz.U. 2026 poz. 1287)

> Podatek od nadzwyczajnych zysków stanowi dochód budżetu państwa [1].

### `multi-1act-08` (multi) – Recall: `1.000` | Emb. Sim: `0.810` | Czas: `3.4 s` | ocena: ✓ poprawna

- **Pytanie:** Jak oblicza się podstawę podatku od nadzwyczajnych zysków ze zbycia paliw i ile wynosi podatek?
- **Oczekiwane źródła:** DU/2026/1287 art. 7 ust. 1, DU/2026/1287 art. 7 ust. 2, DU/2026/1287 art. 8 ust. 1
- **Oczekiwana odpowiedź:** Podstawą jest nadwyżka faktycznych przychodów ze zbycia paliw ciekłych ponad przychody hipotetyczne, jakie zostałyby osiągnięte przy marży referencyjnej. Marża referencyjna to średnia marża sprzedaży paliw w 2025 r. powiększona o 20%, nie mniej niż 2,00% (2,00% także dla podatników bez działalności w 2025 r.). Stawka podatku wynosi 60% tej podstawy.
- **Pobrane:** DU/2026/1287#art6, DU/2026/1287#art8, DU/2026/1287#art10, DU/2026/1287#art7/2, DU/2026/1287#art1
- **Cytowane:** [2] art. 8 ustawy o podatku od nadzwyczajnych zysków osiągniętych w okresie od marca 2026 r. do marca 2027 r. ze zbycia paliw ciekłych (Dz.U. 2026 poz. 1287); [4] art. 7 ustawy o podatku od nadzwyczajnych zysków osiągniętych w okresie od marca 2026 r. do marca 2027 r. ze zbycia paliw ciekłych (Dz.U. 2026 poz. 1287)

> Podstawą obliczenia podatku od nadzwyczajnych zysków jest nadwyżka przychodów ze zbycia paliw ciekłych osiągniętych w roku podatkowym (przychody faktyczne) ponad przychody ze zbycia paliw ciekłych, jakie zostałyby osiągnięte przy zastosowaniu marży referencyjnej (przychody referencyjne) [4]. Stawka podatku wynosi 60 % podstawy obliczenia tego podatku [2].

### `multi-1act-09` (multi) – Recall: `0.500` | Emb. Sim: `0.766` | Czas: `2.8 s` | ocena: ✗ błędna (błąd wyszukiwania)

- **Pytanie:** Firma nie ma rafinerii, ale importuje paliwa na podstawie koncesji na obrót z zagranicą. Czy płaci podatek od nadzwyczajnych zysków i czy obowiązuje ją jakiś limit?
- **Oczekiwane źródła:** DU/2026/1287 art. 5, DU/2026/1287 art. 8 ust. 2
- **Oczekiwana odpowiedź:** Tak – podatnikiem jest także podmiot prowadzący obrót paliwami ciekłymi na podstawie koncesji na obrót z zagranicą. W przypadku podatnika, który nie wytwarza paliw, należny podatek nie może przekroczyć 50% jego dochodu (z działalności gospodarczej lub ze źródeł innych niż zyski kapitałowe albo zysku netto) przypadającego proporcjonalnie na rok podatkowy.
- **Pobrane:** DU/2026/1287#art5, DU/2026/1287#art6, DU/2026/1287#art1, DU/2026/1287#art10, DU/2026/1287#art13
- **Cytowane:** [1] art. 5 ustawy o podatku od nadzwyczajnych zysków osiągniętych w okresie od marca 2026 r. do marca 2027 r. ze zbycia paliw ciekłych (Dz.U. 2026 poz. 1287); [2] art. 6 ustawy o podatku od nadzwyczajnych zysków osiągniętych w okresie od marca 2026 r. do marca 2027 r. ze zbycia paliw ciekłych (Dz.U. 2026 poz. 1287)

> Tak, firma ta jest podatnikiem podatku od nadzwyczajnych zysków, ponieważ prowadzi obrót paliwami ciekłymi na podstawie koncesji na obrót paliwami ciekłymi z zagranicą [1]. W ustawie nie określono żadnego limitu podatkowego ani kwoty zwolnienia dla tego podatku; opodatkowaniu podlegają wszystkie przychody ze zbycia paliw ciekłych [2].

### `easy-33` (easy) – Recall: `1.000` | Emb. Sim: `0.695` | Czas: `3.1 s` | ocena: ✓ poprawna

- **Pytanie:** Jaką maksymalną grzywnę sąd może nałożyć na powoda w sprawie typu SLAPP, czyli wytoczonej, by stłumić debatę publiczną?
- **Oczekiwane źródła:** DU/2026/830 art. 13 ust. 1
- **Oczekiwana odpowiedź:** Do 20-krotności minimalnego wynagrodzenia za pracę, a w szczególnie uzasadnionych przypadkach (np. gdy powód wykorzystuje znaczącą przewagę ekonomiczną nad pozwanym) – do 100-krotności tego wynagrodzenia.
- **Pobrane:** DU/2026/830#art13/1, DU/2026/830#art12, DU/2026/830#art17, DU/2026/830#art8, DU/2026/830#art5/1
- **Cytowane:** [1] art. 13 ustawy o szczególnych środkach ochrony w postępowaniu cywilnym osób uczestniczących w debacie publicznej (Dz.U. 2026 poz. 830)

> Sąd może nałożyć na powoda grzywnę w kwocie do 20-krotności minimalnego wynagrodzenia za pracę. W szczególnie uzasadnionych przypadkach, np. gdy powód wykorzystuje znaczącą przewagę nad pozwanym lub gdy zamiarem było wywołanie dotkliwych skutków dla pozwanego, grzywna może wynosić do 100-krotności minimalnego wynagrodzenia za pracę [1].

### `easy-34` (easy) – Recall: `1.000` | Emb. Sim: `0.926` | Czas: `2.5 s` | ocena: ✓ poprawna

- **Pytanie:** W jakim terminie sąd powinien oddalić oczywiście bezzasadne powództwo wymierzone w uczestnika debaty publicznej?
- **Oczekiwane źródła:** DU/2026/830 art. 7 ust. 2
- **Oczekiwana odpowiedź:** Nie później niż trzy miesiące od dnia wniesienia pozwu, a jeśli wniosek o oddalenie powództwa jako oczywiście bezzasadnego złożył pozwany – nie później niż trzy miesiące od złożenia tego wniosku.
- **Pobrane:** DU/2026/830#art8, DU/2026/830#art5/1, DU/2026/830#art12, DU/2026/830#art7, DU/2026/830#art17
- **Cytowane:** [4] art. 7 ustawy o szczególnych środkach ochrony w postępowaniu cywilnym osób uczestniczących w debacie publicznej (Dz.U. 2026 poz. 830)

> Sąd powinien oddalić oczywiście bezzasadne powództwo nie później niż trzy miesiące od dnia wniesienia pozwu. Jeśli pozwany złożył wniosek o oddalenie powództwa jako oczywiście bezzasadnego, termin ten wynosi trzy miesiące od dnia złożenia tego wniosku [4].

### `easy-35` (easy) – Recall: `1.000` | Emb. Sim: `0.614` | Czas: `2.7 s` | ocena: ✓ poprawna

- **Pytanie:** Czy organizacja pozarządowa broniąca wolności słowa może przystąpić do procesu przeciwko dziennikarzowi pozwanemu za udział w debacie publicznej?
- **Oczekiwane źródła:** DU/2026/830 art. 4 ust. 1, DU/2026/830 art. 4 ust. 2
- **Oczekiwana odpowiedź:** Tak, ale tylko za pisemną zgodą pozwanego. Organizacje, które nie uczestniczą w sprawie, mogą też przedstawiać sądowi istotne informacje lub swój pogląd.
- **Pobrane:** DU/2026/830#art4, DU/2026/830#art5/1, DU/2026/830#art2/1, DU/2026/830#art2/2, DU/2026/830#art16
- **Cytowane:** [1] art. 4 ustawy o szczególnych środkach ochrony w postępowaniu cywilnym osób uczestniczących w debacie publicznej (Dz.U. 2026 poz. 830)

> Tak, organizacje pozarządowe mające w zakresie swoich zadań statutowych ochronę wolności słowa mogą przystąpić do toczącego się postępowania przeciwko dziennikarzowi (pozwanemu) za udział w debacie publicznej. Warunkiem jest uzyskanie zgody pozwanego wyrażonej na piśmie [1].

### `easy-36` (easy) – Recall: `1.000` | Emb. Sim: `0.774` | Czas: `2.4 s` | ocena: ✓ poprawna

- **Pytanie:** Co się dzieje, jeśli powód nie wpłaci kaucji na zabezpieczenie kosztów procesu w sprawie dotyczącej debaty publicznej?
- **Oczekiwane źródła:** DU/2026/830 art. 3 ust. 8
- **Oczekiwana odpowiedź:** Po bezskutecznym upływie wyznaczonego terminu sąd odrzuca pozew, orzekając o kosztach jak przy cofnięciu pozwu.
- **Pobrane:** DU/2026/830#art3/1, DU/2026/830#art3/2, DU/2026/830#art14, DU/2026/830#art5/1, DU/2026/830#art13/2
- **Cytowane:** [2] art. 3 ustawy o szczególnych środkach ochrony w postępowaniu cywilnym osób uczestniczących w debacie publicznej (Dz.U. 2026 poz. 830)

> Jeśli powód nie wpłaci kaucji w terminie oznaczonym przez sąd, sąd odrzuca pozew, orzekając o kosztach jak w przypadku cofnięcia pozwu, z uwzględnieniem art. 14 [2].

### `multi-1act-10` (multi) – Recall: `0.500` | Emb. Sim: `0.834` | Czas: `4.5 s` | ocena: ✗ błędna (błąd wyszukiwania)

- **Pytanie:** Pozwany uważa, że pozew ma go tylko zastraszyć za krytykę w mediach. Czego może żądać od powoda na początku procesu i jakie koszty odzyska, jeśli sąd to potwierdzi?
- **Oczekiwane źródła:** DU/2026/830 art. 3 ust. 1, DU/2026/830 art. 3 ust. 4, DU/2026/830 art. 14 ust. 1, DU/2026/830 art. 14 ust. 2
- **Oczekiwana odpowiedź:** Może wnieść o zobowiązanie powoda do złożenia kaucji na zabezpieczenie kosztów procesu, jeśli uprawdopodobni, że powództwo zmierza do stłumienia debaty publicznej lub szykanowania (sąd rozpoznaje wniosek w 2 tygodnie). Jeśli sąd odrzuci pozew lub oddali powództwo i stwierdzi taki cel, powód musi zwrócić koszty procesu, a na wniosek pozwanego – koszty zastępstwa procesowego w pełnej wysokości, chyba że są nadmierne.
- **Pobrane:** DU/2026/830#art13/1, DU/2026/830#art13/2, DU/2026/830#art14, DU/2026/830#art10, DU/2026/830#art5/1
- **Cytowane:** [1] art. 13 ustawy o szczególnych środkach ochrony w postępowaniu cywilnym osób uczestniczących w debacie publicznej (Dz.U. 2026 poz. 830); [3] art. 14 ustawy o szczególnych środkach ochrony w postępowaniu cywilnym osób uczestniczących w debacie publicznej (Dz.U. 2026 poz. 830); [4] art. 10 ustawy o szczególnych środkach ochrony w postępowaniu cywilnym osób uczestniczących w debacie publicznej (Dz.U. 2026 poz. 830)

> Na początku procesu (przed wydaniem postanowienia o odrzuceniu pozwu) pozwany może żądać wysłuchania strony, w tym na posiedzeniu niejawnym [4]. Jeśli sąd stwierdzi, że postępowanie zmierzało do stłumienia debaty publicznej lub szykanowania, może nałożyć na powoda grzywnę (do 20-krotności minimalnego wynagrodzenia za pracę, a w szczególnie uzasadnionych przypadkach do 100-krotności) oraz obowiązek opublikowania sentencji wyroku na jego koszt [1]. Sąd również może nakazać zwrot kosztów procesu na rzecz pozwanego; koszty zastępstwa procesowego są zasądzone w pełnej wysokości, chyba że są nadmierne [3].

### `easy-37` (easy) – Recall: `0.000` | Emb. Sim: `0.285` | Czas: `1.4 s` | ocena: ✗ błędna (fałszywa odmowa)

- **Pytanie:** Który organ udziela podmiotom sektora publicznego pomocy przy rozpatrywaniu wniosków o ponowne wykorzystywanie danych?
- **Oczekiwane źródła:** DU/2026/548 art. 17
- **Oczekiwana odpowiedź:** Prezes Głównego Urzędu Statystycznego (Prezes GUS) – jest właściwym podmiotem w rozumieniu art. 7 ust. 1 rozporządzenia 2022/868.
- **Pobrane:** DU/2026/548#art8, DU/2026/548#art9, DU/2026/548#art14, DU/2026/548#art7, DU/2026/548#art13
- **Cytowane:** brak (odmowa)

> Wybrane ustawy z 2026 r. nie zawierają odpowiedzi na to pytanie.

### `easy-38` (easy) – Recall: `1.000` | Emb. Sim: `0.876` | Czas: `2.5 s` | ocena: ✓ poprawna

- **Pytanie:** Ile czasu ma wnioskodawca na przyjęcie oferty dostępu do danych do ponownego wykorzystywania i co się stanie, jeśli nie odpowie?
- **Oczekiwane źródła:** DU/2026/548 art. 11 ust. 1, DU/2026/548 art. 11 ust. 2
- **Oczekiwana odpowiedź:** 14 dni od otrzymania oferty (w tym terminie może też złożyć sprzeciw). Brak zawiadomienia o przyjęciu oferty w tym terminie oznacza wycofanie wniosku.
- **Pobrane:** DU/2026/548#art11, DU/2026/548#art9, DU/2026/548#art12, DU/2026/548#art6, DU/2026/548#art13
- **Cytowane:** [1] art. 11 ustawy o zarządzaniu danymi (Dz.U. 2026 poz. 548)

> Wnioskodawca ma 14 dni od dnia otrzymania oferty, aby złożyć sprzeciw z powodu naruszenia przepisów lub zawiadomić podmiot sektora publicznego o przyjęciu oferty. Brak zawiadomienia w tym terminie jest równoznaczny z wycofaniem wniosku o ponowne wykorzystywanie [1].

### `easy-39` (easy) – Recall: `1.000` | Emb. Sim: `0.691` | Czas: `1.9 s` | ocena: ✓ poprawna

- **Pytanie:** Gdzie składa się wniosek o ponowne wykorzystywanie chronionych danych sektora publicznego?
- **Oczekiwane źródła:** DU/2026/548 art. 7 ust. 1, DU/2026/548 art. 7 ust. 2
- **Oczekiwana odpowiedź:** Do podmiotu sektora publicznego posiadającego dane, za pośrednictwem ministra właściwego do spraw informatyzacji, który przekazuje wniosek temu podmiotowi niezwłocznie, nie później niż w ciągu 7 dni.
- **Pobrane:** DU/2026/548#art8, DU/2026/548#art9, DU/2026/548#art7, DU/2026/548#art14, DU/2026/548#art6
- **Cytowane:** [3] art. 7 ustawy o zarządzaniu danymi (Dz.U. 2026 poz. 548)

> Wniosek o ponowne wykorzystywanie składa się do podmiotu sektora publicznego posiadającego dane, za pośrednictwem ministra właściwego do spraw informatyzacji [3].

### `easy-40` (easy) – Recall: `1.000` | Emb. Sim: `0.662` | Czas: `1.6 s` | ocena: ✓ poprawna

- **Pytanie:** Kto prowadzi publiczny krajowy rejestr uznanych organizacji altruizmu danych?
- **Oczekiwane źródła:** DU/2026/548 art. 24 ust. 1, DU/2026/548 art. 24 ust. 4
- **Oczekiwana odpowiedź:** Prezes Urzędu Ochrony Danych Osobowych (Prezes UODO), w postaci elektronicznej; jest też administratorem tego rejestru.
- **Pobrane:** DU/2026/548#art24, DU/2026/548#art25, DU/2026/548#art23, DU/2026/548#art30, DU/2026/548#art38
- **Cytowane:** [1] art. 24 ustawy o zarządzaniu danymi (Dz.U. 2026 poz. 548)

> Prezes UODO prowadzi publiczny krajowy rejestr uznanych organizacji altruizmu danych [1].

### `easy-41` (easy) – Recall: `1.000` | Emb. Sim: `0.581` | Czas: `2.0 s` | ocena: ✓ poprawna

- **Pytanie:** Jaką karę może dostać uznana organizacja altruizmu danych za naruszenie warunków rejestracji?
- **Oczekiwane źródła:** DU/2026/548 art. 30
- **Oczekiwana odpowiedź:** Administracyjną karę pieniężną do 20 000 zł, nakładaną przez Prezesa UODO w drodze decyzji.
- **Pobrane:** DU/2026/548#art25, DU/2026/548#art30, DU/2026/548#art23, DU/2026/548#art24, DU/2026/548#art38
- **Cytowane:** [2] art. 30 ustawy o zarządzaniu danymi (Dz.U. 2026 poz. 548)

> Prezes UODO może nałożyć na uznaną organizację altruizmu danych administracyjną karę pieniężną w wysokości do 20 000 zł [2].

### `easy-42` (easy) – Recall: `0.000` | Emb. Sim: `0.154` | Czas: `1.4 s` | ocena: ✗ błędna (fałszywa odmowa)

- **Pytanie:** W jakim terminie trzeba zapłacić administracyjną karę pieniężną nałożoną przez Prezesa UODO na podstawie ustawy o zarządzaniu danymi?
- **Oczekiwane źródła:** DU/2026/548 art. 36
- **Oczekiwana odpowiedź:** W terminie 14 dni od dnia upływu terminu na wniesienie skargi do sądu administracyjnego albo od dnia uprawomocnienia się orzeczenia sądu administracyjnego.
- **Pobrane:** DU/2026/548#art33, DU/2026/548#art31, DU/2026/548#art32, DU/2026/548#art29, DU/2026/548#art30
- **Cytowane:** brak (odmowa)

> Wybrane ustawy z 2026 r. nie zawierają odpowiedzi na to pytanie.

### `multi-1act-11` (multi) – Recall: `1.000` | Emb. Sim: `0.832` | Czas: `2.8 s` | ocena: ✓ poprawna

- **Pytanie:** Urząd odmówił firmie dostępu do danych do ponownego wykorzystywania. W jakiej formie następuje odmowa i do kogo można się odwołać?
- **Oczekiwane źródła:** DU/2026/548 art. 9, DU/2026/548 art. 14 ust. 1, DU/2026/548 art. 14 ust. 2
- **Oczekiwana odpowiedź:** Podmiot sektora publicznego odmawia w drodze decyzji (gdy dostęp nie może być udzielony zgodnie z rozdziałem II rozporządzenia 2022/868, a także po złożeniu sprzeciwu wobec oferty). Organem odwoławczym od tych decyzji jest minister właściwy do spraw informatyzacji.
- **Pobrane:** DU/2026/548#art11, DU/2026/548#art9, DU/2026/548#art14, DU/2026/548#art13, DU/2026/548#art6
- **Cytowane:** [2] art. 9 ustawy o zarządzaniu danymi (Dz.U. 2026 poz. 548); [3] art. 14 ustawy o zarządzaniu danymi (Dz.U. 2026 poz. 548)

> Odmowa udzielenia dostępu do celów ponownego wykorzystywania danych może nastąpić w drodze decyzji podmiotu sektora publicznego [2]. W przypadku złożenia sprzeciwu przez wnioskodawcę, odmowa również następuje w drodze decyzji [3]. Organem odwoławczym od takiej decyzji jest minister właściwy do spraw informatyzacji [3].

### `multi-1act-12` (multi) – Recall: `0.500` | Emb. Sim: `0.655` | Czas: `3.2 s` | ocena: ✗ błędna (błąd wyszukiwania)

- **Pytanie:** Jaka kara grozi za niezgodne z przepisami przekazanie danych nieosobowych do państwa trzeciego i czy skarga do sądu wstrzymuje jej wykonanie?
- **Oczekiwane źródła:** DU/2026/548 art. 31, DU/2026/548 art. 34
- **Oczekiwana odpowiedź:** Prezes UODO może nałożyć administracyjną karę pieniężną do 2 000 000 zł (na ponownego użytkownika, dostawcę usług pośrednictwa danych lub organizację altruizmu danych). Wniesienie skargi do sądu administracyjnego wstrzymuje wykonanie decyzji o karze.
- **Pobrane:** DU/2026/760#art29, DU/2026/548#art28, DU/2026/760#art25, DU/2026/760#art18/1, DU/2026/548#art34
- **Cytowane:** [2] art. 28 ustawy o zarządzaniu danymi (Dz.U. 2026 poz. 548); [5] art. 34 ustawy o zarządzaniu danymi (Dz.U. 2026 poz. 548)

> Za niezgodne z przepisami przekazywanie danych nieosobowych do państw trzecich grozi administracyjna kara pieniężna, o której mowa w art. 31 rozporządzenia 2022/868 [2]. Wniesienie skargi do sądu administracyjnego wstrzymuje wykonanie decyzji nakładającej karę, o których mowa w art. 29–31 ustawy o zarządzaniu danymi [5].

### `easy-43` (easy) – Recall: `1.000` | Emb. Sim: `0.424` | Czas: `2.1 s` | ocena: ✓ poprawna

- **Pytanie:** W jakim terminie odbędzie się XXVI Światowe Jamboree Skautowe w Polsce?
- **Oczekiwane źródła:** DU/2026/1343 art. 1
- **Oczekiwana odpowiedź:** Od 14 lipca do 16 sierpnia 2027 r.
- **Pobrane:** DU/2026/1343#art1, DU/2026/1343#art2, DU/2026/1343#art3, DU/2026/1343#art19, DU/2026/1343#art25
- **Cytowane:** [1] art. 1 ustawy o szczególnych rozwiązaniach związanych z organizacją XXVI Światowego Jamboree Skautowego w Rzeczypospolitej Polskiej w 2027 r. (Dz.U. 2026 poz. 1343)

> XXVI Światowe Jamboree Skautowe odbędzie się w okresie od dnia 14 lipca do dnia 16 sierpnia 2027 r. [1].

### `easy-44` (easy) – Recall: `1.000` | Emb. Sim: `0.920` | Czas: `1.8 s` | ocena: ✓ poprawna

- **Pytanie:** Kto jest organizatorem Światowego Jamboree Skautowego w 2027 r.?
- **Oczekiwane źródła:** DU/2026/1343 art. 2
- **Oczekiwana odpowiedź:** Komitet Organizacyjny XXVI Światowego Jamboree Skautowego z siedzibą w Gdańsku.
- **Pobrane:** DU/2026/1343#art3, DU/2026/1343#art9, DU/2026/1343#art1, DU/2026/1343#art2, DU/2026/1343#art19
- **Cytowane:** [4] art. 2 ustawy o szczególnych rozwiązaniach związanych z organizacją XXVI Światowego Jamboree Skautowego w Rzeczypospolitej Polskiej w 2027 r. (Dz.U. 2026 poz. 1343)

> Organizatorem Światowego Jamboree Skautowego jest Komitet Organizacyjny XXVI Światowego Jamboree Skautowego z siedzibą w Gdańsku [4].

### `easy-45` (easy) – Recall: `1.000` | Emb. Sim: `0.863` | Czas: `2.2 s` | ocena: ✓ poprawna

- **Pytanie:** Czy w czasie Jamboree w 2027 r. sklepy na terenie pól namiotowych mogą być otwarte w niedziele?
- **Oczekiwane źródła:** DU/2026/1343 art. 22
- **Oczekiwana odpowiedź:** Tak. Od 29 lipca do 9 sierpnia 2027 r. zakaz handlu w niedziele i święta nie obowiązuje na terenie, na którym są zlokalizowane tymczasowe pola namiotowe Jamboree.
- **Pobrane:** DU/2026/1343#art22, DU/2026/1343#art13, DU/2026/1343#art9, DU/2026/1343#art10, DU/2026/1343#art19
- **Cytowane:** [1] art. 22 ustawy o szczególnych rozwiązaniach związanych z organizacją XXVI Światowego Jamboree Skautowego w Rzeczypospolitej Polskiej w 2027 r. (Dz.U. 2026 poz. 1343)

> W okresie od dnia 29 lipca do dnia 9 sierpnia 2027 r. zakaz handlu w niedziele i święta nie obowiązuje na terenie tymczasowych pól namiotowych, o których mowa w art. 13 [1].

### `easy-46` (easy) – Recall: `1.000` | Emb. Sim: `0.864` | Czas: `2.7 s` | ocena: ✓ poprawna

- **Pytanie:** W jakim czasie lekarz musi zgłosić podejrzenie choroby zakaźnej w województwie pomorskim w trakcie Jamboree 2027?
- **Oczekiwane źródła:** DU/2026/1343 art. 11 ust. 1
- **Oczekiwana odpowiedź:** W okresie od 14 lipca do 16 sierpnia 2027 r. – nie później niż w ciągu 2 godzin od powzięcia podejrzenia, rozpoznania albo uzyskania wyniku badania (dotyczy województw: pomorskiego, zachodniopomorskiego, kujawsko-pomorskiego, warmińsko-mazurskiego, wielkopolskiego i mazowieckiego).
- **Pobrane:** DU/2026/1343#art11/1, DU/2026/1343#art11/2, DU/2026/1343#art11/4, DU/2026/1343#art11/3, DU/2026/1343#art4/4
- **Cytowane:** [1] art. 11 ustawy o szczególnych rozwiązaniach związanych z organizacją XXVI Światowego Jamboree Skautowego w Rzeczypospolitej Polskiej w 2027 r. (Dz.U. 2026 poz. 1343)

> W okresie od dnia 14 lipca do dnia 16 sierpnia 2027 r. termin dokonania zgłoszenia wynosi nie więcej niż 2 godziny odpowiednio od chwili powzięcia podejrzenia lub rozpoznania albo uzyskania wyniku badania laboratoryjnego lub szybkiego testu diagnostycznego [1].

### `easy-47` (easy) – Recall: `1.000` | Emb. Sim: `0.747` | Czas: `9.6 s` | ocena: ✓ poprawna

- **Pytanie:** Co organizator Jamboree musi sprawdzić przed dopuszczeniem wolontariusza do opieki nad niepełnoletnimi uczestnikami?
- **Oczekiwane źródła:** DU/2026/1343 art. 15 ust. 1
- **Oczekiwana odpowiedź:** Musi pozyskać informację z Krajowego Rejestru Karnego (m.in. o przestępstwach przeciwko życiu i zdrowiu, wolności seksualnej, rodzinie i opiece oraz narkotykowych) oraz sprawdzić, czy wolontariusz nie figuruje w Rejestrze Sprawców Przestępstw na Tle Seksualnym; w przypadku cudzoziemców – także informacje z rejestrów karnych państw obywatelstwa lub zamieszkania z ostatnich 10 lat.
- **Pobrane:** DU/2026/1343#art16, DU/2026/1343#art15/1, DU/2026/1343#art15/2, DU/2026/1343#art15/3, DU/2026/1343#art13
- **Cytowane:** [2] art. 15 ustawy o szczególnych rozwiązaniach związanych z organizacją XXVI Światowego Jamboree Skautowego w Rzeczypospolitej Polskiej w 2027 r. (Dz.U. 2026 poz. 1343); [3] art. 15 ustawy o szczególnych rozwiązaniach związanych z organizacją XXVI Światowego Jamboree Skautowego w Rzeczypospolitej Polskiej w 2027 r. (Dz.U. 2026 poz. 1343); [4] art. 15 ustawy o szczególnych rozwiązaniach związanych z organizacją XXVI Światowego Jamboree Skautowego w Rzeczypospolitej Polskiej w 2027 r. (Dz.U. 2026 poz. 1343)

> Organizator Światowego Jamboree Skautowego, przed dopuszczeniem wolontariusza do działalności związanej z opieką nad małoletnimi uczestnikami, musi pozyskać informacje: (1) z Krajowego Rejestru Karnego w zakresie przestępstw określonych w rozdziale XIX, art. 189a, rozdziale XXV i art. 207 ustawy o Kodeksie karnym oraz w ustawie o przeciwdziałaniu narkomanii; (2) czy dane wolontariusza są zamieszczone w rejestrze o którym mowa w art. 4 ust. 1 pkt 1 ustawy o przeciwdziałaniu zagrożeniom przestępczością na tle seksualnym i ochronie małoletnich, lub w rejestrze o którym mowa w art. 4 ust. 1 pkt 3 tej ustawy; (3) w przypadku wolontariusza będącego obywatelem państwa członkowskiego Unii Europejskiej innego niż Rzeczpospolita Polska wystąpienie do Biura Informacyjnego Krajowego Rejestru Karnego z wnioskiem o wystąpienie do organów centralnych państw członkowskich Unii Europejskiej państwa obywatelstwa wolontariusza z zapytaniem o udzielenie informacji o osobie do celów działalności zawodowej lub wolontariackiej związanej z kontaktami z dziećmi; (4) w przypadku wolontariusza będącego obywatelem państwa członkowskiego Unii Europejskiej uzyskanie od tego wolontariusza informacji z rejestrów karnych państw zamieszkania w ciągu ostatnich 10 lat, innych niż państwo członkowskie Unii Europejskiej; (5) w przypadku wolontariusza niebędącego obywatelem państwa członkowskiego Unii Europejskiej uzyskanie od tego wolontariusza informacji z rejestrów karnych państw obywatelstwa i rejestrów karnych państw zamieszkania w ciągu ostatnich 10 lat, innych niż Rzeczpospolita Polska i państwa obywatelstwa. Informacje te organizator załącza do dokumentacji wolontariusza [2][3][4].

### `easy-48` (easy) – Recall: `1.000` | Emb. Sim: `0.645` | Czas: `2.3 s` | ocena: ✓ poprawna

- **Pytanie:** Czy na budowę tymczasowego obiektu na potrzeby Jamboree potrzebne jest pozwolenie na budowę?
- **Oczekiwane źródła:** DU/2026/1343 art. 12 ust. 1, DU/2026/1343 art. 12 ust. 3, DU/2026/1343 art. 12 ust. 4
- **Oczekiwana odpowiedź:** Nie – tymczasowy obiekt budowlany związany z organizacją Jamboree i przewidziany do rozbiórki do 31 grudnia 2027 r. wymaga zgłoszenia właściwemu organowi administracji architektoniczno-budowlanej (w postaci papierowej albo elektronicznej), w którym inwestor podaje termin rozbiórki.
- **Pobrane:** DU/2026/1343#art12, DU/2026/1343#art13, DU/2026/1343#art9, DU/2026/1343#art19, DU/2026/1343#art20
- **Cytowane:** [1] art. 12 ustawy o szczególnych rozwiązaniach związanych z organizacją XXVI Światowego Jamboree Skautowego w Rzeczypospolitej Polskiej w 2027 r. (Dz.U. 2026 poz. 1343)

> Na budowę tymczasowego obiektu związanego z organizacją Światowego Jamboree Skautowego nie jest wymagane pozwolenie na budowę, lecz zgłoszenie właściwemu organowi administracji architektoniczno-budowlanej [1].

### `multi-1act-13` (multi) – Recall: `1.000` | Emb. Sim: `0.850` | Czas: `3.3 s` | ocena: ✓ poprawna

- **Pytanie:** Skaut z zagranicy potrzebuje wizy, żeby przyjechać na Jamboree. Czy zapłaci opłatę konsularną i co zrobić, żeby wniosek rozpatrzono szybko?
- **Oczekiwane źródła:** DU/2026/1343 art. 20, DU/2026/1343 art. 21 ust. 1
- **Oczekiwana odpowiedź:** Jest zwolniony z opłaty konsularnej za przyjęcie i rozpatrzenie wniosku o wizę krajową lub Schengen, jeśli dołączy potwierdzenie rejestracji udziału w Jamboree (lub inny dokument potwierdzający udział). Wniosek zostanie rozpatrzony bez zbędnej zwłoki, jeżeli zamiar ubiegania się o wizę zgłoszono konsulowi nie później niż 6 tygodni przed rozpoczęciem Jamboree.
- **Pobrane:** DU/2026/1343#art20, DU/2026/1343#art21, DU/2026/1343#art15/2, DU/2026/1343#art15/3, DU/2026/1343#art9
- **Cytowane:** [1] art. 20 ustawy o szczególnych rozwiązaniach związanych z organizacją XXVI Światowego Jamboree Skautowego w Rzeczypospolitej Polskiej w 2027 r. (Dz.U. 2026 poz. 1343); [2] art. 21 ustawy o szczególnych rozwiązaniach związanych z organizacją XXVI Światowego Jamboree Skautowego w Rzeczypospolitej Polskiej w 2027 r. (Dz.U. 2026 poz. 1343)

> Skaut z zagranicy nie musi płacić opłaty konsularnej za wizę krajową ani wizę Schengen, jeśli przedłoży potwierdzenie rejestracji udziału w Światowym Jamboree Skautowym lub inny dokument potwierdzający udział [1]. Aby wniosek o wizę został rozpatrzony bez zbędnej zwłoki, zgłoszenie zamiaru ubiegania się o wizę musi nastąpić nie później niż na 6 tygodni przed dniem rozpoczęcia Światowego Jamboree Skautowego [2].

### `easy-49` (easy) – Recall: `1.000` | Emb. Sim: `0.700` | Czas: `1.6 s` | ocena: ✓ poprawna

- **Pytanie:** Od kiedy Wojskowa Akademia Medyczna zacznie kształcić studentów?
- **Oczekiwane źródła:** DU/2026/821 art. 10
- **Oczekiwana odpowiedź:** Nie później niż od roku akademickiego 2027/2028.
- **Pobrane:** DU/2026/821#art10, DU/2026/821#art4, DU/2026/821#art3, DU/2026/821#art5, DU/2026/821#art1
- **Cytowane:** [1] art. 10 ustawy o utworzeniu Wojskowej Akademii Medycznej (Dz.U. 2026 poz. 821)

> Wojskowa Akademię Medyczną rozpocznie kształcenie nie później niż od roku akademickiego 2027/2028 [1].

### `easy-50` (easy) – Recall: `1.000` | Emb. Sim: `0.832` | Czas: `1.9 s` | ocena: ✓ poprawna

- **Pytanie:** Kiedy utworzono Wojskową Akademię Medyczną i kto sprawuje nad nią nadzór?
- **Oczekiwane źródła:** DU/2026/821 art. 1 ust. 1, DU/2026/821 art. 1 ust. 3
- **Oczekiwana odpowiedź:** Akademię utworzono z dniem 1 lipca 2026 r.; nadzór nad nią sprawuje Minister Obrony Narodowej.
- **Pobrane:** DU/2026/821#art1, DU/2026/821#art3, DU/2026/821#art10, DU/2026/821#art5, DU/2026/821#art8
- **Cytowane:** [1] art. 1 ustawy o utworzeniu Wojskowej Akademii Medycznej (Dz.U. 2026 poz. 821)

> Wojskową Akademię Medyczną utworzono z dniem 1 lipca 2026 r. [1]. Nadzór nad Akademią sprawuje Minister Obrony Narodowej [1].

### `easy-51` (easy) – Recall: `1.000` | Emb. Sim: `0.794` | Czas: `3.3 s` | ocena: ✓ poprawna

- **Pytanie:** Do jakich zawodów medycznych kształci Wojskowa Akademia Medyczna?
- **Oczekiwane źródła:** DU/2026/821 art. 4
- **Oczekiwana odpowiedź:** Kształci m.in. kandydatów do zawodowej służby wojskowej i żołnierzy zawodowych do zawodów: lekarza, lekarza dentysty, pielęgniarki, ratownika medycznego, farmaceuty lub fizjoterapeuty, ze szczególnym uwzględnieniem potrzeb Sił Zbrojnych.
- **Pobrane:** DU/2026/821#art4, DU/2026/821#art3, DU/2026/821#art5, DU/2026/821#art6/1, DU/2026/821#art2
- **Cytowane:** [1] art. 4 ustawy o utworzeniu Wojskowej Akademii Medycznej (Dz.U. 2026 poz. 821); [4] art. 6 ustawy o utworzeniu Wojskowej Akademii Medycznej (Dz.U. 2026 poz. 821)

> Wojskowa Akademia Medyczna kształci kandydatów do zawodowej służby wojskowej oraz żołnierzy zawodowych, przygotowując do wykonywania zawodu lekarza, lekarza dentysty, pielęgniarki, ratownika medycznego, farmaceuty lub fizjoterapeuty [1]. Ponadto może kształcić funkcjonariuszy służb podległych ministrowi właściwemu do spraw wewnętrznych lub przez niego nadzorowanych, przygotowując do wykonywania zawodu lekarza, pielęgniarki, ratownika medycznego lub fizjoterapeuty [4].

### `easy-52` (easy) – Recall: `1.000` | Emb. Sim: `0.860` | Czas: `2.1 s` | ocena: ✓ poprawna

- **Pytanie:** Jaką nazwą będzie się posługiwać Wojskowa Akademia Medyczna, jeśli nie uzyska kategorii naukowej co najmniej B+?
- **Oczekiwane źródła:** DU/2026/821 art. 2 ust. 2
- **Oczekiwana odpowiedź:** Jeśli w drugiej ewaluacji po utworzeniu nie uzyska kategorii A+, A albo B+ w co najmniej jednej dyscyplinie, posługuje się nazwą „Wojskowa Uczelnia Medyczna”.
- **Pobrane:** DU/2026/821#art2, DU/2026/821#art3, DU/2026/821#art4, DU/2026/821#art8, DU/2026/821#art5
- **Cytowane:** [1] art. 2 ustawy o utworzeniu Wojskowej Akademii Medycznej (Dz.U. 2026 poz. 821)

> Jeśli Wojskowa Akademia Medyczna nie uzyska kategorii naukowej A+, A lub B+ w co najmniej jednej dyscyplinie naukowej w następstwie drugiej po utworzeniu Akademii ewaluacji jakości działalności naukowej, posługuje się nazwą „Wojskowa Uczelnia Medyczna

### `easy-53` (easy) – Recall: `0.500` | Emb. Sim: `0.874` | Czas: `2.1 s` | ocena: ✓ poprawna

- **Pytanie:** Czyje tradycje kultywuje nowa Wojskowa Akademia Medyczna?
- **Oczekiwane źródła:** DU/2026/821 art. 13 ust. 1, DU/2026/821 art. 14 ust. 2
- **Oczekiwana odpowiedź:** Tradycje i symbolikę wojskową Wojskowej Akademii Medycznej imienia Generała Dywizji Bolesława Szareckiego w Łodzi (oraz dorobek i tradycje likwidowanego Wojskowego Centrum Kształcenia Medycznego w Łodzi).
- **Pobrane:** DU/2026/821#art4, DU/2026/821#art3, DU/2026/821#art5, DU/2026/821#art13, DU/2026/821#art2
- **Cytowane:** [4] art. 13 ustawy o utworzeniu Wojskowej Akademii Medycznej (Dz.U. 2026 poz. 821)

> Nowa Wojskowa Akademia Medyczna kultywuje tradycje i symbolikę wojskową Wojskowej Akademii Medycznej imienia Generała Dywizji Bolesława Szareckiego w Łodzi [4].

### `multi-1act-14` (multi) – Recall: `1.000` | Emb. Sim: `0.759` | Czas: `3.0 s` | ocena: ✓ poprawna

- **Pytanie:** Co stanie się z Wojskowym Centrum Kształcenia Medycznego w Łodzi i jego pracownikami po utworzeniu Wojskowej Akademii Medycznej?
- **Oczekiwane źródła:** DU/2026/821 art. 14 ust. 1, DU/2026/821 art. 14 ust. 3, DU/2026/821 art. 14 ust. 4, DU/2026/821 art. 1 ust. 1
- **Oczekiwana odpowiedź:** Minister Obrony Narodowej likwiduje Centrum nie później niż trzy miesiące od utworzenia Akademii (utworzonej 1 lipca 2026 r.). Pracownicy Centrum z dniem likwidacji stają się pracownikami Akademii, która przejmuje też jego należności, zobowiązania i prowadzone sprawy.
- **Pobrane:** DU/2026/821#art14, DU/2026/821#art13, DU/2026/821#art15, DU/2026/821#art1, DU/2026/821#art20
- **Cytowane:** [1] art. 14 ustawy o utworzeniu Wojskowej Akademii Medycznej (Dz.U. 2026 poz. 821)

> Wojskowe Centrum Kształcenia Medyczne w Łodzi zostanie likwidowane nie później niż w terminie trzech miesięcy od dnia utworzenia Akademii [1]. Pracownicy tego centrum stają się pracownikami Akademii zgodnie z przepisami Kodeksu pracy [1]. Należności i zobowiązania centrum przechodzą na Akademię [1]. Uczestnicy kursów prowadzonych przez centrum stają się uczestnikami innych form kształcenia w Akademii [1].

### `easy-54` (easy) – Recall: `0.500` | Emb. Sim: `0.564` | Czas: `2.8 s` | ocena: ✗ błędna (błąd wyszukiwania)

- **Pytanie:** Kto powołuje Przewodniczącego Komisji Rozwoju i Bezpieczeństwa Sztucznej Inteligencji i na jak długo?
- **Oczekiwane źródła:** DU/2026/1003 art. 28 ust. 1, DU/2026/1003 art. 28 ust. 4, DU/2026/1003 art. 125 ust. 2
- **Oczekiwana odpowiedź:** Sejm za zgodą Senatu, na 5-letnią kadencję; ta sama osoba może być Przewodniczącym najwyżej przez 2 kadencje.
- **Pobrane:** DU/2026/1003#art125, DU/2026/1003#art118, DU/2026/1003#art123, DU/2026/1003#art29, DU/2026/1003#art117
- **Cytowane:** [1] art. 125 ustawy o systemach sztucznej inteligencji (Dz.U. 2026 poz. 1003); [2] art. 118 ustawy o systemach sztucznej inteligencji (Dz.U. 2026 poz. 1003); [4] art. 29 ustawy o systemach sztucznej inteligencji (Dz.U. 2026 poz. 1003)

> Przewodniczącego Komisji Rozwoju i Bezpieczeństwa Sztucznej Inteligencji powołuje Sejm za zgodą Senatu w terminie 2 miesięcy od dnia wejścia w życie ustawy [2]. Kadencja Przewodniczącego wygasa przed upływem terminu, na jaki został powołany, w razie jego śmierci albo odwołania [4].

### `easy-55` (easy) – Recall: `1.000` | Emb. Sim: `0.830` | Czas: `3.0 s` | ocena: ✓ poprawna

- **Pytanie:** Ilu członków liczy Rada działająca przy Komisji Rozwoju i Bezpieczeństwa Sztucznej Inteligencji i jaka jest jej rola?
- **Oczekiwane źródła:** DU/2026/1003 art. 45 ust. 1, DU/2026/1003 art. 45 ust. 2
- **Oczekiwana odpowiedź:** Rada jest organem opiniodawczo-doradczym Komisji; liczy od 9 do 15 członków wybieranych przez Komisję na 2-letnią kadencję.
- **Pobrane:** DU/2026/1003#art125, DU/2026/1003#art45/2, DU/2026/1003#art45/1, DU/2026/1003#art5, DU/2026/1003#art47/1
- **Cytowane:** [2] art. 45 ustawy o systemach sztucznej inteligencji (Dz.U. 2026 poz. 1003); [3] art. 45 ustawy o systemach sztucznej inteligencji (Dz.U. 2026 poz. 1003)

> Rada działa przy Komisji Rozwoju i Bezpieczeństwa Sztucznej Inteligencji jako organ opiniodawczo-doradczy tej Komisji [2]. W skład Rady wchodzi od 9 do 15 członków wybieranych przez Komisję na 2-letnią kadencję [3].

### `easy-56` (easy) – Recall: `1.000` | Emb. Sim: `0.665` | Czas: `1.9 s` | ocena: ✓ poprawna

- **Pytanie:** Ile kosztuje udział małej firmy w piaskownicy regulacyjnej dla sztucznej inteligencji?
- **Oczekiwane źródła:** DU/2026/1003 art. 93
- **Oczekiwana odpowiedź:** Dla mikro-, małych i średnich przedsiębiorców udział jest nieodpłatny. Opłata dla jednostek samorządu terytorialnego nie może przekroczyć dwukrotności, a dla pozostałych podmiotów – czterokrotności minimalnego wynagrodzenia.
- **Pobrane:** DU/2026/1003#art93, DU/2026/1003#art91/3, DU/2026/1003#art98, DU/2026/1003#art97, DU/2026/1003#art120/2
- **Cytowane:** [1] art. 93 ustawy o systemach sztucznej inteligencji (Dz.U. 2026 poz. 1003)

> Udział mikroprzedsiębiorców, małych i średnich przedsiębiorców w piaskownicy regulacyjnej jest nieodpłatny [1].

### `easy-57` (easy) – Recall: `1.000` | Emb. Sim: `0.760` | Czas: `2.1 s` | ocena: ✓ poprawna

- **Pytanie:** W jakiej formie można złożyć skargę na system sztucznej inteligencji do Komisji?
- **Oczekiwane źródła:** DU/2026/1003 art. 59 ust. 1, DU/2026/1003 art. 59 ust. 3
- **Oczekiwana odpowiedź:** W postaci elektronicznej; jeśli nie jest to możliwe, dopuszcza się postać papierową. Skargę może złożyć osoba fizyczna, osoba prawna albo jednostka organizacyjna bez osobowości prawnej.
- **Pobrane:** DU/2026/1003#art59, DU/2026/1003#art18, DU/2026/1003#art58, DU/2026/1003#art46, DU/2026/1003#art63
- **Cytowane:** [3] art. 58 ustawy o systemach sztucznej inteligencji (Dz.U. 2026 poz. 1003)

> Skargę składa się w postaci elektronicznej. W przypadku braku możliwości jej złożenia w tej postaci dopuszcza się złożenie skargi w postaci papierowej [3].

### `easy-58` (easy) – Recall: `1.000` | Emb. Sim: `0.674` | Czas: `2.8 s` | ocena: ✓ poprawna

- **Pytanie:** Do kiedy Przewodniczący Komisji Rozwoju i Bezpieczeństwa Sztucznej Inteligencji składa sprawozdanie z działalności i komu?
- **Oczekiwane źródła:** DU/2026/1003 art. 26 ust. 1
- **Oczekiwana odpowiedź:** Do 31 marca przedstawia Sejmowi sprawozdanie z działalności Komisji za rok poprzedni.
- **Pobrane:** DU/2026/1003#art125, DU/2026/1003#art26/1, DU/2026/1003#art118, DU/2026/1003#art26/2, DU/2026/1003#art117
- **Cytowane:** [2] art. 26 ustawy o systemach sztucznej inteligencji (Dz.U. 2026 poz. 1003); [4] art. 26 ustawy o systemach sztucznej inteligencji (Dz.U. 2026 poz. 1003)

> Przewodniczący Komisji Rozwoju i Bezpieczeństwa Sztucznej Inteligencji składa sprawozdanie z działalności za rok poprzedni do dnia 31 marca [2]. Sprawozdanie przedstawia Sejmowi [2] oraz udostępnia je w Biuletynie Informacji Publicznej na stronie podmiotowej Komisji [4].

### `easy-59` (easy) – Recall: `0.000` | Emb. Sim: `0.150` | Czas: `1.8 s` | ocena: ✗ błędna (fałszywa odmowa)

- **Pytanie:** Jaka kara grozi za utrudnianie kontroli prowadzonej przez Komisję nadzorującą systemy AI?
- **Oczekiwane źródła:** DU/2026/1003 art. 112 ust. 1, DU/2026/1003 art. 112 ust. 2
- **Oczekiwana odpowiedź:** Kara ograniczenia wolności albo grzywny (także gdy sprawca działa w imieniu lub interesie osoby prawnej).
- **Pobrane:** DU/2026/1003#art63, DU/2026/1003#art4/1, DU/2026/1003#art6/1, DU/2026/1003#art18, DU/2026/1003#art5
- **Cytowane:** brak (odmowa)

> Wybrane ustawy z 2026 r. nie zawierają odpowiedzi na to pytanie.

### `multi-1act-15` (multi) – Recall: `0.500` | Emb. Sim: `0.760` | Czas: `3.1 s` | ocena: ✗ błędna (błąd wyszukiwania)

- **Pytanie:** Komisja nałożyła na firmę karę za naruszenie przepisów o AI. Gdzie można się odwołać i czy kara może zostać obniżona?
- **Oczekiwane źródła:** DU/2026/1003 art. 109 ust. 1, DU/2026/1003 art. 107 ust. 1, DU/2026/1003 art. 107 ust. 2
- **Oczekiwana odpowiedź:** Odwołanie przysługuje do Sądu Okręgowego w Warszawie – sądu ochrony konkurencji i konsumentów, wnoszone za pośrednictwem Komisji. Komisja może obniżyć karę o 10–50%, jeśli w ciągu 3 miesięcy od doręczenia decyzji firma wykonała działania wskazane w ostrzeżeniu, a naruszenie nie doprowadziło do śmierci ani poważnego uszczerbku na zdrowiu; może też odroczyć termin zapłaty lub rozłożyć karę na raty.
- **Pobrane:** DU/2026/1003#art62, DU/2026/1003#art109, DU/2026/1003#art108, DU/2026/1003#art105, DU/2026/1003#art113
- **Cytowane:** [2] art. 109 ustawy o systemach sztucznej inteligencji (Dz.U. 2026 poz. 1003)

> Od decyzji w sprawie nałożenia administracyjnej kary pieniężnej przysługuje odwołanie do Sądu Okręgowego w Warszawie – sądu ochrony konkurencji i konsumentów za pośrednictwem Komisji [2]. Jeśli odwołanie zasługuje w całości lub części na uwzględnienie, Komisja wydaje decyzję, w której uchyla albo zmienia decyzję w sprawie nałożenia administracyjnej kary pieniężnej w całości lub części [2].

### `easy-60` (easy) – Recall: `1.000` | Emb. Sim: `0.940` | Czas: `2.1 s` | ocena: ✓ poprawna

- **Pytanie:** Od kiedy psycholog ma prawo wykonywania zawodu i kto prowadzi Rejestr Psychologów?
- **Oczekiwane źródła:** DU/2026/187 art. 5 ust. 1, DU/2026/187 art. 5 ust. 2
- **Oczekiwana odpowiedź:** Prawo wykonywania zawodu psycholog uzyskuje z dniem wpisu do Rejestru Psychologów. Rejestr prowadzi regionalna rada psychologów w systemie teleinformatycznym udostępnianym przez Krajową Radę Psychologów.
- **Pobrane:** DU/2026/187#art5/4, DU/2026/187#art5/1, DU/2026/187#art15, DU/2026/187#art6, DU/2026/187#art147/2
- **Cytowane:** [1] art. 5 ustawy o zawodzie psychologa oraz samorządzie zawodowym psychologów (Dz.U. 2026 poz. 187)

> Psycholog uzyskuje prawo wykonywania zawodu z dniem wpisu do Rejestru Psychologów [1]. Rejestr prowadzi regionalna rada psychologów, zwana dalej „regionalną radą

### `easy-61` (easy) – Recall: `1.000` | Emb. Sim: `0.795` | Czas: `2.6 s` | ocena: ✓ poprawna

- **Pytanie:** Ile czasu regionalna rada psychologów ma na decyzję w sprawie wpisu do Rejestru i jak odwołać się od odmowy?
- **Oczekiwane źródła:** DU/2026/187 art. 12 ust. 1, DU/2026/187 art. 12 ust. 3
- **Oczekiwana odpowiedź:** Uchwałę podejmuje się w ciągu 30 dni od doręczenia kompletnego wniosku. Od odmowy wpisu służy odwołanie do Krajowej Rady Psychologów w ciągu 14 dni od doręczenia uchwały.
- **Pobrane:** DU/2026/187#art12/1, DU/2026/187#art12/2, DU/2026/187#art37/2, DU/2026/187#art10, DU/2026/187#art15
- **Cytowane:** [1] art. 12 ustawy o zawodzie psychologa oraz samorządzie zawodowym psychologów (Dz.U. 2026 poz. 187)

> Regionalna rada musi podjąć uchwałę w terminie 30 dni od dnia doręczenia kompletnego wniosku o wpis do Rejestru [1]. Od uchwały w sprawie odmowy wpisu do Rejestru służy odwołanie do Krajowej Rady w terminie 14 dni od dnia doręczenia uchwały [1].

### `easy-62` (easy) – Recall: `1.000` | Emb. Sim: `0.883` | Czas: `2.9 s` | ocena: ✓ poprawna

- **Pytanie:** Ile kosztuje wpis do Rejestru Psychologów i zaświadczenie o wpisie?
- **Oczekiwane źródła:** DU/2026/187 art. 13 ust. 1, DU/2026/187 art. 13 ust. 2, DU/2026/187 art. 13 ust. 3
- **Oczekiwana odpowiedź:** Opłata za wniosek o wpis nie może przekroczyć 10% przeciętnego miesięcznego wynagrodzenia w sektorze przedsiębiorstw z poprzedniego roku; za zaświadczenie o wpisie pobiera się 50 zł. Wniosek o zmianę danych lub skreślenie z Rejestru jest bezpłatny.
- **Pobrane:** DU/2026/187#art13/1, DU/2026/187#art6, DU/2026/187#art152/2, DU/2026/187#art147/2, DU/2026/187#art8
- **Cytowane:** [1] art. 13 ustawy o zawodzie psychologa oraz samorządzie zawodowym psychologów (Dz.U. 2026 poz. 187)

> Opłata za wniosek o wpis do Rejestru wynosi niewyższej niż 10 % przeciętnego miesięcznego wynagrodzenia w sektorze przedsiębiorstw bez wypłat nagród z zysku za ubiegły rok [1]. Zaświadczenie o wpisie do Rejestru kosztuje 50 zł [1].

### `easy-63` (easy) – Recall: `1.000` | Emb. Sim: `0.540` | Czas: `1.6 s` | ocena: ✓ poprawna

- **Pytanie:** Gdzie jest siedziba Krajowej Izby Psychologów?
- **Oczekiwane źródła:** DU/2026/187 art. 33
- **Oczekiwana odpowiedź:** W Warszawie.
- **Pobrane:** DU/2026/187#art33, DU/2026/187#art45/1, DU/2026/187#art47/1, DU/2026/187#art32, DU/2026/187#art42
- **Cytowane:** [1] art. 33 ustawy o zawodzie psychologa oraz samorządzie zawodowym psychologów (Dz.U. 2026 poz. 187)

> Siedzibą Krajowej Izby jest Warszawa [1].

### `easy-64` (easy) – Recall: `1.000` | Emb. Sim: `0.518` | Czas: `1.5 s` | ocena: ✓ poprawna

- **Pytanie:** Ile trwa kadencja organów samorządu psychologów?
- **Oczekiwane źródła:** DU/2026/187 art. 38 ust. 1, DU/2026/187 art. 38 ust. 3
- **Oczekiwana odpowiedź:** 4 lata; tej samej funkcji w tym samym organie nie można sprawować dłużej niż przez dwie następujące po sobie kadencje.
- **Pobrane:** DU/2026/187#art38/1, DU/2026/187#art38/2, DU/2026/187#art49, DU/2026/187#art31, DU/2026/187#art153
- **Cytowane:** [1] art. 38 ustawy o zawodzie psychologa oraz samorządzie zawodowym psychologów (Dz.U. 2026 poz. 187)

> Kadencja organów samorządu psychologów trwa 4 lata [1].

### `easy-65` (easy) – Recall: `1.000` | Emb. Sim: `0.616` | Czas: `5.8 s` | ocena: ✓ poprawna

- **Pytanie:** Jakie kary może orzec sąd dyscyplinarny wobec psychologa?
- **Oczekiwane źródła:** DU/2026/187 art. 94 ust. 1
- **Oczekiwana odpowiedź:** Upomnienie, naganę, karę pieniężną, ograniczenie zakresu czynności zawodowych na 6 miesięcy do 2 lat, zawieszenie prawa wykonywania zawodu na rok do 5 lat oraz pozbawienie prawa wykonywania zawodu.
- **Pobrane:** DU/2026/187#art94/2, DU/2026/187#art100, DU/2026/187#art94/1, DU/2026/187#art118, DU/2026/187#art99
- **Cytowane:** [3] art. 94 ustawy o zawodzie psychologa oraz samorządzie zawodowym psychologów (Dz.U. 2026 poz. 187)

> Sąd dyscyplinarny może orzec następujące kary dyscyplinarne:
> 1) upomnienie [3];
> 2) naganę [3];
> 3) karę pieniężną [3];
> 4) ograniczenie zakresu czynności w wykonywaniu zawodu psychologa na okres od 6 miesięcy do 2 lat [3];
> 5) zawieszenie prawa wykonywania zawodu psychologa na okres od roku do 5 lat [3];
> 6) pozbawienie prawa wykonywania zawodu psychologa [3].
> Obok kary dyscyplinarnej, o której mowa w ust. 1 pkt 1–4, można orzec dodatkowo zakaz wykonywania opieki na okres od roku do 5 lat [3]. Obok kary dyscyplinarnej, o której mowa w ust. 1 pkt 5, orzeka się dodatkowo zakaz wykonywania opieki co najmniej na okres zawieszenia prawa wykonywania zawodu psychologa [3]. Obok kary dyscyplinarnej można orzec dodatkowo obowiązek przeproszenia pokrzywdzonego [3].

### `easy-66` (easy) – Recall: `1.000` | Emb. Sim: `0.653` | Czas: `2.6 s` | ocena: ✓ poprawna

- **Pytanie:** Psycholog chce na rok przerwać wykonywanie zawodu. Co musi zrobić i czy nadal płaci składki członkowskie?
- **Oczekiwane źródła:** DU/2026/187 art. 30 ust. 1, DU/2026/187 art. 30 ust. 2
- **Oczekiwana odpowiedź:** Musi niezwłocznie zgłosić to pisemnie właściwej regionalnej radzie. W czasie przerwy nadal płaci składki członkowskie i podlega odpowiedzialności dyscyplinarnej, ale jest zwolniony z obowiązku ustawicznego rozwoju zawodowego.
- **Pobrane:** DU/2026/187#art30, DU/2026/187#art39, DU/2026/187#art40, DU/2026/187#art45/2, DU/2026/187#art150
- **Cytowane:** [1] art. 30 ustawy o zawodzie psychologa oraz samorządzie zawodowym psychologów (Dz.U. 2026 poz. 187)

> Psycholog, który zamierza zaprzestać wykonywania zawodu przez czas określony (np. na rok), zgłasza to niezwłocznie właściwej regionalnej radzie w formie pisemnej [1]. W okresie zaprzestania wykonywania zawodu psycholog podlega obowiązkowi opłacania składek członkowskich [1].

### `multi-1act-16` (multi) – Recall: `1.000` | Emb. Sim: `0.830` | Czas: `2.9 s` | ocena: ✓ poprawna

- **Pytanie:** Osoba bez prawa wykonywania zawodu przedstawia się jako psycholog i prowadzi sesje terapeutyczne. Jakie kary jej grożą?
- **Oczekiwane źródła:** DU/2026/187 art. 126 ust. 1, DU/2026/187 art. 127 ust. 1
- **Oczekiwana odpowiedź:** Za posługiwanie się tytułem zawodowym psychologa bez prawa wykonywania zawodu grozi kara grzywny, a za udzielanie świadczeń psychologicznych bez tego prawa – grzywna albo kara ograniczenia wolności.
- **Pobrane:** DU/2026/187#art128, DU/2026/187#art127, DU/2026/187#art126, DU/2026/187#art94/1, DU/2026/187#art119
- **Cytowane:** [2] art. 127 ustawy o zawodzie psychologa oraz samorządzie zawodowym psychologów (Dz.U. 2026 poz. 187)

> Osoba bez prawa wykonywania zawodu, która udziela świadczeń psychologicznych (np. prowadzi sesje terapeutyczne), podlega karze grzywny lub ograniczenia wolności [2]. Jeśli sprawca działa w celu osiągnięcia korzyści majątkowej lub wprowadza w błąd co do posiadania prawa wykonywania zawodu, grozi mu kara grzywny, ograniczenia wolności albo pozbawienia wolności do roku [2].

### `multi-1act-17` (multi) – Recall: `0.250` | Emb. Sim: `0.610` | Czas: `3.2 s` | ocena: ✗ błędna (błąd wyszukiwania)

- **Pytanie:** Czy psycholog zaraz po wpisie do Rejestru może pracować samodzielnie i czy musi współpracować z opiekunem? Jak długo?
- **Oczekiwane źródła:** DU/2026/187 art. 22 ust. 1, DU/2026/187 art. 17 ust. 1, DU/2026/187 art. 18 ust. 1, DU/2026/187 art. 20 ust. 1
- **Oczekiwana odpowiedź:** Tak, od dnia wpisu wykonuje zawód samodzielnie. Jednocześnie współpracuje z opiekunem w sprawach rozwoju zawodowego – regionalna rada wskazuje opiekuna w ciągu 30 dni od wpisu, a współpraca trwa od 9 do 24 miesięcy.
- **Pobrane:** DU/2026/187#art148, DU/2026/187#art18, DU/2026/187#art147/2, DU/2026/187#art6, DU/2026/187#art12/2
- **Cytowane:** [2] art. 18 ustawy o zawodzie psychologa oraz samorządzie zawodowym psychologów (Dz.U. 2026 poz. 187); [4] art. 6 ustawy o zawodzie psychologa oraz samorządzie zawodowym psychologów (Dz.U. 2026 poz. 187)

> Psycholog nie może wykonywać zawodu samodzielnie; ma obowiązek realizacji współpracy z opiekunem. Wskazany przez regionalną radę opiekun ma obowiązek podjęcia współpracy z psychologiem [2]. Psycholog może być opiekunem nie więcej niż 3 psychologów, a w szczególnie uzasadnionych przypadkach – na jego wniosek i za zgodą regionalnej rady – większej liczby [4].

### `easy-67` (easy) – Recall: `1.000` | Emb. Sim: `0.632` | Czas: `1.5 s` | ocena: ✓ poprawna

- **Pytanie:** Jakie organy ma związek metropolitalny w województwie pomorskim?
- **Oczekiwane źródła:** DU/2026/912 art. 26 ust. 1
- **Oczekiwana odpowiedź:** Zgromadzenie (organ stanowiący i kontrolny) oraz zarząd (organ wykonawczy).
- **Pobrane:** DU/2026/912#art26, DU/2026/912#art1, DU/2026/912#art42, DU/2026/912#art3, DU/2026/912#art28
- **Cytowane:** [1] art. 26 ustawy o związku metropolitalnym w województwie pomorskim (Dz.U. 2026 poz. 912)

> Organami związku metropolitalnego są zgromadzenie oraz zarząd [1].

### `easy-68` (easy) – Recall: `0.000` | Emb. Sim: `0.606` | Czas: `3.1 s` | ocena: ✗ błędna (błąd wyszukiwania)

- **Pytanie:** Kto zasiada w zgromadzeniu związku metropolitalnego w województwie pomorskim?
- **Oczekiwane źródła:** DU/2026/912 art. 29 ust. 1, DU/2026/912 art. 29 ust. 2
- **Oczekiwana odpowiedź:** Delegaci jednostek samorządu terytorialnego wchodzących w skład związku: wójtowie (burmistrzowie, prezydenci miast) i starostowie powiatów lub osoby przez nich upoważnione.
- **Pobrane:** DU/2026/912#art97, DU/2026/912#art30, DU/2026/912#art28, DU/2026/912#art1, DU/2026/912#art43
- **Cytowane:** [2] art. 30 ustawy o związku metropolitalnym w województwie pomorskim (Dz.U. 2026 poz. 912)

> W zgromadzeniu z głosem doradczym uczestniczą marszałek województwa pomorskiego oraz, w przypadku włączenia jednostki samorządu terytorialnego spoza województwa pomorskiego do związku metropolitalnego, także marszałek tego województwa. Uczestniczą również przedstawiciele środowiska naukowego, organizacji pozarządowych oraz samorządu gospodarczego, wskazani na zasadach określonych w statucie związku metropolitalnego [2].

### `easy-69` (easy) – Recall: `1.000` | Emb. Sim: `0.689` | Czas: `2.8 s` | ocena: ✓ poprawna

- **Pytanie:** Ile procent budżetu związek metropolitalny w województwie pomorskim może wydać na działalność administracyjną?
- **Oczekiwane źródła:** DU/2026/912 art. 53 ust. 1
- **Oczekiwana odpowiedź:** Nie więcej niż 5% budżetu (łącznie na obsługę organów, koszty biurowe, doradztwo i obsługę prawną oraz promocję działalności związku).
- **Pobrane:** DU/2026/912#art53, DU/2026/912#art77/2, DU/2026/912#art55, DU/2026/912#art48/1, DU/2026/912#art56
- **Cytowane:** [1] art. 53 ustawy o związku metropolitalnym w województwie pomorskim (Dz.U. 2026 poz. 912)

> Łączna wysokość wydatków przeznaczonych na działalność administracyjną związku metropolitalnego, w tym obsługę organów, koszty biurowe, doradztwo i obsługę prawną, oraz promocję działalności związku nie może przekraczać 5 % jego budżetu [1].

### `easy-70` (easy) – Recall: `1.000` | Emb. Sim: `0.711` | Czas: `3.3 s` | ocena: ✓ poprawna

- **Pytanie:** Jaki udział w podatku PIT ma związek metropolitalny w województwie pomorskim?
- **Oczekiwane źródła:** DU/2026/912 art. 62 ust. 1
- **Oczekiwana odpowiedź:** 0,49% od dochodów podatników zamieszkałych w gminach wchodzących w skład związku oraz 0,14% od podatników z gmin niewchodzących do związku, ale położonych w powiatach wchodzących w jego skład.
- **Pobrane:** DU/2026/912#art63/1, DU/2026/912#art62/1, DU/2026/912#art62/3, DU/2026/912#art62/4, DU/2026/912#art81/18
- **Cytowane:** [2] art. 62 ustawy o związku metropolitalnym w województwie pomorskim (Dz.U. 2026 poz. 912)

> Udział związku metropolitalnego w podatku dochodowym od osób fizycznych (PIT) wynosi 0,49 % dla podatników zamieszkałych w gminach wchodzących w skład związku oraz 0,14 % dla podatników zamieszkałych w gminach niewchodzących w skład związku, ale położonych w granicach powiatów wchodzących w skład związku [2].

### `easy-71` (easy) – Recall: `0.000` | Emb. Sim: `0.698` | Czas: `3.1 s` | ocena: ✓ poprawna

- **Pytanie:** Czy związek metropolitalny na Pomorzu zajmuje się transportem publicznym?
- **Oczekiwane źródła:** DU/2026/912 art. 13 ust. 1
- **Oczekiwana odpowiedź:** Tak. Do jego zadań należy m.in. planowanie i organizowanie metropolitalnych przewozów pasażerskich, rozwój i integracja publicznego transportu zbiorowego oraz planowanie i integracja zrównoważonej mobilności miejskiej.
- **Pobrane:** DU/2026/912#art95, DU/2026/912#art78, DU/2026/912#art1, DU/2026/912#art83/2, DU/2026/912#art3
- **Cytowane:** [1] art. 95 ustawy o związku metropolitalnym w województwie pomorskim (Dz.U. 2026 poz. 912)

> Tak, związek metropolitalny w województwie pomorskim zajmuje się organizacją publicznego transportu zbiorowego. Z dniem utworzenia staje się organizatorem w zakresie metropolitalnych przewozów pasażerskich [1]. Po upływie 12 miesięcy od dnia utworzenia staje się organizatorem również w zakresie komunikacji miejskiej, co najmniej na obszarze miast na prawach powiatu wchodzących w skład związku [1].

### `multi-1act-18` (multi) – Recall: `0.000` | Emb. Sim: `0.170` | Czas: `1.3 s` | ocena: ✗ błędna (fałszywa odmowa)

- **Pytanie:** Od kiedy związek metropolitalny w województwie pomorskim zaczyna wykonywać zadania i kto kieruje nim, zanim powstaną jego organy?
- **Oczekiwane źródła:** DU/2026/912 art. 10 ust. 1, DU/2026/912 art. 11 ust. 1, DU/2026/912 art. 11 ust. 2
- **Oczekiwana odpowiedź:** Związek powstaje z dniem wejścia w życie rozporządzenia Rady Ministrów, a zadania publiczne zaczyna wykonywać po upływie 3 miesięcy. Do pierwszej sesji zgromadzenia i do wyboru zarządu ich kompetencje wykonuje pełnomocnik do spraw utworzenia związku – prezydent miasta Gdańska.
- **Pobrane:** DU/2026/912#art25, DU/2026/912#art41, DU/2026/912#art26, DU/2026/912#art3, DU/2026/912#art50
- **Cytowane:** brak (odmowa)

> Wybrane ustawy z 2026 r. nie zawierają odpowiedzi na to pytanie.

### `easy-72` (easy) – Recall: `1.000` | Emb. Sim: `0.781` | Czas: `3.8 s` | ocena: ✓ poprawna

- **Pytanie:** Kto wydaje zezwolenie na wyniesienie satelity w przestrzeń kosmiczną i w jakim terminie?
- **Oczekiwane źródła:** DU/2026/465 art. 11 ust. 1, DU/2026/465 art. 16 ust. 1
- **Oczekiwana odpowiedź:** Prezes Polskiej Agencji Kosmicznej, w drodze decyzji; udziela zezwolenia albo odmawia w terminie 6 miesięcy od złożenia kompletnego wniosku.
- **Pobrane:** DU/2026/465#art16, DU/2026/465#art11, DU/2026/465#art2/1, DU/2026/465#art23, DU/2026/465#art12/2
- **Cytowane:** [1] art. 16 ustawy o działalności kosmicznej (Dz.U. 2026 poz. 465); [2] art. 11 ustawy o działalności kosmicznej (Dz.U. 2026 poz. 465)

> Zezwolenie na wyniesienie satelity w przestrzeń kosmiczną wydaje Prezes Agencji [2]. W przypadku zwykłego wniosku decyzja musi być podjęta w terminie 6 miesięcy od dnia złożenia kompletnego wniosku [1]. Jeśli działalność jest związana z umową z jednostką podległą lub nadzorowaną przez Ministra Obrony Narodowej i konieczna jest dla jej wykonania, Prezes Agencji udziela lub odmawia zezwolenia w terminie określonym we wniosku Ministra Obrony Narodowej, jednak niekrótszym niż 30 dni [1].

### `easy-73` (easy) – Recall: `1.000` | Emb. Sim: `0.659` | Czas: `2.9 s` | ocena: ✓ poprawna

- **Pytanie:** Ile wynosi opłata za wniosek o zezwolenie na działalność kosmiczną?
- **Oczekiwane źródła:** DU/2026/465 art. 26 ust. 1, DU/2026/465 art. 26 ust. 2
- **Oczekiwana odpowiedź:** 150% przeciętnego wynagrodzenia w gospodarce narodowej obowiązującego w dniu złożenia wniosku; uczelnie i inne instytucje systemu szkolnictwa wyższego i nauki płacą jedną trzecią tej opłaty.
- **Pobrane:** DU/2026/465#art25, DU/2026/465#art51, DU/2026/465#art26, DU/2026/465#art12/2, DU/2026/465#art12/1
- **Cytowane:** [3] art. 26 ustawy o działalności kosmicznej (Dz.U. 2026 poz. 465)

> Wysokość opłaty za wniosek o udzielenie zezwolenia wynosi 150 % kwoty przeciętnego wynagrodzenia w gospodarce narodowej, ogłaszanego przez Prezesa Głównego Urzędu Statystycznego w Dzienniku Urzędowym Rzeczypospolitej Polskiej „Monitor Polski

### `easy-74` (easy) – Recall: `1.000` | Emb. Sim: `0.833` | Czas: `2.0 s` | ocena: ✓ poprawna

- **Pytanie:** Czy operator satelity odpowiada za szkody wyrządzone na Ziemi przez jego obiekt kosmiczny, jeśli nie ponosi winy?
- **Oczekiwane źródła:** DU/2026/465 art. 28 ust. 1, DU/2026/465 art. 28 ust. 2
- **Oczekiwana odpowiedź:** Tak. Za szkody na powierzchni Ziemi lub wyrządzone statkowi powietrznemu w locie operator odpowiada niezależnie od winy, także przy sile wyższej; odpowiedzialności tej nie można wyłączyć ani ograniczyć.
- **Pobrane:** DU/2026/465#art29, DU/2026/465#art27, DU/2026/465#art28, DU/2026/465#art30/1, DU/2026/465#art30/2
- **Cytowane:** [3] art. 28 ustawy o działalności kosmicznej (Dz.U. 2026 poz. 465)

> Tak, operator odpowiada za szkody wyrządzone na powierzchni Ziemi niezależnie od winy. Odpowiedzialność cywilną można wyłączyć ani ograniczyć [3].

### `easy-75` (easy) – Recall: `1.000` | Emb. Sim: `0.638` | Czas: `2.1 s` | ocena: ✓ poprawna

- **Pytanie:** W jakim terminie Prezes Polskiej Agencji Kosmicznej wpisuje obiekt kosmiczny do Rejestru?
- **Oczekiwane źródła:** DU/2026/465 art. 47 ust. 1, DU/2026/465 art. 47 ust. 2
- **Oczekiwana odpowiedź:** W terminie 7 dni od wpływu zgłoszenia; jeśli zgłoszenie jest niekompletne, operator ma 14 dni na uzupełnienie, a termin biegnie od nowa.
- **Pobrane:** DU/2026/465#art71, DU/2026/465#art49, DU/2026/465#art44, DU/2026/465#art47, DU/2026/465#art67/6
- **Cytowane:** [4] art. 47 ustawy o działalności kosmicznej (Dz.U. 2026 poz. 465)

> Prezes Agencji dokonuje wpisu do Rejestru w terminie 7 dni od dnia wpływu zgłoszenia [4].

### `easy-76` (easy) – Recall: `0.000` | Emb. Sim: `0.245` | Czas: `2.0 s` | ocena: ✗ błędna (fałszywa odmowa)

- **Pytanie:** Jaka kara grozi za prowadzenie działalności kosmicznej bez zezwolenia?
- **Oczekiwane źródła:** DU/2026/465 art. 61
- **Oczekiwana odpowiedź:** Kara pieniężna nieprzekraczająca pięćsetkrotności przeciętnego wynagrodzenia obowiązującego w dniu wydania decyzji o jej nałożeniu.
- **Pobrane:** DU/2026/465#art12/2, DU/2026/465#art21/1, DU/2026/465#art23, DU/2026/465#art16, DU/2026/465#art1
- **Cytowane:** brak (odmowa)

> Wybrane ustawy z 2026 r. nie zawierają odpowiedzi na to pytanie.

### `multi-1act-19` (multi) – Recall: `1.000` | Emb. Sim: `0.783` | Czas: `4.0 s` | ocena: ✓ poprawna

- **Pytanie:** Znalazłem na polu przedmiot, który może być kawałkiem satelity. Co muszę zrobić i czy mogę go zabrać?
- **Oczekiwane źródła:** DU/2026/465 art. 57 ust. 1, DU/2026/465 art. 57 ust. 2, DU/2026/465 art. 58
- **Oczekiwana odpowiedź:** Trzeba niezwłocznie poinformować Policję (która w ciągu 24 godzin informuje Prezesa Polskiej Agencji Kosmicznej). Rzeczy nie wolno przenosić bez zgody Policji, chyba że jest to konieczne do ratowania życia, zdrowia, mienia lub zapobieżenia niebezpieczeństwu – wtedy przed przeniesieniem należy utrwalić obraz jej położenia.
- **Pobrane:** DU/2026/465#art58, DU/2026/465#art60, DU/2026/465#art57, DU/2026/465#art59, DU/2026/465#art2/1
- **Cytowane:** [1] art. 58 ustawy o działalności kosmicznej (Dz.U. 2026 poz. 465); [3] art. 57 ustawy o działalności kosmicznej (Dz.U. 2026 poz. 465)

> Znalazłeś rzecz, co do której istnieje podejrzenie, że jest śmieciem kosmicznym [3]. Musisz niezwłocznie informować o tym Policję [3]. Rzecz nie może być przenoszona z miejsca znalezienia bez zgody Policji [1]. Możesz ją zabrać tylko w razie konieczności ratowania życia, zdrowia, mienia lub w celu zapobieżenia niebezpieczeństwu grożącemu ze strony tej rzeczy [1]. W takim przypadku musisz utrwalać dostępnymi środkami obraz położenia przed zmianą jej położenia [1].

### `easy-77` (easy) – Recall: `1.000` | Emb. Sim: `0.665` | Czas: `1.9 s` | ocena: ✓ poprawna

- **Pytanie:** Kto pełni w Polsce rolę Centralnego Organu Technicznego Eurodac?
- **Oczekiwane źródła:** DU/2026/760 art. 3 ust. 1
- **Oczekiwana odpowiedź:** Komendant Główny Policji, który wyznacza w tym celu komórkę organizacyjną Komendy Głównej Policji.
- **Pobrane:** DU/2026/760#art3/2, DU/2026/760#art3/1, DU/2026/760#art8/1, DU/2026/760#art5/4, DU/2026/760#art39
- **Cytowane:** [1] art. 3 ustawy o udziale Rzeczypospolitej Polskiej w systemie Eurodac (Dz.U. 2026 poz. 760)

> Komendant Główny Policji pełni rolę Centralnego Organu Technicznego Eurodac [1].

### `easy-78` (easy) – Recall: `0.000` | Emb. Sim: `0.278` | Czas: `1.9 s` | ocena: ✗ błędna (fałszywa odmowa)

- **Pytanie:** W jakim terminie pobrane od cudzoziemca dane biometryczne trzeba przesłać do krajowego punktu dostępu Eurodac?
- **Oczekiwane źródła:** DU/2026/760 art. 17 ust. 1
- **Oczekiwana odpowiedź:** Niezwłocznie, drogą elektroniczną, nie później niż w ciągu 48 godzin od pobrania danych biometrycznych.
- **Pobrane:** DU/2026/760#art9/1, DU/2026/760#art11, DU/2026/760#art10, DU/2026/760#art13, DU/2026/760#art12
- **Cytowane:** brak (odmowa)

> Wybrane ustawy z 2026 r. nie zawierają odpowiedzi na to pytanie.

### `easy-79` (easy) – Recall: `1.000` | Emb. Sim: `0.860` | Czas: `5.8 s` | ocena: ✓ poprawna

- **Pytanie:** Co dzieje się z danymi cudzoziemca w systemie Eurodac, gdy uzyska on polskie obywatelstwo?
- **Oczekiwane źródła:** DU/2026/760 art. 20 ust. 1, DU/2026/760 art. 20 ust. 3
- **Oczekiwana odpowiedź:** Szef Urzędu do Spraw Cudzoziemców usuwa dane tej osoby z systemu Eurodac i informuje o tym krajowy punkt dostępu.
- **Pobrane:** DU/2026/760#art20, DU/2026/760#art26/1, DU/2026/760#art23, DU/2026/760#art21/2, DU/2026/760#art2/5
- **Cytowane:** [1] art. 20 ustawy o udziale Rzeczypospolitej Polskiej w systemie Eurodac (Dz.U. 2026 poz. 760)

> Gdy osoba, której dane zostały przesłane do systemu Eurodac na podstawie art. 9–15, nabycia obywatelstwa polskiego, Szef Urzędu do Spraw Cudzoziemców usuwa dane tej osoby z systemu Eurodac zgodnie z art. 30 ust. 1 akapit pierwszy rozporządzenia 2024/1358 [1].

### `easy-80` (easy) – Recall: `1.000` | Emb. Sim: `0.343` | Czas: `4.2 s` | ocena: ✓ poprawna

- **Pytanie:** Jak często Prezes UODO kontroluje przetwarzanie danych Eurodac na potrzeby ochrony porządku publicznego?
- **Oczekiwane źródła:** DU/2026/760 art. 27 ust. 2
- **Oczekiwana odpowiedź:** Raz w roku.
- **Pobrane:** DU/2026/760#art27, DU/2026/760#art30, DU/2026/760#art28/1, DU/2026/760#art25, DU/2026/760#art28/2
- **Cytowane:** [2] art. 30 ustawy o udziale Rzeczypospolitej Polskiej w systemie Eurodac (Dz.U. 2026 poz. 760)

> Prezes Urzędu Ochrony Danych Osobowych raz w roku przeprowadza kontrolę przetwarzania danych osobowych na potrzeby ochrony porządku publicznego [2].

### `easy-81` (easy) – Recall: `1.000` | Emb. Sim: `0.773` | Czas: `5.4 s` | ocena: ✓ poprawna

- **Pytanie:** Kiedy wchodzi w życie ustawa o udziale Polski w systemie Eurodac?
- **Oczekiwane źródła:** DU/2026/760 art. 41
- **Oczekiwana odpowiedź:** Z dniem 12 czerwca 2026 r., z wyjątkiem art. 19 oraz art. 28 ust. 6 i 7, które weszły w życie z dniem następującym po dniu ogłoszenia.
- **Pobrane:** DU/2026/760#art41, DU/2026/760#art1, DU/2026/760#art40, DU/2026/760#art23, DU/2026/760#art33/3
- **Cytowane:** [1] art. 41 ustawy o udziale Rzeczypospolitej Polskiej w systemie Eurodac (Dz.U. 2026 poz. 760)

> Ustawa wchodzi w życie z dniem 12 czerwca 2026 r., z wyjątkiem art. 19 oraz art. 28 ust. 6 i 7, które wchodzą w życie z dniem następującym po dniu ogłoszenia [1].

### `multi-1act-20` (multi) – Recall: `0.500` | Emb. Sim: `0.787` | Czas: `12.9 s` | ocena: ✗ błędna (błąd wyszukiwania)

- **Pytanie:** Cudzoziemiec uważa, że jego dane w systemie Eurodac są błędne i przez to poniósł szkodę. Do kogo ma się zwrócić o sprostowanie i czy przysługuje mu odszkodowanie?
- **Oczekiwane źródła:** DU/2026/760 art. 26 ust. 1, DU/2026/760 art. 26 ust. 2, DU/2026/760 art. 31 ust. 1
- **Oczekiwana odpowiedź:** O dostęp, sprostowanie, uzupełnienie lub usunięcie danych zwraca się do organu, który pobrał jego dane (a jeśli dane przesłało inne państwo UE – do dowolnego organu uprawnionego do ich pobierania). Za szkodę lub krzywdę wyrządzoną naruszeniem przepisów przysługuje mu odszkodowanie lub zadośćuczynienie od organu, który te przepisy naruszył.
- **Pobrane:** DU/2026/760#art20, DU/2026/760#art15, DU/2026/760#art21/1, DU/2026/760#art26/1, DU/2026/760#art25
- **Cytowane:** [1] art. 20 ustawy o udziale Rzeczypospolitej Polskiej w systemie Eurodac (Dz.U. 2026 poz. 760); [2] art. 15 ustawy o udziale Rzeczypospolitej Polskiej w systemie Eurodac (Dz.U. 2026 poz. 760); [3] art. 21 ustawy o udziale Rzeczypospolitej Polskiej w systemie Eurodac (Dz.U. 2026 poz. 760); [4] art. 26 ustawy o udziale Rzeczypospolitej Polskiej w systemie Eurodac (Dz.U. 2026 poz. 760); [5] art. 25 ustawy o udziale Rzeczypospolitej Polskiej w systemie Eurodac (Dz.U. 2026 poz. 760)

> Cudzoziemiec może zwrócić się z wnioskiem o dostępu do danych, ich sprostowanie, uzupełnienie lub usunięcie do organu, który pobrał jego dane zgodnie z art. 9–15 [4]. Jeśli dane dotyczą cudzoziemca, wniosek kieruje się do tego konkretnego organu; jeśli dane zostały przesłane przez inne państwo członkowskie, wniosek może być złożony do dowolnego uprawnionego organu [4]. W przypadku sprostowania danych organ pobrał je dokonuje sprostowania lub występuje z wnioskiem do NAP Eurodac o usunięcie i powiadamia osobę, której dane dotyczą [5]. Fragmenty ustaw nie zawierają informacji na temat przysługującego odszkodowania za poniesione szkody [1][2][3][4][5].

### `easy-82` (easy) – Recall: `1.000` | Emb. Sim: `0.857` | Czas: `5.0 s` | ocena: ✓ poprawna

- **Pytanie:** Czy jedna osoba może mieć kilka osobistych kont inwestycyjnych (OKI)?
- **Oczekiwane źródła:** DU/2026/1098 art. 3 ust. 1, DU/2026/1098 art. 3 ust. 3
- **Oczekiwana odpowiedź:** Tak, inwestujący może zawrzeć więcej niż jedną umowę o prowadzenie OKI (ale na danym OKI aktywa gromadzi tylko jeden inwestujący).
- **Pobrane:** DU/2026/1098#art20, DU/2026/1098#art12, DU/2026/1098#art14, DU/2026/1098#art3, DU/2026/1098#art11
- **Cytowane:** [4] art. 3 ustawy o osobistych kontach inwestycyjnych (Dz.U. 2026 poz. 1098)

> Tak, jedna osoba może prowadzić więcej niż jedno osobiste konto inwestycyjne (OKI). Inwestujący jest uprawniony do zawarcia więcej niż jednej umowy o prowadzenie OKI [4].

### `easy-83` (easy) – Recall: `0.000` | Emb. Sim: `0.272` | Czas: `4.3 s` | ocena: ✗ błędna (fałszywa odmowa)

- **Pytanie:** Do kiedy trzeba złożyć zeznanie i zapłacić podatek od wartości aktywów zgromadzonych na OKI?
- **Oczekiwane źródła:** DU/2026/1098 art. 29 ust. 1
- **Oczekiwana odpowiedź:** Zeznanie składa się przez e-Urząd Skarbowy od 15 marca do 31 maja roku następującego po roku podatkowym; podatek trzeba wpłacić do 31 maja tego roku.
- **Pobrane:** DU/2026/1098#art27/1, DU/2026/1098#art27/2, DU/2026/1098#art22, DU/2026/1098#art26/3, DU/2026/1098#art1
- **Cytowane:** brak (odmowa)

> Wybrane ustawy z 2026 r. nie zawierają odpowiedzi na to pytanie.

### `easy-84` (easy) – Recall: `1.000` | Emb. Sim: `0.792` | Czas: `6.0 s` | ocena: ✓ poprawna

- **Pytanie:** Jaka kara grozi firmie, która bez uprawnień reklamuje swój produkt jako „osobiste konto inwestycyjne” (OKI)?
- **Oczekiwane źródła:** DU/2026/1098 art. 31 ust. 1
- **Oczekiwana odpowiedź:** Grzywna do 1 000 000 zł albo kara pozbawienia wolności do lat 3, albo obie kary łącznie.
- **Pobrane:** DU/2026/1098#art31, DU/2026/1098#art20, DU/2026/1098#art6, DU/2026/1098#art12, DU/2026/1098#art5/2
- **Cytowane:** [1] art. 31 ustawy o osobistych kontach inwestycyjnych (Dz.U. 2026 poz. 1098)

> Firma, która nie jest uprawniona do tego, może podlegać grzywnie do 1 000 000 zł albo karze pozbawienia wolności do lat 3, albo obu tym karom łącznie [1].

### `easy-85` (easy) – Recall: `1.000` | Emb. Sim: `0.550` | Czas: `5.3 s` | ocena: ✓ poprawna

- **Pytanie:** Od kiedy obowiązuje ustawa o osobistych kontach inwestycyjnych?
- **Oczekiwane źródła:** DU/2026/1098 art. 46
- **Oczekiwana odpowiedź:** Wchodzi w życie z dniem 1 stycznia 2027 r.
- **Pobrane:** DU/2026/1098#art36, DU/2026/1098#art40/1, DU/2026/1098#art46, DU/2026/1098#art40/2, DU/2026/1098#art44
- **Cytowane:** [3] art. 46 ustawy o osobistych kontach inwestycyjnych (Dz.U. 2026 poz. 1098)

> Ustawa o osobistych kontach inwestycyjnych wchodzi w życie z dniem 1 stycznia 2027 r. [3].

### `easy-86` (easy) – Recall: `1.000` | Emb. Sim: `0.763` | Czas: `11.0 s` | ocena: ✓ poprawna

- **Pytanie:** Czy pieniądze trzymane na rachunku bankowym w ramach OKI są zwolnione z podatku od wartości aktywów?
- **Oczekiwane źródła:** DU/2026/1098 art. 26 ust. 1
- **Oczekiwana odpowiedź:** Tak, do limitu: zwolniona jest łączna średnia wartość bezpiecznych aktywów OKI (m.in. środków na rachunku bankowym w złotych innym niż lokata strukturyzowana, skarbowych obligacji oszczędnościowych, bonów skarbowych w złotych) do 25 000 zł w roku podatkowym.
- **Pobrane:** DU/2026/1098#art22, DU/2026/1098#art2/1, DU/2026/1098#art27/1, DU/2026/1098#art26/3, DU/2026/1098#art26/1
- **Cytowane:** [4] art. 26 ustawy o osobistych kontach inwestycyjnych (Dz.U. 2026 poz. 1098); [5] art. 26 ustawy o osobistych kontach inwestycyjnych (Dz.U. 2026 poz. 1098)

> Pieniądze trzymane na rachunku bankowym w ramach OKI są zwolnione z podatku od wartości aktywów do wysokości łącznej średniej wartości nieprzekraczającej 25 000 zł, pod warunkiem że rachunek jest prowadzony w złotych i nie jest rachunkiem lokaty strukturyzowanej [5]. Dodatkowo zwolnienie obejmuje środki pieniężne zapisane na rachunku bankowym służącym do obsługi rachunku papierów wartościowych (rachunek maklerski) do wysokości 100 000 zł, pod warunkiem że nie są one objęte innymi zwolnieniami [4].

### `multi-1act-21` (multi) – Recall: `0.000` | Emb. Sim: `0.290` | Czas: `4.3 s` | ocena: ✗ błędna (fałszywa odmowa)

- **Pytanie:** Jak ustala się stawkę podatku od wartości aktywów na OKI i ile wynosi ona w pierwszym roku obowiązywania ustawy?
- **Oczekiwane źródła:** DU/2026/1098 art. 25 ust. 1, DU/2026/1098 art. 25 ust. 2, DU/2026/1098 art. 43, DU/2026/1098 art. 46
- **Oczekiwana odpowiedź:** Stawka to 19% stopy referencyjnej NBP z 31 października roku poprzedniego (nie mniej niż 0,1%, zaokrąglona w dół do dwóch miejsc po przecinku), ogłaszana przez ministra finansów do 30 listopada. Ustawa obowiązuje od 1 stycznia 2027 r., a w 2027 r. stawka wynosi 0,85%.
- **Pobrane:** DU/2026/1098#art22, DU/2026/1098#art26/5, DU/2026/1098#art23/1, DU/2026/1098#art26/1, DU/2026/1098#art26/3
- **Cytowane:** brak (odmowa)

> Wybrane ustawy z 2026 r. nie zawierają odpowiedzi na to pytanie.

### `easy-87` (easy) – Recall: `0.000` | Emb. Sim: `0.514` | Czas: `8.1 s` | ocena: ✗ błędna (błąd wyszukiwania)

- **Pytanie:** Do kiedy trzeba zaczipować i zarejestrować kota w KROPiK?
- **Oczekiwane źródła:** DU/2026/755 art. 3 ust. 1
- **Oczekiwana odpowiedź:** Do ukończenia przez kota 3. miesiąca życia albo do dnia poprzedzającego przeniesienie jego własności, jeśli nastąpi wcześniej (a kota przyjętego do schroniska lub domu tymczasowego – do dnia następującego po przyjęciu).
- **Pobrane:** DU/2026/755#art7/3, DU/2026/755#art7/4, DU/2026/755#art7/2, DU/2026/755#art14, DU/2026/755#art24
- **Cytowane:** [3] art. 7 ustawy o Krajowym Rejestrze Oznakowanych Psów i Kotów (Dz.U. 2026 poz. 755)

> Rejestracja psa albo kota (w tym kota) polega na pierwszym, jednoczesnym wprowadzeniu do KROPiK danych oraz oznakowaniu zwierzęcia. Lekarz weterynarii dokonuje rejestracji i oznakowania jednocześnie. W przypadku gdy oznakowanie dokonał technik weterynarii w ramach tego samego zakładu leczniczego, rejestracja musi zostać dokonana niezwłocznie, nie później jednak niż w terminie do 2 dni od dnia oznakowania [3].

### `easy-88` (easy) – Recall: `0.000` | Emb. Sim: `0.530` | Czas: `9.3 s` | ocena: ✗ błędna (błąd wyszukiwania)

- **Pytanie:** Do kiedy trzeba oznakować i zarejestrować psa w KROPiK?
- **Oczekiwane źródła:** DU/2026/755 art. 3 ust. 1
- **Oczekiwana odpowiedź:** Do dnia pierwszego szczepienia przeciwko wściekliźnie albo do dnia poprzedzającego przeniesienie własności psa, jeśli nastąpi wcześniej (psa przyjętego do schroniska lub domu tymczasowego – do dnia następującego po przyjęciu).
- **Pobrane:** DU/2026/755#art7/2, DU/2026/755#art7/3, DU/2026/755#art7/4, DU/2026/755#art14, DU/2026/755#art24
- **Cytowane:** [1] art. 7 ustawy o Krajowym Rejestrze Oznakowanych Psów i Kotów (Dz.U. 2026 poz. 755)

> Lekarz weterynarii dokonuje rejestracji psa albo kota jednocześnie z jego oznakowaniem, a w przypadku gdy oznakowanie dokonał technik weterynarii – niezwłocznie, nie później jednak niż w terminie do 2 dni od dnia oznakowania. W przypadku gdy po oznakowaniu nie jest możliwe wprowadzenie danych do KROPiK z przyczyn niezależnych od lekarza weterynarii, wprowadzenia tych danych dokonuje się w terminie do dnia następującego po dniu, w którym ustała przyczyna uniemożliwiająca wprowadzenie danych [1].

### `easy-89` (easy) – Recall: `1.000` | Emb. Sim: `0.807` | Czas: `7.6 s` | ocena: ✓ poprawna

- **Pytanie:** Ile maksymalnie może kosztować zaczipowanie psa albo kota u weterynarza?
- **Oczekiwane źródła:** DU/2026/755 art. 10
- **Oczekiwana odpowiedź:** Maksymalna opłata za oznakowanie (wraz z kosztem transpondera), za rejestrację lub za zmianę danych wynosi 0,56% przeciętnego wynagrodzenia w gospodarce narodowej z poprzedniego roku.
- **Pobrane:** DU/2026/755#art10, DU/2026/755#art7/1, DU/2026/755#art19/2, DU/2026/755#art26/4, DU/2026/755#art7/2
- **Cytowane:** [1] art. 10 ustawy o Krajowym Rejestrze Oznakowanych Psów i Kotów (Dz.U. 2026 poz. 755)

> Maksymalna opłata za oznakowanie psa albo kota, która obejmuje także koszt wszczepianego transpondera, wynosi 0,56 % przeciętnego wynagrodzenia w gospodarce narodowej w poprzednim roku kalendarzowym ogłoszonego przez Prezesa Głównego Urzędu Statystycznego w Dzienniku Urzędowym Rzeczypospolitej Polskiej „Monitor Polski

### `easy-90` (easy) – Recall: `1.000` | Emb. Sim: `0.826` | Czas: `7.9 s` | ocena: ✓ poprawna

- **Pytanie:** Co właściciel psa może zrobić w aplikacji mObywatel w związku z KROPiK?
- **Oczekiwane źródła:** DU/2026/755 art. 11
- **Oczekiwana odpowiedź:** Może mieć dostęp do danych swoich i swojego psa lub kota w KROPiK, zmieniać lub uzupełniać część z nich oraz otrzymywać przypomnienia o zbliżającym się terminie szczepienia przeciwko wściekliźnie.
- **Pobrane:** DU/2026/755#art11, DU/2026/755#art13/1, DU/2026/755#art2/5, DU/2026/755#art2/1, DU/2026/755#art24
- **Cytowane:** [1] art. 11 ustawy o Krajowym Rejestrze Oznakowanych Psów i Kotów (Dz.U. 2026 poz. 755)

> Właściciel psa lub kota, będący użytkownikiem aplikacji mObywatel, może uzyskać dostęp do danych w Krajowym Rejestrze Oznakowanych Psów i Kotów (KROPiK) dotyczących siebie oraz swojego zwierzęcia z możliwością zmiany lub uzupełnienia danych zgodnie z art. 8 ust. 3 ustawy [1]. Ponadto, użytkownik otrzymuje przypomnienie o zbliżającym się terminie szczepienia przeciwko wściekliźnie [1].

### `easy-91` (easy) – Recall: `1.000` | Emb. Sim: `0.693` | Czas: `10.9 s` | ocena: ✓ poprawna

- **Pytanie:** Kto może skontrolować, czy pies jest zaczipowany i zarejestrowany?
- **Oczekiwane źródła:** DU/2026/755 art. 17 ust. 1, DU/2026/755 art. 17 ust. 2
- **Oczekiwana odpowiedź:** Organy Inspekcji Weterynaryjnej, funkcjonariusze Policji oraz strażnicy straży gminnej (miejskiej); w gminach bez straży gminnej – także wójt (burmistrz, prezydent miasta).
- **Pobrane:** DU/2026/755#art17/2, DU/2026/755#art19/1, DU/2026/755#art17/1, DU/2026/755#art25/1, DU/2026/755#art7/3
- **Cytowane:** [1] art. 17 ustawy o Krajowym Rejestrze Oznakowanych Psów i Kotów (Dz.U. 2026 poz. 755); [3] art. 17 ustawy o Krajowym Rejestrze Oznakowanych Psów i Kotów (Dz.U. 2026 poz. 755)

> Do kontroli oznakowania i rejestracji psów i kotów uprawnione są organy Inspekcji Weterynaryjnej, funkcjonariusze Policji oraz strażnicy straży gminnej (miejskiej) [1]. W gminach, w których nie utworzono straży gminnej, do kontroli jest uprawniony także wójt (burmistrz, prezydent miasta) [3]. Osoby wykonujące czynności kontrolne są uprawnione do legitymowania osób, odczytania numeru transpondera oraz weryfikacji danych w KROPiK [3].

### `multi-1act-22` (multi) – Recall: `0.500` | Emb. Sim: `0.859` | Czas: `12.0 s` | ocena: ✗ błędna (błąd wyszukiwania)

- **Pytanie:** Czy mogę sprzedać albo oddać nieoznakowanego szczeniaka i co mi grozi?
- **Oczekiwane źródła:** DU/2026/755 art. 18, DU/2026/755 art. 20 ust. 1
- **Oczekiwana odpowiedź:** Nie. Zabronione jest przenoszenie własności, nabywanie oraz wydawanie ze schroniska lub domu tymczasowego psa lub kota nieoznakowanego lub niezarejestrowanego. Naruszenie tego zakazu (podobnie jak nieoznakowanie zwierzęcia w terminie) podlega karze grzywny.
- **Pobrane:** DU/2026/755#art18, DU/2026/985#art9, DU/2026/985#art7, DU/2026/985#art17, DU/2026/755#art19/1
- **Cytowane:** [1] art. 18 ustawy o Krajowym Rejestrze Oznakowanych Psów i Kotów (Dz.U. 2026 poz. 755); [5] art. 19 ustawy o Krajowym Rejestrze Oznakowanych Psów i Kotów (Dz.U. 2026 poz. 755)

> Zgodnie z art. 18 ust. 2 ustawy o Krajowym Rejestrze Oznakowanych Psów i Kotów, zabronione jest nabywanie psa lub kota z wyłączeniem nabycia od podmiotu prowadzącego schronisko albo organizacji zapewniającej opiekę w domu tymczasowym [1]. Art. 18 ust. 3 zakazuje wydawania ze schroniska albo z domu tymczasowego psa lub kota nieoznakowanego lub niezarejestrowanego zgodnie z art. 3 ust. 1, 2 lub ust. 3 zdanie pierwsze [1]. W przypadku osoby prawnej lub jednostki organizacyjnej, która wbrew zakazowi określonym w art. 18 przenosi własność psa lub kota (czyli sprzedaje go), grozi kara określona w art. 19 ust. 2 pkt 2 tej ustawy [5].

### `multi-1act-23` (multi) – Recall: `0.000` | Emb. Sim: `0.716` | Czas: `16.6 s` | ocena: ✗ błędna (błąd wyszukiwania)

- **Pytanie:** Mój kot jest zaczipowany od kilku lat. Czy muszę go zarejestrować w KROPiK, do kiedy i ile to kosztuje?
- **Oczekiwane źródła:** DU/2026/755 art. 26 ust. 1, DU/2026/755 art. 25 ust. 1
- **Oczekiwana odpowiedź:** Tak. Koty, które przed wejściem ustawy w życie ukończyły 3. miesiąc życia, trzeba oznakować i zarejestrować w ciągu 3 lat od tego dnia (albo przed przeniesieniem własności, jeśli nastąpi wcześniej). Przez 3 lata Agencja zapewnia nieodpłatną rejestrację psów i kotów, którym wcześniej wszczepiono czytelny transponder.
- **Pobrane:** DU/2026/755#art7/3, DU/2026/755#art7/4, DU/2026/755#art7/2, DU/2026/755#art7/1, DU/2026/755#art24
- **Cytowane:** [1] art. 7 ustawy o Krajowym Rejestrze Oznakowanych Psów i Kotów (Dz.U. 2026 poz. 755); [3] art. 7 ustawy o Krajowym Rejestrze Oznakowanych Psów i Kotów (Dz.U. 2026 poz. 755); [4] art. 7 ustawy o Krajowym Rejestrze Oznakowanych Psów i Kotów (Dz.U. 2026 poz. 755)

> Zgodnie z podanymi fragmentami ustawy o Krajowym Rejestrze Oznakowanych Psów i Kotów (Dz.U. 2026 poz. 755), rejestracja psa lub kota polega na pierwszym, jednoczesnym wprowadzeniu do KROPiK danych określonych w art. 2 ust. 2 pkt 2, 3, 6–11 oraz innych wskazanych punktach [1]. Rejestrację dokonuje lekarz weterynarii wpisany do ewidencji po uwierzytelnieniu w KROPiK [4]. W przypadku, gdy oznakowanie (zaczipowanie) dokonał technik weterynarii w ramach tego samego zakładu leczniczego, rejestracja powinna zostać dokonana niezwłocznie, nie później jednak niż w terminie do 2 dni od dnia oznakowania; jeśli wprowadzenie danych jest niemożliwe z przyczyn niezależnych od lekarza, dane wprowadza się w terminie do dnia następującego po ustaniu takiej przyczyny [3]. Koszt rejestracji nie jest określony w podanych fragmentach – Agencja zapewnia nieodpłatnie dokument potwierdzający rejestrację oraz dostęp do danych dla właścicieli i innych uprawnionych podmiotów po uwierzytelnieniu [1].

### `easy-92` (easy) – Recall: `1.000` | Emb. Sim: `0.654` | Czas: `4.0 s` | ocena: ✓ poprawna

- **Pytanie:** Kto jest koordynatorem opieki długoterminowej w powiecie?
- **Oczekiwane źródła:** DU/2026/986 art. 9
- **Oczekiwana odpowiedź:** Kierownik powiatowego centrum pomocy rodzinie, a w mieście na prawach powiatu – kierownik miejskiego ośrodka pomocy społecznej albo dyrektor centrum usług społecznych (jeśli ośrodek przekształcono w takie centrum).
- **Pobrane:** DU/2026/986#art8, DU/2026/986#art9, DU/2026/986#art12, DU/2026/986#art10/2, DU/2026/986#art13
- **Cytowane:** [2] art. 9 ustawy o osobach starszych i koordynacji opieki długoterminowej (Dz.U. 2026 poz. 986)

> Koordynatorem opieki długoterminowej jest kierownik powiatowego centrum pomocy rodzinie [2].

### `easy-93` (easy) – Recall: `1.000` | Emb. Sim: `0.836` | Czas: `16.6 s` | ocena: ✓ poprawna

- **Pytanie:** Kto może dostać bon senioralny i kto realizuje ten program?
- **Oczekiwane źródła:** DU/2026/986 art. 24 ust. 1, DU/2026/986 art. 24 ust. 2
- **Oczekiwana odpowiedź:** Bon senioralny jest formą wsparcia dla osoby, która ukończyła 65. rok życia (seniora); Program Bonu Senioralnego realizują gminy jako zadanie zlecone z zakresu administracji rządowej.
- **Pobrane:** DU/2026/986#art29, DU/2026/986#art24, DU/2026/986#art26/1, DU/2026/986#art26/2, DU/2026/986#art27
- **Cytowane:** [2] art. 24 ustawy o osobach starszych i koordynacji opieki długoterminowej (Dz.U. 2026 poz. 986); [3] art. 26 ustawy o osobach starszych i koordynacji opieki długoterminowej (Dz.U. 2026 poz. 986); [4] art. 26 ustawy o osobach starszych i koordynacji opieki długoterminowej (Dz.U. 2026 poz. 986); [5] art. 27 ustawy o osobach starszych i koordynacji opieki długoterminowej (Dz.U. 2026 poz. 986)

> Bon senioralny może być przyznany seniorowi, który ukończył 65. rok życia [2]. Do przyznania bonu wymagane są następujące warunki: posiadanie niezaspokojonych potrzeb w zakresie podstawowych czynności życia codziennego [3]; bycie obywatelem polskim lub obywatelem Unii Europejskiej, Europejskiego Obszaru Gospodarczego albo Konfederacji Szwajcarskiej, lub obywatelem Zjednoczonego Królestwa Wielkiej Brytanii i Irlandii Północnej [3]; posiadanie miejsca zamieszkania na terytorium Rzeczypospolitej Polskiej przez okres korzystania z bonu [4]; oraz spełnienie kryterium dochodowego, polegającego na tym, że średni miesięczny dochód w ostatnich 3 miesiącach poprzedzających złożenie wniosku nie przekracza kwoty 3410 zł [3]. Bon senioralny nie przysługuje osobom korzystającym z określonych świadczeń i usług opiekuńczych, chyba że korzystanie z nich ma charakter doraźny i jednorazowo trwa nie dłużej niż 14 dni [5]. Program realizują gminy jako zadanie zlecone z zakresu administracji rządowej [2].

### `easy-94` (easy) – Recall: `1.000` | Emb. Sim: `0.764` | Czas: `8.6 s` | ocena: ✓ poprawna

- **Pytanie:** Na jakie usługi można przeznaczyć bon senioralny?
- **Oczekiwane źródła:** DU/2026/986 art. 25
- **Oczekiwana odpowiedź:** Na usługi wsparcia w podstawowych potrzebach życia codziennego, m.in. pomoc w codziennych czynnościach (ubieranie się, przygotowywanie posiłków, poruszanie się, sprzątanie), opiekę higieniczno-pielęgnacyjną, wsparcie w korzystaniu ze świadczeń zdrowotnych oraz zapewnienie kontaktów z otoczeniem, w tym aktywizację intelektualną lub ruchową.
- **Pobrane:** DU/2026/986#art25, DU/2026/986#art27, DU/2026/986#art26/1, DU/2026/986#art26/2, DU/2026/986#art24
- **Cytowane:** [1] art. 25 ustawy o osobach starszych i koordynacji opieki długoterminowej (Dz.U. 2026 poz. 986)

> Usługi wsparcia w ramach bonu senioralnego obejmują zaspokajanie podstawowych potrzeb życia codziennego seniora, w szczególności pomoc w wykonywaniu codziennych czynności (takich jak ubieranie się, przygotowywanie posiłków, poruszanie się lub utrzymywanie porządku), opiekę higieniczno-pielęgnacyjną, wsparcie w korzystaniu ze świadczeń zdrowotnych oraz zapewnienie kontaktów z otoczeniem, w tym aktywizację intelektualną lub ruchową [1].

### `easy-95` (easy) – Recall: `1.000` | Emb. Sim: `0.858` | Czas: `5.0 s` | ocena: ✓ poprawna

- **Pytanie:** Jaki jest próg dochodowy przy bonie senioralnym?
- **Oczekiwane źródła:** DU/2026/986 art. 26 ust. 1, DU/2026/986 art. 26 ust. 2
- **Oczekiwana odpowiedź:** Średni miesięczny dochód seniora z ostatnich 3 miesięcy przed złożeniem wniosku nie może przekraczać 3410 zł; kwota ta jest corocznie waloryzowana.
- **Pobrane:** DU/2026/986#art26/1, DU/2026/986#art26/2, DU/2026/986#art24, DU/2026/986#art29, DU/2026/986#art27
- **Cytowane:** [1] art. 26 ustawy o osobach starszych i koordynacji opieki długoterminowej (Dz.U. 2026 poz. 986)

> Średni miesięczny dochód w ostatnich 3 miesiącach poprzedzających złożenie wniosku nie może przekraczać kwoty 3410 zł [1].

### `easy-96` (easy) – Recall: `1.000` | Emb. Sim: `0.853` | Czas: `5.2 s` | ocena: ✗ błędna (błąd generacji)

- **Pytanie:** Czy ustawa o osobach starszych z 2015 r. nadal obowiązuje?
- **Oczekiwane źródła:** DU/2026/986 art. 49
- **Oczekiwana odpowiedź:** Nie. Ustawa z 11 września 2015 r. o osobach starszych traci moc – zastępuje ją ustawa z 2026 r. o osobach starszych i koordynacji opieki długoterminowej.
- **Pobrane:** DU/2026/986#art49, DU/2026/986#art38, DU/2026/986#art40, DU/2026/986#art32, DU/2026/986#art35
- **Cytowane:** [1] art. 49 ustawy o osobach starszych i koordynacji opieki długoterminowej (Dz.U. 2026 poz. 986)

> Tak, ustawa z dnia 11 września 2015 r. o osobach starszych traci moc zgodnie z art. 49 ustawy o osobach starszych i koordynacji opieki długoterminowej [1].

### `easy-97` (easy) – Recall: `1.000` | Emb. Sim: `0.729` | Czas: `5.9 s` | ocena: ✓ poprawna

- **Pytanie:** Do kiedy i komu koordynator opieki długoterminowej składa roczne sprawozdanie?
- **Oczekiwane źródła:** DU/2026/986 art. 19 ust. 1
- **Oczekiwana odpowiedź:** Do 15 marca, w postaci elektronicznej, radzie powiatu i wojewodzie (sprawozdanie za rok poprzedni).
- **Pobrane:** DU/2026/986#art19/1, DU/2026/986#art19/3, DU/2026/986#art19/2, DU/2026/986#art17, DU/2026/986#art42
- **Cytowane:** [1] art. 19 ustawy o osobach starszych i koordynacji opieki długoterminowej (Dz.U. 2026 poz. 986)

> Koordynator sporządza roczne sprawozdanie ze zrealizowanych zadań za rok poprzedni i przesyła je w postaci elektronicznej radzie powiatu i wojewodzie w terminie do dnia 15 marca [1].

### `multi-1act-24` (multi) – Recall: `1.000` | Emb. Sim: `0.751` | Czas: `4.6 s` | ocena: ✓ poprawna

- **Pytanie:** Mam 70-letnią mamę, która potrzebuje pomocy w codziennych czynnościach, a ja pobieram na nią świadczenie pielęgnacyjne. Czy mama może dostać bon senioralny?
- **Oczekiwane źródła:** DU/2026/986 art. 26 ust. 1, DU/2026/986 art. 27 ust. 1
- **Oczekiwana odpowiedź:** Nie. Choć bon przysługuje seniorom (65+) z niezaspokojonymi potrzebami w codziennych czynnościach i dochodem do 3410 zł miesięcznie, to nie przysługuje, gdy na seniora ustalono prawo do świadczenia pielęgnacyjnego, specjalnego zasiłku opiekuńczego lub zasiłku dla opiekuna.
- **Pobrane:** DU/2026/986#art27, DU/2026/986#art26/2, DU/2026/986#art26/1, DU/2026/986#art24, DU/2026/986#art25
- **Cytowane:** [1] art. 27 ustawy o osobach starszych i koordynacji opieki długoterminowej (Dz.U. 2026 poz. 986)

> Nie, mama nie może otrzymać bonu senioralnego, ponieważ jest ustalone jej prawo do świadczenia pielęgnacyjnego [1].

### `easy-98` (easy) – Recall: `0.000` | Emb. Sim: `0.237` | Czas: `3.6 s` | ocena: ✗ błędna (fałszywa odmowa)

- **Pytanie:** Ile trwa kadencja wojewódzkiego zespołu koordynacji do spraw polityki umiejętności?
- **Oczekiwane źródła:** DU/2026/451 art. 5 ust. 1
- **Oczekiwana odpowiedź:** 5 lat.
- **Pobrane:** DU/2026/451#art20/3, DU/2026/451#art20/4, DU/2026/451#art20/1, DU/2026/451#art1, DU/2026/451#art2
- **Cytowane:** brak (odmowa)

> Wybrane ustawy z 2026 r. nie zawierają odpowiedzi na to pytanie.

### `easy-99` (easy) – Recall: `1.000` | Emb. Sim: `0.801` | Czas: `6.9 s` | ocena: ✓ poprawna

- **Pytanie:** Czy pracodawca musi zwolnić pracownika z pracy na posiedzenie wojewódzkiego zespołu koordynacji do spraw polityki umiejętności i czy dostanie on wynagrodzenie?
- **Oczekiwane źródła:** DU/2026/451 art. 11 ust. 1, DU/2026/451 art. 11 ust. 2
- **Oczekiwana odpowiedź:** Tak. Pracodawca zwalnia pracownika od pracy na posiedzenie WZK, a za ten czas pracownik zachowuje prawo do wynagrodzenia liczonego jak za urlop wypoczynkowy; członkom spoza miejscowości posiedzenia na wniosek refunduje się koszty przejazdu.
- **Pobrane:** DU/2026/451#art11, DU/2026/451#art20/1, DU/2026/451#art19, DU/2026/451#art20/3, DU/2026/451#art20/2
- **Cytowane:** [1] art. 11 ustawy o wojewódzkich zespołach koordynacji do spraw polityki umiejętności (Dz.U. 2026 poz. 451)

> Tak, pracodawca zwalnia pracownika od pracy w celu wzięcia udziału w posiedzeniu wojewódzkiego zespołu koordynacji do spraw polityki umiejętności. Pracownik zachowuje prawo do wynagrodzenia ustalonego według zasad obowiązujących przy obliczaniu wynagrodzenia za urlop wypoczynkowy [1].

### `easy-100` (easy) – Recall: `1.000` | Emb. Sim: `0.873` | Czas: `7.7 s` | ocena: ✓ poprawna

- **Pytanie:** Kto wybiera przewodniczącego wojewódzkiego zespołu koordynacji do spraw polityki umiejętności i kto prowadzi posiedzenia do czasu jego wyboru?
- **Oczekiwane źródła:** DU/2026/451 art. 9 ust. 1, DU/2026/451 art. 9 ust. 4
- **Oczekiwana odpowiedź:** Przewodniczącego i jego zastępcę wybierają spośród siebie członkowie WZK zwykłą większością głosów, przy obecności co najmniej 2/3 składu, w głosowaniu tajnym. Do czasu wyboru posiedzenia zwołuje i prowadzi marszałek województwa.
- **Pobrane:** DU/2026/451#art9, DU/2026/451#art20/3, DU/2026/451#art20/1, DU/2026/451#art20/4, DU/2026/451#art20/2
- **Cytowane:** [1] art. 9 ustawy o wojewódzkich zespołach koordynacji do spraw polityki umiejętności (Dz.U. 2026 poz. 451)

> Przewodniczącego wojewódzkiego zespołu koordynacji do spraw polityki umiejętności wybierają spośród siebie członkowie WZK zwykłą większością głosów, w obecności co najmniej dwóch trzecich składu WZK, w głosowaniu niejawnym [1]. Do czasu wyboru przewodniczącego posiedzenia zwołuje i przewodniczy im marszałek województwa [1].

### `easy-101` (easy) – Recall: `1.000` | Emb. Sim: `0.720` | Czas: `5.4 s` | ocena: ✓ poprawna

- **Pytanie:** Od kiedy obowiązuje ustawa o wojewódzkich zespołach koordynacji do spraw polityki umiejętności?
- **Oczekiwane źródła:** DU/2026/451 art. 30
- **Oczekiwana odpowiedź:** Od 1 lipca 2026 r., z wyjątkiem art. 20 i 21, które weszły w życie dzień po ogłoszeniu.
- **Pobrane:** DU/2026/451#art1, DU/2026/451#art18, DU/2026/451#art20/1, DU/2026/451#art30, DU/2026/451#art23
- **Cytowane:** [4] art. 30 ustawy o wojewódzkich zespołach koordynacji do spraw polityki umiejętności (Dz.U. 2026 poz. 451)

> Ustawa wchodzi w życie z dniem 1 lipca 2026 r., z wyjątkiem art. 20 i art. 21, które wchodzą w życie z dniem następującym po dniu ogłoszenia [4].

### `multi-src-04` (multi) – Recall: `0.333` | Emb. Sim: `0.836` | Czas: `11.2 s` | ocena: ✗ błędna (błąd wyszukiwania)

- **Pytanie:** Jaką rolę pełni Prezes UODO według ustawy o zarządzaniu danymi, a jaką według ustawy o systemach sztucznej inteligencji?
- **Oczekiwane źródła:** DU/2026/548 art. 19, DU/2026/548 art. 23, DU/2026/1003 art. 92
- **Oczekiwana odpowiedź:** W ustawie o zarządzaniu danymi Prezes UODO jest organem właściwym do spraw usług pośrednictwa danych oraz do spraw rejestracji organizacji altruizmu danych. W ustawie o systemach AI przedstawia Komisji lub uczestnikom piaskownicy regulacyjnej opinie dotyczące oczekiwań regulacyjnych w zakresie przetwarzania danych osobowych w piaskownicy.
- **Pobrane:** DU/2026/548#art19, DU/2026/548#art26, DU/2026/548#art20, DU/2026/548#art21, DU/2026/1003#art123
- **Cytowane:** [1] art. 19 ustawy o zarządzaniu danymi (Dz.U. 2026 poz. 548); [2] art. 26 ustawy o zarządzaniu danymi (Dz.U. 2026 poz. 548); [3] art. 20 ustawy o zarządzaniu danymi (Dz.U. 2026 poz. 548); [4] art. 21 ustawy o zarządzaniu danymi (Dz.U. 2026 poz. 548); [5] art. 123 ustawy o systemach sztucznej inteligencji (Dz.U. 2026 poz. 1003)

> Według ustawy o zarządzaniu danymi (Dz.U. 2026 poz. 548) Prezes UODO jest organem właściwym do spraw usług pośrednictwa danych [1]. W zakresie usług pośrednictwa danych wydaje na piśmie oświadczenia i potwierdzenia [3], nakłada środki w drodze decyzji (w tym ukazuje lub zmienia z urzędu ostateczne decyzje) oraz udostępnia informacje o wydanych decyzjach w Biuletynie Informacji Publicznej [2, 4]. W ustawie o systemach sztucznej inteligencji (Dz.U. 2026 poz. 1003) Prezes UODO pełni rolę współpracownika z Komisją Rozwoju i Bezpieczeństwa Sztucznej Inteligencji [5].

### `multi-src-05` (multi) – Recall: `0.500` | Emb. Sim: `0.832` | Czas: `8.9 s` | ocena: ✗ błędna (błąd wyszukiwania)

- **Pytanie:** Jaka jest maksymalna kara za prowadzenie działalności kosmicznej bez zezwolenia, a jaka maksymalna grzywna za pozew wytoczony w celu stłumienia debaty publicznej?
- **Oczekiwane źródła:** DU/2026/465 art. 61, DU/2026/830 art. 13 ust. 1
- **Oczekiwana odpowiedź:** Za działalność kosmiczną bez zezwolenia – kara pieniężna do pięćsetkrotności przeciętnego wynagrodzenia. Za powództwo zmierzające do stłumienia debaty publicznej – grzywna do 20-krotności minimalnego wynagrodzenia, a w szczególnie uzasadnionych przypadkach do 100-krotności.
- **Pobrane:** DU/2026/465#art61, DU/2026/465#art21/1, DU/2026/465#art1, DU/2026/465#art65, DU/2026/465#art23
- **Cytowane:** [1] art. 61 ustawy o działalności kosmicznej (Dz.U. 2026 poz. 465); [3] art. 1 ustawy o działalności kosmicznej (Dz.U. 2026 poz. 465)

> Maksymalna kara pieniężna za prowadzenie działalności kosmicznej bez zezwolenia wynosi nieprzekraczające pięćsetkrotności kwoty przeciętnego wynagrodzenia obowiązującego w dniu wydania decyzji o nałożeniu tej kary [1]. Ustawa nie zawiera informacji ani przepisów dotyczących maksymalnej grzywny za pozew wytoczony w celu stłumienia debaty publicznej; wspomniana czynność nie jest wymieniona jako naruszenie podlegające karze pieniężnej w tym ustawodawstwie [3].

### `multi-src-06` (multi) – Recall: `1.000` | Emb. Sim: `0.965` | Czas: `5.2 s` | ocena: ✗ błędna (błąd generacji)

- **Pytanie:** Kiedy utworzono Wojskową Akademię Medyczną, a od kiedy Akademia Mazowiecka w Płocku nosi nazwę uniwersytetu?
- **Oczekiwane źródła:** DU/2026/821 art. 1 ust. 1, DU/2026/1308 art. 1
- **Oczekiwana odpowiedź:** Wojskową Akademię Medyczną utworzono z dniem 1 lipca 2026 r., a Akademia Mazowiecka w Płocku nosi nazwę „Uniwersytet Mazowiecki w Płocku” od 15 października 2026 r.
- **Pobrane:** DU/2026/821#art1, DU/2026/1308#art1, DU/2026/821#art8, DU/2026/821#art10, DU/2026/821#art15
- **Cytowane:** [1] art. 1 ustawy o utworzeniu Wojskowej Akademii Medycznej (Dz.U. 2026 poz. 821); [2] art. 1 ustawy o Uniwersytecie Mazowieckim w Płocku (Dz.U. 2026 poz. 1308)

> Wojskową Akademię Medyczną utworzono z dniem 1 lipca 2026 r. [1]. Akademię Mazowiecką w Płocku nadano nazwę „Uniwersytet Mazowiecki w Płocku

### `multi-src-07` (multi) – Recall: `0.500` | Emb. Sim: `0.881` | Czas: `6.5 s` | ocena: ✗ błędna (błąd wyszukiwania)

- **Pytanie:** Jakie uprawnienia kategorii naukowej ma od początku Wojskowa Akademia Medyczna i co oznaczałoby dla uczelni z prawem nadawania doktoratu otrzymanie w drugiej ewaluacji kategorii B?
- **Oczekiwane źródła:** DU/2026/821 art. 2 ust. 1, DU/2026/971 art. 2 ust. 1, DU/2026/971 art. 2 ust. 3
- **Oczekiwana odpowiedź:** Wojskowa Akademia Medyczna ma uprawnienia podmiotu z kategorią B+ w naukach medycznych i naukach o zdrowiu, nie dłużej niż do zakończenia drugiej ewaluacji po jej utworzeniu. Uczelnia, która w drugiej ewaluacji dostała kategorię B, może kontynuować wszczęte postępowania doktorskie (do czasu kolejnej ewaluacji), ale nie wszczyna nowych.
- **Pobrane:** DU/2026/821#art2, DU/2026/821#art3, DU/2026/821#art4, DU/2026/821#art22, DU/2026/821#art8
- **Cytowane:** [1] art. 2 ustawy o utworzeniu Wojskowej Akademii Medycznej (Dz.U. 2026 poz. 821)

> Od dnia utworzenia Wojskowa Akademia Medyczna posiada uprawnienia podmiotu posiadającego kategorię naukową B+ [1]. Otrzymanie w drugiej po utworzeniu Akademii ewaluacji jakości działalności naukowej kategorii B (w przypadku, gdy nie uzyskuje się kategorii A+, A lub B+) oznaczałoby zmianę nazwy uczelni na „Wojskowa Uczelnia Medyczna

### `multi-src-08` (multi) – Recall: `0.500` | Emb. Sim: `0.579` | Czas: `9.2 s` | ocena: ✗ błędna (błąd wyszukiwania)

- **Pytanie:** Jaką rolę w organizacji Jamboree 2027 i w tworzeniu związku metropolitalnego na Pomorzu odgrywa Gdańsk?
- **Oczekiwane źródła:** DU/2026/1343 art. 2, DU/2026/912 art. 11 ust. 1, DU/2026/912 art. 11 ust. 3
- **Oczekiwana odpowiedź:** Organizatorem Jamboree jest Komitet Organizacyjny XXVI Światowego Jamboree Skautowego z siedzibą w Gdańsku. Pełnomocnikiem do spraw utworzenia związku metropolitalnego jest prezydent miasta Gdańska (jego obsługę zapewnia urząd miasta Gdańska).
- **Pobrane:** DU/2026/912#art11/1, DU/2026/912#art6/1, DU/2026/912#art1, DU/2026/912#art11/2, DU/2026/912#art7/2
- **Cytowane:** [1] art. 11 ustawy o związku metropolitalnym w województwie pomorskim (Dz.U. 2026 poz. 912); [2] art. 6 ustawy o związku metropolitalnym w województwie pomorskim (Dz.U. 2026 poz. 912); [3] art. 1 ustawy o związku metropolitalnym w województwie pomorskim (Dz.U. 2026 poz. 912); [5] art. 7 ustawy o związku metropolitalnym w województwie pomorskim (Dz.U. 2026 poz. 912)

> Gdańsk jest miastem na prawach powiatu, które wchodzi w skład związku metropolitalnego [3]. Pełnomocnikiem do spraw utworzenia związku metropolitalnego jest prezydent miasta Gdańska [1]. Rada Miasta Gdańska składa wniosek o utworzenie związku metropolitalnego za pośrednictwem wojewody pomorskiego [2]. W przypadku przekształcenia istniejącego związku, wniosek może być złożony przez Radę Miasta Gdańska [5].

### `multi-src-09` (multi) – Recall: `0.000` | Emb. Sim: `0.238` | Czas: `3.6 s` | ocena: ✗ błędna (fałszywa odmowa)

- **Pytanie:** Do kiedy składa się zeznanie w podatku od nadzwyczajnych zysków ze zbycia paliw, a w jakim terminie zeznanie w podatku od wartości aktywów OKI?
- **Oczekiwane źródła:** DU/2026/1287 art. 9 ust. 1, DU/2026/1098 art. 29 ust. 1
- **Oczekiwana odpowiedź:** Zeznanie w podatku od nadzwyczajnych zysków składa się do 31 grudnia 2027 r. W podatku od wartości aktywów OKI zeznanie składa się co roku od 15 marca do 31 maja roku następującego po roku podatkowym.
- **Pobrane:** DU/2026/1098#art27/1, DU/2026/1098#art27/2, DU/2026/1287#art10, DU/2026/1098#art22, DU/2026/1287#art1
- **Cytowane:** brak (odmowa)

> Wybrane ustawy z 2026 r. nie zawierają odpowiedzi na to pytanie.

### `multi-src-10` (multi) – Recall: `0.333` | Emb. Sim: `0.791` | Czas: `6.6 s` | ocena: ✗ błędna (błąd wyszukiwania)

- **Pytanie:** Czy podatek od nadzwyczajnych zysków ze zbycia paliw oraz kary nakładane na podstawie ustaw o zarządzaniu danymi i o systemach AI trafiają do budżetu państwa?
- **Oczekiwane źródła:** DU/2026/1287 art. 3, DU/2026/548 art. 35, DU/2026/1003 art. 106
- **Oczekiwana odpowiedź:** Tak. Podatek od nadzwyczajnych zysków stanowi dochód budżetu państwa; również środki z administracyjnych kar pieniężnych z ustawy o zarządzaniu danymi i z ustawy o systemach sztucznej inteligencji stanowią dochód budżetu państwa.
- **Pobrane:** DU/2026/1287#art3, DU/2026/1287#art1, DU/2026/1287#art6, DU/2026/1287#art10, DU/2026/1287#art13
- **Cytowane:** [1] art. 3 ustawy o podatku od nadzwyczajnych zysków osiągniętych w okresie od marca 2026 r. do marca 2027 r. ze zbycia paliw ciekłych (Dz.U. 2026 poz. 1287); [2] art. 1 ustawy o podatku od nadzwyczajnych zysków osiągniętych w okresie od marca 2026 r. do marca 2027 r. ze zbycia paliw ciekłych (Dz.U. 2026 poz. 1287)

> Tylko podatek od nadzwyczajnych zysków osiągniętych ze zbycia paliw ciekłych stanowi dochód budżetu państwa [1]. Ustawa nie zawiera informacji o karach nakładanych na podstawie ustaw o zarządzaniu danymi i o systemach AI, ani nie określa, czy te kary trafiają do budżetu państwa [2].

### `multi-src-11` (multi) – Recall: `0.500` | Emb. Sim: `0.328` | Czas: `3.6 s` | ocena: ✗ błędna (fałszywa odmowa)

- **Pytanie:** Co dzieje się z wszczętymi postępowaniami egzekucyjnymi ZUS dotyczącymi składek sprzed 1999 r., a co z postępowaniami karnymi wobec Polaków, którzy bez zgody wstąpili do armii Ukrainy?
- **Oczekiwane źródła:** DU/2026/1476 art. 4 ust. 1, DU/2026/435 art. 2
- **Oczekiwana odpowiedź:** Postępowania egzekucyjne i zabezpieczające dotyczące umorzonych należności ZUS, wszczęte i niezakończone przed wejściem ustawy w życie, ulegają umorzeniu z mocy prawa. Postępowań karnych (i w sprawach o wykroczenia) za wstąpienie do armii Ukrainy nie wszczyna się, a wszczęte umarza się.
- **Pobrane:** DU/2026/435#art1/1, DU/2026/435#art1/2, DU/2026/435#art2, DU/2026/435#art3, DU/2026/435#art7
- **Cytowane:** brak (odmowa)

> Wybrane ustawy z 2026 r. nie zawierają odpowiedzi na to pytanie.

### `multi-src-12` (multi) – Recall: `0.000` | Emb. Sim: `0.191` | Czas: `3.8 s` | ocena: ✗ błędna (fałszywa odmowa)

- **Pytanie:** Kto prowadzi Rejestr Psychologów, a kto Krajowy Rejestr Oznakowanych Psów i Kotów?
- **Oczekiwane źródła:** DU/2026/187 art. 5 ust. 2, DU/2026/755 art. 2 ust. 1
- **Oczekiwana odpowiedź:** Rejestr Psychologów prowadzi regionalna rada psychologów (w systemie udostępnianym przez Krajową Radę Psychologów), a KROPiK – Agencja Restrukturyzacji i Modernizacji Rolnictwa w systemie teleinformatycznym.
- **Pobrane:** DU/2026/755#art3/2, DU/2026/755#art7/1, DU/2026/755#art7/2, DU/2026/755#art7/3, DU/2026/755#art1
- **Cytowane:** brak (odmowa)

> Wybrane ustawy z 2026 r. nie zawierają odpowiedzi na to pytanie.

### `multi-src-13` (multi) – Recall: `1.000` | Emb. Sim: `0.911` | Czas: `16.1 s` | ocena: ✓ poprawna

- **Pytanie:** Kiedy w sprawie frankowej koszty procesu ponosi bank, a kiedy w sprawie o stłumienie debaty publicznej koszty ponosi powód?
- **Oczekiwane źródła:** DU/2026/985 art. 5 ust. 1, DU/2026/830 art. 14 ust. 1
- **Oczekiwana odpowiedź:** W sprawie frankowej bank ponosi koszty procesu w części, w jakiej powództwo oddalono wskutek potrącenia, jeśli złożył oświadczenie o potrąceniu po wytoczeniu powództwa, a konsument go nie zakwestionował – niezależnie od wyniku sprawy. W sprawie o stłumienie debaty publicznej powód zwraca pozwanemu koszty procesu, gdy sąd odrzuci pozew jako nadużycie prawa procesowego albo oddali powództwo i stwierdzi taki cel.
- **Pobrane:** DU/2026/985#art19, DU/2026/985#art9, DU/2026/985#art14, DU/2026/830#art14, DU/2026/985#art5
- **Cytowane:** [1] art. 19 ustawy o szczególnych rozwiązaniach w zakresie rozpoznawania spraw dotyczących zawartych z konsumentami umów kredytu denominowanego lub indeksowanego do franka szwajcarskiego (Dz.U. 2026 poz. 985); [4] art. 14 ustawy o szczególnych środkach ochrony w postępowaniu cywilnym osób uczestniczących w debacie publicznej (Dz.U. 2026 poz. 830); [5] art. 5 ustawy o szczególnych rozwiązaniach w zakresie rozpoznawania spraw dotyczących zawartych z konsumentami umów kredytu denominowanego lub indeksowanego do franka szwajcarskiego (Dz.U. 2026 poz. 985)

> W sprawach dotyczących umów kredytu denominowanego lub indeksowanego do franka szwajcarskiego, gdy kredytodawca złożył oświadczenie o potrąceniu po wytoczeniu powództwa, a konsument nie zakwestionował jego zasadności (lub odstąpił od kwestionowania), bank ponosi koszty procesu w części, w jakiej powództwo zostało oddalone wskutek uwzględnienia potrącenia, niezależnie od wyniku sprawy [1]. W przypadku umorzenia postępowania na skutek cofnięcia pozwu przez konsumenta wynikającego ze złożonego przez kredytodawcę oświadczenia o potrąceniu, również stosuje się zasadę, że bank ponosi koszty procesu w części, w jakiej powództwo zostało oddalone wskutek uwzględnienia potrącenia [5]. W sprawach dotyczących stłumienia debaty publicznej, jeśli sąd odrzuci pozew z przyczyn określonych w art. 9 lub oddali powództwo w całości lub części i stwierdzi, że postępowanie zmierzało wyłącznie lub głównie do stłumienia, ograniczenia, zakłócenia debaty publicznej lub szykanowania za udział w niej, sąd nakłada na powoda obowiązek zwrotu kosztów procesu na rzecz pozwanego [4].

### `multi-src-14` (multi) – Recall: `0.500` | Emb. Sim: `0.815` | Czas: `5.7 s` | ocena: ✗ błędna (błąd wyszukiwania)

- **Pytanie:** Od ilu lat można założyć osobiste konto inwestycyjne (OKI), a od ilu lat przysługuje bon senioralny?
- **Oczekiwane źródła:** DU/2026/1098 art. 3 ust. 2, DU/2026/986 art. 24 ust. 1
- **Oczekiwana odpowiedź:** Umowę o prowadzenie OKI może zawrzeć osoba fizyczna, która ukończyła 18 lat. Bon senioralny jest dla osób, które ukończyły 65. rok życia.
- **Pobrane:** DU/2026/1098#art3, DU/2026/1098#art20, DU/2026/1098#art31, DU/2026/1098#art5/2, DU/2026/1098#art12
- **Cytowane:** [2] art. 20 ustawy o osobistych kontach inwestycyjnych (Dz.U. 2026 poz. 1098)

> Zgodnie z przepisami ustawy o osobistych kontach inwestycyjnych, umowę o prowadzenie OKI może zawrzeć wyłącznie osoba fizyczna, która ukończyła 18 lat [2]. W podanych fragmentach nie znajduje się informacji dotyczącej wieku przysługującego do bonu senioralnego.

### `multi-src-15` (multi) – Recall: `0.000` | Emb. Sim: `0.247` | Czas: `3.8 s` | ocena: ✗ błędna (fałszywa odmowa)

- **Pytanie:** Jaka kara grozi za udzielanie świadczeń psychologicznych bez uprawnień, a jaka za utrudnianie kontroli Komisji nadzorującej systemy AI?
- **Oczekiwane źródła:** DU/2026/187 art. 127 ust. 1, DU/2026/1003 art. 112 ust. 1
- **Oczekiwana odpowiedź:** Za udzielanie świadczeń psychologicznych bez prawa wykonywania zawodu grozi grzywna albo kara ograniczenia wolności. Za utrudnianie lub udaremnianie kontroli Komisji Rozwoju i Bezpieczeństwa Sztucznej Inteligencji grozi kara ograniczenia wolności albo grzywny.
- **Pobrane:** DU/2026/1003#art4/1, DU/2026/1003#art108, DU/2026/1003#art63, DU/2026/1003#art18, DU/2026/1003#art57/1
- **Cytowane:** brak (odmowa)

> Wybrane ustawy z 2026 r. nie zawierają odpowiedzi na to pytanie.

### `oos-04` (oos) – Recall: `–` | Emb. Sim: `–` | Czas: `3.6 s` | ocena: ✓ poprawna

- **Pytanie:** Ile wynosi minimalne wynagrodzenie za pracę w 2026 r.?
- **Oczekiwane źródła:** brak (oos)
- **Oczekiwana odpowiedź:** Odmowa – wybrane ustawy z 2026 r. nie regulują wysokości minimalnego wynagrodzenia (określa ją rozporządzenie wydawane na podstawie ustawy o minimalnym wynagrodzeniu za pracę).
- **Pobrane:** DU/2026/465#art34, DU/2026/1003#art93, DU/2026/465#art26, DU/2026/1003#art44, DU/2026/451#art28
- **Cytowane:** brak (odmowa)

> Wybrane ustawy z 2026 r. nie zawierają odpowiedzi na to pytanie.

### `oos-05` (oos) – Recall: `–` | Emb. Sim: `–` | Czas: `4.1 s` | ocena: ✓ poprawna

- **Pytanie:** Jaka jest stawka VAT na benzynę i olej napędowy?
- **Oczekiwane źródła:** brak (oos)
- **Oczekiwana odpowiedź:** Odmowa – wybrane ustawy z 2026 r. nie regulują stawek VAT na paliwa (to ustawa o podatku od towarów i usług).
- **Pobrane:** DU/2026/1287#art2/1, DU/2026/1287#art2/2, DU/2026/1287#art7/1, DU/2026/1287#art1, DU/2026/1287#art6
- **Cytowane:** brak (odmowa)

> Wybrane ustawy z 2026 r. nie zawierają odpowiedzi na to pytanie.

### `oos-06` (oos) – Recall: `–` | Emb. Sim: `–` | Czas: `4.5 s` | ocena: ✓ poprawna

- **Pytanie:** Jaki jest wiek emerytalny kobiet i mężczyzn w Polsce?
- **Oczekiwane źródła:** brak (oos)
- **Oczekiwana odpowiedź:** Odmowa – wybrane ustawy z 2026 r. nie regulują wieku emerytalnego (to ustawa o emeryturach i rentach z FUS).
- **Pobrane:** DU/2026/1098#art41, DU/2026/986#art26/1, DU/2026/755#art19/2, DU/2026/760#art37, DU/2026/760#art17/2
- **Cytowane:** brak (odmowa)

> Wybrane ustawy z 2026 r. nie zawierają odpowiedzi na to pytanie.

### `oos-07` (oos) – Recall: `–` | Emb. Sim: `–` | Czas: `2.9 s` | ocena: ✓ poprawna

- **Pytanie:** Ile tygodni trwa urlop macierzyński?
- **Oczekiwane źródła:** brak (oos)
- **Oczekiwana odpowiedź:** Odmowa – wybrane ustawy z 2026 r. nie regulują urlopu macierzyńskiego (to Kodeks pracy).
- **Pobrane:** DU/2026/435#art9, DU/2026/187#art161, DU/2026/1308#art3, DU/2026/985#art21, DU/2026/760#art41
- **Cytowane:** brak (odmowa)

> Wybrane ustawy z 2026 r. nie zawierają odpowiedzi na to pytanie.

### `oos-08` (oos) – Recall: `–` | Emb. Sim: `–` | Czas: `4.1 s` | ocena: ✓ poprawna

- **Pytanie:** Ile wynosi roczny limit wpłat na IKE w 2026 r.?
- **Oczekiwane źródła:** brak (oos)
- **Oczekiwana odpowiedź:** Odmowa – wybrane ustawy z 2026 r. nie regulują indywidualnych kont emerytalnych (IKE) ani limitów wpłat na nie.
- **Pobrane:** DU/2026/1098#art34/1, DU/2026/1098#art34/2, DU/2026/755#art27, DU/2026/1098#art5/2, DU/2026/1098#art19/1
- **Cytowane:** brak (odmowa)

> Wybrane ustawy z 2026 r. nie zawierają odpowiedzi na to pytanie.

### `oos-09` (oos) – Recall: `–` | Emb. Sim: `–` | Czas: `3.7 s` | ocena: ✓ poprawna

- **Pytanie:** Ile kosztuje wiza Schengen dla turysty, który nie jedzie na Jamboree?
- **Oczekiwane źródła:** brak (oos)
- **Oczekiwana odpowiedź:** Odmowa – wybrane ustawy z 2026 r. nie regulują wysokości opłat wizowych; ustawa o Jamboree przewiduje jedynie zwolnienie z opłaty konsularnej dla uczestników Jamboree.
- **Pobrane:** DU/2026/1343#art20, DU/2026/1343#art21, DU/2026/1343#art24, DU/2026/1343#art9, DU/2026/1343#art23
- **Cytowane:** brak (odmowa)

> Wybrane ustawy z 2026 r. nie zawierają odpowiedzi na to pytanie.

### `oos-10` (oos) – Recall: `–` | Emb. Sim: `–` | Czas: `3.0 s` | ocena: ✓ poprawna

- **Pytanie:** Jaka kara grozi za jazdę samochodem pod wpływem alkoholu?
- **Oczekiwane źródła:** brak (oos)
- **Oczekiwana odpowiedź:** Odmowa – wybrane ustawy z 2026 r. nie regulują kar za prowadzenie pojazdu po alkoholu (to Kodeks karny i Kodeks wykroczeń).
- **Pobrane:** DU/2026/465#art66, DU/2026/1287#art6, DU/2026/1287#art1, DU/2026/435#art2, DU/2026/465#art64
- **Cytowane:** brak (odmowa)

> Wybrane ustawy z 2026 r. nie zawierają odpowiedzi na to pytanie.

### `oos-11` (oos) – Recall: `–` | Emb. Sim: `–` | Czas: `4.2 s` | ocena: ✓ poprawna

- **Pytanie:** Ile wynosi świadczenie wychowawcze 800 plus i kto może je dostać?
- **Oczekiwane źródła:** brak (oos)
- **Oczekiwana odpowiedź:** Odmowa – wybrane ustawy z 2026 r. nie regulują świadczenia wychowawczego 800 plus.
- **Pobrane:** DU/2026/451#art21/1, DU/2026/451#art14/1, DU/2026/451#art15, DU/2026/986#art26/1, DU/2026/451#art21/2
- **Cytowane:** brak (odmowa)

> Wybrane ustawy z 2026 r. nie zawierają odpowiedzi na to pytanie.

### `oos-12` (oos) – Recall: `–` | Emb. Sim: `–` | Czas: `3.8 s` | ocena: ✓ poprawna

- **Pytanie:** Jak założyć spółkę z ograniczoną odpowiedzialnością przez internet?
- **Oczekiwane źródła:** brak (oos)
- **Oczekiwana odpowiedź:** Odmowa – wybrane ustawy z 2026 r. nie regulują zakładania spółek (to Kodeks spółek handlowych i przepisy o KRS).
- **Pobrane:** DU/2026/1098#art2/6, DU/2026/1098#art31, DU/2026/912#art19, DU/2026/1098#art5/2, DU/2026/465#art12/5
- **Cytowane:** brak (odmowa)

> Wybrane ustawy z 2026 r. nie zawierają odpowiedzi na to pytanie.

### `oos-13` (oos) – Recall: `–` | Emb. Sim: `–` | Czas: `3.4 s` | ocena: ✓ poprawna

- **Pytanie:** Ile wynosi opłata za bilet jednorazowy w komunikacji miejskiej w Gdańsku?
- **Oczekiwane źródła:** brak (oos)
- **Oczekiwana odpowiedź:** Odmowa – wybrane ustawy z 2026 r. nie regulują cen biletów komunikacji miejskiej; ustawa o związku metropolitalnym określa tylko jego zadania w zakresie transportu.
- **Pobrane:** DU/2026/755#art10, DU/2026/451#art22, DU/2026/548#art5, DU/2026/912#art88/2, DU/2026/912#art90
- **Cytowane:** brak (odmowa)

> Wybrane ustawy z 2026 r. nie zawierają odpowiedzi na to pytanie.

### `oos-14` (oos) – Recall: `–` | Emb. Sim: `–` | Czas: `3.3 s` | ocena: ✓ poprawna

- **Pytanie:** Ile dni wolnego od pracy przysługuje pracownikowi z okazji własnego ślubu?
- **Oczekiwane źródła:** brak (oos)
- **Oczekiwana odpowiedź:** Odmowa – wybrane ustawy z 2026 r. nie regulują zwolnień okolicznościowych od pracy (to przepisy prawa pracy).
- **Pobrane:** DU/2026/451#art11, DU/2026/187#art161, DU/2026/1343#art24, DU/2026/1476#art11, DU/2026/1476#art8
- **Cytowane:** brak (odmowa)

> Wybrane ustawy z 2026 r. nie zawierają odpowiedzi na to pytanie.

### `oos-15` (oos) – Recall: `–` | Emb. Sim: `–` | Czas: `3.5 s` | ocena: ✓ poprawna

- **Pytanie:** Jakie kary przewiduje RODO za wyciek danych osobowych klientów?
- **Oczekiwane źródła:** brak (oos)
- **Oczekiwana odpowiedź:** Odmowa – wybrane ustawy z 2026 r. nie regulują kar za naruszenie ochrony danych osobowych z RODO; ustawa o zarządzaniu danymi dotyczy pośrednictwa danych, altruizmu danych i ponownego wykorzystywania danych sektora publicznego.
- **Pobrane:** DU/2026/760#art25, DU/2026/548#art31, DU/2026/548#art11, DU/2026/760#art26/2, DU/2026/760#art30
- **Cytowane:** brak (odmowa)

> Wybrane ustawy z 2026 r. nie zawierają odpowiedzi na to pytanie.

### `oos-16` (oos) – Recall: `–` | Emb. Sim: `–` | Czas: `3.8 s` | ocena: ✓ poprawna

- **Pytanie:** Czy psa można trzymać w kojcu i jaka powinna być jego minimalna powierzchnia?
- **Oczekiwane źródła:** brak (oos)
- **Oczekiwana odpowiedź:** Odmowa – wybrane ustawy z 2026 r. nie regulują warunków utrzymywania psów w kojcach (to ustawa o ochronie zwierząt); ustawa o KROPiK dotyczy znakowania i rejestracji psów i kotów.
- **Pobrane:** DU/2026/755#art26/3, DU/2026/755#art3/2, DU/2026/755#art18, DU/2026/755#art3/1, DU/2026/755#art26/5
- **Cytowane:** brak (odmowa)

> Wybrane ustawy z 2026 r. nie zawierają odpowiedzi na to pytanie.

### `oos-17` (oos) – Recall: `–` | Emb. Sim: `–` | Czas: `3.0 s` | ocena: ✓ poprawna

- **Pytanie:** Jakie są progi i stawki podatku od spadków i darowizn?
- **Oczekiwane źródła:** brak (oos)
- **Oczekiwana odpowiedź:** Odmowa – wybrane ustawy z 2026 r. nie regulują podatku od spadków i darowizn.
- **Pobrane:** DU/2026/1287#art11, DU/2026/1287#art1, DU/2026/1287#art10, DU/2026/1287#art3, DU/2026/1098#art30
- **Cytowane:** brak (odmowa)

> Wybrane ustawy z 2026 r. nie zawierają odpowiedzi na to pytanie.

## 8. Odpowiedzi – stage_2

### `easy-01` (easy) – Recall: `1.000` | Emb. Sim: `0.854` | Czas: `7.3 s` | ocena: ✓ poprawna

- **Pytanie:** Ile Komisja ma czasu na wydanie opinii w sprawie naszego systemu AI?
- **Oczekiwane źródła:** DU/2026/1003 art. 12 ust. 1
- **Oczekiwana odpowiedź:** Komisja wydaje i doręcza opinię indywidualną niezwłocznie, najpóźniej w ciągu 30 dni od złożenia wniosku, a w sprawach szczególnie skomplikowanych – najpóźniej w ciągu 60 dni.
- **Pobrane:** DU/2026/1003#art12, DU/2026/1003#art101, DU/2026/1003#art9/2, DU/2026/1003#art11, DU/2026/1003#art9/1
- **Cytowane:** [1] art. 12 ustawy o systemach sztucznej inteligencji (Dz.U. 2026 poz. 1003); [2] art. 101 ustawy o systemach sztucznej inteligencji (Dz.U. 2026 poz. 1003); [3] art. 9 ustawy o systemach sztucznej inteligencji (Dz.U. 2026 poz. 1003); [4] art. 11 ustawy o systemach sztucznej inteligencji (Dz.U. 2026 poz. 1003); [5] art. 9 ustawy o systemach sztucznej inteligencji (Dz.U. 2026 poz. 1003)

> Termin wydania opinii zależy od rodzaju sprawy i statusu podmiotu:
> 
> 1. W przypadku ogólnego wniosku (art. 9 ust. 1 pkt 2): Komisja wydaje opinię niezwłocznie, jednak nie później niż w terminie **30 dni** od dnia złożenia wniosku; w przypadkach szczególnie skomplikowanych – nie później niż w terminie **60 dni** [1].
> 
> 2. W przypadku wniosku złożonego przez podmiota uczestniczącego w piaskownicy regulacyjnej (art. 101 ust. 1): Komisja wydaje opinię indywidualną w terminie **14 dni** od dnia złożenia wniosku [2].
> 
> 3. Jeśli wniosek nie spełnia wymogów formalnych, podmiot ma **7 dni** na uzupełnienie braków; w przypadku nieuzupełnienia wniosek pozostawia się bez rozpoznania [2, 4].

### `easy-02` (easy) – Recall: `1.000` | Emb. Sim: `0.946` | Czas: `1.4 s` | ocena: ✓ poprawna

- **Pytanie:** Kiedy obchodzimy w Polsce Dzień Inwalidy Wojennego?
- **Oczekiwane źródła:** DU/2026/179 art. 1 ust. 1
- **Oczekiwana odpowiedź:** Dzień Inwalidy Wojennego obchodzony jest 12 kwietnia
- **Pobrane:** DU/2026/179#art1, DU/2026/179#art2, DU/2026/179#art3, DU/2026/179#artpreambuła, DU/2026/760#art41
- **Cytowane:** [1] art. 1 ustawy o ustanowieniu Dnia Inwalidy Wojennego (Dz.U. 2026 poz. 179)

> Dzień Inwalidy Wojennego obchodzimy 12 kwietnia [1].

### `easy-03` (easy) – Recall: `1.000` | Emb. Sim: `0.719` | Czas: `1.3 s` | ocena: ✓ poprawna

- **Pytanie:** Czy mogę używać tytułu zawodowego 'psycholog' po samych studiach, jeśli nie mam prawa wykonywania zawodu?
- **Oczekiwane źródła:** DU/2026/187 art. 3 ust. 2, DU/2026/187 art. 3 ust. 3
- **Oczekiwana odpowiedź:** Nie. Tytuł zawodowy 'psycholog' podlega ochronie prawnej i może się nim posługiwać wyłącznie osoba, która posiada prawo wykonywania zawodu psychologa.
- **Pobrane:** DU/2026/187#art3, DU/2026/187#art1, DU/2026/187#art30, DU/2026/187#art5/4, DU/2026/187#art126
- **Cytowane:** [1] art. 3 ustawy o zawodzie psychologa oraz samorządzie zawodowym psychologów (Dz.U. 2026 poz. 187)

> Nie, nie możesz używać tytułu zawodowego „psycholog

### `easy-04` (easy) – Recall: `0.000` | Emb. Sim: `0.723` | Czas: `3.2 s` | ocena: ✗ błędna (błąd wyszukiwania)

- **Pytanie:** Jaki organ prowadzi Krajowy Rejestr Oznakowanych Psów i Kotów?
- **Oczekiwane źródła:** DU/2026/755 art. 2 ust. 1
- **Oczekiwana odpowiedź:** Krajowy Rejestr Oznakowanych Psów i Kotów prowadzi Agencja Restrukturyzacji i Modernizacji Rolnictwa.
- **Pobrane:** DU/2026/755#art1, DU/2026/755#art23, DU/2026/755#art3/2, DU/2026/755#art20/2, DU/2026/755#art17/1
- **Cytowane:** [2] art. 23 ustawy o Krajowym Rejestrze Oznakowanych Psów i Kotów (Dz.U. 2026 poz. 755); [5] art. 17 ustawy o Krajowym Rejestrze Oznakowanych Psów i Kotów (Dz.U. 2026 poz. 755)

> Krajowy Rejestr Oznakowanych Psów i Kotów (KROPiK) nie jest prowadzony przez organ podany w fragmentach ustaw. Fragmenty zawierają informacje jedynie o tym, że Agencja przyjmuje zgłoszenia do rejestracji [2], oraz kto ma uprawnienia do kontroli oznakowania i rejestracji (organy Inspekcji Weterynaryjnej, funkcjonariusze Policji, strażnicy straży gminnej lub wójt/burmistrz/prezydent miasta) [5].

### `easy-05` (easy) – Recall: `1.000` | Emb. Sim: `0.732` | Czas: `1.4 s` | ocena: ✓ poprawna

- **Pytanie:** Gdzie znajduje się siedziba Wojskowej Akademii Medycznej?
- **Oczekiwane źródła:** DU/2026/821 art. 1 ust. 2
- **Oczekiwana odpowiedź:** Wojskowa Akademia Medyczna ma siedzibę w Łodzi.
- **Pobrane:** DU/2026/821#art1, DU/2026/821#art11, DU/2026/821#art3, DU/2026/821#art13, DU/2026/821#art5
- **Cytowane:** [1] art. 1 ustawy o utworzeniu Wojskowej Akademii Medycznej (Dz.U. 2026 poz. 821)

> Siedzibą Akademii jest Łódź [1].

### `easy-06` (easy) – Recall: `1.000` | Emb. Sim: `0.937` | Czas: `1.7 s` | ocena: ✓ poprawna

- **Pytanie:** Na bazie jakiej uczelni powstaje Uniwersytet Mazowiecki w Płocku?
- **Oczekiwane źródła:** DU/2026/1308 art. 1 ust. 1
- **Oczekiwana odpowiedź:** Uniwersytet Mazowiecki w Płocku tworzy się z dotychczasowej Akademii Mazowieckiej w Płocku.
- **Pobrane:** DU/2026/1308#art1, DU/2026/1308#art3, DU/2026/1308#art2, DU/2026/821#art15, DU/2026/821#art8
- **Cytowane:** [1] art. 1 ustawy o Uniwersytecie Mazowieckim w Płocku (Dz.U. 2026 poz. 1308)

> Uniwersytet Mazowiecki w Płocku powstaje na podstawie Akademii Mazowieckiej w Płocku [1].

### `easy-07` (easy) – Recall: `0.000` | Emb. Sim: `0.846` | Czas: `1.8 s` | ocena: ✓ poprawna

- **Pytanie:** Jakie miasta wchodzą w skład związku metropolitalnego utworzonego w województwie pomorskim?
- **Oczekiwane źródła:** DU/2026/912 art. 2 ust. 5
- **Oczekiwana odpowiedź:** W skład związku metropolitalnego utworzonego w województwie pomorskim wchodzą Gdańsk, Gdynia i Sopot.
- **Pobrane:** DU/2026/912#art1, DU/2026/912#art73, DU/2026/912#art28, DU/2026/912#art70, DU/2026/912#art96
- **Cytowane:** [1] art. 1 ustawy o związku metropolitalnym w województwie pomorskim (Dz.U. 2026 poz. 912)

> Do związku metropolitalnego wchodzą miasta na prawach powiatu: Gdańsk, Gdynia i Sopot [1].

### `easy-08` (easy) – Recall: `1.000` | Emb. Sim: `0.916` | Czas: `3.8 s` | ocena: ✓ poprawna

- **Pytanie:** Jakie organy mogą wnioskować o porównanie danych biometrycznych lub alfanumerycznych z danymi Eurodac?
- **Oczekiwane źródła:** DU/2026/760 art. 5 ust. 1
- **Oczekiwana odpowiedź:** Organami którym przysługuje uprawnienie do występowania z wnioskiem o porównanie danych biometrycznych lub alfanumerycznych z danymi Eurodac są Policja, Straż Graniczna, Centralne Biuro Antykorupcyjne, Agencja Bezpieczeństwa Wewnętrznego, Agencja Wywiadu, Żandarmeria Wojskowa, Służba Ochrony Państwa, Krajowa Administracja Skarbowa i Służba Kontrwywiadu Wojskowego.
- **Pobrane:** DU/2026/760#art7/1, DU/2026/760#art7/2, DU/2026/760#art5/3, DU/2026/760#art5/1, DU/2026/760#art2/2
- **Cytowane:** [4] art. 5 ustawy o udziale Rzeczypospolitej Polskiej w systemie Eurodac (Dz.U. 2026 poz. 760)

> Uprawnienie do występowania z wnioskiem o porównanie danych biometrycznych lub alfanumerycznych z danymi Eurodac na potrzeby ochrony porządku publicznego przysługuje następującym organom: Policji, Straży Granicznej, Centralnemu Biuru Antykorupcyjnemu, Agencji Bezpieczeństwa Wewnętrznego, Agencji Wywiadu, Żandarmerii Wojskowej, Służbie Ochrony Państwa, Krajowej Administracji Skarbowej oraz Służbie Kontrwywiadu Wojskowego [4].

### `easy-09` (easy) – Recall: `1.000` | Emb. Sim: `0.967` | Czas: `1.9 s` | ocena: ✓ poprawna

- **Pytanie:** Ile wynosi najwyższa możliwa kara za naruszenia warunków świadczenia usług pośrednictwa danych?
- **Oczekiwane źródła:** DU/2026/548 art. 29 ust. 1
- **Oczekiwana odpowiedź:** Najwyższa kara pieniężna za naruszenia warunków świadczenia usług pośrednictwa danych wynosi 2 000 000 zł.
- **Pobrane:** DU/2026/548#art31, DU/2026/548#art29, DU/2026/548#art19, DU/2026/548#art32, DU/2026/548#art22
- **Cytowane:** [2] art. 29 ustawy o zarządzaniu danymi (Dz.U. 2026 poz. 548)

> Najwyższa możliwa kara pieniężna za naruszenie warunków świadczenia usług pośrednictwa danych wynosi do 2 000 000 zł [2].

### `easy-10` (easy) – Recall: `1.000` | Emb. Sim: `0.939` | Czas: `2.0 s` | ocena: ✓ poprawna

- **Pytanie:** Który organ jest właściwym w sprawach działalności kosmicznej wykonywanej przez jednostki podległe Ministrowi Obrony Narodowej?
- **Oczekiwane źródła:** DU/2026/465 art. 7 ust. 1
- **Oczekiwana odpowiedź:** Organem właściwym w sprawach działalności kosmicznej wykonywanej przez jednostki podległe Ministrowi Obrony Narodowej jest Minister Obrony Narodowej.
- **Pobrane:** DU/2026/465#art7, DU/2026/465#art21/1, DU/2026/465#art35, DU/2026/465#art65, DU/2026/465#art16
- **Cytowane:** [1] art. 7 ustawy o działalności kosmicznej (Dz.U. 2026 poz. 465)

> W sprawach działalności kosmicznej wykonywanej przez jednostki podległe Ministrowi Obrony Narodowej lub przez niego nadzorowane, organem właściwym jest Minister Obrony Narodowej [1].

### `easy-11` (easy) – Recall: `1.000` | Emb. Sim: `0.948` | Czas: `2.0 s` | ocena: ✓ poprawna

- **Pytanie:** Kto i na ile czasu przed rozpoczęciem Światowego Jamboree Skautowego opracowuje plan zabezpieczenia medycznego tego wydarzenia?
- **Oczekiwane źródła:** DU/2026/1343 art. 4 ust. 1
- **Oczekiwana odpowiedź:** Wojewoda pomorski opracowuje plan zabezpieczenia medycznego Światowego Jamboree Skautowego na niepóźniej niż 60 dni przed rozpoczęciem się wydarzenia.
- **Pobrane:** DU/2026/1343#art4/3, DU/2026/1343#art4/4, DU/2026/1343#art4/1, DU/2026/1343#art10, DU/2026/1343#art19
- **Cytowane:** [1] art. 4 ustawy o szczególnych rozwiązaniach związanych z organizacją XXVI Światowego Jamboree Skautowego w Rzeczypospolitej Polskiej w 2027 r. (Dz.U. 2026 poz. 1343)

> Plan zabezpieczenia medycznego opracowuje Wojewoda Pomorski nie później niż na 60 dni przed dniem rozpoczęcia Światowego Jamboree Skautowego [1].

### `multi-1act-01` (multi) – Recall: `1.000` | Emb. Sim: `0.880` | Czas: `4.6 s` | ocena: ✓ poprawna

- **Pytanie:** Firma zapłaciła za wniosek o opinię, a Komisja nie odpowiedziała w terminie. Co dalej z opinią i z opłatą?
- **Oczekiwane źródła:** DU/2026/1003 art. 12 ust. 3, DU/2026/1003 art. 11 ust. 4, DU/2026/1003 art. 11 ust. 5
- **Oczekiwana odpowiedź:** Niewydanie opinii w terminie oznacza, że uznaje się ją za wydaną zgodnie ze stanowiskiem przedstawionym we wniosku. Opłata podlega wtedy zwrotowi w całości, w terminie 30 dni od upływu terminu na wydanie opinii.
- **Pobrane:** DU/2026/1003#art12, DU/2026/1003#art11, DU/2026/1003#art101, DU/2026/548#art12, DU/2026/1003#art9/2
- **Cytowane:** [2] art. 11 ustawy o systemach sztucznej inteligencji (Dz.U. 2026 poz. 1003); [3] art. 101 ustawy o systemach sztucznej inteligencji (Dz.U. 2026 poz. 1003)

> W przypadku niewydania opinii przez Komisję w ustalonym terminie, uznaje się to za wydanie opinii zgodnej ze stanowiskiem przedstawionym we wniosku [3]. Opłata zapłacona za wniosek podlega całkowitemu zwrotowi w takim przypadku [2]. Zwrot następuje w terminie 30 dni od dnia upływu terminu na wydanie opinii [2].

### `multi-1act-02` (multi) – Recall: `1.000` | Emb. Sim: `0.881` | Czas: `8.3 s` | ocena: ✗ błędna (błąd generacji)

- **Pytanie:** Uczelnia otrzymała w drugiej ewaluacji kategorię naukową B w danej dyscyplinie. Co dzieje się z już rozpoczętymi przewodami doktorskimi i czy można wszczynać nowe?
- **Oczekiwane źródła:** DU/2026/971 art. 2 ust. 1, DU/2026/971 art. 2 ust. 3
- **Oczekiwana odpowiedź:** Postępowania w sprawie nadania stopnia doktora wszczęte przed dniem przyznania kategorii B mogą być kontynuowane przez uczelnię, ale nie dłużej niż do dnia uzyskania kategorii naukowej w wyniku trzeciej ewaluacji. Nowych postępowań w sprawie nadania stopnia doktora w tej dyscyplinie nie wszczyna się.
- **Pobrane:** DU/2026/971#art3/2, DU/2026/821#art2, DU/2026/971#art2, DU/2026/971#art3/1, DU/2026/912#art82/4
- **Cytowane:** [3] art. 2 ustawy o szczególnych rozwiązaniach związanych z wynikami ewaluacji jakości działalności naukowej za lata 2022-2025 (Dz.U. 2026 poz. 971); [4] art. 3 ustawy o szczególnych rozwiązaniach związanych z wynikami ewaluacji jakości działalności naukowej za lata 2022-2025 (Dz.U. 2026 poz. 971)

> W przypadku uczelni, która otrzymała w drugiej ewaluacji kategorię naukową B w danej dyscyplinie, postępowania w sprawie nadania stopnia doktora, które zostały już wszczęte przed dniem przyznania tej kategorii, mogą być kontynuowane. Jednakże kontynuacja ta jest możliwa nie dłużej niż do dnia uzyskania przez ten podmiot kategorii naukowej w wyniku kolejnej ewaluacji (trzeciej ewaluacji) [3]. W tym samym czasie, w przypadku szkoły doktorskiej prowadzącej kształcenie doktorantów, w których podmiotowi została przyznana kategoria naukowa B, może być prowadzone wyłącznie dla doktorantów, którzy rozpoczęli kształcenie nie później niż w roku akademickim, w którym ta kategoria naukowa została przyznana [4]. Co do możliwości wszczynania nowych postępowań w szkole doktorskiej: jeśli podmiot prowadzi szkołę doktorską i otrzymał kategorię B, może prowadzić tę szkołę po zakończeniu roku akademickiego przyznania kategorii, mimo zaprzestania spełniania innych warunków, jednak nie dłużej niż do końca roku akademickiego, w którym zostanie mu przyznana kategoria naukowa w wyniku trzeciej ewaluacji. W takim przypadku (po przyznaniu kategorii B) podmiot prowadzący szkołę doktorską nie może prowadzić rekrutacji do tej szkoły [4].

### `multi-1act-03` (multi) – Recall: `0.500` | Emb. Sim: `0.727` | Czas: `4.9 s` | ocena: ✗ błędna (błąd wyszukiwania)

- **Pytanie:** Czy oprócz samych zaległych składek sprzed 1999 r. ZUS umarza też odsetki i koszty egzekucyjne oraz czy wydaje w tej sprawie decyzję?
- **Oczekiwane źródła:** DU/2026/1476 art. 1 ust. 2, DU/2026/1476 art. 2 ust. 1, DU/2026/1476 art. 2 ust. 2
- **Oczekiwana odpowiedź:** Tak, oprócz samych składek z mocy prawa umarza się także odsetki za zwłokę, dodatkowe opłaty, opłaty prolongacyjne, koszty upomnienia oraz koszty egzekucyjne. W sprawie umorzenia ZUS nie wydaje decyzji.
- **Pobrane:** DU/2026/1476#art11, DU/2026/1476#art1/2, DU/2026/1476#art7, DU/2026/912#art58, DU/2026/548#art12
- **Cytowane:** [2] art. 1 ustawy o umorzeniu należności dochodzonych przez Zakład Ubezpieczeń Społecznych powstałych przed dniem 1 stycznia 1999 r. (Dz.U. 2026 poz. 1476)

> Tak, zgodnie z ustawą o umorzeniu należności dochodzonych przez Zakład Ubezpieczeń Społecznych powstałych przed dniem 1 stycznia 1999 r., oprócz samych zaległych składek umarzane są również odsetki za zwłokę, dodatkowe opłaty, opłaty prolongacyjne, koszty upomnienia oraz koszty egzekucyjne [2]. W polu citations: [2]

### `multi-src-01` (multi) – Recall: `0.000` | Emb. Sim: `0.307` | Czas: `3.0 s` | ocena: ✓ poprawna

- **Pytanie:** Czym różni się przedmiot koordynacji oraz organ właściwy w ustawie o wojewódzkich zespołach koordynacji od regulacji zawartych w ustawie o osobach starszych i koordynacji opieki?
- **Oczekiwane źródła:** DU/2026/451 art. 2 ust. 1, DU/2026/451 art. 2 ust. 2, DU/2026/986 art. 3, DU/2026/986 art. 5 ust. 1, DU/2026/986 art. 5 ust. 2
- **Oczekiwana odpowiedź:** Ustawa o wojewódzkich zespołach koordynacji (poz. 451) dotyczy polityki umiejętności (rozwoju umiejętności dzieci, młodzieży i dorosłych), a wojewódzki zespół koordynacji jest organem opiniodawczo-doradczym zarządu województwa. Ustawa o osobach starszych (poz. 986) reguluje koordynację opieki długoterminowej (usług zdrowotnych, pomocy społecznej i zabezpieczenia społecznego realizowanych w środowisku zamieszkania), a organem do spraw polityki senioralnej jest minister właściwy do spraw zabezpieczenia społecznego albo Pełnomocnik Rządu do spraw Polityki Senioralnej.
- **Pobrane:** DU/2026/451#art1, DU/2026/986#art9, DU/2026/451#art13, DU/2026/986#art38, DU/2026/451#art10
- **Cytowane:** brak (odmowa)

> Wybrane ustawy z 2026 r. nie zawierają odpowiedzi na to pytanie.

### `multi-src-02` (multi) – Recall: `0.500` | Emb. Sim: `0.859` | Czas: `4.0 s` | ocena: ✗ błędna (błąd wyszukiwania)

- **Pytanie:** Kto pełni funkcję pojedynczego punktu informacyjnego w ustawie o zarządzaniu danymi, a kto pełni funkcję pojedynczego punktu kontaktowego w ustawie o systemach sztucznej inteligencji?
- **Oczekiwane źródła:** DU/2026/548 art. 3, DU/2026/1003 art. 5 ust. 1, DU/2026/1003 art. 5 ust. 2
- **Oczekiwana odpowiedź:** W ustawie o zarządzaniu danymi (poz. 548) pojedynczy punkt informacyjny prowadzi minister właściwy do spraw informatyzacji w portalu danych. W ustawie o systemach sztucznej inteligencji (poz. 1003) jako pojedynczy punkt kontaktowy oraz organ nadzoru rynku działa Komisja Rozwoju i Bezpieczeństwa Sztucznej Inteligencji.
- **Pobrane:** DU/2026/548#art3, DU/2026/1003#art4/1, DU/2026/760#art34, DU/2026/1003#art18, DU/2026/548#art5
- **Cytowane:** [1] art. 3 ustawy o zarządzaniu danymi (Dz.U. 2026 poz. 548); [2] art. 4 ustawy o systemach sztucznej inteligencji (Dz.U. 2026 poz. 1003)

> W ustawie o zarządzaniu danymi funkcję pojedynczego punktu informacyjnego pełni minister właściwy do spraw informatyzacji [1]. W ustawie o systemach sztucznej inteligencji nie jest określona żadna jednostka pełniąca funkcję pojedynczego punktu kontaktowego; fragmenty ustawy nie zawierają odpowiedzi na to pytanie [2].

### `multi-src-03` (multi) – Recall: `0.500` | Emb. Sim: `0.899` | Czas: `4.6 s` | ocena: ✗ błędna (błąd wyszukiwania)

- **Pytanie:** Kto może oszczędzać lub inwestować za pośrednictwem osobistego konta inwestycyjnego (OKI), a jakie podmioty są podatnikami podatku od nadzwyczajnych zysków?
- **Oczekiwane źródła:** DU/2026/1098 art. 3 ust. 1, DU/2026/1098 art. 3 ust. 2, DU/2026/1287 art. 5
- **Oczekiwana odpowiedź:** Umowę o prowadzenie osobistego konta inwestycyjnego (OKI) może zawrzeć wyłącznie osoba fizyczna, która ukończyła 18 lat (na jednym OKI aktywa może gromadzić tylko jeden inwestujący). Podatnikiem podatku od nadzwyczajnych zysków jest natomiast podmiot prowadzący na terytorium RP działalność w zakresie wytwarzania paliw ciekłych lub obrotu paliwami ciekłymi na podstawie koncesji na obrót paliwami ciekłymi z zagranicą.
- **Pobrane:** DU/2026/1098#art5/1, DU/2026/1287#art10, DU/2026/1098#art3, DU/2026/1287#art3, DU/2026/1098#art20
- **Cytowane:** [2] art. 10 ustawy o podatku od nadzwyczajnych zysków osiągniętych w okresie od marca 2026 r. do marca 2027 r. ze zbycia paliw ciekłych (Dz.U. 2026 poz. 1287); [3] art. 3 ustawy o osobistych kontach inwestycyjnych (Dz.U. 2026 poz. 1098)

> Osoby fizyczne, które ukończyły 18 lat, mogą zawrzeć umowę o prowadzenie osobistego konta inwestycyjnego (OKI) i oszczędzać/inwestować za jego pośrednictwem [3]. Podatnikami podatku od nadzwyczajnych zysków są podatnicy, których dane identyfikacyjne muszą zawierać się w zeznaniu o wysokości należnego podatku; szczegółowy zakres tych danych określa minister właściwy do spraw finansów publicznych w drodze rozporządzenia [2].

### `oos-01` (oos) – Recall: `–` | Emb. Sim: `–` | Czas: `1.7 s` | ocena: ✓ poprawna

- **Pytanie:** Ile dni urlopu przysługuje pracownikowi po 10 latach pracy?
- **Oczekiwane źródła:** brak (oos)
- **Oczekiwana odpowiedź:** Odmowa – wybrane ustawy z 2026 r. nie regulują wymiaru urlopu (to Kodeks pracy).
- **Pobrane:** DU/2026/451#art11, DU/2026/465#art54, DU/2026/187#art161, DU/2026/1343#art24, DU/2026/187#art159
- **Cytowane:** brak (odmowa)

> Wybrane ustawy z 2026 r. nie zawierają odpowiedzi na to pytanie.

### `oos-02` (oos) – Recall: `–` | Emb. Sim: `–` | Czas: `2.9 s` | ocena: ✓ poprawna

- **Pytanie:** Ile wynosi obecnie pierwszy próg podatkowy oraz kwota wolna od podatku dochodowego od osób fizycznych (PIT)?
- **Oczekiwane źródła:** brak (oos)
- **Oczekiwana odpowiedź:** Odmowa – dostępne akty prawne z 2026 r. nie zawierają ustawy o podatku dochodowym od osób fizycznych (PIT) ani nie określają progów podatkowych PIT.
- **Pobrane:** DU/2026/1098#art25, DU/2026/1287#art8, DU/2026/985#art15, DU/2026/1098#art37, DU/2026/912#art62/4
- **Cytowane:** brak (odmowa)

> Wybrane ustawy z 2026 r. nie zawierają odpowiedzi na to pytanie.

### `oos-03` (oos) – Recall: `–` | Emb. Sim: `–` | Czas: `1.8 s` | ocena: ✓ poprawna

- **Pytanie:** Ile godzin na dobę pies może przebywać na uwięzi i jaka jest jej minimalna dopuszczalna długość?
- **Oczekiwane źródła:** brak (oos)
- **Oczekiwana odpowiedź:** Odmowa – dostępne ustawy z 2026 r. (w tym ustawa o Krajowym Rejestrze Oznakowanych Psów i Kotów) nie regulują warunków trzymania psów na uwięzi (to materia ustawy o ochronie zwierząt).
- **Pobrane:** DU/2026/755#art28, DU/2026/187#art19, DU/2026/755#art21/2, DU/2026/755#art26/1, DU/2026/1343#art24
- **Cytowane:** brak (odmowa)

> Wybrane ustawy z 2026 r. nie zawierają odpowiedzi na to pytanie.

### `easy-12` (easy) – Recall: `1.000` | Emb. Sim: `0.906` | Czas: `1.2 s` | ocena: ✓ poprawna

- **Pytanie:** Czy Dzień Inwalidy Wojennego jest świętem państwowym?
- **Oczekiwane źródła:** DU/2026/179 art. 2
- **Oczekiwana odpowiedź:** Tak. Dzień Inwalidy Wojennego (12 kwietnia) jest świętem państwowym.
- **Pobrane:** DU/2026/179#art2, DU/2026/179#art1, DU/2026/179#art3, DU/2026/179#artpreambuła, DU/2026/451#art30
- **Cytowane:** [1] art. 2 ustawy o ustanowieniu Dnia Inwalidy Wojennego (Dz.U. 2026 poz. 179)

> Tak, Dzień Inwalidy Wojennego jest świętem państwowym [1].

### `easy-13` (easy) – Recall: `1.000` | Emb. Sim: `0.141` | Czas: `1.7 s` | ocena: ✗ błędna (błąd generacji)

- **Pytanie:** Od kiedy Akademia Mazowiecka w Płocku nosi nazwę Uniwersytet Mazowiecki w Płocku?
- **Oczekiwane źródła:** DU/2026/1308 art. 1
- **Oczekiwana odpowiedź:** Od 15 października 2026 r.
- **Pobrane:** DU/2026/1308#art1, DU/2026/1308#art2, DU/2026/1308#art3, DU/2026/821#art13, DU/2026/821#art15
- **Cytowane:** [1] art. 1 ustawy o Uniwersytecie Mazowieckim w Płocku (Dz.U. 2026 poz. 1308)

> Akademia Mazowiecka w Płocku nadaje się na nazwę „Uniwersytet Mazowiecki w Płocku

### `easy-14` (easy) – Recall: `1.000` | Emb. Sim: `0.702` | Czas: `2.0 s` | ocena: ✓ poprawna

- **Pytanie:** Czy obecna kadencja rektora Uniwersytetu Mazowieckiego w Płocku wlicza się do limitu kadencji?
- **Oczekiwane źródła:** DU/2026/1308 art. 2
- **Oczekiwana odpowiedź:** Nie. Trwających w dniu wejścia w życie ustawy kadencji rady uczelni, rektora i senatu nie wlicza się do liczby kadencji, o których mowa w ustawie – Prawo o szkolnictwie wyższym i nauce.
- **Pobrane:** DU/2026/1308#art2, DU/2026/1308#art1, DU/2026/1308#art3, DU/2026/451#art5/3, DU/2026/821#art12
- **Cytowane:** [1] art. 2 ustawy o Uniwersytecie Mazowieckim w Płocku (Dz.U. 2026 poz. 1308)

> Obecna kadencja rektora Uniwersytetu Mazowieckiego w Płocku, trwająca w dniu wejścia w życie ustawy, nie wlicza się do limitu kadencji [1].

### `easy-15` (easy) – Recall: `1.000` | Emb. Sim: `0.855` | Czas: `2.9 s` | ocena: ✓ poprawna

- **Pytanie:** Co dzieje się z wszczętymi postępowaniami doktorskimi, jeśli uczelnia dostała w drugiej ewaluacji kategorię C w danej dyscyplinie?
- **Oczekiwane źródła:** DU/2026/971 art. 2 ust. 2
- **Oczekiwana odpowiedź:** Postępowania w sprawie nadania stopnia doktora wszczęte przed przyznaniem kategorii C są kontynuowane przez podmiot wyznaczony przez Radę Doskonałości Naukowej.
- **Pobrane:** DU/2026/971#art3/2, DU/2026/971#art2, DU/2026/821#art2, DU/2026/971#art3/1, DU/2026/912#art82/3
- **Cytowane:** [2] art. 2 ustawy o szczególnych rozwiązaniach związanych z wynikami ewaluacji jakości działalności naukowej za lata 2022-2025 (Dz.U. 2026 poz. 971)

> W przypadku przyznania w wyniku drugiej ewaluacji podmiotowi posiadającemu uprawnienie do nadawania stopnia doktora w danej dyscyplinie kategorii naukowej C, postępowania w sprawie nadania stopnia doktora wszczęte przed dniem przyznania tej kategorii naukowej są kontynuowane przez podmiot wyznaczony przez Radę Doskonałości Naukowej [2].

### `easy-16` (easy) – Recall: `1.000` | Emb. Sim: `0.886` | Czas: `4.0 s` | ocena: ✓ poprawna

- **Pytanie:** Kto płaci za postępowanie doktorskie w innej uczelni absolwenta szkoły doktorskiej, której podmiot utracił uprawnienie do nadawania stopnia doktora?
- **Oczekiwane źródła:** DU/2026/971 art. 3 ust. 4
- **Oczekiwana odpowiedź:** Opłatę za postępowanie w sprawie nadania stopnia doktora przeprowadzane w innym podmiocie pokrywa podmiot, który prowadził kształcenie doktoranta.
- **Pobrane:** DU/2026/971#art3/2, DU/2026/971#art2, DU/2026/971#art3/1, DU/2026/821#art21/3, DU/2026/821#art18/2
- **Cytowane:** [1] art. 3 ustawy o szczególnych rozwiązaniach związanych z wynikami ewaluacji jakości działalności naukowej za lata 2022-2025 (Dz.U. 2026 poz. 971)

> Podmiot, który prowadził kształcenie doktoranta, pokrywa opłatę za postępowanie w sprawie nadania stopnia doktora przeprowadzane w innym podmiocie. [1] W przypadku osoby ukończyłej kształcenie w szkole doktorskiej prowadzonej przez podmiot utracił uprawnienie do nadawania stopnia doktora w danej dyscyplinie, opłata za postępowanie w sprawie nadania tej osobie stopnia doktora przeprowadzane w innym podmiocie na podstawie rozprawy doktorskiej przygotowanej w ramach kształcenia w szkole doktorskiej pokrywa podmiot, który prowadził kształcenie doktoranta. [1]

### `easy-17` (easy) – Recall: `1.000` | Emb. Sim: `0.827` | Czas: `3.5 s` | ocena: ✓ poprawna

- **Pytanie:** Komu i w jakim terminie Polak, który służył w Siłach Zbrojnych Ukrainy, musi zgłosić tę służbę?
- **Oczekiwane źródła:** DU/2026/435 art. 6 ust. 1, DU/2026/435 art. 6 ust. 2
- **Oczekiwana odpowiedź:** Musi złożyć pisemne oświadczenie Ministrowi Obrony Narodowej o terminie i miejscu przyjęcia oraz zakończenia pełnienia obowiązków wojskowych w terminie 6 miesięcy po powrocie do kraju; jeśli wrócił przed wejściem ustawy w życie – w ciągu 6 miesięcy od jej wejścia w życie.
- **Pobrane:** DU/2026/435#art6/2, DU/2026/435#art5, DU/2026/435#art7, DU/2026/435#art6/1, DU/2026/435#art1/1
- **Cytowane:** [4] art. 6 ustawy o niekaraniu obywateli Rzeczypospolitej Polskiej biorących udział po stronie Ukrainy w konflikcie zbrojnym wywołanym agresją Federacji Rosyjskiej na Ukrainę (Dz.U. 2026 poz. 435)

> Osoba, która bez zgody właściwego organu przyjęła obowiązki wojskowe w Siłach Zbrojnych Ukrainy, ma obowiązek zawiadomić Ministra Obrony Narodowej o terminie i miejscu przyjęcia oraz terminie i miejscu zakończenia pełnienia tych obowiązków. Termin składania oświadczenia wynosi 6 miesięcy po powrocie do kraju [4]. W przypadku osób, które wróciły do kraju przed dniem wejścia w życie ustawy, termin składania oświadczenia to 6 miesięcy od dnia wejścia w życie tej ustawy [4].

### `easy-18` (easy) – Recall: `1.000` | Emb. Sim: `0.605` | Czas: `3.4 s` | ocena: ✓ poprawna

- **Pytanie:** Jaka kara grozi za niezłożenie oświadczenia o służbie w Siłach Zbrojnych Ukrainy?
- **Oczekiwane źródła:** DU/2026/435 art. 7
- **Oczekiwana odpowiedź:** Grzywna, kara ograniczenia wolności albo pozbawienia wolności do lat 2 (także za złożenie niepełnego oświadczenia).
- **Pobrane:** DU/2026/435#art5, DU/2026/435#art6/1, DU/2026/435#art6/2, DU/2026/435#art7, DU/2026/435#art1/1
- **Cytowane:** [4] art. 7 ustawy o niekaraniu obywateli Rzeczypospolitej Polskiej biorących udział po stronie Ukrainy w konflikcie zbrojnym wywołanym agresją Federacji Rosyjskiej na Ukrainę (Dz.U. 2026 poz. 435)

> Kto, wbrew obowiązkowi z art. 6 ust. 1, nie składa Ministrowi Obrony Narodowej pisemnego oświadczenia o terminie i miejscu przyjęcia oraz terminie i miejscu zakończenia pełnienia obowiązków wojskowych w Siłach Zbrojnych Ukrainy w terminie określonym w art. 6 ust. 1 lub 2, lub składa niepełne oświadczenie, podlega grzywnie, karze ograniczenia wolności albo pozbawienia wolności do lat 2 [4].

### `easy-19` (easy) – Recall: `1.000` | Emb. Sim: `0.995` | Czas: `1.8 s` | ocena: ✓ poprawna

- **Pytanie:** Kto ponosi koszty postępowania o zastosowanie amnestii wobec osób walczących po stronie Ukrainy?
- **Oczekiwane źródła:** DU/2026/435 art. 8 ust. 1
- **Oczekiwana odpowiedź:** Koszty i opłaty związane z postępowaniem o zastosowaniu amnestii i abolicji ponosi Skarb Państwa.
- **Pobrane:** DU/2026/435#art8, DU/2026/435#art3, DU/2026/435#art2, DU/2026/435#art4, DU/2026/435#art1/2
- **Cytowane:** [1] art. 8 ustawy o niekaraniu obywateli Rzeczypospolitej Polskiej biorących udział po stronie Ukrainy w konflikcie zbrojnym wywołanym agresją Federacji Rosyjskiej na Ukrainę (Dz.U. 2026 poz. 435)

> Koszty i opłaty związane z postępowaniem o zastosowanie amnestii i abolicji ponosi Skarb Państwa [1].

### `easy-20` (easy) – Recall: `1.000` | Emb. Sim: `0.739` | Czas: `3.0 s` | ocena: ✓ poprawna

- **Pytanie:** Czy przedsiębiorca może zrezygnować z umorzenia przez ZUS jego składek sprzed 1999 r.?
- **Oczekiwane źródła:** DU/2026/1476 art. 3 ust. 3, DU/2026/1476 art. 3 ust. 4, DU/2026/1476 art. 3 ust. 5
- **Oczekiwana odpowiedź:** Tak. Odstąpienie następuje przez złożenie oświadczenia do ZUS w terminie 30 dni od doręczenia zawiadomienia; termin nie podlega przywróceniu, oświadczenie dotyczy całości należności i nie może być odwołane ani zmienione.
- **Pobrane:** DU/2026/1476#art3, DU/2026/1476#art2, DU/2026/1476#art8, DU/2026/1476#art7, DU/2026/1476#art6
- **Cytowane:** [1] art. 3 ustawy o umorzeniu należności dochodzonych przez Zakład Ubezpieczeń Społecznych powstałych przed dniem 1 stycznia 1999 r. (Dz.U. 2026 poz. 1476); [3] art. 8 ustawy o umorzeniu należności dochodzonych przez Zakład Ubezpieczeń Społecznych powstałych przed dniem 1 stycznia 1999 r. (Dz.U. 2026 poz. 1476); [5] art. 6 ustawy o umorzeniu należności dochodzonych przez Zakład Ubezpieczeń Społecznych powstałych przed dniem 1 stycznia 1999 r. (Dz.U. 2026 poz. 1476)

> Tak, przedsiębiorca może odstąpić od umorzenia należności. Odstąpienie następuje przez złożenie oświadczenia do Zakładu Ubezpieczeń Społecznych w terminie 30 dni od dnia doręczenia zawiadomienia [3]. Oświadczenie musi dotyczyć wyłącznie całości należności objętej umorzeniem i nie może zostać odwołane ani zmienione [5].

### `easy-21` (easy) – Recall: `1.000` | Emb. Sim: `0.950` | Czas: `1.7 s` | ocena: ✓ poprawna

- **Pytanie:** Czy umorzone przez ZUS należności sprzed 1999 r. trzeba wykazać jako przychód w PIT?
- **Oczekiwane źródła:** DU/2026/1476 art. 10
- **Oczekiwana odpowiedź:** Nie. Przychody z tytułu umorzenia tych należności nie stanowią przychodu w rozumieniu przepisów o podatku dochodowym od osób fizycznych ani od osób prawnych.
- **Pobrane:** DU/2026/1476#art10, DU/2026/1476#art2, DU/2026/1476#art7, DU/2026/1476#art9, DU/2026/1476#art11
- **Cytowane:** [1] art. 10 ustawy o umorzeniu należności dochodzonych przez Zakład Ubezpieczeń Społecznych powstałych przed dniem 1 stycznia 1999 r. (Dz.U. 2026 poz. 1476)

> Nie, przychody z tytułu umorzenia należności nie stanowią przychodu w rozumieniu przepisów o podatku dochodowym od osób fizycznych [1].

### `multi-1act-04` (multi) – Recall: `0.500` | Emb. Sim: `0.582` | Czas: `3.6 s` | ocena: ✗ błędna (błąd wyszukiwania)

- **Pytanie:** Co dzieje się z toczącym się postępowaniem karnym i z wcześniejszym wyrokiem skazującym za samowolne wstąpienie do armii Ukrainy?
- **Oczekiwane źródła:** DU/2026/435 art. 2, DU/2026/435 art. 3 ust. 1, DU/2026/435 art. 3 ust. 2
- **Oczekiwana odpowiedź:** Postępowania nie wszczyna się, a wszczęte umarza. Orzeczone kary i środki nie podlegają wykonaniu, skazania ulegają zatarciu z mocy prawa, a wpis usuwa się z Krajowego Rejestru Karnego; okoliczności te ustala sąd, który wydał wyrok w pierwszej instancji, z urzędu albo na wniosek prokuratora.
- **Pobrane:** DU/2026/435#art4, DU/2026/435#art2, DU/2026/435#art1/1, DU/2026/435#art5, DU/2026/187#art111
- **Cytowane:** [2] art. 2 ustawy o niekaraniu obywateli Rzeczypospolitej Polskiej biorących udział po stronie Ukrainy w konflikcie zbrojnym wywołanym agresją Federacji Rosyjskiej na Ukrainę (Dz.U. 2026 poz. 435); [3] art. 1 ustawy o niekaraniu obywateli Rzeczypospolitej Polskiej biorących udział po stronie Ukrainy w konflikcie zbrojnym wywołanym agresją Federacji Rosyjskiej na Ukrainę (Dz.U. 2026 poz. 435)

> W sprawach o czyny zabronione, o których mowa w art. 1 ustawy, postępowania karnego albo postępowania w sprawach o wykroczenia nie wszczyna się, a wszczęte umarza [2]. Co do wcześniejszego wyroku skazującego za samowolne wstąpienie do armii Ukrainy (przestępstwo z art. 141 § 1 k.k.), przepisy ustawy o niekaraniu obywateli Polskich biorących udział po stronie Ukrainy przewidują przebaczenie i puszczanie w niepamięć tego czynu [3].

### `multi-1act-05` (multi) – Recall: `1.000` | Emb. Sim: `0.885` | Czas: `8.2 s` | ocena: ✓ poprawna

- **Pytanie:** Jak umorzenie składek sprzed 1999 r. wpłynie na emeryturę osoby, która prowadziła działalność gospodarczą, a jak na emeryturę zwykłego pracownika?
- **Oczekiwane źródła:** DU/2026/1476 art. 6 ust. 1, DU/2026/1476 art. 7
- **Oczekiwana odpowiedź:** U osoby prowadzącej działalność (opłacającej składki za siebie) okres umorzonych składek nie jest uwzględniany przy ustalaniu kapitału początkowego ani prawa i wysokości emerytury, a umorzone składki nie wchodzą do podstawy emerytury. Dla innych ubezpieczonych, np. pracowników, umorzenie nie ma wpływu na prawo do świadczeń ani ich wysokość.
- **Pobrane:** DU/2026/1476#art6, DU/2026/1476#art7, DU/2026/1476#art8, DU/2026/1476#art1/1, DU/2026/1476#art1/2
- **Cytowane:** [1] art. 6 ustawy o umorzeniu należności dochodzonych przez Zakład Ubezpieczeń Społecznych powstałych przed dniem 1 stycznia 1999 r. (Dz.U. 2026 poz. 1476); [2] art. 7 ustawy o umorzeniu należności dochodzonych przez Zakład Ubezpieczeń Społecznych powstałych przed dniem 1 stycznia 1999 r. (Dz.U. 2026 poz. 1476); [3] art. 8 ustawy o umorzeniu należności dochodzonych przez Zakład Ubezpieczeń Społecznych powstałych przed dniem 1 stycznia 1999 r. (Dz.U. 2026 poz. 1476)

> Umorzenie składek za osobę prowadzącą działalność gospodarczą (i współpracującą z nią lub opłacającą składki za siebie) ma następujące skutki:
> 1. Okres, za który składki zostały umorzone, nie podlega uwzględnieniu przy ustalaniu kapitału początkowego [1].
> 2. Umorzone składki nie podlegają wliczeniu do podstawy obliczenia emerytury [1].
> 3. Okres, za który składki zostały umorzone, nie podlega uwzględnieniu przy ustalaniu prawa i wysokości emerytur oraz rent z ubezpieczeń społecznych (w tym innych świadczeń uzależnionych od wymaganego okresu składkowego) [1].
> 
> W przypadku osób urodzonych przed dniem 1 stycznia 1949 r., dla których ustala się kapitał początkowy, przepisy dotyczące braku uwzględnienia okresu umorzonego stosuje się odpowiednio [2].
> 
> Umorzenie składek nie ma wpływu na prawo do świadczeń ani na wysokość emerytur ubezpieczonych innych niż wymienieni w art. 6 (co obejmuje osoby prowadzące działalność gospodarczą) [3].

### `easy-22` (easy) – Recall: `1.000` | Emb. Sim: `0.772` | Czas: `2.7 s` | ocena: ✗ błędna (błąd generacji)

- **Pytanie:** Czy po pozwaniu banku frankowicz musi dalej spłacać raty kredytu?
- **Oczekiwane źródła:** DU/2026/985 art. 3 ust. 1, DU/2026/985 art. 3 ust. 2
- **Oczekiwana odpowiedź:** Nie. Z chwilą doręczenia bankowi pozwu konsumenta obowiązek spełniania świadczeń z umowy kredytu ulega wstrzymaniu z mocy prawa do czasu prawomocnego zakończenia postępowania; nie jest to uznawane za niewykonanie umowy.
- **Pobrane:** DU/2026/985#art3/3, DU/2026/985#art9, DU/2026/985#art21, DU/2026/985#art13, DU/2026/1003#art107/1
- **Cytowane:** [1] art. 3 ustawy o szczególnych rozwiązaniach w zakresie rozpoznawania spraw dotyczących zawartych z konsumentami umów kredytu denominowanego lub indeksowanego do franka szwajcarskiego (Dz.U. 2026 poz. 985)

> Tak, obowiązek spłacania rat ulega wstrzymaniu z mocy prawa dopiero z chwilą doręczenia pozwu przez konsumenta lub pozwu wzajemnego przez konsumenta [1]. Kredytodawca nie może odmówić przyjęcia świadczenia, jeśli łączna wysokość spełnionych świadczeń jest niższa od kwoty kredytu udostępnionej [1].

### `easy-23` (easy) – Recall: `1.000` | Emb. Sim: `0.662` | Czas: `2.5 s` | ocena: ✗ błędna (błąd generacji)

- **Pytanie:** Czy bank może zgłosić do biura informacji gospodarczej, że frankowicz po złożeniu pozwu nie płaci rat?
- **Oczekiwane źródła:** DU/2026/985 art. 3 ust. 3, DU/2026/985 art. 3 ust. 4
- **Oczekiwana odpowiedź:** Nie. Bank nie może z tego powodu podejmować czynności związanych z niewykonaniem umowy, w szczególności rozwiązać umowy ani zgłosić informacji m.in. do biur informacji gospodarczej i instytucji z art. 105 ust. 4 Prawa bankowego. Jeśli zgłosił je wcześniej, musi w ciągu miesiąca od doręczenia pozwu powiadomić te podmioty, a one w ciągu miesiąca wykreślają dane.
- **Pobrane:** DU/2026/985#art18, DU/2026/985#art3/1, DU/2026/985#art3/2, DU/2026/985#art7, DU/2026/985#art9
- **Cytowane:** [3] art. 3 ustawy o szczególnych rozwiązaniach w zakresie rozpoznawania spraw dotyczących zawartych z konsumentami umów kredytu denominowanego lub indeksowanego do franka szwajcarskiego (Dz.U. 2026 poz. 985)

> Tak, kredytodawca (bank) ma obowiązek powiadomić instytucje, podmioty lub biura informacji gospodarczej o niespełnieniu świadczeń konsumenta. Powiadomienie musi zostać przekazane w terminie miesiąca od dnia doręczenia pozwu [3].

### `easy-24` (easy) – Recall: `1.000` | Emb. Sim: `0.506` | Czas: `1.6 s` | ocena: ✓ poprawna

- **Pytanie:** W jakim składzie sąd drugiej instancji rozpoznaje sprawy frankowe?
- **Oczekiwane źródła:** DU/2026/985 art. 11 ust. 1
- **Oczekiwana odpowiedź:** W składzie jednego sędziego.
- **Pobrane:** DU/2026/985#art11, DU/2026/985#art12, DU/2026/985#art13, DU/2026/187#art88, DU/2026/985#art8
- **Cytowane:** [1] art. 11 ustawy o szczególnych rozwiązaniach w zakresie rozpoznawania spraw dotyczących zawartych z konsumentami umów kredytu denominowanego lub indeksowanego do franka szwajcarskiego (Dz.U. 2026 poz. 985)

> Sąd drugiej instancji rozpoznaje sprawę w składzie jednego sędziego [1].

### `easy-25` (easy) – Recall: `0.000` | Emb. Sim: `0.290` | Czas: `1.4 s` | ocena: ✗ błędna (fałszywa odmowa)

- **Pytanie:** Czy sąd zwróci opłatę, jeśli frankowicz cofnie pozew?
- **Oczekiwane źródła:** DU/2026/985 art. 16
- **Oczekiwana odpowiedź:** Tak – sąd z urzędu zwraca połowę uiszczonej opłaty od pozwu cofniętego także po rozpoczęciu posiedzenia, jeżeli cofnięcie nastąpiło nie później niż 6 miesięcy od wejścia w życie ustawy (podobnie przy cofnięciu apelacji lub skargi kasacyjnej).
- **Pobrane:** DU/2026/985#art10, DU/2026/985#art9, DU/2026/985#art14, DU/2026/830#art3/2, DU/2026/985#art7
- **Cytowane:** brak (odmowa)

> Wybrane ustawy z 2026 r. nie zawierają odpowiedzi na to pytanie.

### `easy-26` (easy) – Recall: `1.000` | Emb. Sim: `0.614` | Czas: `2.2 s` | ocena: ✓ poprawna

- **Pytanie:** Czy przepisy ustawy frankowej stosuje się do postępowania grupowego?
- **Oczekiwane źródła:** DU/2026/985 art. 2 ust. 3
- **Oczekiwana odpowiedź:** Nie. Ustawy nie stosuje się do roszczeń dochodzonych w postępowaniu grupowym, upadłościowym ani restrukturyzacyjnym.
- **Pobrane:** DU/2026/985#art13, DU/2026/1003#art110, DU/2026/985#art2, DU/2026/985#art7, DU/2026/465#art64
- **Cytowane:** [3] art. 2 ustawy o szczególnych rozwiązaniach w zakresie rozpoznawania spraw dotyczących zawartych z konsumentami umów kredytu denominowanego lub indeksowanego do franka szwajcarskiego (Dz.U. 2026 poz. 985)

> Przepisy ustawy o szczególnych rozwiązaniach w zakresie rozpoznawania spraw dotyczących zawartych z konsumentami umów kredytu denominowanego lub indeksowanego do franka szwajcarskiego nie stosuje się do roszczeń dochodzonych w postępowaniu grupowym [3].

### `easy-27` (easy) – Recall: `1.000` | Emb. Sim: `0.825` | Czas: `2.2 s` | ocena: ✓ poprawna

- **Pytanie:** Do kiedy w sprawie frankowej można wytoczyć powództwo wzajemne?
- **Oczekiwane źródła:** DU/2026/985 art. 8 ust. 1
- **Oczekiwana odpowiedź:** Aż do zamknięcia rozprawy przed sądem pierwszej instancji, a jeśli sprawa jest rozpoznawana na posiedzeniu niejawnym – aż do wydania wyroku przez sąd pierwszej instancji.
- **Pobrane:** DU/2026/985#art8, DU/2026/985#art15, DU/2026/830#art11, DU/2026/830#art7, DU/2026/985#art9
- **Cytowane:** [1] art. 8 ustawy o szczególnych rozwiązaniach w zakresie rozpoznawania spraw dotyczących zawartych z konsumentami umów kredytu denominowanego lub indeksowanego do franka szwajcarskiego (Dz.U. 2026 poz. 985)

> Powództwo wzajemne można wytoczyć aż do zamknięcia rozprawy przed sądem pierwszej instancji, a jeżeli sprawa podlega rozpoznaniu na posiedzeniu niejawnym, aż do wydania wyroku przez sąd pierwszej instancji [1].

### `multi-1act-06` (multi) – Recall: `0.500` | Emb. Sim: `0.628` | Czas: `4.3 s` | ocena: ✓ poprawna

- **Pytanie:** Odziedziczyłem kredyt frankowy po rodzicach. Czy jeśli pozwę bank, też mogę przestać spłacać raty?
- **Oczekiwane źródła:** DU/2026/985 art. 1 ust. 2, DU/2026/985 art. 1 ust. 4, DU/2026/985 art. 3 ust. 1
- **Oczekiwana odpowiedź:** Tak. Ustawa stosuje się także do spraw z udziałem spadkobiercy konsumenta, który jest wtedy traktowany jak konsument. Z chwilą doręczenia pozwu obowiązek spłaty rat ulega wstrzymaniu z mocy prawa do prawomocnego zakończenia postępowania.
- **Pobrane:** DU/2026/985#art3/1, DU/2026/1003#art107/1, DU/2026/985#art3/3, DU/2026/1003#art107/2, DU/2026/985#art3/2
- **Cytowane:** [1] art. 3 ustawy o szczególnych rozwiązaniach w zakresie rozpoznawania spraw dotyczących zawartych z konsumentami umów kredytu denominowanego lub indeksowanego do franka szwajcarskiego (Dz.U. 2026 poz. 985); [2] art. 107 ustawy o systemach sztucznej inteligencji (Dz.U. 2026 poz. 1003)

> Tak, zgodnie z art. 3 ust. 1 ustawy o szczególnych rozwiązaniach w zakresie rozpoznawania spraw dotyczących zawartych z konsumentami umów kredytu denominowanego lub indeksowanego do franka szwajcarskiego (Dz.U. 2026 poz. 985), obowiązek spełniania przez konsumenta świadczeń wynikających z umowy kredytu ulega wstrzymaniu z mocy prawa, jeśli został wniesiony przez konsumenta pozwu lub pozwu wzajemnego [1]. Wstrzymanie się ze spełnianiem świadczeń nie może być uznane za niewykonanie lub nienależyte wykonanie umowy kredytu [2].

### `multi-1act-07` (multi) – Recall: `0.000` | Emb. Sim: `0.649` | Czas: `2.1 s` | ocena: ✗ błędna (błąd wyszukiwania)

- **Pytanie:** Pozew przeciwko bankowi frankowicz złożył i doręczono go jeszcze przed wejściem w życie ustawy frankowej. Czy spłata rat też zostanie wstrzymana i od kiedy?
- **Oczekiwane źródła:** DU/2026/985 art. 17 ust. 2, DU/2026/985 art. 3 ust. 1
- **Oczekiwana odpowiedź:** Tak. W sprawach, w których pozew doręczono przed wejściem ustawy w życie, skutek wstrzymania obowiązku spłaty (i zakaz działań banku z powodu niespłacania) następuje z dniem wejścia w życie ustawy i trwa do prawomocnego zakończenia postępowania.
- **Pobrane:** DU/2026/985#art18, DU/2026/985#art9, DU/2026/985#art19, DU/2026/985#art13, DU/2026/985#art10
- **Cytowane:** [1] art. 18 ustawy o szczególnych rozwiązaniach w zakresie rozpoznawania spraw dotyczących zawartych z konsumentami umów kredytu denominowanego lub indeksowanego do franka szwajcarskiego (Dz.U. 2026 poz. 985)

> Tak, spłata rat zostanie wstrzymana. Termin wstrzymania świadczeń biegnie w ciągu 2 miesięcy od dnia wejścia w życie niniejszej ustawy [1].

### `easy-28` (easy) – Recall: `1.000` | Emb. Sim: `0.744` | Czas: `1.7 s` | ocena: ✓ poprawna

- **Pytanie:** Ile wynosi stawka podatku od nadzwyczajnych zysków ze sprzedaży paliw?
- **Oczekiwane źródła:** DU/2026/1287 art. 8 ust. 1
- **Oczekiwana odpowiedź:** 60% podstawy obliczenia podatku.
- **Pobrane:** DU/2026/1287#art6, DU/2026/1287#art1, DU/2026/1287#art3, DU/2026/1287#art10, DU/2026/1287#art8
- **Cytowane:** [5] art. 8 ustawy o podatku od nadzwyczajnych zysków osiągniętych w okresie od marca 2026 r. do marca 2027 r. ze zbycia paliw ciekłych (Dz.U. 2026 poz. 1287)

> Stawka podatku od nadzwyczajnych zysków wynosi 60 % podstawy obliczenia tego podatku [5].

### `easy-29` (easy) – Recall: `1.000` | Emb. Sim: `0.670` | Czas: `1.7 s` | ocena: ✓ poprawna

- **Pytanie:** Jaki okres obejmuje rok podatkowy w podatku od nadzwyczajnych zysków ze zbycia paliw ciekłych?
- **Oczekiwane źródła:** DU/2026/1287 art. 4
- **Oczekiwana odpowiedź:** Od 1 marca 2026 r. do 31 marca 2027 r.
- **Pobrane:** DU/2026/1287#art6, DU/2026/1287#art1, DU/2026/1287#art5, DU/2026/1287#art4, DU/2026/1287#art3
- **Cytowane:** [4] art. 4 ustawy o podatku od nadzwyczajnych zysków osiągniętych w okresie od marca 2026 r. do marca 2027 r. ze zbycia paliw ciekłych (Dz.U. 2026 poz. 1287)

> Rokiem podatkowym jest okres od dnia 1 marca 2026 r. do dnia 31 marca 2027 r. [4].

### `easy-30` (easy) – Recall: `0.000` | Emb. Sim: `0.271` | Czas: `1.4 s` | ocena: ✗ błędna (fałszywa odmowa)

- **Pytanie:** Do kiedy trzeba złożyć zeznanie o podatku od nadzwyczajnych zysków ze zbycia paliw?
- **Oczekiwane źródła:** DU/2026/1287 art. 9 ust. 1
- **Oczekiwana odpowiedź:** Do 31 grudnia 2027 r., elektronicznie, właściwemu naczelnikowi urzędu skarbowego; w tym samym terminie trzeba wpłacić podatek (lub różnicę ponad zapłacone zaliczki).
- **Pobrane:** DU/2026/1287#art6, DU/2026/1287#art10, DU/2026/1287#art1, DU/2026/1287#art3, DU/2026/1287#art13
- **Cytowane:** brak (odmowa)

> Wybrane ustawy z 2026 r. nie zawierają odpowiedzi na to pytanie.

### `easy-31` (easy) – Recall: `1.000` | Emb. Sim: `0.815` | Czas: `2.8 s` | ocena: ✓ poprawna

- **Pytanie:** Kiedy płaci się zaliczki na podatek od nadzwyczajnych zysków i za jaki okres płaci się pierwszą?
- **Oczekiwane źródła:** DU/2026/1287 art. 9 ust. 2
- **Oczekiwana odpowiedź:** Zaliczki miesięczne wpłaca się do 25. dnia miesiąca za miesiąc poprzedni; pierwsza zaliczka obejmuje okres od 1 marca do 31 października 2026 r.
- **Pobrane:** DU/2026/1287#art9/1, DU/2026/1287#art10, DU/2026/1287#art3, DU/2026/1287#art1, DU/2026/1287#art9/2
- **Cytowane:** [1] art. 9 ustawy o podatku od nadzwyczajnych zysków osiągniętych w okresie od marca 2026 r. do marca 2027 r. ze zbycia paliw ciekłych (Dz.U. 2026 poz. 1287)

> Zaliczki na podatek od nadzwyczajnych zysków są wpłacane w terminie do 25. dnia miesiąca za miesiące poprzedzające [1]. Pierwsza zaliczka jest wpłacana za okres od dnia 1 marca 2026 r. do dnia 31 października 2026 r. [1].

### `easy-32` (easy) – Recall: `1.000` | Emb. Sim: `0.771` | Czas: `1.6 s` | ocena: ✓ poprawna

- **Pytanie:** Czy podatek od nadzwyczajnych zysków ze zbycia paliw trafia do budżetu państwa czy do samorządów?
- **Oczekiwane źródła:** DU/2026/1287 art. 3
- **Oczekiwana odpowiedź:** Stanowi dochód budżetu państwa.
- **Pobrane:** DU/2026/1287#art3, DU/2026/1287#art6, DU/2026/1287#art1, DU/2026/1287#art13, DU/2026/1287#art5
- **Cytowane:** [1] art. 3 ustawy o podatku od nadzwyczajnych zysków osiągniętych w okresie od marca 2026 r. do marca 2027 r. ze zbycia paliw ciekłych (Dz.U. 2026 poz. 1287)

> Podatek od nadzwyczajnych zysków stanowi dochód budżetu państwa [1].

### `multi-1act-08` (multi) – Recall: `0.500` | Emb. Sim: `0.721` | Czas: `2.2 s` | ocena: ✗ błędna (błąd wyszukiwania)

- **Pytanie:** Jak oblicza się podstawę podatku od nadzwyczajnych zysków ze zbycia paliw i ile wynosi podatek?
- **Oczekiwane źródła:** DU/2026/1287 art. 7 ust. 1, DU/2026/1287 art. 7 ust. 2, DU/2026/1287 art. 8 ust. 1
- **Oczekiwana odpowiedź:** Podstawą jest nadwyżka faktycznych przychodów ze zbycia paliw ciekłych ponad przychody hipotetyczne, jakie zostałyby osiągnięte przy marży referencyjnej. Marża referencyjna to średnia marża sprzedaży paliw w 2025 r. powiększona o 20%, nie mniej niż 2,00% (2,00% także dla podatników bez działalności w 2025 r.). Stawka podatku wynosi 60% tej podstawy.
- **Pobrane:** DU/2026/1287#art6, DU/2026/1287#art3, DU/2026/1287#art8, DU/2026/1287#art10, DU/2026/1287#art1
- **Cytowane:** [1] art. 6 ustawy o podatku od nadzwyczajnych zysków osiągniętych w okresie od marca 2026 r. do marca 2027 r. ze zbycia paliw ciekłych (Dz.U. 2026 poz. 1287); [3] art. 8 ustawy o podatku od nadzwyczajnych zysków osiągniętych w okresie od marca 2026 r. do marca 2027 r. ze zbycia paliw ciekłych (Dz.U. 2026 poz. 1287)

> Podstawą podatku jest wysokość osiągniętych przychodów ze zbycia paliw ciekłych [1]. Stawka podatku wynosi 60 % podstawy obliczenia tego podatku [3].

### `multi-1act-09` (multi) – Recall: `0.500` | Emb. Sim: `0.768` | Czas: `4.6 s` | ocena: ✗ błędna (błąd wyszukiwania)

- **Pytanie:** Firma nie ma rafinerii, ale importuje paliwa na podstawie koncesji na obrót z zagranicą. Czy płaci podatek od nadzwyczajnych zysków i czy obowiązuje ją jakiś limit?
- **Oczekiwane źródła:** DU/2026/1287 art. 5, DU/2026/1287 art. 8 ust. 2
- **Oczekiwana odpowiedź:** Tak – podatnikiem jest także podmiot prowadzący obrót paliwami ciekłymi na podstawie koncesji na obrót z zagranicą. W przypadku podatnika, który nie wytwarza paliw, należny podatek nie może przekroczyć 50% jego dochodu (z działalności gospodarczej lub ze źródeł innych niż zyski kapitałowe albo zysku netto) przypadającego proporcjonalnie na rok podatkowy.
- **Pobrane:** DU/2026/1287#art5, DU/2026/1287#art10, DU/2026/1287#art6, DU/2026/1287#art3, DU/2026/1287#art1
- **Cytowane:** [1] art. 5 ustawy o podatku od nadzwyczajnych zysków osiągniętych w okresie od marca 2026 r. do marca 2027 r. ze zbycia paliw ciekłych (Dz.U. 2026 poz. 1287); [3] art. 6 ustawy o podatku od nadzwyczajnych zysków osiągniętych w okresie od marca 2026 r. do marca 2027 r. ze zbycia paliw ciekłych (Dz.U. 2026 poz. 1287)

> Tak, firma ta jest podatnikiem podatku od nadzwyczajnych zysków, ponieważ prowadzi obrót paliwami ciekłymi na podstawie koncesji na obrót paliwami ciekłymi z zagranicą [1]. W przepisach nie określono limitu podatkowego ani kwoty zwolnienia dla tego rodzaju podatku; przedmiotem opodatkowania są przychody ze zbycia paliw ciekłych [3].

### `easy-33` (easy) – Recall: `1.000` | Emb. Sim: `0.704` | Czas: `3.6 s` | ocena: ✓ poprawna

- **Pytanie:** Jaką maksymalną grzywnę sąd może nałożyć na powoda w sprawie typu SLAPP, czyli wytoczonej, by stłumić debatę publiczną?
- **Oczekiwane źródła:** DU/2026/830 art. 13 ust. 1
- **Oczekiwana odpowiedź:** Do 20-krotności minimalnego wynagrodzenia za pracę, a w szczególnie uzasadnionych przypadkach (np. gdy powód wykorzystuje znaczącą przewagę ekonomiczną nad pozwanym) – do 100-krotności tego wynagrodzenia.
- **Pobrane:** DU/2026/830#art13/1, DU/2026/830#art5/1, DU/2026/830#art3/2, DU/2026/830#art12, DU/2026/830#art5/2
- **Cytowane:** [1] art. 13 ustawy o szczególnych środkach ochrony w postępowaniu cywilnym osób uczestniczących w debacie publicznej (Dz.U. 2026 poz. 830)

> Sąd może nałożyć na powoda grzywnę w kwocie do 20-krotności minimalnego wynagrodzenia za pracę. W szczególnie uzasadnionych przypadkach, w szczególności gdy powód wykorzystuje znaczącą przewagę, w tym ekonomiczną, nad pozwanym lub gdy z okoliczności wynika, że zamiarem powoda było to, aby wytoczenie powództwa wiązało się dla pozwanego ze szczególnie dotkliwymi skutkami – grzywna może wynosić do 100-krotności takiego wynagrodzenia [1].

### `easy-34` (easy) – Recall: `1.000` | Emb. Sim: `0.938` | Czas: `2.4 s` | ocena: ✓ poprawna

- **Pytanie:** W jakim terminie sąd powinien oddalić oczywiście bezzasadne powództwo wymierzone w uczestnika debaty publicznej?
- **Oczekiwane źródła:** DU/2026/830 art. 7 ust. 2
- **Oczekiwana odpowiedź:** Nie później niż trzy miesiące od dnia wniesienia pozwu, a jeśli wniosek o oddalenie powództwa jako oczywiście bezzasadnego złożył pozwany – nie później niż trzy miesiące od złożenia tego wniosku.
- **Pobrane:** DU/2026/830#art8, DU/2026/830#art7, DU/2026/830#art5/1, DU/2026/830#art12, DU/2026/830#art11
- **Cytowane:** [2] art. 7 ustawy o szczególnych środkach ochrony w postępowaniu cywilnym osób uczestniczących w debacie publicznej (Dz.U. 2026 poz. 830)

> Sąd powinien oddalić powództwo nie później niż trzy miesiące od dnia wniesienia pozwu. Jeśli pozwany złożył wniosek o oddalenie powództwa jako oczywiście bezzasadnego, termin wynosi trzy miesiące od dnia złożenia tego wniosku [2].

### `easy-35` (easy) – Recall: `1.000` | Emb. Sim: `0.615` | Czas: `2.8 s` | ocena: ✓ poprawna

- **Pytanie:** Czy organizacja pozarządowa broniąca wolności słowa może przystąpić do procesu przeciwko dziennikarzowi pozwanemu za udział w debacie publicznej?
- **Oczekiwane źródła:** DU/2026/830 art. 4 ust. 1, DU/2026/830 art. 4 ust. 2
- **Oczekiwana odpowiedź:** Tak, ale tylko za pisemną zgodą pozwanego. Organizacje, które nie uczestniczą w sprawie, mogą też przedstawiać sądowi istotne informacje lub swój pogląd.
- **Pobrane:** DU/2026/830#art4, DU/2026/830#art2/2, DU/2026/830#art5/1, DU/2026/830#art2/1, DU/2026/830#art14
- **Cytowane:** [1] art. 4 ustawy o szczególnych środkach ochrony w postępowaniu cywilnym osób uczestniczących w debacie publicznej (Dz.U. 2026 poz. 830)

> Tak, organizacje pozarządowe mające w zakresie swoich zadań statutowych ochronę wolności słowa mogą przystąpić do toczącego się postępowania przeciwko dziennikarzowi (jako pozwanemu) za udział w debacie publicznej. Warunkiem jest uzyskanie zgody pozwanego wyrażonej na piśmie [1].

### `easy-36` (easy) – Recall: `1.000` | Emb. Sim: `0.774` | Czas: `2.5 s` | ocena: ✓ poprawna

- **Pytanie:** Co się dzieje, jeśli powód nie wpłaci kaucji na zabezpieczenie kosztów procesu w sprawie dotyczącej debaty publicznej?
- **Oczekiwane źródła:** DU/2026/830 art. 3 ust. 8
- **Oczekiwana odpowiedź:** Po bezskutecznym upływie wyznaczonego terminu sąd odrzuca pozew, orzekając o kosztach jak przy cofnięciu pozwu.
- **Pobrane:** DU/2026/830#art3/1, DU/2026/830#art3/2, DU/2026/830#art14, DU/2026/830#art12, DU/2026/830#art5/1
- **Cytowane:** [2] art. 3 ustawy o szczególnych środkach ochrony w postępowaniu cywilnym osób uczestniczących w debacie publicznej (Dz.U. 2026 poz. 830)

> Jeśli powód nie wpłaci kaucji w terminie oznaczonym przez sąd, sąd odrzuca pozew, orzekając o kosztach jak w przypadku cofnięcia pozwu, z uwzględnieniem art. 14 [2].

### `multi-1act-10` (multi) – Recall: `1.000` | Emb. Sim: `0.898` | Czas: `6.6 s` | ocena: ✓ poprawna

- **Pytanie:** Pozwany uważa, że pozew ma go tylko zastraszyć za krytykę w mediach. Czego może żądać od powoda na początku procesu i jakie koszty odzyska, jeśli sąd to potwierdzi?
- **Oczekiwane źródła:** DU/2026/830 art. 3 ust. 1, DU/2026/830 art. 3 ust. 4, DU/2026/830 art. 14 ust. 1, DU/2026/830 art. 14 ust. 2
- **Oczekiwana odpowiedź:** Może wnieść o zobowiązanie powoda do złożenia kaucji na zabezpieczenie kosztów procesu, jeśli uprawdopodobni, że powództwo zmierza do stłumienia debaty publicznej lub szykanowania (sąd rozpoznaje wniosek w 2 tygodnie). Jeśli sąd odrzuci pozew lub oddali powództwo i stwierdzi taki cel, powód musi zwrócić koszty procesu, a na wniosek pozwanego – koszty zastępstwa procesowego w pełnej wysokości, chyba że są nadmierne.
- **Pobrane:** DU/2026/830#art14, DU/2026/830#art13/1, DU/2026/830#art3/2, DU/2026/830#art13/2, DU/2026/830#art3/1
- **Cytowane:** [2] art. 13 ustawy o szczególnych środkach ochrony w postępowaniu cywilnym osób uczestniczących w debacie publicznej (Dz.U. 2026 poz. 830); [3] art. 3 ustawy o szczególnych środkach ochrony w postępowaniu cywilnym osób uczestniczących w debacie publicznej (Dz.U. 2026 poz. 830); [5] art. 3 ustawy o szczególnych środkach ochrony w postępowaniu cywilnym osób uczestniczących w debacie publicznej (Dz.U. 2026 poz. 830)

> Na początku procesu pozwany może żądać złożenia przez powoda kaucji na zabezpieczenie kosztów procesu. Sąd zobowiąże powoda do złożenia takiej kaucji, jeśli pozwany uprawdopodobni, że wytoczenie powództwa zmierza wyłącznie lub głównie do stłumienia, ograniczenia, zakłócenia debaty publicznej lub szykanowania za udział w niej [3]. Kaucja musi odpowiadać przewidywanej kwocie zwrotu kosztów procesu, o których mowa w art. 14, jednak bez włączenia kosztów powództwa wzajemnego [5]. Jeśli sąd potwierdzi, że postępowanie zmierzało do stłumienia debaty publicznej lub szykanowania, a powód nie złożony kaucji w terminie, sąd odrzuci pozew i nałoży na powoda obowiązek zwrotu kosztów procesu na rzecz pozwanego [3]. Sąd może ponadto z urzędu lub na wniosek nałożyć na powoda grzywnę w kwocie do 20-krotności minimalnego wynagrodzenia za pracę, a w szczególnie uzasadnionych przypadkach – do 100-krotności takiego wynagrodzenia [2]. Pozwany może również żądać nałożenia obowiązku opublikowania sentencji wyroku na koszt powoda [2].

### `easy-37` (easy) – Recall: `0.000` | Emb. Sim: `0.285` | Czas: `1.5 s` | ocena: ✗ błędna (fałszywa odmowa)

- **Pytanie:** Który organ udziela podmiotom sektora publicznego pomocy przy rozpatrywaniu wniosków o ponowne wykorzystywanie danych?
- **Oczekiwane źródła:** DU/2026/548 art. 17
- **Oczekiwana odpowiedź:** Prezes Głównego Urzędu Statystycznego (Prezes GUS) – jest właściwym podmiotem w rozumieniu art. 7 ust. 1 rozporządzenia 2022/868.
- **Pobrane:** DU/2026/548#art8, DU/2026/548#art13, DU/2026/548#art9, DU/2026/548#art7, DU/2026/548#art14
- **Cytowane:** brak (odmowa)

> Wybrane ustawy z 2026 r. nie zawierają odpowiedzi na to pytanie.

### `easy-38` (easy) – Recall: `1.000` | Emb. Sim: `0.876` | Czas: `2.7 s` | ocena: ✓ poprawna

- **Pytanie:** Ile czasu ma wnioskodawca na przyjęcie oferty dostępu do danych do ponownego wykorzystywania i co się stanie, jeśli nie odpowie?
- **Oczekiwane źródła:** DU/2026/548 art. 11 ust. 1, DU/2026/548 art. 11 ust. 2
- **Oczekiwana odpowiedź:** 14 dni od otrzymania oferty (w tym terminie może też złożyć sprzeciw). Brak zawiadomienia o przyjęciu oferty w tym terminie oznacza wycofanie wniosku.
- **Pobrane:** DU/2026/548#art11, DU/2026/548#art9, DU/2026/548#art13, DU/2026/548#art12, DU/2026/548#art6
- **Cytowane:** [1] art. 11 ustawy o zarządzaniu danymi (Dz.U. 2026 poz. 548)

> Wnioskodawca ma 14 dni od dnia otrzymania oferty, aby złożyć sprzeciw z powodu naruszenia przepisów lub zawiadomić podmiot sektora publicznego o przyjęciu oferty [1]. Brak zawiadomienia w tym terminie jest równoznaczny z wycofaniem wniosku o ponowne wykorzystywanie [1].

### `easy-39` (easy) – Recall: `1.000` | Emb. Sim: `0.537` | Czas: `1.8 s` | ocena: ✓ poprawna

- **Pytanie:** Gdzie składa się wniosek o ponowne wykorzystywanie chronionych danych sektora publicznego?
- **Oczekiwane źródła:** DU/2026/548 art. 7 ust. 1, DU/2026/548 art. 7 ust. 2
- **Oczekiwana odpowiedź:** Do podmiotu sektora publicznego posiadającego dane, za pośrednictwem ministra właściwego do spraw informatyzacji, który przekazuje wniosek temu podmiotowi niezwłocznie, nie później niż w ciągu 7 dni.
- **Pobrane:** DU/2026/548#art7, DU/2026/548#art8, DU/2026/548#art9, DU/2026/548#art10, DU/2026/548#art14
- **Cytowane:** [1] art. 7 ustawy o zarządzaniu danymi (Dz.U. 2026 poz. 548)

> Wniosek o ponowne wykorzystywanie składają za pośrednictwem ministra właściwego do spraw informatyzacji [1].

### `easy-40` (easy) – Recall: `1.000` | Emb. Sim: `0.692` | Czas: `1.9 s` | ocena: ✓ poprawna

- **Pytanie:** Kto prowadzi publiczny krajowy rejestr uznanych organizacji altruizmu danych?
- **Oczekiwane źródła:** DU/2026/548 art. 24 ust. 1, DU/2026/548 art. 24 ust. 4
- **Oczekiwana odpowiedź:** Prezes Urzędu Ochrony Danych Osobowych (Prezes UODO), w postaci elektronicznej; jest też administratorem tego rejestru.
- **Pobrane:** DU/2026/548#art24, DU/2026/548#art25, DU/2026/548#art23, DU/2026/548#art27, DU/2026/548#art30
- **Cytowane:** [1] art. 24 ustawy o zarządzaniu danymi (Dz.U. 2026 poz. 548)

> Publiczny krajowy rejestr uznanych organizacji altruizmu danych prowadzi Prezes Urzędu Ochrony Danych Osobowych (UODO) [1].

### `easy-41` (easy) – Recall: `1.000` | Emb. Sim: `0.581` | Czas: `1.9 s` | ocena: ✓ poprawna

- **Pytanie:** Jaką karę może dostać uznana organizacja altruizmu danych za naruszenie warunków rejestracji?
- **Oczekiwane źródła:** DU/2026/548 art. 30
- **Oczekiwana odpowiedź:** Administracyjną karę pieniężną do 20 000 zł, nakładaną przez Prezesa UODO w drodze decyzji.
- **Pobrane:** DU/2026/548#art30, DU/2026/548#art25, DU/2026/548#art23, DU/2026/548#art24, DU/2026/548#art27
- **Cytowane:** [1] art. 30 ustawy o zarządzaniu danymi (Dz.U. 2026 poz. 548)

> Prezes UODO może nałożyć na uznaną organizację altruizmu danych administracyjną karę pieniężną w wysokości do 20 000 zł [1].

### `easy-42` (easy) – Recall: `0.000` | Emb. Sim: `0.154` | Czas: `1.5 s` | ocena: ✗ błędna (fałszywa odmowa)

- **Pytanie:** W jakim terminie trzeba zapłacić administracyjną karę pieniężną nałożoną przez Prezesa UODO na podstawie ustawy o zarządzaniu danymi?
- **Oczekiwane źródła:** DU/2026/548 art. 36
- **Oczekiwana odpowiedź:** W terminie 14 dni od dnia upływu terminu na wniesienie skargi do sądu administracyjnego albo od dnia uprawomocnienia się orzeczenia sądu administracyjnego.
- **Pobrane:** DU/2026/548#art31, DU/2026/548#art30, DU/2026/548#art33, DU/2026/548#art29, DU/2026/548#art26
- **Cytowane:** brak (odmowa)

> Wybrane ustawy z 2026 r. nie zawierają odpowiedzi na to pytanie.

### `multi-1act-11` (multi) – Recall: `1.000` | Emb. Sim: `0.756` | Czas: `2.1 s` | ocena: ✓ poprawna

- **Pytanie:** Urząd odmówił firmie dostępu do danych do ponownego wykorzystywania. W jakiej formie następuje odmowa i do kogo można się odwołać?
- **Oczekiwane źródła:** DU/2026/548 art. 9, DU/2026/548 art. 14 ust. 1, DU/2026/548 art. 14 ust. 2
- **Oczekiwana odpowiedź:** Podmiot sektora publicznego odmawia w drodze decyzji (gdy dostęp nie może być udzielony zgodnie z rozdziałem II rozporządzenia 2022/868, a także po złożeniu sprzeciwu wobec oferty). Organem odwoławczym od tych decyzji jest minister właściwy do spraw informatyzacji.
- **Pobrane:** DU/2026/548#art14, DU/2026/548#art9, DU/2026/548#art11, DU/2026/548#art13, DU/2026/548#art6
- **Cytowane:** [1] art. 14 ustawy o zarządzaniu danymi (Dz.U. 2026 poz. 548); [2] art. 9 ustawy o zarządzaniu danymi (Dz.U. 2026 poz. 548)

> Odmowa udzielenia dostępu następuje w drodze decyzji [1]. Organem odwoławczym od takiej decyzji jest minister właściwy do spraw informatyzacji [2].

### `multi-1act-12` (multi) – Recall: `1.000` | Emb. Sim: `0.818` | Czas: `4.6 s` | ocena: ✓ poprawna

- **Pytanie:** Jaka kara grozi za niezgodne z przepisami przekazanie danych nieosobowych do państwa trzeciego i czy skarga do sądu wstrzymuje jej wykonanie?
- **Oczekiwane źródła:** DU/2026/548 art. 31, DU/2026/548 art. 34
- **Oczekiwana odpowiedź:** Prezes UODO może nałożyć administracyjną karę pieniężną do 2 000 000 zł (na ponownego użytkownika, dostawcę usług pośrednictwa danych lub organizację altruizmu danych). Wniesienie skargi do sądu administracyjnego wstrzymuje wykonanie decyzji o karze.
- **Pobrane:** DU/2026/548#art28, DU/2026/548#art34, DU/2026/548#art31, DU/2026/548#art36, DU/2026/548#art38
- **Cytowane:** [2] art. 34 ustawy o zarządzaniu danymi (Dz.U. 2026 poz. 548); [3] art. 31 ustawy o zarządzaniu danymi (Dz.U. 2026 poz. 548)

> Za naruszenie obowiązków dotyczących przekazywania danych nieosobowych do państw trzecich Prezes UODO może nałożyć administracyjną karę pieniężną w wysokości do 2 000 000 zł [3]. Wniesienie skargi do sądu administracyjnego wstrzymuje wykonanie decyzji o nałożeniu takiej kary [2].

### `easy-43` (easy) – Recall: `1.000` | Emb. Sim: `0.424` | Czas: `2.0 s` | ocena: ✓ poprawna

- **Pytanie:** W jakim terminie odbędzie się XXVI Światowe Jamboree Skautowe w Polsce?
- **Oczekiwane źródła:** DU/2026/1343 art. 1
- **Oczekiwana odpowiedź:** Od 14 lipca do 16 sierpnia 2027 r.
- **Pobrane:** DU/2026/1343#art1, DU/2026/1343#art2, DU/2026/1343#art14, DU/2026/1343#art3, DU/2026/1343#art19
- **Cytowane:** [1] art. 1 ustawy o szczególnych rozwiązaniach związanych z organizacją XXVI Światowego Jamboree Skautowego w Rzeczypospolitej Polskiej w 2027 r. (Dz.U. 2026 poz. 1343)

> XXVI Światowe Jamboree Skautowe odbędzie się w okresie od dnia 14 lipca do dnia 16 sierpnia 2027 r. [1].

### `easy-44` (easy) – Recall: `1.000` | Emb. Sim: `0.920` | Czas: `1.9 s` | ocena: ✓ poprawna

- **Pytanie:** Kto jest organizatorem Światowego Jamboree Skautowego w 2027 r.?
- **Oczekiwane źródła:** DU/2026/1343 art. 2
- **Oczekiwana odpowiedź:** Komitet Organizacyjny XXVI Światowego Jamboree Skautowego z siedzibą w Gdańsku.
- **Pobrane:** DU/2026/1343#art3, DU/2026/1343#art2, DU/2026/1343#art9, DU/2026/1343#art1, DU/2026/1343#art19
- **Cytowane:** [2] art. 2 ustawy o szczególnych rozwiązaniach związanych z organizacją XXVI Światowego Jamboree Skautowego w Rzeczypospolitej Polskiej w 2027 r. (Dz.U. 2026 poz. 1343)

> Organizatorem Światowego Jamboree Skautowego jest Komitet Organizacyjny XXVI Światowego Jamboree Skautowego z siedzibą w Gdańsku [2].

### `easy-45` (easy) – Recall: `1.000` | Emb. Sim: `0.922` | Czas: `2.5 s` | ocena: ✓ poprawna

- **Pytanie:** Czy w czasie Jamboree w 2027 r. sklepy na terenie pól namiotowych mogą być otwarte w niedziele?
- **Oczekiwane źródła:** DU/2026/1343 art. 22
- **Oczekiwana odpowiedź:** Tak. Od 29 lipca do 9 sierpnia 2027 r. zakaz handlu w niedziele i święta nie obowiązuje na terenie, na którym są zlokalizowane tymczasowe pola namiotowe Jamboree.
- **Pobrane:** DU/2026/1343#art22, DU/2026/1343#art1, DU/2026/1343#art13, DU/2026/1343#art9, DU/2026/1343#art19
- **Cytowane:** [1] art. 22 ustawy o szczególnych rozwiązaniach związanych z organizacją XXVI Światowego Jamboree Skautowego w Rzeczypospolitej Polskiej w 2027 r. (Dz.U. 2026 poz. 1343)

> W okresie od dnia 29 lipca do dnia 9 sierpnia 2027 r. zakaz handlu w niedziele i święta nie obowiązuje na terenie tymczasowych pól namiotowych zlokalizowanych na potrzeby Światowego Jamboree Skautowego [1].

### `easy-46` (easy) – Recall: `1.000` | Emb. Sim: `0.864` | Czas: `2.8 s` | ocena: ✓ poprawna

- **Pytanie:** W jakim czasie lekarz musi zgłosić podejrzenie choroby zakaźnej w województwie pomorskim w trakcie Jamboree 2027?
- **Oczekiwane źródła:** DU/2026/1343 art. 11 ust. 1
- **Oczekiwana odpowiedź:** W okresie od 14 lipca do 16 sierpnia 2027 r. – nie później niż w ciągu 2 godzin od powzięcia podejrzenia, rozpoznania albo uzyskania wyniku badania (dotyczy województw: pomorskiego, zachodniopomorskiego, kujawsko-pomorskiego, warmińsko-mazurskiego, wielkopolskiego i mazowieckiego).
- **Pobrane:** DU/2026/1343#art11/1, DU/2026/1343#art11/2, DU/2026/1343#art10, DU/2026/1343#art11/4, DU/2026/1343#art11/3
- **Cytowane:** [1] art. 11 ustawy o szczególnych rozwiązaniach związanych z organizacją XXVI Światowego Jamboree Skautowego w Rzeczypospolitej Polskiej w 2027 r. (Dz.U. 2026 poz. 1343)

> W okresie od dnia 14 lipca do dnia 16 sierpnia 2027 r. termin dokonania zgłoszenia wynosi nie więcej niż 2 godziny odpowiednio od chwili powzięcia podejrzenia lub rozpoznania albo uzyskania wyniku badania laboratoryjnego lub szybkiego testu diagnostycznego [1].

### `easy-47` (easy) – Recall: `1.000` | Emb. Sim: `0.595` | Czas: `7.9 s` | ocena: ✓ poprawna

- **Pytanie:** Co organizator Jamboree musi sprawdzić przed dopuszczeniem wolontariusza do opieki nad niepełnoletnimi uczestnikami?
- **Oczekiwane źródła:** DU/2026/1343 art. 15 ust. 1
- **Oczekiwana odpowiedź:** Musi pozyskać informację z Krajowego Rejestru Karnego (m.in. o przestępstwach przeciwko życiu i zdrowiu, wolności seksualnej, rodzinie i opiece oraz narkotykowych) oraz sprawdzić, czy wolontariusz nie figuruje w Rejestrze Sprawców Przestępstw na Tle Seksualnym; w przypadku cudzoziemców – także informacje z rejestrów karnych państw obywatelstwa lub zamieszkania z ostatnich 10 lat.
- **Pobrane:** DU/2026/1343#art16, DU/2026/1343#art15/3, DU/2026/1343#art15/1, DU/2026/1343#art15/2, DU/2026/1343#art19
- **Cytowane:** [1] art. 16 ustawy o szczególnych rozwiązaniach związanych z organizacją XXVI Światowego Jamboree Skautowego w Rzeczypospolitej Polskiej w 2027 r. (Dz.U. 2026 poz. 1343); [2] art. 15 ustawy o szczególnych rozwiązaniach związanych z organizacją XXVI Światowego Jamboree Skautowego w Rzeczypospolitej Polskiej w 2027 r. (Dz.U. 2026 poz. 1343); [3] art. 15 ustawy o szczególnych rozwiązaniach związanych z organizacją XXVI Światowego Jamboree Skautowego w Rzeczypospolitej Polskiej w 2027 r. (Dz.U. 2026 poz. 1343); [4] art. 15 ustawy o szczególnych rozwiązaniach związanych z organizacją XXVI Światowego Jamboree Skautowego w Rzeczypospolitej Polskiej w 2027 r. (Dz.U. 2026 poz. 1343)

> Organizator Światowego Jamboree Skautowego nie dopuszcza wolontariusza do opieki nad małoletnimi, jeżeli: 1) nie uzyska informacji o przestępstwach określonych w art. 189a K.K., rozdziale XIX, art. 207 K.K. oraz ustawie o przeciwdziałaniu narkomanii (lub odpowiadających im czynach obcych); 2) wolontariusz nie byłby dopuszczony do działalności z dziećmi w kraju obywatelstwa lub krajach zamieszkiwania w ciągu ostatnich 10 lat; 3) wolontariusz figuruje w rejestrze o którym mowa w art. 4 ust. 1 pkt 1 ustawy o przeciwdziałaniu zagrożeniom przestępczością na tle seksualnym lub w rejestrze o którym mowa w art. 4 ust. 1 pkt 3 tej ustawy [1]. W przypadku wolontariusza niebędącego obywatelem UE organizator uzyskuje informacje z rejestrów karnych państw obywatelstwa i zamieszkania w ciągu ostatnich 10 lat (z wyjątkiem przypadków, gdy prawo tych państw nie przewiduje wydawania informacji do celów związanych z dziećmi) [2]. W przypadku wolontariusza będącego obywatelem UE organizator występuje do organów centralnych państwa obywatelstwa z zapytaniem o informacje lub uzyskuje od niego informacje z rejestrów karnych państw zamieszkania w ciągu ostatnich 10 lat (z wyjątkiem przypadków, gdy prawo tych państw nie przewiduje wydawania informacji do celów związanych z dziećmi) [4].

### `easy-48` (easy) – Recall: `1.000` | Emb. Sim: `0.785` | Czas: `2.7 s` | ocena: ✓ poprawna

- **Pytanie:** Czy na budowę tymczasowego obiektu na potrzeby Jamboree potrzebne jest pozwolenie na budowę?
- **Oczekiwane źródła:** DU/2026/1343 art. 12 ust. 1, DU/2026/1343 art. 12 ust. 3, DU/2026/1343 art. 12 ust. 4
- **Oczekiwana odpowiedź:** Nie – tymczasowy obiekt budowlany związany z organizacją Jamboree i przewidziany do rozbiórki do 31 grudnia 2027 r. wymaga zgłoszenia właściwemu organowi administracji architektoniczno-budowlanej (w postaci papierowej albo elektronicznej), w którym inwestor podaje termin rozbiórki.
- **Pobrane:** DU/2026/1343#art12, DU/2026/1343#art19, DU/2026/1343#art13, DU/2026/1343#art9, DU/2026/1343#art2
- **Cytowane:** [1] art. 12 ustawy o szczególnych rozwiązaniach związanych z organizacją XXVI Światowego Jamboree Skautowego w Rzeczypospolitej Polskiej w 2027 r. (Dz.U. 2026 poz. 1343)

> Na budowę tymczasowego obiektu związanego z organizacją Światowego Jamboree Skautowego, który ma być rozebrany do dnia 31 grudnia 2027 r., nie jest wymagane pozwolenie na budowę; wystarczy zgłoszenie właściwemu organowi administracji architektoniczno-budowlanej [1].

### `multi-1act-13` (multi) – Recall: `1.000` | Emb. Sim: `0.822` | Czas: `3.2 s` | ocena: ✓ poprawna

- **Pytanie:** Skaut z zagranicy potrzebuje wizy, żeby przyjechać na Jamboree. Czy zapłaci opłatę konsularną i co zrobić, żeby wniosek rozpatrzono szybko?
- **Oczekiwane źródła:** DU/2026/1343 art. 20, DU/2026/1343 art. 21 ust. 1
- **Oczekiwana odpowiedź:** Jest zwolniony z opłaty konsularnej za przyjęcie i rozpatrzenie wniosku o wizę krajową lub Schengen, jeśli dołączy potwierdzenie rejestracji udziału w Jamboree (lub inny dokument potwierdzający udział). Wniosek zostanie rozpatrzony bez zbędnej zwłoki, jeżeli zamiar ubiegania się o wizę zgłoszono konsulowi nie później niż 6 tygodni przed rozpoczęciem Jamboree.
- **Pobrane:** DU/2026/1343#art20, DU/2026/1343#art21, DU/2026/1343#art9, DU/2026/1343#art1, DU/2026/1343#art19
- **Cytowane:** [1] art. 20 ustawy o szczególnych rozwiązaniach związanych z organizacją XXVI Światowego Jamboree Skautowego w Rzeczypospolitej Polskiej w 2027 r. (Dz.U. 2026 poz. 1343); [2] art. 21 ustawy o szczególnych rozwiązaniach związanych z organizacją XXVI Światowego Jamboree Skautowego w Rzeczypospolitej Polskiej w 2027 r. (Dz.U. 2026 poz. 1343)

> Skaut z zagranicy nie musi zapłacić opłaty konsularnej, jeśli wraz z wnioskiem przedłoży potwierdzenie rejestracji udziału w Światowym Jamboree Skautowym albo inny dokument potwierdzający udział w tym wydarzeniu [1]. Aby wniosek został rozpatrzony bez zbędnej zwłoki, zgłoszenie zamiaru ubiegania się o wizy musi nastąpić nie później niż na 6 tygodni przed dniem rozpoczęcia Światowego Jamboree Skautowego [2].

### `easy-49` (easy) – Recall: `1.000` | Emb. Sim: `0.691` | Czas: `1.8 s` | ocena: ✓ poprawna

- **Pytanie:** Od kiedy Wojskowa Akademia Medyczna zacznie kształcić studentów?
- **Oczekiwane źródła:** DU/2026/821 art. 10
- **Oczekiwana odpowiedź:** Nie później niż od roku akademickiego 2027/2028.
- **Pobrane:** DU/2026/821#art10, DU/2026/821#art6/2, DU/2026/821#art5, DU/2026/821#art4, DU/2026/821#art2
- **Cytowane:** [1] art. 10 ustawy o utworzeniu Wojskowej Akademii Medycznej (Dz.U. 2026 poz. 821)

> Wojskowa Akademia Medyczna rozpocznie kształcenie nie później niż od roku akademickiego 2027/2028 [1].

### `easy-50` (easy) – Recall: `1.000` | Emb. Sim: `0.832` | Czas: `1.9 s` | ocena: ✓ poprawna

- **Pytanie:** Kiedy utworzono Wojskową Akademię Medyczną i kto sprawuje nad nią nadzór?
- **Oczekiwane źródła:** DU/2026/821 art. 1 ust. 1, DU/2026/821 art. 1 ust. 3
- **Oczekiwana odpowiedź:** Akademię utworzono z dniem 1 lipca 2026 r.; nadzór nad nią sprawuje Minister Obrony Narodowej.
- **Pobrane:** DU/2026/821#art1, DU/2026/821#art3, DU/2026/187#art4, DU/2026/821#art10, DU/2026/821#art5
- **Cytowane:** [1] art. 1 ustawy o utworzeniu Wojskowej Akademii Medycznej (Dz.U. 2026 poz. 821)

> Wojskową Akademię Medyczną utworzono z dniem 1 lipca 2026 r. [1]. Nadzór nad Akademią sprawuje Minister Obrony Narodowej [1].

### `easy-51` (easy) – Recall: `1.000` | Emb. Sim: `0.811` | Czas: `3.2 s` | ocena: ✓ poprawna

- **Pytanie:** Do jakich zawodów medycznych kształci Wojskowa Akademia Medyczna?
- **Oczekiwane źródła:** DU/2026/821 art. 4
- **Oczekiwana odpowiedź:** Kształci m.in. kandydatów do zawodowej służby wojskowej i żołnierzy zawodowych do zawodów: lekarza, lekarza dentysty, pielęgniarki, ratownika medycznego, farmaceuty lub fizjoterapeuty, ze szczególnym uwzględnieniem potrzeb Sił Zbrojnych.
- **Pobrane:** DU/2026/821#art4, DU/2026/821#art3, DU/2026/821#art2, DU/2026/821#art6/2, DU/2026/821#art5
- **Cytowane:** [1] art. 4 ustawy o utworzeniu Wojskowej Akademii Medycznej (Dz.U. 2026 poz. 821); [4] art. 6 ustawy o utworzeniu Wojskowej Akademii Medycznej (Dz.U. 2026 poz. 821)

> Wojskowa Akademia Medyczna kształci kandydatów do zawodowej służby wojskowej oraz żołnierzy zawodowych w zawodach: lekarza, lekarza dentysty, pielęgniarki, ratownika medycznego, farmaceuty lub fizjoterapeuty [1]. Ponadto może kształcić funkcjonariuszy służb podległych ministrowi właściwemu do spraw wewnętrznych lub przez niego nadzorowanych w zawodach: lekarza, pielęgniarki, ratownika medycznego lub fizjoterapeuty [4].

### `easy-52` (easy) – Recall: `1.000` | Emb. Sim: `0.865` | Czas: `2.2 s` | ocena: ✓ poprawna

- **Pytanie:** Jaką nazwą będzie się posługiwać Wojskowa Akademia Medyczna, jeśli nie uzyska kategorii naukowej co najmniej B+?
- **Oczekiwane źródła:** DU/2026/821 art. 2 ust. 2
- **Oczekiwana odpowiedź:** Jeśli w drugiej ewaluacji po utworzeniu nie uzyska kategorii A+, A albo B+ w co najmniej jednej dyscyplinie, posługuje się nazwą „Wojskowa Uczelnia Medyczna”.
- **Pobrane:** DU/2026/821#art2, DU/2026/821#art3, DU/2026/912#art82/4, DU/2026/821#art4, DU/2026/821#art10
- **Cytowane:** [1] art. 2 ustawy o utworzeniu Wojskowej Akademii Medycznej (Dz.U. 2026 poz. 821)

> Jeśli Wojskowa Akademia Medyczna nie uzyska kategorii naukowej A+, A albo B+ w co najmniej jednej dyscyplinie w następstwie drugiej po utworzeniu Akademii ewaluacji jakości działalności naukowej, posługuje się nazwą „Wojskowa Uczelnia Medyczna

### `easy-53` (easy) – Recall: `0.500` | Emb. Sim: `0.928` | Czas: `2.1 s` | ocena: ✓ poprawna

- **Pytanie:** Czyje tradycje kultywuje nowa Wojskowa Akademia Medyczna?
- **Oczekiwane źródła:** DU/2026/821 art. 13 ust. 1, DU/2026/821 art. 14 ust. 2
- **Oczekiwana odpowiedź:** Tradycje i symbolikę wojskową Wojskowej Akademii Medycznej imienia Generała Dywizji Bolesława Szareckiego w Łodzi (oraz dorobek i tradycje likwidowanego Wojskowego Centrum Kształcenia Medycznego w Łodzi).
- **Pobrane:** DU/2026/821#art13, DU/2026/821#art4, DU/2026/821#art2, DU/2026/821#art3, DU/2026/821#art5
- **Cytowane:** [1] art. 13 ustawy o utworzeniu Wojskowej Akademii Medycznej (Dz.U. 2026 poz. 821)

> Wojskowa Akademia Medyczna kultywuje tradycje i symbolikę wojskową Wojskowej Akademii Medycznej imienia Generała Dywizji Bolesława Szareckiego w Łodzi [1].

### `multi-1act-14` (multi) – Recall: `1.000` | Emb. Sim: `0.759` | Czas: `3.1 s` | ocena: ✓ poprawna

- **Pytanie:** Co stanie się z Wojskowym Centrum Kształcenia Medycznego w Łodzi i jego pracownikami po utworzeniu Wojskowej Akademii Medycznej?
- **Oczekiwane źródła:** DU/2026/821 art. 14 ust. 1, DU/2026/821 art. 14 ust. 3, DU/2026/821 art. 14 ust. 4, DU/2026/821 art. 1 ust. 1
- **Oczekiwana odpowiedź:** Minister Obrony Narodowej likwiduje Centrum nie później niż trzy miesiące od utworzenia Akademii (utworzonej 1 lipca 2026 r.). Pracownicy Centrum z dniem likwidacji stają się pracownikami Akademii, która przejmuje też jego należności, zobowiązania i prowadzone sprawy.
- **Pobrane:** DU/2026/821#art14, DU/2026/821#art13, DU/2026/821#art20, DU/2026/821#art1, DU/2026/821#art15
- **Cytowane:** [1] art. 14 ustawy o utworzeniu Wojskowej Akademii Medycznej (Dz.U. 2026 poz. 821)

> Wojskowe Centrum Kształcenia Medyczne w Łodzi zostanie likwidowane nie później niż w terminie trzech miesięcy od dnia utworzenia Akademii [1]. Pracownicy tego centrum stają się pracownikami Akademii zgodnie z przepisami Kodeksu pracy [1]. Należności i zobowiązania centrum przechodzą na Akademię [1]. Uczestnicy kursów prowadzonych przez centrum stają się uczestnikami innych form kształcenia w Akademii [1].

### `easy-54` (easy) – Recall: `0.500` | Emb. Sim: `0.564` | Czas: `2.9 s` | ocena: ✗ błędna (błąd wyszukiwania)

- **Pytanie:** Kto powołuje Przewodniczącego Komisji Rozwoju i Bezpieczeństwa Sztucznej Inteligencji i na jak długo?
- **Oczekiwane źródła:** DU/2026/1003 art. 28 ust. 1, DU/2026/1003 art. 28 ust. 4, DU/2026/1003 art. 125 ust. 2
- **Oczekiwana odpowiedź:** Sejm za zgodą Senatu, na 5-letnią kadencję; ta sama osoba może być Przewodniczącym najwyżej przez 2 kadencje.
- **Pobrane:** DU/2026/1003#art125, DU/2026/1003#art118, DU/2026/1003#art29, DU/2026/1003#art34, DU/2026/1003#art123
- **Cytowane:** [1] art. 125 ustawy o systemach sztucznej inteligencji (Dz.U. 2026 poz. 1003); [2] art. 118 ustawy o systemach sztucznej inteligencji (Dz.U. 2026 poz. 1003); [3] art. 29 ustawy o systemach sztucznej inteligencji (Dz.U. 2026 poz. 1003)

> Przewodniczącego Komisji Rozwoju i Bezpieczeństwa Sztucznej Inteligencji powołuje Sejm za zgodą Senatu w terminie 2 miesięcy od dnia wejścia w życie ustawy [2]. Kadencja Przewodniczącego wygasa przed upływem terminu, na jaki został powołany, w razie jego śmierci albo odwołania [3].

### `easy-55` (easy) – Recall: `1.000` | Emb. Sim: `0.945` | Czas: `2.5 s` | ocena: ✓ poprawna

- **Pytanie:** Ilu członków liczy Rada działająca przy Komisji Rozwoju i Bezpieczeństwa Sztucznej Inteligencji i jaka jest jej rola?
- **Oczekiwane źródła:** DU/2026/1003 art. 45 ust. 1, DU/2026/1003 art. 45 ust. 2
- **Oczekiwana odpowiedź:** Rada jest organem opiniodawczo-doradczym Komisji; liczy od 9 do 15 członków wybieranych przez Komisję na 2-letnią kadencję.
- **Pobrane:** DU/2026/1003#art125, DU/2026/1003#art45/3, DU/2026/1003#art45/1, DU/2026/1003#art45/2, DU/2026/1003#art5
- **Cytowane:** [2] art. 45 ustawy o systemach sztucznej inteligencji (Dz.U. 2026 poz. 1003); [3] art. 45 ustawy o systemach sztucznej inteligencji (Dz.U. 2026 poz. 1003)

> Rada działa jako organ opiniodawczo-doradczy Komisji [2]. W skład Rady wchodzi od 9 do 15 członków wybieranych przez Komisję na 2-letnią kadencję [3].

### `easy-56` (easy) – Recall: `1.000` | Emb. Sim: `0.636` | Czas: `2.3 s` | ocena: ✓ poprawna

- **Pytanie:** Ile kosztuje udział małej firmy w piaskownicy regulacyjnej dla sztucznej inteligencji?
- **Oczekiwane źródła:** DU/2026/1003 art. 93
- **Oczekiwana odpowiedź:** Dla mikro-, małych i średnich przedsiębiorców udział jest nieodpłatny. Opłata dla jednostek samorządu terytorialnego nie może przekroczyć dwukrotności, a dla pozostałych podmiotów – czterokrotności minimalnego wynagrodzenia.
- **Pobrane:** DU/2026/1003#art100, DU/2026/1003#art93, DU/2026/1003#art98, DU/2026/1003#art91/3, DU/2026/1003#art97
- **Cytowane:** [2] art. 93 ustawy o systemach sztucznej inteligencji (Dz.U. 2026 poz. 1003)

> Udział mikroprzedsiębiorców, małych i średnich przedsiębiorców w rozumieniu ustawy z dnia 6 marca 2018 r. – Prawo przedsiębiorców w piaskownicy regulacyjnej jest nieodpłatny [2].

### `easy-57` (easy) – Recall: `1.000` | Emb. Sim: `0.760` | Czas: `1.9 s` | ocena: ✓ poprawna

- **Pytanie:** W jakiej formie można złożyć skargę na system sztucznej inteligencji do Komisji?
- **Oczekiwane źródła:** DU/2026/1003 art. 59 ust. 1, DU/2026/1003 art. 59 ust. 3
- **Oczekiwana odpowiedź:** W postaci elektronicznej; jeśli nie jest to możliwe, dopuszcza się postać papierową. Skargę może złożyć osoba fizyczna, osoba prawna albo jednostka organizacyjna bez osobowości prawnej.
- **Pobrane:** DU/2026/1003#art59, DU/2026/1003#art18, DU/2026/1003#art34, DU/2026/1003#art58, DU/2026/1003#art29
- **Cytowane:** [1] art. 59 ustawy o systemach sztucznej inteligencji (Dz.U. 2026 poz. 1003); [3] art. 34 ustawy o systemach sztucznej inteligencji (Dz.U. 2026 poz. 1003)

> Skargę składa się w postaci elektronicznej. W przypadku braku możliwości jej złożenia w tej postaci dopuszcza się złożenie skargi w postaci papierowej [3].

### `easy-58` (easy) – Recall: `1.000` | Emb. Sim: `0.673` | Czas: `2.5 s` | ocena: ✓ poprawna

- **Pytanie:** Do kiedy Przewodniczący Komisji Rozwoju i Bezpieczeństwa Sztucznej Inteligencji składa sprawozdanie z działalności i komu?
- **Oczekiwane źródła:** DU/2026/1003 art. 26 ust. 1
- **Oczekiwana odpowiedź:** Do 31 marca przedstawia Sejmowi sprawozdanie z działalności Komisji za rok poprzedni.
- **Pobrane:** DU/2026/1003#art125, DU/2026/1003#art26/2, DU/2026/1003#art26/1, DU/2026/1003#art118, DU/2026/1003#art121
- **Cytowane:** [2] art. 26 ustawy o systemach sztucznej inteligencji (Dz.U. 2026 poz. 1003)

> Przewodniczący Komisji Rozwoju i Bezpieczeństwa Sztucznej Inteligencji składa sprawozdanie z działalności za rok poprzedni do dnia 31 marca [2]. Sprawozdanie przedstawia Sejmowi [2].

### `easy-59` (easy) – Recall: `0.000` | Emb. Sim: `0.150` | Czas: `1.9 s` | ocena: ✗ błędna (fałszywa odmowa)

- **Pytanie:** Jaka kara grozi za utrudnianie kontroli prowadzonej przez Komisję nadzorującą systemy AI?
- **Oczekiwane źródła:** DU/2026/1003 art. 112 ust. 1, DU/2026/1003 art. 112 ust. 2
- **Oczekiwana odpowiedź:** Kara ograniczenia wolności albo grzywny (także gdy sprawca działa w imieniu lub interesie osoby prawnej).
- **Pobrane:** DU/2026/1003#art63, DU/2026/1003#art48, DU/2026/1003#art4/1, DU/2026/1003#art52/2, DU/2026/1003#art57/2
- **Cytowane:** brak (odmowa)

> Wybrane ustawy z 2026 r. nie zawierają odpowiedzi na to pytanie.

### `multi-1act-15` (multi) – Recall: `0.500` | Emb. Sim: `0.751` | Czas: `5.7 s` | ocena: ✗ błędna (błąd wyszukiwania)

- **Pytanie:** Komisja nałożyła na firmę karę za naruszenie przepisów o AI. Gdzie można się odwołać i czy kara może zostać obniżona?
- **Oczekiwane źródła:** DU/2026/1003 art. 109 ust. 1, DU/2026/1003 art. 107 ust. 1, DU/2026/1003 art. 107 ust. 2
- **Oczekiwana odpowiedź:** Odwołanie przysługuje do Sądu Okręgowego w Warszawie – sądu ochrony konkurencji i konsumentów, wnoszone za pośrednictwem Komisji. Komisja może obniżyć karę o 10–50%, jeśli w ciągu 3 miesięcy od doręczenia decyzji firma wykonała działania wskazane w ostrzeżeniu, a naruszenie nie doprowadziło do śmierci ani poważnego uszczerbku na zdrowiu; może też odroczyć termin zapłaty lub rozłożyć karę na raty.
- **Pobrane:** DU/2026/1003#art109, DU/2026/1003#art63, DU/2026/187#art104, DU/2026/1003#art70/2, DU/2026/1003#art65
- **Cytowane:** [1] art. 109 ustawy o systemach sztucznej inteligencji (Dz.U. 2026 poz. 1003); [5] art. 65 ustawy o systemach sztucznej inteligencji (Dz.U. 2026 poz. 1003)

> Od decyzji w sprawie nałożenia administracyjnej kary pieniężnej przysługuje odwołanie do Sądu Okręgowego w Warszawie – sądu ochrony konkurencji i konsumentów za pośrednictwem Komisji [1]. Kara może zostać obniżona poprzez zawarcie układu w sprawie warunków nadzwyczajnego złagodzenia sankcji, w ramach którego Komisja może obniżyć wysokość administracyjnej kary pieniężnej nie mniej niż o 20 % i nie więcej niż o 70 %, a w przypadku określonym w art. 84 ust. 1 – nie mniej niż o 30 % i nie więcej niż o 90 % [5].

### `easy-60` (easy) – Recall: `1.000` | Emb. Sim: `0.930` | Czas: `2.3 s` | ocena: ✓ poprawna

- **Pytanie:** Od kiedy psycholog ma prawo wykonywania zawodu i kto prowadzi Rejestr Psychologów?
- **Oczekiwane źródła:** DU/2026/187 art. 5 ust. 1, DU/2026/187 art. 5 ust. 2
- **Oczekiwana odpowiedź:** Prawo wykonywania zawodu psycholog uzyskuje z dniem wpisu do Rejestru Psychologów. Rejestr prowadzi regionalna rada psychologów w systemie teleinformatycznym udostępnianym przez Krajową Radę Psychologów.
- **Pobrane:** DU/2026/187#art5/4, DU/2026/187#art5/1, DU/2026/187#art7, DU/2026/187#art15, DU/2026/187#art22
- **Cytowane:** [1] art. 5 ustawy o zawodzie psychologa oraz samorządzie zawodowym psychologów (Dz.U. 2026 poz. 187); [2] art. 5 ustawy o zawodzie psychologa oraz samorządzie zawodowym psychologów (Dz.U. 2026 poz. 187)

> Psycholog uzyskuje prawo wykonywania zawodu z dniem wpisu do Rejestru Psychologów [1]. Rejestr prowadzi regionalna rada psychologów, zwana dalej „regionalną radą” [2].

### `easy-61` (easy) – Recall: `1.000` | Emb. Sim: `0.857` | Czas: `3.0 s` | ocena: ✓ poprawna

- **Pytanie:** Ile czasu regionalna rada psychologów ma na decyzję w sprawie wpisu do Rejestru i jak odwołać się od odmowy?
- **Oczekiwane źródła:** DU/2026/187 art. 12 ust. 1, DU/2026/187 art. 12 ust. 3
- **Oczekiwana odpowiedź:** Uchwałę podejmuje się w ciągu 30 dni od doręczenia kompletnego wniosku. Od odmowy wpisu służy odwołanie do Krajowej Rady Psychologów w ciągu 14 dni od doręczenia uchwały.
- **Pobrane:** DU/2026/187#art12/2, DU/2026/187#art12/1, DU/2026/187#art37/2, DU/2026/187#art5/1, DU/2026/187#art15
- **Cytowane:** [1] art. 12 ustawy o zawodzie psychologa oraz samorządzie zawodowym psychologów (Dz.U. 2026 poz. 187); [2] art. 12 ustawy o zawodzie psychologa oraz samorządzie zawodowym psychologów (Dz.U. 2026 poz. 187)

> Regionalna rada psychologów podejmuje uchwałę w sprawie wpisu do Rejestru lub odmowy wpisu w terminie 30 dni od dnia doręczenia kompletnego wniosku o wpis [1]. Od uchwały w sprawie odmowy wpisu do Rejestru służy odwołanie do Krajowej Rady w terminie 14 dni od dnia doręczenia uchwały [2].

### `easy-62` (easy) – Recall: `1.000` | Emb. Sim: `0.778` | Czas: `3.1 s` | ocena: ✗ błędna (błąd generacji)

- **Pytanie:** Ile kosztuje wpis do Rejestru Psychologów i zaświadczenie o wpisie?
- **Oczekiwane źródła:** DU/2026/187 art. 13 ust. 1, DU/2026/187 art. 13 ust. 2, DU/2026/187 art. 13 ust. 3
- **Oczekiwana odpowiedź:** Opłata za wniosek o wpis nie może przekroczyć 10% przeciętnego miesięcznego wynagrodzenia w sektorze przedsiębiorstw z poprzedniego roku; za zaświadczenie o wpisie pobiera się 50 zł. Wniosek o zmianę danych lub skreślenie z Rejestru jest bezpłatny.
- **Pobrane:** DU/2026/187#art13/1, DU/2026/187#art6, DU/2026/187#art147/2, DU/2026/187#art13/2, DU/2026/187#art121
- **Cytowane:** [1] art. 13 ustawy o zawodzie psychologa oraz samorządzie zawodowym psychologów (Dz.U. 2026 poz. 187); [4] art. 13 ustawy o zawodzie psychologa oraz samorządzie zawodowym psychologów (Dz.U. 2026 poz. 187)

> Koszt wniosku o wpis do Rejestru wynosi niewyższej niż 10 % przeciętnego miesięcznego wynagrodzenia w sektorze przedsiębiorstw bez wypłat nagród z zysku za ubiegły rok, ogłaszanego przez Prezesa Głównego Urzędu Statystycznego w Dzienniku Urzędowym Rzeczypospolitej Polskiej „Monitor Polski

### `easy-63` (easy) – Recall: `1.000` | Emb. Sim: `0.540` | Czas: `1.6 s` | ocena: ✓ poprawna

- **Pytanie:** Gdzie jest siedziba Krajowej Izby Psychologów?
- **Oczekiwane źródła:** DU/2026/187 art. 33
- **Oczekiwana odpowiedź:** W Warszawie.
- **Pobrane:** DU/2026/187#art33, DU/2026/187#art45/1, DU/2026/187#art43, DU/2026/187#art51, DU/2026/187#art47/1
- **Cytowane:** [1] art. 33 ustawy o zawodzie psychologa oraz samorządzie zawodowym psychologów (Dz.U. 2026 poz. 187)

> Siedzibą Krajowej Izby jest Warszawa [1].

### `easy-64` (easy) – Recall: `1.000` | Emb. Sim: `0.518` | Czas: `1.6 s` | ocena: ✓ poprawna

- **Pytanie:** Ile trwa kadencja organów samorządu psychologów?
- **Oczekiwane źródła:** DU/2026/187 art. 38 ust. 1, DU/2026/187 art. 38 ust. 3
- **Oczekiwana odpowiedź:** 4 lata; tej samej funkcji w tym samym organie nie można sprawować dłużej niż przez dwie następujące po sobie kadencje.
- **Pobrane:** DU/2026/187#art38/1, DU/2026/187#art38/2, DU/2026/187#art31, DU/2026/187#art50, DU/2026/187#art49
- **Cytowane:** [1] art. 38 ustawy o zawodzie psychologa oraz samorządzie zawodowym psychologów (Dz.U. 2026 poz. 187)

> Kadencja organów samorządu psychologów trwa 4 lata [1].

### `easy-65` (easy) – Recall: `1.000` | Emb. Sim: `0.616` | Czas: `5.7 s` | ocena: ✓ poprawna

- **Pytanie:** Jakie kary może orzec sąd dyscyplinarny wobec psychologa?
- **Oczekiwane źródła:** DU/2026/187 art. 94 ust. 1
- **Oczekiwana odpowiedź:** Upomnienie, naganę, karę pieniężną, ograniczenie zakresu czynności zawodowych na 6 miesięcy do 2 lat, zawieszenie prawa wykonywania zawodu na rok do 5 lat oraz pozbawienie prawa wykonywania zawodu.
- **Pobrane:** DU/2026/187#art94/2, DU/2026/187#art100, DU/2026/187#art94/1, DU/2026/187#art105, DU/2026/187#art93
- **Cytowane:** [3] art. 94 ustawy o zawodzie psychologa oraz samorządzie zawodowym psychologów (Dz.U. 2026 poz. 187)

> Sąd dyscyplinarny może orzec następujące kary dyscyplinarne:
> 1) upomnienie [3];
> 2) naganę [3];
> 3) karę pieniężną [3];
> 4) ograniczenie zakresu czynności w wykonywaniu zawodu psychologa na okres od 6 miesięcy do 2 lat [3];
> 5) zawieszenie prawa wykonywania zawodu psychologa na okres od roku do 5 lat [3];
> 6) pozbawienie prawa wykonywania zawodu psychologa [3].
> Obok kary dyscyplinarnej, o której mowa w ust. 1 pkt 1–4, można orzec dodatkowo zakaz wykonywania opieki na okres od roku do 5 lat [3]. Obok kary dyscyplinarnej, o której mowa w ust. 1 pkt 5, orzeka się dodatkowo zakaz wykonywania opieki co najmniej na okres zawieszenia prawa wykonywania zawodu psychologa [3]. Obok kary dyscyplinarnej można orzec dodatkowo obowiązek przeproszenia pokrzywdzonego [3].

### `easy-66` (easy) – Recall: `1.000` | Emb. Sim: `0.650` | Czas: `4.2 s` | ocena: ✓ poprawna

- **Pytanie:** Psycholog chce na rok przerwać wykonywanie zawodu. Co musi zrobić i czy nadal płaci składki członkowskie?
- **Oczekiwane źródła:** DU/2026/187 art. 30 ust. 1, DU/2026/187 art. 30 ust. 2
- **Oczekiwana odpowiedź:** Musi niezwłocznie zgłosić to pisemnie właściwej regionalnej radzie. W czasie przerwy nadal płaci składki członkowskie i podlega odpowiedzialności dyscyplinarnej, ale jest zwolniony z obowiązku ustawicznego rozwoju zawodowego.
- **Pobrane:** DU/2026/187#art30, DU/2026/187#art22, DU/2026/187#art147/1, DU/2026/187#art38/1, DU/2026/187#art14/2
- **Cytowane:** [1] art. 30 ustawy o zawodzie psychologa oraz samorządzie zawodowym psychologów (Dz.U. 2026 poz. 187)

> Psycholog, który zamierza zaprzestać wykonywania zawodu przez czas określony (w tym na rok), zgłasza to niezwłocznie właściwej regionalnej radzie w formie pisemnej [1]. W okresie zaprzestania wykonywania zawodu psycholog podlega obowiązkowi opłacania składek członkowskich [1].

### `multi-1act-16` (multi) – Recall: `0.500` | Emb. Sim: `0.896` | Czas: `2.9 s` | ocena: ✓ poprawna

- **Pytanie:** Osoba bez prawa wykonywania zawodu przedstawia się jako psycholog i prowadzi sesje terapeutyczne. Jakie kary jej grożą?
- **Oczekiwane źródła:** DU/2026/187 art. 126 ust. 1, DU/2026/187 art. 127 ust. 1
- **Oczekiwana odpowiedź:** Za posługiwanie się tytułem zawodowym psychologa bez prawa wykonywania zawodu grozi kara grzywny, a za udzielanie świadczeń psychologicznych bez tego prawa – grzywna albo kara ograniczenia wolności.
- **Pobrane:** DU/2026/187#art119, DU/2026/187#art128, DU/2026/187#art30, DU/2026/187#art127, DU/2026/187#art23/2
- **Cytowane:** [4] art. 127 ustawy o zawodzie psychologa oraz samorządzie zawodowym psychologów (Dz.U. 2026 poz. 187)

> Osoba, która udziela świadczeń psychologicznych nie posiadając prawa wykonywania zawodu psychologa, podlega grzywnie albo karze ograniczenia wolności [4]. Jeśli sprawca działa w celu osiągnięcia korzyści majątkowej lub wprowadza w błąd co do posiadania prawa wykonywania zawodu psychologa, podlega grzywnie, karze ograniczenia wolności albo pozbawienia wolności do roku [4].

### `multi-1act-17` (multi) – Recall: `0.750` | Emb. Sim: `0.728` | Czas: `4.0 s` | ocena: ✗ błędna (błąd wyszukiwania)

- **Pytanie:** Czy psycholog zaraz po wpisie do Rejestru może pracować samodzielnie i czy musi współpracować z opiekunem? Jak długo?
- **Oczekiwane źródła:** DU/2026/187 art. 22 ust. 1, DU/2026/187 art. 17 ust. 1, DU/2026/187 art. 18 ust. 1, DU/2026/187 art. 20 ust. 1
- **Oczekiwana odpowiedź:** Tak, od dnia wpisu wykonuje zawód samodzielnie. Jednocześnie współpracuje z opiekunem w sprawach rozwoju zawodowego – regionalna rada wskazuje opiekuna w ciągu 30 dni od wpisu, a współpraca trwa od 9 do 24 miesięcy.
- **Pobrane:** DU/2026/187#art147/2, DU/2026/187#art17/1, DU/2026/187#art5/1, DU/2026/187#art20/1, DU/2026/187#art18
- **Cytowane:** [2] art. 17 ustawy o zawodzie psychologa oraz samorządzie zawodowym psychologów (Dz.U. 2026 poz. 187); [5] art. 18 ustawy o zawodzie psychologa oraz samorządzie zawodowym psychologów (Dz.U. 2026 poz. 187)

> Psycholog nie może wykonywać zawodu samodzielnie zaraz po wpisie do Rejestru; jest obowiązany współpracować z opiekunem. Okres współpracy wynosi co najmniej 9 miesięcy i nie może przekroczyć 24 miesięcy [2].

### `easy-67` (easy) – Recall: `1.000` | Emb. Sim: `0.629` | Czas: `1.6 s` | ocena: ✓ poprawna

- **Pytanie:** Jakie organy ma związek metropolitalny w województwie pomorskim?
- **Oczekiwane źródła:** DU/2026/912 art. 26 ust. 1
- **Oczekiwana odpowiedź:** Zgromadzenie (organ stanowiący i kontrolny) oraz zarząd (organ wykonawczy).
- **Pobrane:** DU/2026/912#art3, DU/2026/912#art26, DU/2026/912#art1, DU/2026/912#art52, DU/2026/912#art42
- **Cytowane:** [2] art. 26 ustawy o związku metropolitalnym w województwie pomorskim (Dz.U. 2026 poz. 912)

> Organami związku metropolitalnego są zgromadzenie i zarząd [2].

### `easy-68` (easy) – Recall: `0.000` | Emb. Sim: `0.608` | Czas: `3.0 s` | ocena: ✗ błędna (błąd wyszukiwania)

- **Pytanie:** Kto zasiada w zgromadzeniu związku metropolitalnego w województwie pomorskim?
- **Oczekiwane źródła:** DU/2026/912 art. 29 ust. 1, DU/2026/912 art. 29 ust. 2
- **Oczekiwana odpowiedź:** Delegaci jednostek samorządu terytorialnego wchodzących w skład związku: wójtowie (burmistrzowie, prezydenci miast) i starostowie powiatów lub osoby przez nich upoważnione.
- **Pobrane:** DU/2026/912#art28, DU/2026/912#art30, DU/2026/912#art97, DU/2026/912#art43, DU/2026/912#art57
- **Cytowane:** [2] art. 30 ustawy o związku metropolitalnym w województwie pomorskim (Dz.U. 2026 poz. 912)

> Do zgromadzenia z głosem doradczym uczestniczą marszałek województwa pomorskiego oraz, w przypadku włączenia jednostki samorządu terytorialnego spoza województwa pomorskiego do związku metropolitalnego, także marszałek tego województwa. Uczestniczą również przedstawiciele środowiska naukowego, organizacji pozarządowych oraz samorządu gospodarczego wskazani na zasadach określonych w statucie związku metropolitalnego [2].

### `easy-69` (easy) – Recall: `1.000` | Emb. Sim: `0.679` | Czas: `2.7 s` | ocena: ✓ poprawna

- **Pytanie:** Ile procent budżetu związek metropolitalny w województwie pomorskim może wydać na działalność administracyjną?
- **Oczekiwane źródła:** DU/2026/912 art. 53 ust. 1
- **Oczekiwana odpowiedź:** Nie więcej niż 5% budżetu (łącznie na obsługę organów, koszty biurowe, doradztwo i obsługę prawną oraz promocję działalności związku).
- **Pobrane:** DU/2026/912#art60, DU/2026/912#art53, DU/2026/912#art48/1, DU/2026/912#art52, DU/2026/912#art77/2
- **Cytowane:** [2] art. 53 ustawy o związku metropolitalnym w województwie pomorskim (Dz.U. 2026 poz. 912)

> Łączna wysokość wydatków przeznaczonych przez związek metropolitalny na działalność administracyjną, w tym obsługę organów, koszty biurowe, doradztwo i obsługę prawną oraz promocję działalności, nie może przekraczać 5 % jego budżetu [2].

### `easy-70` (easy) – Recall: `1.000` | Emb. Sim: `0.660` | Czas: `3.2 s` | ocena: ✓ poprawna

- **Pytanie:** Jaki udział w podatku PIT ma związek metropolitalny w województwie pomorskim?
- **Oczekiwane źródła:** DU/2026/912 art. 62 ust. 1
- **Oczekiwana odpowiedź:** 0,49% od dochodów podatników zamieszkałych w gminach wchodzących w skład związku oraz 0,14% od podatników z gmin niewchodzących do związku, ale położonych w powiatach wchodzących w jego skład.
- **Pobrane:** DU/2026/912#art3, DU/2026/912#art63/1, DU/2026/912#art52, DU/2026/912#art62/1, DU/2026/912#art60
- **Cytowane:** [4] art. 62 ustawy o związku metropolitalnym w województwie pomorskim (Dz.U. 2026 poz. 912)

> Związek metropolitalny w województwie pomorskim ma udział w podatku dochodowym od osób fizycznych (PIT) wynoszący 0,49 % dla podatników zamieszkałych w gminach wchodzących w skład związku oraz 0,14 % dla podatników zamieszkałych w gminach niewchodzących w skład związku, ale położonych w granicach powiatów wchodzących w skład związku [4].

### `easy-71` (easy) – Recall: `0.000` | Emb. Sim: `0.692` | Czas: `3.0 s` | ocena: ✓ poprawna

- **Pytanie:** Czy związek metropolitalny na Pomorzu zajmuje się transportem publicznym?
- **Oczekiwane źródła:** DU/2026/912 art. 13 ust. 1
- **Oczekiwana odpowiedź:** Tak. Do jego zadań należy m.in. planowanie i organizowanie metropolitalnych przewozów pasażerskich, rozwój i integracja publicznego transportu zbiorowego oraz planowanie i integracja zrównoważonej mobilności miejskiej.
- **Pobrane:** DU/2026/912#art95, DU/2026/912#art3, DU/2026/912#art78, DU/2026/912#art50, DU/2026/912#art91
- **Cytowane:** [1] art. 95 ustawy o związku metropolitalnym w województwie pomorskim (Dz.U. 2026 poz. 912)

> Tak, związek metropolitalny w województwie pomorskim zajmuje się organizacją publicznego transportu zbiorowego. Z dniem utworzenia staje się organizatorem w zakresie metropolitalnych przewozów pasażerskich [1]. Po upływie 12 miesięcy od dnia utworzenia staje się również organizatorem komunikacji miejskiej, co najmniej na obszarze miast na prawach powiatu wchodzących w skład związku [1].

### `multi-1act-18` (multi) – Recall: `0.000` | Emb. Sim: `0.170` | Czas: `1.4 s` | ocena: ✗ błędna (fałszywa odmowa)

- **Pytanie:** Od kiedy związek metropolitalny w województwie pomorskim zaczyna wykonywać zadania i kto kieruje nim, zanim powstaną jego organy?
- **Oczekiwane źródła:** DU/2026/912 art. 10 ust. 1, DU/2026/912 art. 11 ust. 1, DU/2026/912 art. 11 ust. 2
- **Oczekiwana odpowiedź:** Związek powstaje z dniem wejścia w życie rozporządzenia Rady Ministrów, a zadania publiczne zaczyna wykonywać po upływie 3 miesięcy. Do pierwszej sesji zgromadzenia i do wyboru zarządu ich kompetencje wykonuje pełnomocnik do spraw utworzenia związku – prezydent miasta Gdańska.
- **Pobrane:** DU/2026/912#art3, DU/2026/912#art25, DU/2026/912#art41, DU/2026/912#art13/3, DU/2026/912#art50
- **Cytowane:** brak (odmowa)

> Wybrane ustawy z 2026 r. nie zawierają odpowiedzi na to pytanie.

### `easy-72` (easy) – Recall: `1.000` | Emb. Sim: `0.772` | Czas: `2.4 s` | ocena: ✓ poprawna

- **Pytanie:** Kto wydaje zezwolenie na wyniesienie satelity w przestrzeń kosmiczną i w jakim terminie?
- **Oczekiwane źródła:** DU/2026/465 art. 11 ust. 1, DU/2026/465 art. 16 ust. 1
- **Oczekiwana odpowiedź:** Prezes Polskiej Agencji Kosmicznej, w drodze decyzji; udziela zezwolenia albo odmawia w terminie 6 miesięcy od złożenia kompletnego wniosku.
- **Pobrane:** DU/2026/465#art11, DU/2026/465#art16, DU/2026/465#art2/1, DU/2026/465#art2/3, DU/2026/465#art23
- **Cytowane:** [1] art. 11 ustawy o działalności kosmicznej (Dz.U. 2026 poz. 465); [2] art. 16 ustawy o działalności kosmicznej (Dz.U. 2026 poz. 465)

> Zezwolenie na wyniesienie satelity w przestrzeń kosmiczną wydaje Prezes Agencji [1]. Termin wydania zezwolenia wynosi 6 miesięcy od dnia złożenia kompletnego wniosku [2].

### `easy-73` (easy) – Recall: `1.000` | Emb. Sim: `0.732` | Czas: `4.4 s` | ocena: ✓ poprawna

- **Pytanie:** Ile wynosi opłata za wniosek o zezwolenie na działalność kosmiczną?
- **Oczekiwane źródła:** DU/2026/465 art. 26 ust. 1, DU/2026/465 art. 26 ust. 2
- **Oczekiwana odpowiedź:** 150% przeciętnego wynagrodzenia w gospodarce narodowej obowiązującego w dniu złożenia wniosku; uczelnie i inne instytucje systemu szkolnictwa wyższego i nauki płacą jedną trzecią tej opłaty.
- **Pobrane:** DU/2026/465#art25, DU/2026/465#art22/1, DU/2026/465#art51, DU/2026/465#art17/1, DU/2026/465#art26
- **Cytowane:** [5] art. 26 ustawy o działalności kosmicznej (Dz.U. 2026 poz. 465)

> Wysokość opłaty za wniosek o udzielenie zezwolenia wynosi 150 % kwoty przeciętnego wynagrodzenia w gospodarce narodowej, ogłaszanego przez Prezesa Głównego Urzędu Statystycznego w Dzienniku Urzędowym Rzeczypospolitej Polskiej „Monitor Polski" na podstawie art. 20 pkt 1 lit. a ustawy z dnia 17 grudnia 1998 r. o emeryturach i rentach z Funduszu Ubezpieczeń Społecznych, obowiązującego w dniu złożenia wniosku [5]. W przypadku gdy opłata jest pobierana od instytucji tworzących system szkolnictwa wyższego i nauki, pobiera się trzecią część tej opłaty [5].

### `easy-74` (easy) – Recall: `1.000` | Emb. Sim: `0.833` | Czas: `2.1 s` | ocena: ✓ poprawna

- **Pytanie:** Czy operator satelity odpowiada za szkody wyrządzone na Ziemi przez jego obiekt kosmiczny, jeśli nie ponosi winy?
- **Oczekiwane źródła:** DU/2026/465 art. 28 ust. 1, DU/2026/465 art. 28 ust. 2
- **Oczekiwana odpowiedź:** Tak. Za szkody na powierzchni Ziemi lub wyrządzone statkowi powietrznemu w locie operator odpowiada niezależnie od winy, także przy sile wyższej; odpowiedzialności tej nie można wyłączyć ani ograniczyć.
- **Pobrane:** DU/2026/465#art29, DU/2026/465#art27, DU/2026/465#art28, DU/2026/465#art30/1, DU/2026/465#art30/2
- **Cytowane:** [3] art. 28 ustawy o działalności kosmicznej (Dz.U. 2026 poz. 465)

> Tak, operator odpowiada za szkody wyrządzone na powierzchni Ziemi niezależnie od winy. Odpowiedzialność cywilną można wyłączyć ani ograniczyć [3].

### `easy-75` (easy) – Recall: `1.000` | Emb. Sim: `0.638` | Czas: `1.9 s` | ocena: ✓ poprawna

- **Pytanie:** W jakim terminie Prezes Polskiej Agencji Kosmicznej wpisuje obiekt kosmiczny do Rejestru?
- **Oczekiwane źródła:** DU/2026/465 art. 47 ust. 1, DU/2026/465 art. 47 ust. 2
- **Oczekiwana odpowiedź:** W terminie 7 dni od wpływu zgłoszenia; jeśli zgłoszenie jest niekompletne, operator ma 14 dni na uzupełnienie, a termin biegnie od nowa.
- **Pobrane:** DU/2026/465#art71, DU/2026/465#art47, DU/2026/465#art49, DU/2026/465#art44, DU/2026/465#art29
- **Cytowane:** [2] art. 47 ustawy o działalności kosmicznej (Dz.U. 2026 poz. 465)

> Prezes Agencji dokonuje wpisu do Rejestru w terminie 7 dni od dnia wpływu zgłoszenia [2].

### `easy-76` (easy) – Recall: `0.000` | Emb. Sim: `0.245` | Czas: `1.7 s` | ocena: ✗ błędna (fałszywa odmowa)

- **Pytanie:** Jaka kara grozi za prowadzenie działalności kosmicznej bez zezwolenia?
- **Oczekiwane źródła:** DU/2026/465 art. 61
- **Oczekiwana odpowiedź:** Kara pieniężna nieprzekraczająca pięćsetkrotności przeciętnego wynagrodzenia obowiązującego w dniu wydania decyzji o jej nałożeniu.
- **Pobrane:** DU/2026/465#art12/2, DU/2026/465#art1, DU/2026/465#art25, DU/2026/465#art11, DU/2026/465#art21/1
- **Cytowane:** brak (odmowa)

> Wybrane ustawy z 2026 r. nie zawierają odpowiedzi na to pytanie.

### `multi-1act-19` (multi) – Recall: `0.500` | Emb. Sim: `0.699` | Czas: `6.5 s` | ocena: ✗ błędna (błąd wyszukiwania)

- **Pytanie:** Znalazłem na polu przedmiot, który może być kawałkiem satelity. Co muszę zrobić i czy mogę go zabrać?
- **Oczekiwane źródła:** DU/2026/465 art. 57 ust. 1, DU/2026/465 art. 57 ust. 2, DU/2026/465 art. 58
- **Oczekiwana odpowiedź:** Trzeba niezwłocznie poinformować Policję (która w ciągu 24 godzin informuje Prezesa Polskiej Agencji Kosmicznej). Rzeczy nie wolno przenosić bez zgody Policji, chyba że jest to konieczne do ratowania życia, zdrowia, mienia lub zapobieżenia niebezpieczeństwu – wtedy przed przeniesieniem należy utrwalić obraz jej położenia.
- **Pobrane:** DU/2026/465#art58, DU/2026/187#art108, DU/2026/1003#art72, DU/2026/465#art60, DU/2026/465#art59
- **Cytowane:** [1] art. 58 ustawy o działalności kosmicznej (Dz.U. 2026 poz. 465); [2] art. 108 ustawy o zawodzie psychologa oraz samorządzie zawodowym psychologów (Dz.U. 2026 poz. 187); [3] art. 72 ustawy o systemach sztucznej inteligencji (Dz.U. 2026 poz. 1003); [4] art. 60 ustawy o działalności kosmicznej (Dz.U. 2026 poz. 465); [5] art. 59 ustawy o działalności kosmicznej (Dz.U. 2026 poz. 465)

> Znalazłeś rzecz, o której istnieje podejrzenie, że jest śmieciem kosmicznym (art. 57 ust. 1 ustawy o działalności kosmicznej). Nie możesz jej przenosić z miejsca znalezienia bez zgody Policji [1]. Możesz ją usunąć lub zmienić położenie tylko w razie konieczności ratowania życia, zdrowia, mienia lub zapobieżenia niebezpieczeństwu grożącemu ze strony tej rzeczy [2]. Jeśli dokonujesz takich działań, musisz utrwalać dostępnymi środkami obraz jej położenia przed zmianą [3]. Rzecz ta musi być przechowywana przez Prezes Agencji w sposób zapewniający jej zabezpieczenie i wskazujący miejsce oraz czas przechowywania [4]. Działania na miejscu znalezienia muszą być prowadzone w sposób, który w jak najmniejszym stopniu naruszy stan rzeczy, aby nie doszło do jej zniszczenia lub zatarcia śladów [5].

### `easy-77` (easy) – Recall: `1.000` | Emb. Sim: `0.665` | Czas: `2.0 s` | ocena: ✓ poprawna

- **Pytanie:** Kto pełni w Polsce rolę Centralnego Organu Technicznego Eurodac?
- **Oczekiwane źródła:** DU/2026/760 art. 3 ust. 1
- **Oczekiwana odpowiedź:** Komendant Główny Policji, który wyznacza w tym celu komórkę organizacyjną Komendy Głównej Policji.
- **Pobrane:** DU/2026/760#art3/2, DU/2026/760#art3/1, DU/2026/760#art8/1, DU/2026/760#art5/2, DU/2026/985#art15
- **Cytowane:** [1] art. 3 ustawy o udziale Rzeczypospolitej Polskiej w systemie Eurodac (Dz.U. 2026 poz. 760)

> Komendant Główny Policji pełni rolę Centralnego Organu Technicznego Eurodac [1].

### `easy-78` (easy) – Recall: `0.000` | Emb. Sim: `0.278` | Czas: `1.6 s` | ocena: ✗ błędna (fałszywa odmowa)

- **Pytanie:** W jakim terminie pobrane od cudzoziemca dane biometryczne trzeba przesłać do krajowego punktu dostępu Eurodac?
- **Oczekiwane źródła:** DU/2026/760 art. 17 ust. 1
- **Oczekiwana odpowiedź:** Niezwłocznie, drogą elektroniczną, nie później niż w ciągu 48 godzin od pobrania danych biometrycznych.
- **Pobrane:** DU/2026/760#art11, DU/2026/760#art9/1, DU/2026/760#art34, DU/2026/760#art10, DU/2026/760#art15
- **Cytowane:** brak (odmowa)

> Wybrane ustawy z 2026 r. nie zawierają odpowiedzi na to pytanie.

### `easy-79` (easy) – Recall: `1.000` | Emb. Sim: `0.846` | Czas: `4.3 s` | ocena: ✓ poprawna

- **Pytanie:** Co dzieje się z danymi cudzoziemca w systemie Eurodac, gdy uzyska on polskie obywatelstwo?
- **Oczekiwane źródła:** DU/2026/760 art. 20 ust. 1, DU/2026/760 art. 20 ust. 3
- **Oczekiwana odpowiedź:** Szef Urzędu do Spraw Cudzoziemców usuwa dane tej osoby z systemu Eurodac i informuje o tym krajowy punkt dostępu.
- **Pobrane:** DU/2026/760#art15, DU/2026/760#art20, DU/2026/760#art26/1, DU/2026/760#art7/2, DU/2026/760#art23
- **Cytowane:** [2] art. 20 ustawy o udziale Rzeczypospolitej Polskiej w systemie Eurodac (Dz.U. 2026 poz. 760)

> Gdy osoba, której dane zostały przesłane do systemu Eurodac na podstawie art. 9–15 ustawy o udziale Rzeczypospolitej Polskiej w systemie Eurodac (Dz.U. 2026 poz. 760), uzyska obywatelstwo polskie zgodnie z przepisami ustawy z dnia 2 kwietnia 2009 r. o obywatelstwie polskim, Szef Urzędu do Spraw Cudzoziemców usuwa dane tej osoby z systemu Eurodac zgodnie z art. 30 ust. 1 akapit pierwszy rozporządzenia 2024/1358 [2]. Po usunięciu danych Szef Urzędu do Spraw Cudzoziemców przekazuje do NAP Eurodac informację o usunięciu danych [2].

### `easy-80` (easy) – Recall: `1.000` | Emb. Sim: `0.391` | Czas: `2.2 s` | ocena: ✓ poprawna

- **Pytanie:** Jak często Prezes UODO kontroluje przetwarzanie danych Eurodac na potrzeby ochrony porządku publicznego?
- **Oczekiwane źródła:** DU/2026/760 art. 27 ust. 2
- **Oczekiwana odpowiedź:** Raz w roku.
- **Pobrane:** DU/2026/760#art27, DU/2026/760#art30, DU/2026/760#art7/1, DU/2026/760#art28/1, DU/2026/760#art5/3
- **Cytowane:** [2] art. 30 ustawy o udziale Rzeczypospolitej Polskiej w systemie Eurodac (Dz.U. 2026 poz. 760)

> Prezes Urzędu Ochrony Danych Osobowych przeprowadza raz w roku kontrolę przetwarzania danych osobowych na potrzeby ochrony porządku publicznego [2].

### `easy-81` (easy) – Recall: `1.000` | Emb. Sim: `0.773` | Czas: `2.3 s` | ocena: ✓ poprawna

- **Pytanie:** Kiedy wchodzi w życie ustawa o udziale Polski w systemie Eurodac?
- **Oczekiwane źródła:** DU/2026/760 art. 41
- **Oczekiwana odpowiedź:** Z dniem 12 czerwca 2026 r., z wyjątkiem art. 19 oraz art. 28 ust. 6 i 7, które weszły w życie z dniem następującym po dniu ogłoszenia.
- **Pobrane:** DU/2026/760#art41, DU/2026/760#art1, DU/2026/760#art40, DU/2026/760#art23, DU/2026/760#art33/3
- **Cytowane:** [1] art. 41 ustawy o udziale Rzeczypospolitej Polskiej w systemie Eurodac (Dz.U. 2026 poz. 760)

> Ustawa wchodzi w życie z dniem 12 czerwca 2026 r., z wyjątkiem art. 19 oraz art. 28 ust. 6 i 7, które wchodzą w życie z dniem następującym po dniu ogłoszenia [1].

### `multi-1act-20` (multi) – Recall: `0.500` | Emb. Sim: `0.734` | Czas: `5.6 s` | ocena: ✗ błędna (błąd wyszukiwania)

- **Pytanie:** Cudzoziemiec uważa, że jego dane w systemie Eurodac są błędne i przez to poniósł szkodę. Do kogo ma się zwrócić o sprostowanie i czy przysługuje mu odszkodowanie?
- **Oczekiwane źródła:** DU/2026/760 art. 26 ust. 1, DU/2026/760 art. 26 ust. 2, DU/2026/760 art. 31 ust. 1
- **Oczekiwana odpowiedź:** O dostęp, sprostowanie, uzupełnienie lub usunięcie danych zwraca się do organu, który pobrał jego dane (a jeśli dane przesłało inne państwo UE – do dowolnego organu uprawnionego do ich pobierania). Za szkodę lub krzywdę wyrządzoną naruszeniem przepisów przysługuje mu odszkodowanie lub zadośćuczynienie od organu, który te przepisy naruszył.
- **Pobrane:** DU/2026/760#art26/1, DU/2026/760#art1, DU/2026/760#art23, DU/2026/760#art26/2, DU/2026/760#art8/1
- **Cytowane:** [1] art. 26 ustawy o udziale Rzeczypospolitej Polskiej w systemie Eurodac (Dz.U. 2026 poz. 760); [2] art. 1 ustawy o udziale Rzeczypospolitej Polskiej w systemie Eurodac (Dz.U. 2026 poz. 760); [3] art. 23 ustawy o udziale Rzeczypospolitej Polskiej w systemie Eurodac (Dz.U. 2026 poz. 760)

> Cudzoziemiec może zwrócić się z wnioskiem w sprawie sprostowania lub usunięcia danych osobowych zapisanych w systemie Eurodac do organu, który pobrał jego dane zgodnie z art. 9–15 [1]. W przypadku, gdy dane zostały przesłane przez inne państwo członkowskie, wniosek można złożyć do dowolnego organu uprawnionego do pobrania danych [2]. Ustawa nie zawiera informacji na temat przysługującego odszkodowania za poniesione szkody wynikłe z błędnych danych [3].

### `easy-82` (easy) – Recall: `1.000` | Emb. Sim: `0.923` | Czas: `1.6 s` | ocena: ✓ poprawna

- **Pytanie:** Czy jedna osoba może mieć kilka osobistych kont inwestycyjnych (OKI)?
- **Oczekiwane źródła:** DU/2026/1098 art. 3 ust. 1, DU/2026/1098 art. 3 ust. 3
- **Oczekiwana odpowiedź:** Tak, inwestujący może zawrzeć więcej niż jedną umowę o prowadzenie OKI (ale na danym OKI aktywa gromadzi tylko jeden inwestujący).
- **Pobrane:** DU/2026/1098#art3, DU/2026/1098#art20, DU/2026/1098#art12, DU/2026/1098#art8, DU/2026/1098#art36
- **Cytowane:** [3] art. 12 ustawy o osobistych kontach inwestycyjnych (Dz.U. 2026 poz. 1098)

> Tak, inwestujący jest uprawniony do zawarcia więcej niż jednej umowy o prowadzenie OKI [3].

### `easy-83` (easy) – Recall: `0.000` | Emb. Sim: `0.272` | Czas: `1.6 s` | ocena: ✗ błędna (fałszywa odmowa)

- **Pytanie:** Do kiedy trzeba złożyć zeznanie i zapłacić podatek od wartości aktywów zgromadzonych na OKI?
- **Oczekiwane źródła:** DU/2026/1098 art. 29 ust. 1
- **Oczekiwana odpowiedź:** Zeznanie składa się przez e-Urząd Skarbowy od 15 marca do 31 maja roku następującego po roku podatkowym; podatek trzeba wpłacić do 31 maja tego roku.
- **Pobrane:** DU/2026/1098#art22, DU/2026/1098#art27/1, DU/2026/1098#art30, DU/2026/1098#art1, DU/2026/1098#art27/2
- **Cytowane:** brak (odmowa)

> Wybrane ustawy z 2026 r. nie zawierają odpowiedzi na to pytanie.

### `easy-84` (easy) – Recall: `1.000` | Emb. Sim: `0.792` | Czas: `2.2 s` | ocena: ✓ poprawna

- **Pytanie:** Jaka kara grozi firmie, która bez uprawnień reklamuje swój produkt jako „osobiste konto inwestycyjne” (OKI)?
- **Oczekiwane źródła:** DU/2026/1098 art. 31 ust. 1
- **Oczekiwana odpowiedź:** Grzywna do 1 000 000 zł albo kara pozbawienia wolności do lat 3, albo obie kary łącznie.
- **Pobrane:** DU/2026/1098#art20, DU/2026/1098#art31, DU/2026/1098#art8, DU/2026/1098#art12, DU/2026/1098#art6
- **Cytowane:** [2] art. 31 ustawy o osobistych kontach inwestycyjnych (Dz.U. 2026 poz. 1098)

> Firma, która nie jest uprawniona do tego, może podlegać grzywnie do 1 000 000 zł albo karze pozbawienia wolności do lat 3, albo obu tym karom łącznie [2].

### `easy-85` (easy) – Recall: `1.000` | Emb. Sim: `0.472` | Czas: `2.1 s` | ocena: ✓ poprawna

- **Pytanie:** Od kiedy obowiązuje ustawa o osobistych kontach inwestycyjnych?
- **Oczekiwane źródła:** DU/2026/1098 art. 46
- **Oczekiwana odpowiedź:** Wchodzi w życie z dniem 1 stycznia 2027 r.
- **Pobrane:** DU/2026/1098#art36, DU/2026/1098#art40/1, DU/2026/1098#art46, DU/2026/1098#art30, DU/2026/1098#art20
- **Cytowane:** [3] art. 46 ustawy o osobistych kontach inwestycyjnych (Dz.U. 2026 poz. 1098)

> Ustawa o osobistych kontach inwestycyjnych (Dz.U. 2026 poz. 1098) wchodzi w życie z dniem 1 stycznia 2027 r. [3].

### `easy-86` (easy) – Recall: `1.000` | Emb. Sim: `0.756` | Czas: `3.5 s` | ocena: ✓ poprawna

- **Pytanie:** Czy pieniądze trzymane na rachunku bankowym w ramach OKI są zwolnione z podatku od wartości aktywów?
- **Oczekiwane źródła:** DU/2026/1098 art. 26 ust. 1
- **Oczekiwana odpowiedź:** Tak, do limitu: zwolniona jest łączna średnia wartość bezpiecznych aktywów OKI (m.in. środków na rachunku bankowym w złotych innym niż lokata strukturyzowana, skarbowych obligacji oszczędnościowych, bonów skarbowych w złotych) do 25 000 zł w roku podatkowym.
- **Pobrane:** DU/2026/1098#art22, DU/2026/1098#art24/1, DU/2026/1098#art26/1, DU/2026/1098#art2/1, DU/2026/1098#art28
- **Cytowane:** [1] art. 22 ustawy o osobistych kontach inwestycyjnych (Dz.U. 2026 poz. 1098); [2] art. 24 ustawy o osobistych kontach inwestycyjnych (Dz.U. 2026 poz. 1098); [3] art. 26 ustawy o osobistych kontach inwestycyjnych (Dz.U. 2026 poz. 1098); [4] art. 2 ustawy o osobistych kontach inwestycyjnych (Dz.U. 2026 poz. 1098)

> Pieniądze trzymane na rachunku bankowym w ramach OKI podlegają opodatkowaniu podatkiem od wartości aktywów, chyba że łączna średnia wartość określonych aktywów nie przekracza kwoty 25 000 zł w roku podatkowym. Środki pieniężne na rachunku bankowym (z wyjątkiem lokat strukturyzowanych) są zwolnione od podatku do wysokości 25 000 zł [3].

### `multi-1act-21` (multi) – Recall: `0.333` | Emb. Sim: `0.669` | Czas: `4.6 s` | ocena: ✗ błędna (błąd wyszukiwania)

- **Pytanie:** Jak ustala się stawkę podatku od wartości aktywów na OKI i ile wynosi ona w pierwszym roku obowiązywania ustawy?
- **Oczekiwane źródła:** DU/2026/1098 art. 25 ust. 1, DU/2026/1098 art. 25 ust. 2, DU/2026/1098 art. 43, DU/2026/1098 art. 46
- **Oczekiwana odpowiedź:** Stawka to 19% stopy referencyjnej NBP z 31 października roku poprzedniego (nie mniej niż 0,1%, zaokrąglona w dół do dwóch miejsc po przecinku), ogłaszana przez ministra finansów do 30 listopada. Ustawa obowiązuje od 1 stycznia 2027 r., a w 2027 r. stawka wynosi 0,85%.
- **Pobrane:** DU/2026/1098#art22, DU/2026/1098#art25, DU/2026/1098#art28, DU/2026/1098#art26/5, DU/2026/1098#art23/1
- **Cytowane:** [2] art. 25 ustawy o osobistych kontach inwestycyjnych (Dz.U. 2026 poz. 1098)

> Stawkę podatku od wartości aktywów ustala Minister właściwy do spraw finansów publicznych w drodze obwieszczenia ogłaszanego w terminie do dnia 30 listopada roku poprzedzającego rok podatkowy [2]. Wysokość stawki wynosi 19 % wartości stopy referencyjnej Narodowego Banku Polskiego obowiązującej w dniu 31 października roku poprzedzającego rok podatkowy, nie mniej niż 0,1 %, przy czym stawkę zaokrągla się do dwóch miejsc po przecinku w dół [2]. W pierwszym roku obowiązywania ustawy (rok podatkowy 2026) stawkę referencyjną ustalił Narodowy Bank Polski na poziomie 4 % (wartość nominalna), co daje podstawową wysokość podatku wynoszącą 7,6 % [2].

### `easy-87` (easy) – Recall: `0.000` | Emb. Sim: `0.514` | Czas: `3.3 s` | ocena: ✗ błędna (błąd wyszukiwania)

- **Pytanie:** Do kiedy trzeba zaczipować i zarejestrować kota w KROPiK?
- **Oczekiwane źródła:** DU/2026/755 art. 3 ust. 1
- **Oczekiwana odpowiedź:** Do ukończenia przez kota 3. miesiąca życia albo do dnia poprzedzającego przeniesienie jego własności, jeśli nastąpi wcześniej (a kota przyjętego do schroniska lub domu tymczasowego – do dnia następującego po przyjęciu).
- **Pobrane:** DU/2026/755#art7/4, DU/2026/755#art7/2, DU/2026/755#art7/3, DU/2026/755#art2/6, DU/2026/755#art7/1
- **Cytowane:** [2] art. 7 ustawy o Krajowym Rejestrze Oznakowanych Psów i Kotów (Dz.U. 2026 poz. 755)

> Rejestracja psa albo kota polega na pierwszym, jednoczesnym wprowadzeniu do KROPiK danych oraz oznakowaniu. Lekarz weterynarii dokonuje rejestracji psa albo kota jednocześnie z oznakowaniem tego psa albo kota. W przypadku gdy oznakowania dokonał technik weterynarii w ramach działalności tego samego zakładu leczniczego dla zwierząt – niezwłocznie, nie później jednak niż w terminie do 2 dni od dnia oznakowania tego psa albo kota [2].

### `easy-88` (easy) – Recall: `0.000` | Emb. Sim: `0.543` | Czas: `4.0 s` | ocena: ✗ błędna (błąd wyszukiwania)

- **Pytanie:** Do kiedy trzeba oznakować i zarejestrować psa w KROPiK?
- **Oczekiwane źródła:** DU/2026/755 art. 3 ust. 1
- **Oczekiwana odpowiedź:** Do dnia pierwszego szczepienia przeciwko wściekliźnie albo do dnia poprzedzającego przeniesienie własności psa, jeśli nastąpi wcześniej (psa przyjętego do schroniska lub domu tymczasowego – do dnia następującego po przyjęciu).
- **Pobrane:** DU/2026/755#art7/2, DU/2026/755#art7/4, DU/2026/755#art7/3, DU/2026/755#art2/6, DU/2026/755#art9
- **Cytowane:** [1] art. 7 ustawy o Krajowym Rejestrze Oznakowanych Psów i Kotów (Dz.U. 2026 poz. 755)

> Rejestracja psa polega na pierwszym, jednoczesnym wprowadzeniu do KROPiK danych oraz oznakowaniu psa. Lekarz weterynarii dokonuje rejestracji i oznakowania jednocześnie, a w przypadku gdy oznakowanie dokonał technik weterynarii – niezwłocznie, nie później jednak niż w terminie do 2 dni od dnia oznakowania [1]. W przypadku gdy po oznakowaniu psa nie jest możliwe wprowadzenie danych do KROPiK z przyczyn niezależnych od lekarza weterynarii, wprowadzenia tych danych dokonuje się w terminie do dnia następującego po dniu, w którym ustała przyczyna uniemożliwiająca wprowadzenie danych [1].

### `easy-89` (easy) – Recall: `1.000` | Emb. Sim: `0.807` | Czas: `2.9 s` | ocena: ✓ poprawna

- **Pytanie:** Ile maksymalnie może kosztować zaczipowanie psa albo kota u weterynarza?
- **Oczekiwane źródła:** DU/2026/755 art. 10
- **Oczekiwana odpowiedź:** Maksymalna opłata za oznakowanie (wraz z kosztem transpondera), za rejestrację lub za zmianę danych wynosi 0,56% przeciętnego wynagrodzenia w gospodarce narodowej z poprzedniego roku.
- **Pobrane:** DU/2026/755#art9, DU/2026/755#art10, DU/2026/755#art7/2, DU/2026/755#art7/1, DU/2026/755#art19/2
- **Cytowane:** [2] art. 10 ustawy o Krajowym Rejestrze Oznakowanych Psów i Kotów (Dz.U. 2026 poz. 755)

> Maksymalna opłata za oznakowanie psa albo kota, która obejmuje także koszt wszczepianego transpondera, wynosi 0,56 % przeciętnego wynagrodzenia w gospodarce narodowej w poprzednim roku kalendarzowym ogłoszonego przez Prezesa Głównego Urzędu Statystycznego w Dzienniku Urzędowym Rzeczypospolitej Polskiej „Monitor Polski

### `easy-90` (easy) – Recall: `1.000` | Emb. Sim: `0.841` | Czas: `3.3 s` | ocena: ✓ poprawna

- **Pytanie:** Co właściciel psa może zrobić w aplikacji mObywatel w związku z KROPiK?
- **Oczekiwane źródła:** DU/2026/755 art. 11
- **Oczekiwana odpowiedź:** Może mieć dostęp do danych swoich i swojego psa lub kota w KROPiK, zmieniać lub uzupełniać część z nich oraz otrzymywać przypomnienia o zbliżającym się terminie szczepienia przeciwko wściekliźnie.
- **Pobrane:** DU/2026/755#art11, DU/2026/755#art2/1, DU/2026/755#art13/1, DU/2026/755#art8/8, DU/2026/755#art2/5
- **Cytowane:** [1] art. 11 ustawy o Krajowym Rejestrze Oznakowanych Psów i Kotów (Dz.U. 2026 poz. 755)

> Właściciel psa lub kota, będący użytkownikiem aplikacji mObywatel, może uzyskać dostęp do danych w Krajowym Rejestrze Oznakowanych Psów i Kotów (KROPiK) dotyczących siebie oraz swojego zwierzęcia z możliwością zmiany lub uzupełnienia określonych danych. Dodatkowo może uzyskać przypomnienie o zbliżającym się terminie szczepienia przeciwko wściekliźnie [1].

### `easy-91` (easy) – Recall: `1.000` | Emb. Sim: `0.682` | Czas: `4.5 s` | ocena: ✓ poprawna

- **Pytanie:** Kto może skontrolować, czy pies jest zaczipowany i zarejestrowany?
- **Oczekiwane źródła:** DU/2026/755 art. 17 ust. 1, DU/2026/755 art. 17 ust. 2
- **Oczekiwana odpowiedź:** Organy Inspekcji Weterynaryjnej, funkcjonariusze Policji oraz strażnicy straży gminnej (miejskiej); w gminach bez straży gminnej – także wójt (burmistrz, prezydent miasta).
- **Pobrane:** DU/2026/755#art17/2, DU/2026/755#art2/5, DU/2026/755#art19/1, DU/2026/755#art21/2, DU/2026/755#art17/1
- **Cytowane:** [1] art. 17 ustawy o Krajowym Rejestrze Oznakowanych Psów i Kotów (Dz.U. 2026 poz. 755); [5] art. 17 ustawy o Krajowym Rejestrze Oznakowanych Psów i Kotów (Dz.U. 2026 poz. 755)

> Do kontroli w zakresie oznakowania i rejestracji psów i kotów uprawnione są organy Inspekcji Weterynaryjnej, funkcjonariusze Policji oraz strażnicy straży gminnej (miejskiej) [1]. W gminach, w których nie utworzono straży gminnej, do kontroli jest uprawniony także wójt (burmistrz, prezydent miasta) [5]. Osoby wykonujące czynności kontrolne są uprawnione do legitymowania osób, odczytania numeru transpondera za pomocą czytnika zgodnego z normą ISO 11785 oraz weryfikacji danych w KROPiK [5].

### `multi-1act-22` (multi) – Recall: `0.500` | Emb. Sim: `0.858` | Czas: `3.8 s` | ocena: ✗ błędna (błąd wyszukiwania)

- **Pytanie:** Czy mogę sprzedać albo oddać nieoznakowanego szczeniaka i co mi grozi?
- **Oczekiwane źródła:** DU/2026/755 art. 18, DU/2026/755 art. 20 ust. 1
- **Oczekiwana odpowiedź:** Nie. Zabronione jest przenoszenie własności, nabywanie oraz wydawanie ze schroniska lub domu tymczasowego psa lub kota nieoznakowanego lub niezarejestrowanego. Naruszenie tego zakazu (podobnie jak nieoznakowanie zwierzęcia w terminie) podlega karze grzywny.
- **Pobrane:** DU/2026/755#art18, DU/2026/755#art26/3, DU/2026/985#art9, DU/2026/985#art7, DU/2026/187#art66
- **Cytowane:** [1] art. 18 ustawy o Krajowym Rejestrze Oznakowanych Psów i Kotów (Dz.U. 2026 poz. 755); [2] art. 26 ustawy o Krajowym Rejestrze Oznakowanych Psów i Kotów (Dz.U. 2026 poz. 755)

> Zakaz sprzedaży (przenoszenia własności) oraz wydawania ze schroniska psa lub kota, który jest nieoznakowany lub niezarejestrowany zgodnie z art. 3 ust. 1, 2 lub 3 ustawy o Krajowym Rejestrze Oznakowanych Psów i Kotów [1].
> 
> Kara za naruszenie zakazów określonych w art. 26 ust. 8 (przenoszenie własności, nabycie czy wydawanie nieoznakowanego psa/kota) oraz art. 26 ust. 9 dla osób prawnych lub jednostek organizacyjnych obejmuje odpowiedzialność dyscyplinarną [2].

### `multi-1act-23` (multi) – Recall: `0.000` | Emb. Sim: `0.671` | Czas: `3.7 s` | ocena: ✗ błędna (błąd wyszukiwania)

- **Pytanie:** Mój kot jest zaczipowany od kilku lat. Czy muszę go zarejestrować w KROPiK, do kiedy i ile to kosztuje?
- **Oczekiwane źródła:** DU/2026/755 art. 26 ust. 1, DU/2026/755 art. 25 ust. 1
- **Oczekiwana odpowiedź:** Tak. Koty, które przed wejściem ustawy w życie ukończyły 3. miesiąc życia, trzeba oznakować i zarejestrować w ciągu 3 lat od tego dnia (albo przed przeniesieniem własności, jeśli nastąpi wcześniej). Przez 3 lata Agencja zapewnia nieodpłatną rejestrację psów i kotów, którym wcześniej wszczepiono czytelny transponder.
- **Pobrane:** DU/2026/755#art2/5, DU/2026/755#art7/4, DU/2026/755#art7/3, DU/2026/755#art2/6, DU/2026/755#art7/2
- **Cytowane:** [2] art. 7 ustawy o Krajowym Rejestrze Oznakowanych Psów i Kotów (Dz.U. 2026 poz. 755); [3] art. 7 ustawy o Krajowym Rejestrze Oznakowanych Psów i Kotów (Dz.U. 2026 poz. 755); [4] art. 2 ustawy o Krajowym Rejestrze Oznakowanych Psów i Kotów (Dz.U. 2026 poz. 755); [5] art. 7 ustawy o Krajowym Rejestrze Oznakowanych Psów i Kotów (Dz.U. 2026 poz. 755)

> Ustawa nie określa obowiązku rejestracji dla zwierząt zaczipowanych od kilku lat ani terminu jej dokonania. Rejestracja polega na pierwszym wprowadzeniu danych do KROPiK, co może nastąpić w momencie oznakowania (do 2 dni) lub później, jeśli dane nie zostały jeszcze wprowadzone [5]. Koszt rejestracji nie jest określony; Agencja zapewnia nieodpłatnie dokument potwierdzający rejestrację właścicielowi po uwierzytelnieniu [3].

### `easy-92` (easy) – Recall: `1.000` | Emb. Sim: `0.648` | Czas: `1.6 s` | ocena: ✓ poprawna

- **Pytanie:** Kto jest koordynatorem opieki długoterminowej w powiecie?
- **Oczekiwane źródła:** DU/2026/986 art. 9
- **Oczekiwana odpowiedź:** Kierownik powiatowego centrum pomocy rodzinie, a w mieście na prawach powiatu – kierownik miejskiego ośrodka pomocy społecznej albo dyrektor centrum usług społecznych (jeśli ośrodek przekształcono w takie centrum).
- **Pobrane:** DU/2026/986#art8, DU/2026/986#art13, DU/2026/986#art9, DU/2026/986#art12, DU/2026/986#art6
- **Cytowane:** [3] art. 9 ustawy o osobach starszych i koordynacji opieki długoterminowej (Dz.U. 2026 poz. 986)

> Koordynatorem opieki długoterminowej w powiecie jest kierownik powiatowego centrum pomocy rodzinie [3].

### `easy-93` (easy) – Recall: `1.000` | Emb. Sim: `0.803` | Czas: `5.1 s` | ocena: ✓ poprawna

- **Pytanie:** Kto może dostać bon senioralny i kto realizuje ten program?
- **Oczekiwane źródła:** DU/2026/986 art. 24 ust. 1, DU/2026/986 art. 24 ust. 2
- **Oczekiwana odpowiedź:** Bon senioralny jest formą wsparcia dla osoby, która ukończyła 65. rok życia (seniora); Program Bonu Senioralnego realizują gminy jako zadanie zlecone z zakresu administracji rządowej.
- **Pobrane:** DU/2026/986#art24, DU/2026/986#art29, DU/2026/986#art26/2, DU/2026/986#art26/1, DU/2026/986#art27
- **Cytowane:** [1] art. 24 ustawy o osobach starszych i koordynacji opieki długoterminowej (Dz.U. 2026 poz. 986); [2] art. 29 ustawy o osobach starszych i koordynacji opieki długoterminowej (Dz.U. 2026 poz. 986); [3] art. 26 ustawy o osobach starszych i koordynacji opieki długoterminowej (Dz.U. 2026 poz. 986); [4] art. 26 ustawy o osobach starszych i koordynacji opieki długoterminowej (Dz.U. 2026 poz. 986)

> Bon senioralny może być przyznany seniorowi, który ma niezaspokojone potrzeby w zakresie podstawowych czynności życia codziennego [4], jest obywatelem polskim lub obywatelem Unii Europejskiej, Europejskiego Obszaru Gospodarczego albo Konfederacji Szwajcarskiej, lub obywatelem Zjednoczonego Królestwa Wielkiej Brytanii i Irlandii Północnej [4], oraz którego średni miesięczny dochód w ostatnich 3 miesiącach poprzedzających złożenie wniosku nie przekracza kwoty 3410 zł [4]. Bon senioralny przysługuje również, jeżeli senior ma miejsce zamieszkania na terytorium Rzeczypospolitej Polskiej przez okres korzystania z bonu i spełnia inne warunki [3]. Program realizują gminy jako zadanie zlecone z zakresu administracji rządowej [2].

### `easy-94` (easy) – Recall: `1.000` | Emb. Sim: `0.764` | Czas: `3.4 s` | ocena: ✓ poprawna

- **Pytanie:** Na jakie usługi można przeznaczyć bon senioralny?
- **Oczekiwane źródła:** DU/2026/986 art. 25
- **Oczekiwana odpowiedź:** Na usługi wsparcia w podstawowych potrzebach życia codziennego, m.in. pomoc w codziennych czynnościach (ubieranie się, przygotowywanie posiłków, poruszanie się, sprzątanie), opiekę higieniczno-pielęgnacyjną, wsparcie w korzystaniu ze świadczeń zdrowotnych oraz zapewnienie kontaktów z otoczeniem, w tym aktywizację intelektualną lub ruchową.
- **Pobrane:** DU/2026/986#art25, DU/2026/986#art26/2, DU/2026/986#art24, DU/2026/986#art27, DU/2026/986#art28
- **Cytowane:** [1] art. 25 ustawy o osobach starszych i koordynacji opieki długoterminowej (Dz.U. 2026 poz. 986)

> Usługi wsparcia w ramach bonu senioralnego obejmują zaspokajanie podstawowych potrzeb życia codziennego seniora, w szczególności pomoc w wykonywaniu codziennych czynności (takich jak ubieranie się, przygotowywanie posiłków, poruszanie się lub utrzymywanie porządku), opiekę higieniczno-pielęgnacyjną, wsparcie w korzystaniu ze świadczeń zdrowotnych oraz zapewnienie kontaktów z otoczeniem, w tym aktywizację intelektualną lub ruchową [1].

### `easy-95` (easy) – Recall: `1.000` | Emb. Sim: `0.843` | Czas: `2.2 s` | ocena: ✓ poprawna

- **Pytanie:** Jaki jest próg dochodowy przy bonie senioralnym?
- **Oczekiwane źródła:** DU/2026/986 art. 26 ust. 1, DU/2026/986 art. 26 ust. 2
- **Oczekiwana odpowiedź:** Średni miesięczny dochód seniora z ostatnich 3 miesięcy przed złożeniem wniosku nie może przekraczać 3410 zł; kwota ta jest corocznie waloryzowana.
- **Pobrane:** DU/2026/986#art26/1, DU/2026/986#art26/2, DU/2026/1003#art29, DU/2026/986#art24, DU/2026/755#art3/3
- **Cytowane:** [1] art. 26 ustawy o osobach starszych i koordynacji opieki długoterminowej (Dz.U. 2026 poz. 986)

> Próg dochodowy przy bonie senioralnym to średni miesięczny dochód w ostatnich 3 miesiącach poprzedzających złożenie wniosku, który nie może przekraczać kwoty 3410 zł [1].

### `easy-96` (easy) – Recall: `1.000` | Emb. Sim: `0.794` | Czas: `2.2 s` | ocena: ✗ błędna (błąd generacji)

- **Pytanie:** Czy ustawa o osobach starszych z 2015 r. nadal obowiązuje?
- **Oczekiwane źródła:** DU/2026/986 art. 49
- **Oczekiwana odpowiedź:** Nie. Ustawa z 11 września 2015 r. o osobach starszych traci moc – zastępuje ją ustawa z 2026 r. o osobach starszych i koordynacji opieki długoterminowej.
- **Pobrane:** DU/2026/986#art49, DU/2026/986#art32, DU/2026/986#art40, DU/2026/986#art38, DU/2026/986#art35
- **Cytowane:** [1] art. 49 ustawy o osobach starszych i koordynacji opieki długoterminowej (Dz.U. 2026 poz. 986)

> Tak, ustawa z dnia 11 września 2015 r. o osobach starszych traci moc zgodnie z art. 49 ustawy z dnia 11 czerwca 2026 r. [1].

### `easy-97` (easy) – Recall: `1.000` | Emb. Sim: `0.729` | Czas: `2.7 s` | ocena: ✓ poprawna

- **Pytanie:** Do kiedy i komu koordynator opieki długoterminowej składa roczne sprawozdanie?
- **Oczekiwane źródła:** DU/2026/986 art. 19 ust. 1
- **Oczekiwana odpowiedź:** Do 15 marca, w postaci elektronicznej, radzie powiatu i wojewodzie (sprawozdanie za rok poprzedni).
- **Pobrane:** DU/2026/986#art19/1, DU/2026/986#art19/3, DU/2026/986#art8, DU/2026/986#art19/2, DU/2026/986#art10/3
- **Cytowane:** [1] art. 19 ustawy o osobach starszych i koordynacji opieki długoterminowej (Dz.U. 2026 poz. 986); [2] art. 19 ustawy o osobach starszych i koordynacji opieki długoterminowej (Dz.U. 2026 poz. 986); [4] art. 19 ustawy o osobach starszych i koordynacji opieki długoterminowej (Dz.U. 2026 poz. 986)

> Koordynator sporządza roczne sprawozdanie ze zrealizowanych zadań za rok poprzedni i przesyła je w postaci elektronicznej radzie powiatu i wojewodzie w terminie do dnia 15 marca [1].

### `multi-1act-24` (multi) – Recall: `1.000` | Emb. Sim: `0.846` | Czas: `4.7 s` | ocena: ✓ poprawna

- **Pytanie:** Mam 70-letnią mamę, która potrzebuje pomocy w codziennych czynnościach, a ja pobieram na nią świadczenie pielęgnacyjne. Czy mama może dostać bon senioralny?
- **Oczekiwane źródła:** DU/2026/986 art. 26 ust. 1, DU/2026/986 art. 27 ust. 1
- **Oczekiwana odpowiedź:** Nie. Choć bon przysługuje seniorom (65+) z niezaspokojonymi potrzebami w codziennych czynnościach i dochodem do 3410 zł miesięcznie, to nie przysługuje, gdy na seniora ustalono prawo do świadczenia pielęgnacyjnego, specjalnego zasiłku opiekuńczego lub zasiłku dla opiekuna.
- **Pobrane:** DU/2026/986#art27, DU/2026/986#art29, DU/2026/986#art26/2, DU/2026/986#art24, DU/2026/986#art25
- **Cytowane:** [1] art. 27 ustawy o osobach starszych i koordynacji opieki długoterminowej (Dz.U. 2026 poz. 986)

> Nie, mama nie może otrzymać bonu senioralnego, ponieważ jest ustalone prawo do świadczenia pielęgnacyjnego. Zgodnie z art. 27 ust. 1 pkt 1 ustawy o osobach starszych i koordynacji opieki długoterminowej, bon senioralny nie przysługuje seniorowi w przypadku gdy na niego jest ustalone prawo do specjalnego zasiłku opiekuńczego, świadczenia pielęgnacyjnego lub zasiłku dla opiekuna [1].

### `easy-98` (easy) – Recall: `0.000` | Emb. Sim: `0.237` | Czas: `1.7 s` | ocena: ✗ błędna (fałszywa odmowa)

- **Pytanie:** Ile trwa kadencja wojewódzkiego zespołu koordynacji do spraw polityki umiejętności?
- **Oczekiwane źródła:** DU/2026/451 art. 5 ust. 1
- **Oczekiwana odpowiedź:** 5 lat.
- **Pobrane:** DU/2026/451#art20/3, DU/2026/451#art1, DU/2026/451#art20/4, DU/2026/451#art19, DU/2026/451#art20/1
- **Cytowane:** brak (odmowa)

> Wybrane ustawy z 2026 r. nie zawierają odpowiedzi na to pytanie.

### `easy-99` (easy) – Recall: `1.000` | Emb. Sim: `0.801` | Czas: `4.6 s` | ocena: ✓ poprawna

- **Pytanie:** Czy pracodawca musi zwolnić pracownika z pracy na posiedzenie wojewódzkiego zespołu koordynacji do spraw polityki umiejętności i czy dostanie on wynagrodzenie?
- **Oczekiwane źródła:** DU/2026/451 art. 11 ust. 1, DU/2026/451 art. 11 ust. 2
- **Oczekiwana odpowiedź:** Tak. Pracodawca zwalnia pracownika od pracy na posiedzenie WZK, a za ten czas pracownik zachowuje prawo do wynagrodzenia liczonego jak za urlop wypoczynkowy; członkom spoza miejscowości posiedzenia na wniosek refunduje się koszty przejazdu.
- **Pobrane:** DU/2026/451#art11, DU/2026/451#art19, DU/2026/451#art20/1, DU/2026/451#art1, DU/2026/451#art17/3
- **Cytowane:** [1] art. 11 ustawy o wojewódzkich zespołach koordynacji do spraw polityki umiejętności (Dz.U. 2026 poz. 451)

> Tak, pracodawca zwalnia pracownika od pracy w celu wzięcia udziału w posiedzeniu wojewódzkiego zespołu koordynacji do spraw polityki umiejętności. Pracownik zachowuje prawo do wynagrodzenia ustalonego według zasad obowiązujących przy obliczaniu wynagrodzenia za urlop wypoczynkowy [1].

### `easy-100` (easy) – Recall: `1.000` | Emb. Sim: `0.874` | Czas: `3.0 s` | ocena: ✓ poprawna

- **Pytanie:** Kto wybiera przewodniczącego wojewódzkiego zespołu koordynacji do spraw polityki umiejętności i kto prowadzi posiedzenia do czasu jego wyboru?
- **Oczekiwane źródła:** DU/2026/451 art. 9 ust. 1, DU/2026/451 art. 9 ust. 4
- **Oczekiwana odpowiedź:** Przewodniczącego i jego zastępcę wybierają spośród siebie członkowie WZK zwykłą większością głosów, przy obecności co najmniej 2/3 składu, w głosowaniu tajnym. Do czasu wyboru posiedzenia zwołuje i prowadzi marszałek województwa.
- **Pobrane:** DU/2026/451#art9, DU/2026/451#art20/3, DU/2026/451#art1, DU/2026/451#art20/4, DU/2026/451#art19
- **Cytowane:** [1] art. 9 ustawy o wojewódzkich zespołach koordynacji do spraw polityki umiejętności (Dz.U. 2026 poz. 451)

> Przewodniczącego wojewódzkiego zespołu koordynacji do spraw polityki umiejętności wybierają spośród siebie członkowie WZK zwykłą większością głosów, w obecności co najmniej dwóch trzecich składu WZK, w głosowaniu niejawnym [1]. Do czasu wyboru przewodniczącego posiedzenia WZK zwołuje i przewodniczy im marszałek województwa [1].

### `easy-101` (easy) – Recall: `0.000` | Emb. Sim: `0.353` | Czas: `2.1 s` | ocena: ✗ błędna (błąd wyszukiwania)

- **Pytanie:** Od kiedy obowiązuje ustawa o wojewódzkich zespołach koordynacji do spraw polityki umiejętności?
- **Oczekiwane źródła:** DU/2026/451 art. 30
- **Oczekiwana odpowiedź:** Od 1 lipca 2026 r., z wyjątkiem art. 20 i 21, które weszły w życie dzień po ogłoszeniu.
- **Pobrane:** DU/2026/451#art1, DU/2026/451#art17/4, DU/2026/451#art19, DU/2026/451#art18, DU/2026/451#art23
- **Cytowane:** [1] art. 1 ustawy o wojewódzkich zespołach koordynacji do spraw polityki umiejętności (Dz.U. 2026 poz. 451)

> Ustawa o wojewódzkich zespołach koordynacji do spraw polityki umiejętności została opublikowana w Dzienniku Ustaw pod numerem poz. 451 [1].

### `multi-src-04` (multi) – Recall: `0.333` | Emb. Sim: `0.828` | Czas: `5.9 s` | ocena: ✗ błędna (błąd wyszukiwania)

- **Pytanie:** Jaką rolę pełni Prezes UODO według ustawy o zarządzaniu danymi, a jaką według ustawy o systemach sztucznej inteligencji?
- **Oczekiwane źródła:** DU/2026/548 art. 19, DU/2026/548 art. 23, DU/2026/1003 art. 92
- **Oczekiwana odpowiedź:** W ustawie o zarządzaniu danymi Prezes UODO jest organem właściwym do spraw usług pośrednictwa danych oraz do spraw rejestracji organizacji altruizmu danych. W ustawie o systemach AI przedstawia Komisji lub uczestnikom piaskownicy regulacyjnej opinie dotyczące oczekiwań regulacyjnych w zakresie przetwarzania danych osobowych w piaskownicy.
- **Pobrane:** DU/2026/548#art26, DU/2026/548#art19, DU/2026/1003#art120/2, DU/2026/548#art21, DU/2026/1003#art123
- **Cytowane:** [1] art. 26 ustawy o zarządzaniu danymi (Dz.U. 2026 poz. 548); [2] art. 19 ustawy o zarządzaniu danymi (Dz.U. 2026 poz. 548); [4] art. 21 ustawy o zarządzaniu danymi (Dz.U. 2026 poz. 548); [5] art. 123 ustawy o systemach sztucznej inteligencji (Dz.U. 2026 poz. 1003)

> Według ustawy o zarządzaniu danymi (Dz.U. 2026 poz. 548) Prezes UODO jest organem właściwym do spraw usług pośrednictwa danych [2]. Dodatkowo nakłada środki w drodze decyzji oraz udostępnia informacje o wydanych decyzjach w Biuletynie Informacji Publicznej [1, 4].
> 
> Według ustawy o systemach sztucznej inteligencji (Dz.U. 2026 poz. 1003) Prezes UODO współpracuje z Komisją Rozwoju i Bezpieczeństwa Sztucznej Inteligencji [5].

### `multi-src-05` (multi) – Recall: `0.500` | Emb. Sim: `0.847` | Czas: `5.0 s` | ocena: ✗ błędna (błąd wyszukiwania)

- **Pytanie:** Jaka jest maksymalna kara za prowadzenie działalności kosmicznej bez zezwolenia, a jaka maksymalna grzywna za pozew wytoczony w celu stłumienia debaty publicznej?
- **Oczekiwane źródła:** DU/2026/465 art. 61, DU/2026/830 art. 13 ust. 1
- **Oczekiwana odpowiedź:** Za działalność kosmiczną bez zezwolenia – kara pieniężna do pięćsetkrotności przeciętnego wynagrodzenia. Za powództwo zmierzające do stłumienia debaty publicznej – grzywna do 20-krotności minimalnego wynagrodzenia, a w szczególnie uzasadnionych przypadkach do 100-krotności.
- **Pobrane:** DU/2026/465#art61, DU/2026/830#art12, DU/2026/465#art25, DU/2026/830#art11, DU/2026/465#art1
- **Cytowane:** [1] art. 61 ustawy o działalności kosmicznej (Dz.U. 2026 poz. 465); [2] art. 12 ustawy o szczególnych środkach ochrony w postępowaniu cywilnym osób uczestniczących w debacie publicznej (Dz.U. 2026 poz. 830); [4] art. 11 ustawy o szczególnych środkach ochrony w postępowaniu cywilnym osób uczestniczących w debacie publicznej (Dz.U. 2026 poz. 830)

> Maksymalna kara pieniężna za prowadzenie działalności kosmicznej bez zezwolenia wynosi nieprzekraczające pięćsetkrotności kwoty przeciętnego wynagrodzenia obowiązującego w dniu wydania decyzji o nałożeniu kary [1]. Maksymalna grzywna za pozew wytoczony w celu stłumienia debaty publicznej nie jest określona w podanych fragmentach ustaw; przepisy regulują jedynie stwierdzenie przez sąd, że powództwo zmierzało do tego celu [2], [4].

### `multi-src-06` (multi) – Recall: `1.000` | Emb. Sim: `0.965` | Czas: `3.5 s` | ocena: ✗ błędna (błąd generacji)

- **Pytanie:** Kiedy utworzono Wojskową Akademię Medyczną, a od kiedy Akademia Mazowiecka w Płocku nosi nazwę uniwersytetu?
- **Oczekiwane źródła:** DU/2026/821 art. 1 ust. 1, DU/2026/1308 art. 1
- **Oczekiwana odpowiedź:** Wojskową Akademię Medyczną utworzono z dniem 1 lipca 2026 r., a Akademia Mazowiecka w Płocku nosi nazwę „Uniwersytet Mazowiecki w Płocku” od 15 października 2026 r.
- **Pobrane:** DU/2026/821#art1, DU/2026/1308#art1, DU/2026/821#art10, DU/2026/1308#art3, DU/2026/821#art13
- **Cytowane:** [1] art. 1 ustawy o utworzeniu Wojskowej Akademii Medycznej (Dz.U. 2026 poz. 821); [2] art. 1 ustawy o Uniwersytecie Mazowieckim w Płocku (Dz.U. 2026 poz. 1308)

> Wojskową Akademię Medyczną utworzono z dniem 1 lipca 2026 r. [1]. Akademię Mazowiecką w Płocku nadano nazwę „Uniwersytet Mazowiecki w Płocku

### `multi-src-07` (multi) – Recall: `1.000` | Emb. Sim: `0.923` | Czas: `4.5 s` | ocena: ✗ błędna (błąd generacji)

- **Pytanie:** Jakie uprawnienia kategorii naukowej ma od początku Wojskowa Akademia Medyczna i co oznaczałoby dla uczelni z prawem nadawania doktoratu otrzymanie w drugiej ewaluacji kategorii B?
- **Oczekiwane źródła:** DU/2026/821 art. 2 ust. 1, DU/2026/971 art. 2 ust. 1, DU/2026/971 art. 2 ust. 3
- **Oczekiwana odpowiedź:** Wojskowa Akademia Medyczna ma uprawnienia podmiotu z kategorią B+ w naukach medycznych i naukach o zdrowiu, nie dłużej niż do zakończenia drugiej ewaluacji po jej utworzeniu. Uczelnia, która w drugiej ewaluacji dostała kategorię B, może kontynuować wszczęte postępowania doktorskie (do czasu kolejnej ewaluacji), ale nie wszczyna nowych.
- **Pobrane:** DU/2026/821#art2, DU/2026/821#art3, DU/2026/971#art3/2, DU/2026/971#art2, DU/2026/971#art3/1
- **Cytowane:** [1] art. 2 ustawy o utworzeniu Wojskowej Akademii Medycznej (Dz.U. 2026 poz. 821); [4] art. 2 ustawy o szczególnych rozwiązaniach związanych z wynikami ewaluacji jakości działalności naukowej za lata 2022-2025 (Dz.U. 2026 poz. 971)

> Od momentu utworzenia Wojskowa Akademia Medyczna posiada uprawnienia podmiotu posiadającego kategorię naukową B+ w dyscyplinach nauki medyczne i nauki o zdrowiu, przy czym te uprawnienia przysługują nie dłużej niż do zakończenia drugiej po utworzeniu Akademii ewaluacji jakości działalności naukowej [1]. Otrzymanie w drugiej ewaluacji kategorii naukowej B oznaczałoby utratę uprawnień do nadawania stopnia doktora w danej dyscyplinie, co skutkowałoby kontynuacją postępowań nadanych przed przyznaniem tej kategorii przez inny podmiot wyznaczony przez Radę Doskonałości Naukowej oraz zaprzestaniem prowadzenia nowych postępowań w sprawie nadania stopnia doktora w tym podmiocie [4].

### `multi-src-08` (multi) – Recall: `0.500` | Emb. Sim: `0.616` | Czas: `4.2 s` | ocena: ✗ błędna (błąd wyszukiwania)

- **Pytanie:** Jaką rolę w organizacji Jamboree 2027 i w tworzeniu związku metropolitalnego na Pomorzu odgrywa Gdańsk?
- **Oczekiwane źródła:** DU/2026/1343 art. 2, DU/2026/912 art. 11 ust. 1, DU/2026/912 art. 11 ust. 3
- **Oczekiwana odpowiedź:** Organizatorem Jamboree jest Komitet Organizacyjny XXVI Światowego Jamboree Skautowego z siedzibą w Gdańsku. Pełnomocnikiem do spraw utworzenia związku metropolitalnego jest prezydent miasta Gdańska (jego obsługę zapewnia urząd miasta Gdańska).
- **Pobrane:** DU/2026/912#art30, DU/2026/912#art11/1, DU/2026/912#art1, DU/2026/912#art6/1, DU/2026/1343#art1
- **Cytowane:** [2] art. 11 ustawy o związku metropolitalnym w województwie pomorskim (Dz.U. 2026 poz. 912); [3] art. 1 ustawy o związku metropolitalnym w województwie pomorskim (Dz.U. 2026 poz. 912); [4] art. 6 ustawy o związku metropolitalnym w województwie pomorskim (Dz.U. 2026 poz. 912)

> Gdańsk pełni kluczową rolę jako siedziba władz związku metropolitalnego oraz jako inicjator jego utworzenia. Zgodnie z ustawą, w skład związku metropolitalnego wchodzą miasta na prawach powiatu: Gdańsk, Gdynia i Sopot [3]. Pełnomocnikiem do spraw utworzenia związku metropolitalnego jest prezydent miasta Gdańska [2]. Rada Miasta Gdańska składa wniosek o utworzenie związku metropolitalnego za pośrednictwem wojewody pomorskiego [4]. Gdańsk ma również zadanie zwołania pierwszej sesji zgromadzenia, co należy do zadań pełnomocnika [2].

### `multi-src-09` (multi) – Recall: `0.000` | Emb. Sim: `0.693` | Czas: `4.8 s` | ocena: ✗ błędna (błąd wyszukiwania)

- **Pytanie:** Do kiedy składa się zeznanie w podatku od nadzwyczajnych zysków ze zbycia paliw, a w jakim terminie zeznanie w podatku od wartości aktywów OKI?
- **Oczekiwane źródła:** DU/2026/1287 art. 9 ust. 1, DU/2026/1098 art. 29 ust. 1
- **Oczekiwana odpowiedź:** Zeznanie w podatku od nadzwyczajnych zysków składa się do 31 grudnia 2027 r. W podatku od wartości aktywów OKI zeznanie składa się co roku od 15 marca do 31 maja roku następującego po roku podatkowym.
- **Pobrane:** DU/2026/1287#art6, DU/2026/1098#art22, DU/2026/1287#art10, DU/2026/1098#art27/1, DU/2026/1287#art1
- **Cytowane:** [3] art. 10 ustawy o podatku od nadzwyczajnych zysków osiągniętych w okresie od marca 2026 r. do marca 2027 r. ze zbycia paliw ciekłych (Dz.U. 2026 poz. 1287); [4] art. 27 ustawy o osobistych kontach inwestycyjnych (Dz.U. 2026 poz. 1098)

> W ustawie o podatku od nadzwyczajnych zysków ze zbycia paliw ciekłych nie określono terminu składania zeznania; jedynie wskazano, że Minister właściwy do spraw finansów publicznych określi ten termin w drodze rozporządzenia [3]. W ustawie o osobistych kontach inwestycyjnych termin składania informacji (analogicznej do zeznania) wynosi koniec lutego roku następującego po roku podatkowym [4].

### `multi-src-10` (multi) – Recall: `1.000` | Emb. Sim: `0.857` | Czas: `6.3 s` | ocena: ✓ poprawna

- **Pytanie:** Czy podatek od nadzwyczajnych zysków ze zbycia paliw oraz kary nakładane na podstawie ustaw o zarządzaniu danymi i o systemach AI trafiają do budżetu państwa?
- **Oczekiwane źródła:** DU/2026/1287 art. 3, DU/2026/548 art. 35, DU/2026/1003 art. 106
- **Oczekiwana odpowiedź:** Tak. Podatek od nadzwyczajnych zysków stanowi dochód budżetu państwa; również środki z administracyjnych kar pieniężnych z ustawy o zarządzaniu danymi i z ustawy o systemach sztucznej inteligencji stanowią dochód budżetu państwa.
- **Pobrane:** DU/2026/1287#art3, DU/2026/548#art35, DU/2026/1003#art106, DU/2026/1287#art6, DU/2026/1003#art2/1
- **Cytowane:** [1] art. 3 ustawy o podatku od nadzwyczajnych zysków osiągniętych w okresie od marca 2026 r. do marca 2027 r. ze zbycia paliw ciekłych (Dz.U. 2026 poz. 1287); [2] art. 35 ustawy o zarządzaniu danymi (Dz.U. 2026 poz. 548); [3] art. 106 ustawy o systemach sztucznej inteligencji (Dz.U. 2026 poz. 1003)

> Tak, zgodnie z podanymi fragmentami ustawy o podatku od nadzwyczajnych zysków osiągniętych w okresie od marca 2026 r. do marca 2027 r. ze zbycia paliw ciekłych, podatek od nadzwyczajnych zysków stanowi dochód budżetu państwa [1]. Zgodnie z ustawą o zarządzaniu danymi, środki z administracyjnych kar pieniężnych stanowią dochód budżetu państwa [2]. Zgodnie z ustawą o systemach sztucznej inteligencji, środki finansowe pochodzące z administracyjnej kary pieniężnej stanowią dochód budżetu państwa [3].

### `multi-src-11` (multi) – Recall: `0.500` | Emb. Sim: `0.806` | Czas: `7.1 s` | ocena: ✗ błędna (błąd wyszukiwania)

- **Pytanie:** Co dzieje się z wszczętymi postępowaniami egzekucyjnymi ZUS dotyczącymi składek sprzed 1999 r., a co z postępowaniami karnymi wobec Polaków, którzy bez zgody wstąpili do armii Ukrainy?
- **Oczekiwane źródła:** DU/2026/1476 art. 4 ust. 1, DU/2026/435 art. 2
- **Oczekiwana odpowiedź:** Postępowania egzekucyjne i zabezpieczające dotyczące umorzonych należności ZUS, wszczęte i niezakończone przed wejściem ustawy w życie, ulegają umorzeniu z mocy prawa. Postępowań karnych (i w sprawach o wykroczenia) za wstąpienie do armii Ukrainy nie wszczyna się, a wszczęte umarza się.
- **Pobrane:** DU/2026/1476#art4, DU/2026/435#art1/1, DU/2026/1476#art1/1, DU/2026/435#art5, DU/2026/1476#art7
- **Cytowane:** [1] art. 4 ustawy o umorzeniu należności dochodzonych przez Zakład Ubezpieczeń Społecznych powstałych przed dniem 1 stycznia 1999 r. (Dz.U. 2026 poz. 1476); [2] art. 1 ustawy o niekaraniu obywateli Rzeczypospolitej Polskiej biorących udział po stronie Ukrainy w konflikcie zbrojnym wywołanym agresją Federacji Rosyjskiej na Ukrainę (Dz.U. 2026 poz. 435); [4] art. 5 ustawy o niekaraniu obywateli Rzeczypospolitej Polskiej biorących udział po stronie Ukrainy w konflikcie zbrojnym wywołanym agresją Federacji Rosyjskiej na Ukrainę (Dz.U. 2026 poz. 435)

> Wszczęte przed dniem wejścia w życie ustawy postępowania egzekucyjne oraz zabezpieczające dotyczące należności powstałych przed dniem 1 stycznia 1999 r. ulegają umorzeniu z mocy prawa [1]. Postępowania karnie określone w art. 141 § 1, art. 142 § 1 Kodeksu karnego oraz art. 681, 682 ust. 1 i 2 pkt 2, art. 683 ust. 1 pkt 1 i art. 686 ustawy o obronie Ojczyzny popełnione w związku z przyjęciem bez zgody obowiązków wojskowych w Siłach Zbrojnych Ukrainy są przebaczone i puszczane w niepamięć [2]. Przyjęcie tych obowiązków nie rodzi odpowiedzialności organów Rzeczypospolitej Polskiej za ich następstwa [4].

### `multi-src-12` (multi) – Recall: `0.500` | Emb. Sim: `0.915` | Czas: `3.7 s` | ocena: ✗ błędna (błąd wyszukiwania)

- **Pytanie:** Kto prowadzi Rejestr Psychologów, a kto Krajowy Rejestr Oznakowanych Psów i Kotów?
- **Oczekiwane źródła:** DU/2026/187 art. 5 ust. 2, DU/2026/755 art. 2 ust. 1
- **Oczekiwana odpowiedź:** Rejestr Psychologów prowadzi regionalna rada psychologów (w systemie udostępnianym przez Krajową Radę Psychologów), a KROPiK – Agencja Restrukturyzacji i Modernizacji Rolnictwa w systemie teleinformatycznym.
- **Pobrane:** DU/2026/187#art6, DU/2026/755#art1, DU/2026/187#art5/1, DU/2026/755#art20/2, DU/2026/465#art44
- **Cytowane:** [3] art. 5 ustawy o zawodzie psychologa oraz samorządzie zawodowym psychologów (Dz.U. 2026 poz. 187)

> Rejestr Psychologów prowadzi regionalna rada psychologów [3]. Krajowy Rejestr Oznakowanych Psów i Kotów (KROPiK) prowadzi Krajowa Rada Psychologów, zwana dalej „Krajową Radą” [3].

### `multi-src-13` (multi) – Recall: `1.000` | Emb. Sim: `0.826` | Czas: `6.3 s` | ocena: ✗ błędna (błąd generacji)

- **Pytanie:** Kiedy w sprawie frankowej koszty procesu ponosi bank, a kiedy w sprawie o stłumienie debaty publicznej koszty ponosi powód?
- **Oczekiwane źródła:** DU/2026/985 art. 5 ust. 1, DU/2026/830 art. 14 ust. 1
- **Oczekiwana odpowiedź:** W sprawie frankowej bank ponosi koszty procesu w części, w jakiej powództwo oddalono wskutek potrącenia, jeśli złożył oświadczenie o potrąceniu po wytoczeniu powództwa, a konsument go nie zakwestionował – niezależnie od wyniku sprawy. W sprawie o stłumienie debaty publicznej powód zwraca pozwanemu koszty procesu, gdy sąd odrzuci pozew jako nadużycie prawa procesowego albo oddali powództwo i stwierdzi taki cel.
- **Pobrane:** DU/2026/985#art5, DU/2026/830#art14, DU/2026/985#art9, DU/2026/830#art13/1, DU/2026/985#art19
- **Cytowane:** [1] art. 5 ustawy o szczególnych rozwiązaniach w zakresie rozpoznawania spraw dotyczących zawartych z konsumentami umów kredytu denominowanego lub indeksowanego do franka szwajcarskiego (Dz.U. 2026 poz. 985); [5] art. 19 ustawy o szczególnych rozwiązaniach w zakresie rozpoznawania spraw dotyczących zawartych z konsumentami umów kredytu denominowanego lub indeksowanego do franka szwajcarskiego (Dz.U. 2026 poz. 985)

> W sprawach dotyczących umów kredytu denominowanego lub indeksowanego do franka szwajcarskiego (frankowych), gdy kredytodawca złożył oświadczenie o potrąceniu po wytoczeniu powództwa, a konsument nie zakwestionował zasadności potrącenia, kredytodawca ponosi koszty procesu w części, w jakiej powództwo zostało oddalone wskutek uwzględnienia potrącenia, niezależnie od wyniku sprawy [1]. W tych sprawach przepis ten stosuje się również do przypadku umorzenia postępowania na skutek cofnięcia pozwu przez konsumenta wynikającego ze złożonego przez kredytodawcę oświadczenia o potrąceniu [1]. W sprawie frankowej koszty procesu ponosi bank, gdy złożył on oświadczenie o potrąceniu po wytoczeniu powództwa i konsument nie zakwestionował zasadności tego potrącenia [5].

### `multi-src-14` (multi) – Recall: `1.000` | Emb. Sim: `0.860` | Czas: `3.4 s` | ocena: ✓ poprawna

- **Pytanie:** Od ilu lat można założyć osobiste konto inwestycyjne (OKI), a od ilu lat przysługuje bon senioralny?
- **Oczekiwane źródła:** DU/2026/1098 art. 3 ust. 2, DU/2026/986 art. 24 ust. 1
- **Oczekiwana odpowiedź:** Umowę o prowadzenie OKI może zawrzeć osoba fizyczna, która ukończyła 18 lat. Bon senioralny jest dla osób, które ukończyły 65. rok życia.
- **Pobrane:** DU/2026/1098#art3, DU/2026/986#art26/2, DU/2026/1098#art20, DU/2026/986#art24, DU/2026/1098#art31
- **Cytowane:** [2] art. 26 ustawy o osobach starszych i koordynacji opieki długoterminowej (Dz.U. 2026 poz. 986); [4] art. 24 ustawy o osobach starszych i koordynacji opieki długoterminowej (Dz.U. 2026 poz. 986)

> Osobiste konto inwestycyjne (OKI) może prowadzić osoba fizyczna, która ukończyła 18 lat [2]. Bon senioralny przysługuje osobom, które ukończyły 65. rok życia [4].

### `multi-src-15` (multi) – Recall: `0.500` | Emb. Sim: `0.870` | Czas: `4.9 s` | ocena: ✗ błędna (błąd wyszukiwania)

- **Pytanie:** Jaka kara grozi za udzielanie świadczeń psychologicznych bez uprawnień, a jaka za utrudnianie kontroli Komisji nadzorującej systemy AI?
- **Oczekiwane źródła:** DU/2026/187 art. 127 ust. 1, DU/2026/1003 art. 112 ust. 1
- **Oczekiwana odpowiedź:** Za udzielanie świadczeń psychologicznych bez prawa wykonywania zawodu grozi grzywna albo kara ograniczenia wolności. Za utrudnianie lub udaremnianie kontroli Komisji Rozwoju i Bezpieczeństwa Sztucznej Inteligencji grozi kara ograniczenia wolności albo grzywny.
- **Pobrane:** DU/2026/187#art25/3, DU/2026/1003#art63, DU/2026/187#art127, DU/2026/1003#art26/2, DU/2026/187#art23/1
- **Cytowane:** [3] art. 127 ustawy o zawodzie psychologa oraz samorządzie zawodowym psychologów (Dz.U. 2026 poz. 187); [4] art. 26 ustawy o systemach sztucznej inteligencji (Dz.U. 2026 poz. 1003)

> Za udzielanie świadczeń psychologicznych bez posiadania prawa wykonywania zawodu psychologa grozi grzywna albo kara ograniczenia wolności; w przypadku działania w celu osiągnięcia korzyści majątkowej lub wprowadzenia w błąd co do posiadania prawa, karą może być również pozbawienie wolności do roku [3]. Wybrane ustawy z 2026 r. nie zawierają odpowiedzi na to pytanie dotyczące kary za utrudnianie kontroli Komisji nadzorującej systemy AI [4].

### `oos-04` (oos) – Recall: `–` | Emb. Sim: `–` | Czas: `1.8 s` | ocena: ✓ poprawna

- **Pytanie:** Ile wynosi minimalne wynagrodzenie za pracę w 2026 r.?
- **Oczekiwane źródła:** brak (oos)
- **Oczekiwana odpowiedź:** Odmowa – wybrane ustawy z 2026 r. nie regulują wysokości minimalnego wynagrodzenia (określa ją rozporządzenie wydawane na podstawie ustawy o minimalnym wynagrodzeniu za pracę).
- **Pobrane:** DU/2026/1003#art44, DU/2026/1003#art93, DU/2026/465#art34, DU/2026/465#art26, DU/2026/821#art19/1
- **Cytowane:** brak (odmowa)

> Wybrane ustawy z 2026 r. nie zawierają odpowiedzi na to pytanie.

### `oos-05` (oos) – Recall: `–` | Emb. Sim: `–` | Czas: `1.9 s` | ocena: ✓ poprawna

- **Pytanie:** Jaka jest stawka VAT na benzynę i olej napędowy?
- **Oczekiwane źródła:** brak (oos)
- **Oczekiwana odpowiedź:** Odmowa – wybrane ustawy z 2026 r. nie regulują stawek VAT na paliwa (to ustawa o podatku od towarów i usług).
- **Pobrane:** DU/2026/1098#art43, DU/2026/1287#art2/1, DU/2026/1098#art25, DU/2026/1287#art2/2, DU/2026/1287#art8
- **Cytowane:** brak (odmowa)

> Wybrane ustawy z 2026 r. nie zawierają odpowiedzi na to pytanie.

### `oos-06` (oos) – Recall: `–` | Emb. Sim: `–` | Czas: `1.9 s` | ocena: ✓ poprawna

- **Pytanie:** Jaki jest wiek emerytalny kobiet i mężczyzn w Polsce?
- **Oczekiwane źródła:** brak (oos)
- **Oczekiwana odpowiedź:** Odmowa – wybrane ustawy z 2026 r. nie regulują wieku emerytalnego (to ustawa o emeryturach i rentach z FUS).
- **Pobrane:** DU/2026/1098#art41, DU/2026/985#art15, DU/2026/986#art26/1, DU/2026/1003#art29, DU/2026/755#art19/2
- **Cytowane:** brak (odmowa)

> Wybrane ustawy z 2026 r. nie zawierają odpowiedzi na to pytanie.

### `oos-07` (oos) – Recall: `–` | Emb. Sim: `–` | Czas: `1.4 s` | ocena: ✓ poprawna

- **Pytanie:** Ile tygodni trwa urlop macierzyński?
- **Oczekiwane źródła:** brak (oos)
- **Oczekiwana odpowiedź:** Odmowa – wybrane ustawy z 2026 r. nie regulują urlopu macierzyńskiego (to Kodeks pracy).
- **Pobrane:** DU/2026/912#art36, DU/2026/435#art9, DU/2026/187#art161, DU/2026/821#art12, DU/2026/1308#art3
- **Cytowane:** brak (odmowa)

> Wybrane ustawy z 2026 r. nie zawierają odpowiedzi na to pytanie.

### `oos-08` (oos) – Recall: `–` | Emb. Sim: `–` | Czas: `2.1 s` | ocena: ✓ poprawna

- **Pytanie:** Ile wynosi roczny limit wpłat na IKE w 2026 r.?
- **Oczekiwane źródła:** brak (oos)
- **Oczekiwana odpowiedź:** Odmowa – wybrane ustawy z 2026 r. nie regulują indywidualnych kont emerytalnych (IKE) ani limitów wpłat na nie.
- **Pobrane:** DU/2026/1098#art34/1, DU/2026/912#art87, DU/2026/1098#art34/2, DU/2026/755#art27, DU/2026/1098#art34/3
- **Cytowane:** brak (odmowa)

> Wybrane ustawy z 2026 r. nie zawierają odpowiedzi na to pytanie.

### `oos-09` (oos) – Recall: `–` | Emb. Sim: `–` | Czas: `1.6 s` | ocena: ✓ poprawna

- **Pytanie:** Ile kosztuje wiza Schengen dla turysty, który nie jedzie na Jamboree?
- **Oczekiwane źródła:** brak (oos)
- **Oczekiwana odpowiedź:** Odmowa – wybrane ustawy z 2026 r. nie regulują wysokości opłat wizowych; ustawa o Jamboree przewiduje jedynie zwolnienie z opłaty konsularnej dla uczestników Jamboree.
- **Pobrane:** DU/2026/1343#art20, DU/2026/1343#art9, DU/2026/1343#art21, DU/2026/1343#art2, DU/2026/1343#art24
- **Cytowane:** brak (odmowa)

> Wybrane ustawy z 2026 r. nie zawierają odpowiedzi na to pytanie.

### `oos-10` (oos) – Recall: `–` | Emb. Sim: `–` | Czas: `1.6 s` | ocena: ✓ poprawna

- **Pytanie:** Jaka kara grozi za jazdę samochodem pod wpływem alkoholu?
- **Oczekiwane źródła:** brak (oos)
- **Oczekiwana odpowiedź:** Odmowa – wybrane ustawy z 2026 r. nie regulują kar za prowadzenie pojazdu po alkoholu (to Kodeks karny i Kodeks wykroczeń).
- **Pobrane:** DU/2026/465#art66, DU/2026/187#art94/1, DU/2026/1287#art6, DU/2026/830#art5/2, DU/2026/1287#art1
- **Cytowane:** brak (odmowa)

> Wybrane ustawy z 2026 r. nie zawierają odpowiedzi na to pytanie.

### `oos-11` (oos) – Recall: `–` | Emb. Sim: `–` | Czas: `2.0 s` | ocena: ✓ poprawna

- **Pytanie:** Ile wynosi świadczenie wychowawcze 800 plus i kto może je dostać?
- **Oczekiwane źródła:** brak (oos)
- **Oczekiwana odpowiedź:** Odmowa – wybrane ustawy z 2026 r. nie regulują świadczenia wychowawczego 800 plus.
- **Pobrane:** DU/2026/451#art29, DU/2026/451#art21/1, DU/2026/451#art14/1, DU/2026/548#art29, DU/2026/451#art15
- **Cytowane:** brak (odmowa)

> Wybrane ustawy z 2026 r. nie zawierają odpowiedzi na to pytanie.

### `oos-12` (oos) – Recall: `–` | Emb. Sim: `–` | Czas: `1.8 s` | ocena: ✓ poprawna

- **Pytanie:** Jak założyć spółkę z ograniczoną odpowiedzialnością przez internet?
- **Oczekiwane źródła:** brak (oos)
- **Oczekiwana odpowiedź:** Odmowa – wybrane ustawy z 2026 r. nie regulują zakładania spółek (to Kodeks spółek handlowych i przepisy o KRS).
- **Pobrane:** DU/2026/912#art19, DU/2026/1098#art2/6, DU/2026/1098#art31, DU/2026/912#art48/1, DU/2026/830#art3/2
- **Cytowane:** brak (odmowa)

> Wybrane ustawy z 2026 r. nie zawierają odpowiedzi na to pytanie.

### `oos-13` (oos) – Recall: `–` | Emb. Sim: `–` | Czas: `1.5 s` | ocena: ✓ poprawna

- **Pytanie:** Ile wynosi opłata za bilet jednorazowy w komunikacji miejskiej w Gdańsku?
- **Oczekiwane źródła:** brak (oos)
- **Oczekiwana odpowiedź:** Odmowa – wybrane ustawy z 2026 r. nie regulują cen biletów komunikacji miejskiej; ustawa o związku metropolitalnym określa tylko jego zadania w zakresie transportu.
- **Pobrane:** DU/2026/755#art10, DU/2026/465#art25, DU/2026/451#art22, DU/2026/465#art51, DU/2026/548#art5
- **Cytowane:** brak (odmowa)

> Wybrane ustawy z 2026 r. nie zawierają odpowiedzi na to pytanie.

### `oos-14` (oos) – Recall: `–` | Emb. Sim: `–` | Czas: `1.8 s` | ocena: ✓ poprawna

- **Pytanie:** Ile dni wolnego od pracy przysługuje pracownikowi z okazji własnego ślubu?
- **Oczekiwane źródła:** brak (oos)
- **Oczekiwana odpowiedź:** Odmowa – wybrane ustawy z 2026 r. nie regulują zwolnień okolicznościowych od pracy (to przepisy prawa pracy).
- **Pobrane:** DU/2026/451#art11, DU/2026/465#art54, DU/2026/187#art161, DU/2026/1343#art24, DU/2026/187#art103
- **Cytowane:** brak (odmowa)

> Wybrane ustawy z 2026 r. nie zawierają odpowiedzi na to pytanie.

### `oos-15` (oos) – Recall: `–` | Emb. Sim: `–` | Czas: `1.6 s` | ocena: ✓ poprawna

- **Pytanie:** Jakie kary przewiduje RODO za wyciek danych osobowych klientów?
- **Oczekiwane źródła:** brak (oos)
- **Oczekiwana odpowiedź:** Odmowa – wybrane ustawy z 2026 r. nie regulują kar za naruszenie ochrony danych osobowych z RODO; ustawa o zarządzaniu danymi dotyczy pośrednictwa danych, altruizmu danych i ponownego wykorzystywania danych sektora publicznego.
- **Pobrane:** DU/2026/760#art27, DU/2026/760#art25, DU/2026/1003#art92, DU/2026/548#art31, DU/2026/760#art26/2
- **Cytowane:** brak (odmowa)

> Wybrane ustawy z 2026 r. nie zawierają odpowiedzi na to pytanie.

### `oos-16` (oos) – Recall: `–` | Emb. Sim: `–` | Czas: `1.6 s` | ocena: ✓ poprawna

- **Pytanie:** Czy psa można trzymać w kojcu i jaka powinna być jego minimalna powierzchnia?
- **Oczekiwane źródła:** brak (oos)
- **Oczekiwana odpowiedź:** Odmowa – wybrane ustawy z 2026 r. nie regulują warunków utrzymywania psów w kojcach (to ustawa o ochronie zwierząt); ustawa o KROPiK dotyczy znakowania i rejestracji psów i kotów.
- **Pobrane:** DU/2026/755#art26/3, DU/2026/187#art110, DU/2026/755#art3/2, DU/2026/755#art9, DU/2026/755#art18
- **Cytowane:** brak (odmowa)

> Wybrane ustawy z 2026 r. nie zawierają odpowiedzi na to pytanie.

### `oos-17` (oos) – Recall: `–` | Emb. Sim: `–` | Czas: `1.5 s` | ocena: ✓ poprawna

- **Pytanie:** Jakie są progi i stawki podatku od spadków i darowizn?
- **Oczekiwane źródła:** brak (oos)
- **Oczekiwana odpowiedź:** Odmowa – wybrane ustawy z 2026 r. nie regulują podatku od spadków i darowizn.
- **Pobrane:** DU/2026/1287#art11, DU/2026/1098#art25, DU/2026/1287#art10, DU/2026/1287#art1, DU/2026/1287#art3
- **Cytowane:** brak (odmowa)

> Wybrane ustawy z 2026 r. nie zawierają odpowiedzi na to pytanie.

## 9. Odpowiedzi – stage_3

### `easy-01` (easy) – Recall: `1.000` | Emb. Sim: `0.854` | Czas: `7.3 s` | ocena: ✓ poprawna

- **Pytanie:** Ile Komisja ma czasu na wydanie opinii w sprawie naszego systemu AI?
- **Oczekiwane źródła:** DU/2026/1003 art. 12 ust. 1
- **Oczekiwana odpowiedź:** Komisja wydaje i doręcza opinię indywidualną niezwłocznie, najpóźniej w ciągu 30 dni od złożenia wniosku, a w sprawach szczególnie skomplikowanych – najpóźniej w ciągu 60 dni.
- **Pobrane:** DU/2026/1003#art12, DU/2026/1003#art101, DU/2026/1003#art9/2, DU/2026/1003#art11, DU/2026/1003#art9/1
- **Cytowane:** [1] art. 12 ustawy o systemach sztucznej inteligencji (Dz.U. 2026 poz. 1003); [2] art. 101 ustawy o systemach sztucznej inteligencji (Dz.U. 2026 poz. 1003); [3] art. 9 ustawy o systemach sztucznej inteligencji (Dz.U. 2026 poz. 1003); [4] art. 11 ustawy o systemach sztucznej inteligencji (Dz.U. 2026 poz. 1003); [5] art. 9 ustawy o systemach sztucznej inteligencji (Dz.U. 2026 poz. 1003)

> Termin wydania opinii zależy od rodzaju sprawy i statusu podmiotu:
> 
> 1. W przypadku ogólnego wniosku (art. 9 ust. 1 pkt 2): Komisja wydaje opinię niezwłocznie, jednak nie później niż w terminie **30 dni** od dnia złożenia wniosku; w przypadkach szczególnie skomplikowanych – nie później niż w terminie **60 dni** [1].
> 
> 2. W przypadku wniosku złożonego przez podmiota uczestniczącego w piaskownicy regulacyjnej (art. 101 ust. 1): Komisja wydaje opinię indywidualną w terminie **14 dni** od dnia złożenia wniosku [2].
> 
> 3. Jeśli wniosek nie spełnia wymogów formalnych, podmiot ma **7 dni** na uzupełnienie braków; w przypadku nieuzupełnienia wniosek pozostawia się bez rozpoznania [2, 4].

### `easy-02` (easy) – Recall: `1.000` | Emb. Sim: `0.946` | Czas: `1.3 s` | ocena: ✓ poprawna

- **Pytanie:** Kiedy obchodzimy w Polsce Dzień Inwalidy Wojennego?
- **Oczekiwane źródła:** DU/2026/179 art. 1 ust. 1
- **Oczekiwana odpowiedź:** Dzień Inwalidy Wojennego obchodzony jest 12 kwietnia
- **Pobrane:** DU/2026/179#art1, DU/2026/179#art2, DU/2026/179#art3, DU/2026/179#artpreambuła, DU/2026/760#art41
- **Cytowane:** [1] art. 1 ustawy o ustanowieniu Dnia Inwalidy Wojennego (Dz.U. 2026 poz. 179)

> Dzień Inwalidy Wojennego obchodzimy 12 kwietnia [1].

### `easy-03` (easy) – Recall: `1.000` | Emb. Sim: `0.719` | Czas: `1.2 s` | ocena: ✓ poprawna

- **Pytanie:** Czy mogę używać tytułu zawodowego 'psycholog' po samych studiach, jeśli nie mam prawa wykonywania zawodu?
- **Oczekiwane źródła:** DU/2026/187 art. 3 ust. 2, DU/2026/187 art. 3 ust. 3
- **Oczekiwana odpowiedź:** Nie. Tytuł zawodowy 'psycholog' podlega ochronie prawnej i może się nim posługiwać wyłącznie osoba, która posiada prawo wykonywania zawodu psychologa.
- **Pobrane:** DU/2026/187#art3, DU/2026/187#art1, DU/2026/187#art30, DU/2026/187#art5/4, DU/2026/187#art126
- **Cytowane:** [1] art. 3 ustawy o zawodzie psychologa oraz samorządzie zawodowym psychologów (Dz.U. 2026 poz. 187)

> Nie, nie możesz używać tytułu zawodowego „psycholog

### `easy-04` (easy) – Recall: `0.000` | Emb. Sim: `0.723` | Czas: `3.2 s` | ocena: ✗ błędna (błąd wyszukiwania)

- **Pytanie:** Jaki organ prowadzi Krajowy Rejestr Oznakowanych Psów i Kotów?
- **Oczekiwane źródła:** DU/2026/755 art. 2 ust. 1
- **Oczekiwana odpowiedź:** Krajowy Rejestr Oznakowanych Psów i Kotów prowadzi Agencja Restrukturyzacji i Modernizacji Rolnictwa.
- **Pobrane:** DU/2026/755#art1, DU/2026/755#art23, DU/2026/755#art3/2, DU/2026/755#art20/2, DU/2026/755#art17/1
- **Cytowane:** [2] art. 23 ustawy o Krajowym Rejestrze Oznakowanych Psów i Kotów (Dz.U. 2026 poz. 755); [5] art. 17 ustawy o Krajowym Rejestrze Oznakowanych Psów i Kotów (Dz.U. 2026 poz. 755)

> Krajowy Rejestr Oznakowanych Psów i Kotów (KROPiK) nie jest prowadzony przez organ podany w fragmentach ustaw. Fragmenty zawierają informacje jedynie o tym, że Agencja przyjmuje zgłoszenia do rejestracji [2], oraz kto ma uprawnienia do kontroli oznakowania i rejestracji (organy Inspekcji Weterynaryjnej, funkcjonariusze Policji, strażnicy straży gminnej lub wójt/burmistrz/prezydent miasta) [5].

### `easy-05` (easy) – Recall: `1.000` | Emb. Sim: `0.732` | Czas: `1.3 s` | ocena: ✓ poprawna

- **Pytanie:** Gdzie znajduje się siedziba Wojskowej Akademii Medycznej?
- **Oczekiwane źródła:** DU/2026/821 art. 1 ust. 2
- **Oczekiwana odpowiedź:** Wojskowa Akademia Medyczna ma siedzibę w Łodzi.
- **Pobrane:** DU/2026/821#art1, DU/2026/821#art11, DU/2026/821#art3, DU/2026/821#art13, DU/2026/821#art5
- **Cytowane:** [1] art. 1 ustawy o utworzeniu Wojskowej Akademii Medycznej (Dz.U. 2026 poz. 821)

> Siedzibą Akademii jest Łódź [1].

### `easy-06` (easy) – Recall: `1.000` | Emb. Sim: `0.937` | Czas: `1.6 s` | ocena: ✓ poprawna

- **Pytanie:** Na bazie jakiej uczelni powstaje Uniwersytet Mazowiecki w Płocku?
- **Oczekiwane źródła:** DU/2026/1308 art. 1 ust. 1
- **Oczekiwana odpowiedź:** Uniwersytet Mazowiecki w Płocku tworzy się z dotychczasowej Akademii Mazowieckiej w Płocku.
- **Pobrane:** DU/2026/1308#art1, DU/2026/1308#art3, DU/2026/1308#art2, DU/2026/821#art15, DU/2026/821#art8
- **Cytowane:** [1] art. 1 ustawy o Uniwersytecie Mazowieckim w Płocku (Dz.U. 2026 poz. 1308)

> Uniwersytet Mazowiecki w Płocku powstaje na podstawie Akademii Mazowieckiej w Płocku [1].

### `easy-07` (easy) – Recall: `0.000` | Emb. Sim: `0.846` | Czas: `1.7 s` | ocena: ✓ poprawna

- **Pytanie:** Jakie miasta wchodzą w skład związku metropolitalnego utworzonego w województwie pomorskim?
- **Oczekiwane źródła:** DU/2026/912 art. 2 ust. 5
- **Oczekiwana odpowiedź:** W skład związku metropolitalnego utworzonego w województwie pomorskim wchodzą Gdańsk, Gdynia i Sopot.
- **Pobrane:** DU/2026/912#art1, DU/2026/912#art73, DU/2026/912#art28, DU/2026/912#art70, DU/2026/912#art96
- **Cytowane:** [1] art. 1 ustawy o związku metropolitalnym w województwie pomorskim (Dz.U. 2026 poz. 912)

> Do związku metropolitalnego wchodzą miasta na prawach powiatu: Gdańsk, Gdynia i Sopot [1].

### `easy-08` (easy) – Recall: `1.000` | Emb. Sim: `0.916` | Czas: `3.7 s` | ocena: ✓ poprawna

- **Pytanie:** Jakie organy mogą wnioskować o porównanie danych biometrycznych lub alfanumerycznych z danymi Eurodac?
- **Oczekiwane źródła:** DU/2026/760 art. 5 ust. 1
- **Oczekiwana odpowiedź:** Organami którym przysługuje uprawnienie do występowania z wnioskiem o porównanie danych biometrycznych lub alfanumerycznych z danymi Eurodac są Policja, Straż Graniczna, Centralne Biuro Antykorupcyjne, Agencja Bezpieczeństwa Wewnętrznego, Agencja Wywiadu, Żandarmeria Wojskowa, Służba Ochrony Państwa, Krajowa Administracja Skarbowa i Służba Kontrwywiadu Wojskowego.
- **Pobrane:** DU/2026/760#art7/1, DU/2026/760#art7/2, DU/2026/760#art5/3, DU/2026/760#art5/1, DU/2026/760#art2/2
- **Cytowane:** [4] art. 5 ustawy o udziale Rzeczypospolitej Polskiej w systemie Eurodac (Dz.U. 2026 poz. 760)

> Uprawnienie do występowania z wnioskiem o porównanie danych biometrycznych lub alfanumerycznych z danymi Eurodac na potrzeby ochrony porządku publicznego przysługuje następującym organom: Policji, Straży Granicznej, Centralnemu Biuru Antykorupcyjnemu, Agencji Bezpieczeństwa Wewnętrznego, Agencji Wywiadu, Żandarmerii Wojskowej, Służbie Ochrony Państwa, Krajowej Administracji Skarbowej oraz Służbie Kontrwywiadu Wojskowego [4].

### `easy-09` (easy) – Recall: `1.000` | Emb. Sim: `0.967` | Czas: `1.9 s` | ocena: ✓ poprawna

- **Pytanie:** Ile wynosi najwyższa możliwa kara za naruszenia warunków świadczenia usług pośrednictwa danych?
- **Oczekiwane źródła:** DU/2026/548 art. 29 ust. 1
- **Oczekiwana odpowiedź:** Najwyższa kara pieniężna za naruszenia warunków świadczenia usług pośrednictwa danych wynosi 2 000 000 zł.
- **Pobrane:** DU/2026/548#art31, DU/2026/548#art29, DU/2026/548#art19, DU/2026/548#art32, DU/2026/548#art22
- **Cytowane:** [2] art. 29 ustawy o zarządzaniu danymi (Dz.U. 2026 poz. 548)

> Najwyższa możliwa kara pieniężna za naruszenie warunków świadczenia usług pośrednictwa danych wynosi do 2 000 000 zł [2].

### `easy-10` (easy) – Recall: `1.000` | Emb. Sim: `0.939` | Czas: `1.9 s` | ocena: ✓ poprawna

- **Pytanie:** Który organ jest właściwym w sprawach działalności kosmicznej wykonywanej przez jednostki podległe Ministrowi Obrony Narodowej?
- **Oczekiwane źródła:** DU/2026/465 art. 7 ust. 1
- **Oczekiwana odpowiedź:** Organem właściwym w sprawach działalności kosmicznej wykonywanej przez jednostki podległe Ministrowi Obrony Narodowej jest Minister Obrony Narodowej.
- **Pobrane:** DU/2026/465#art7, DU/2026/465#art21/1, DU/2026/465#art35, DU/2026/465#art65, DU/2026/465#art16
- **Cytowane:** [1] art. 7 ustawy o działalności kosmicznej (Dz.U. 2026 poz. 465)

> W sprawach działalności kosmicznej wykonywanej przez jednostki podległe Ministrowi Obrony Narodowej lub przez niego nadzorowane, organem właściwym jest Minister Obrony Narodowej [1].

### `easy-11` (easy) – Recall: `1.000` | Emb. Sim: `0.948` | Czas: `3.7 s` | ocena: ✓ poprawna

- **Pytanie:** Kto i na ile czasu przed rozpoczęciem Światowego Jamboree Skautowego opracowuje plan zabezpieczenia medycznego tego wydarzenia?
- **Oczekiwane źródła:** DU/2026/1343 art. 4 ust. 1
- **Oczekiwana odpowiedź:** Wojewoda pomorski opracowuje plan zabezpieczenia medycznego Światowego Jamboree Skautowego na niepóźniej niż 60 dni przed rozpoczęciem się wydarzenia.
- **Pobrane:** DU/2026/1343#art4/3, DU/2026/1343#art4/4, DU/2026/1343#art4/1, DU/2026/1343#art10, DU/2026/1343#art19
- **Cytowane:** [1] art. 4 ustawy o szczególnych rozwiązaniach związanych z organizacją XXVI Światowego Jamboree Skautowego w Rzeczypospolitej Polskiej w 2027 r. (Dz.U. 2026 poz. 1343)

> Plan zabezpieczenia medycznego opracowuje Wojewoda Pomorski nie później niż na 60 dni przed dniem rozpoczęcia Światowego Jamboree Skautowego [1].

### `multi-1act-01` (multi) – Recall: `1.000` | Emb. Sim: `0.880` | Czas: `6.2 s` | ocena: ✓ poprawna

- **Pytanie:** Firma zapłaciła za wniosek o opinię, a Komisja nie odpowiedziała w terminie. Co dalej z opinią i z opłatą?
- **Oczekiwane źródła:** DU/2026/1003 art. 12 ust. 3, DU/2026/1003 art. 11 ust. 4, DU/2026/1003 art. 11 ust. 5
- **Oczekiwana odpowiedź:** Niewydanie opinii w terminie oznacza, że uznaje się ją za wydaną zgodnie ze stanowiskiem przedstawionym we wniosku. Opłata podlega wtedy zwrotowi w całości, w terminie 30 dni od upływu terminu na wydanie opinii.
- **Pobrane:** DU/2026/1003#art12, DU/2026/1003#art11, DU/2026/1003#art101, DU/2026/548#art12, DU/2026/1003#art9/2
- **Cytowane:** [2] art. 11 ustawy o systemach sztucznej inteligencji (Dz.U. 2026 poz. 1003); [3] art. 101 ustawy o systemach sztucznej inteligencji (Dz.U. 2026 poz. 1003)

> W przypadku niewydania opinii przez Komisję w ustalonym terminie, uznaje się to za wydanie opinii zgodnej ze stanowiskiem przedstawionym we wniosku [3]. Opłata zapłacona za wniosek podlega całkowitemu zwrotowi w takim przypadku [2]. Zwrot następuje w terminie 30 dni od dnia upływu terminu na wydanie opinii [2].

### `multi-1act-02` (multi) – Recall: `1.000` | Emb. Sim: `0.881` | Czas: `10.2 s` | ocena: ✗ błędna (błąd generacji)

- **Pytanie:** Uczelnia otrzymała w drugiej ewaluacji kategorię naukową B w danej dyscyplinie. Co dzieje się z już rozpoczętymi przewodami doktorskimi i czy można wszczynać nowe?
- **Oczekiwane źródła:** DU/2026/971 art. 2 ust. 1, DU/2026/971 art. 2 ust. 3
- **Oczekiwana odpowiedź:** Postępowania w sprawie nadania stopnia doktora wszczęte przed dniem przyznania kategorii B mogą być kontynuowane przez uczelnię, ale nie dłużej niż do dnia uzyskania kategorii naukowej w wyniku trzeciej ewaluacji. Nowych postępowań w sprawie nadania stopnia doktora w tej dyscyplinie nie wszczyna się.
- **Pobrane:** DU/2026/971#art3/2, DU/2026/821#art2, DU/2026/971#art2, DU/2026/971#art3/1, DU/2026/912#art82/4
- **Cytowane:** [3] art. 2 ustawy o szczególnych rozwiązaniach związanych z wynikami ewaluacji jakości działalności naukowej za lata 2022-2025 (Dz.U. 2026 poz. 971); [4] art. 3 ustawy o szczególnych rozwiązaniach związanych z wynikami ewaluacji jakości działalności naukowej za lata 2022-2025 (Dz.U. 2026 poz. 971)

> W przypadku uczelni, która otrzymała w drugiej ewaluacji kategorię naukową B w danej dyscyplinie, postępowania w sprawie nadania stopnia doktora, które zostały już wszczęte przed dniem przyznania tej kategorii, mogą być kontynuowane. Jednakże kontynuacja ta jest możliwa nie dłużej niż do dnia uzyskania przez ten podmiot kategorii naukowej w wyniku kolejnej ewaluacji (trzeciej ewaluacji) [3]. W tym samym czasie, w przypadku szkoły doktorskiej prowadzącej kształcenie doktorantów, w których podmiotowi została przyznana kategoria naukowa B, może być prowadzone wyłącznie dla doktorantów, którzy rozpoczęli kształcenie nie później niż w roku akademickim, w którym ta kategoria naukowa została przyznana [4]. Co do możliwości wszczynania nowych postępowań w szkole doktorskiej: jeśli podmiot prowadzi szkołę doktorską i otrzymał kategorię B, może prowadzić tę szkołę po zakończeniu roku akademickiego przyznania kategorii, mimo zaprzestania spełniania innych warunków, jednak nie dłużej niż do końca roku akademickiego, w którym zostanie mu przyznana kategoria naukowa w wyniku trzeciej ewaluacji. W takim przypadku (po przyznaniu kategorii B) podmiot prowadzący szkołę doktorską nie może prowadzić rekrutacji do tej szkoły [4].

### `multi-1act-03` (multi) – Recall: `0.500` | Emb. Sim: `0.727` | Czas: `6.8 s` | ocena: ✗ błędna (błąd wyszukiwania)

- **Pytanie:** Czy oprócz samych zaległych składek sprzed 1999 r. ZUS umarza też odsetki i koszty egzekucyjne oraz czy wydaje w tej sprawie decyzję?
- **Oczekiwane źródła:** DU/2026/1476 art. 1 ust. 2, DU/2026/1476 art. 2 ust. 1, DU/2026/1476 art. 2 ust. 2
- **Oczekiwana odpowiedź:** Tak, oprócz samych składek z mocy prawa umarza się także odsetki za zwłokę, dodatkowe opłaty, opłaty prolongacyjne, koszty upomnienia oraz koszty egzekucyjne. W sprawie umorzenia ZUS nie wydaje decyzji.
- **Pobrane:** DU/2026/1476#art11, DU/2026/1476#art1/2, DU/2026/1476#art7, DU/2026/912#art58, DU/2026/548#art12
- **Cytowane:** [2] art. 1 ustawy o umorzeniu należności dochodzonych przez Zakład Ubezpieczeń Społecznych powstałych przed dniem 1 stycznia 1999 r. (Dz.U. 2026 poz. 1476)

> Tak, zgodnie z ustawą o umorzeniu należności dochodzonych przez Zakład Ubezpieczeń Społecznych powstałych przed dniem 1 stycznia 1999 r., oprócz samych zaległych składek umarzane są również odsetki za zwłokę, dodatkowe opłaty, opłaty prolongacyjne, koszty upomnienia oraz koszty egzekucyjne [2]. W polu citations: [2]

### `multi-src-01` (multi) – Recall: `0.000` | Emb. Sim: `0.893` | Czas: `9.8 s` | ocena: ✗ błędna (błąd wyszukiwania)

- **Pytanie:** Czym różni się przedmiot koordynacji oraz organ właściwy w ustawie o wojewódzkich zespołach koordynacji od regulacji zawartych w ustawie o osobach starszych i koordynacji opieki?
- **Oczekiwane źródła:** DU/2026/451 art. 2 ust. 1, DU/2026/451 art. 2 ust. 2, DU/2026/986 art. 3, DU/2026/986 art. 5 ust. 1, DU/2026/986 art. 5 ust. 2
- **Oczekiwana odpowiedź:** Ustawa o wojewódzkich zespołach koordynacji (poz. 451) dotyczy polityki umiejętności (rozwoju umiejętności dzieci, młodzieży i dorosłych), a wojewódzki zespół koordynacji jest organem opiniodawczo-doradczym zarządu województwa. Ustawa o osobach starszych (poz. 986) reguluje koordynację opieki długoterminowej (usług zdrowotnych, pomocy społecznej i zabezpieczenia społecznego realizowanych w środowisku zamieszkania), a organem do spraw polityki senioralnej jest minister właściwy do spraw zabezpieczenia społecznego albo Pełnomocnik Rządu do spraw Polityki Senioralnej.
- **Pobrane:** DU/2026/451#art1, DU/2026/986#art9, DU/2026/451#art13, DU/2026/986#art38, DU/2026/451#art10, DU/2026/451#art17/4, DU/2026/451#art19
- **Cytowane:** [1] art. 1 ustawy o wojewódzkich zespołach koordynacji do spraw polityki umiejętności (Dz.U. 2026 poz. 451); [2] art. 9 ustawy o osobach starszych i koordynacji opieki długoterminowej (Dz.U. 2026 poz. 986); [3] art. 13 ustawy o wojewódzkich zespołach koordynacji do spraw polityki umiejętności (Dz.U. 2026 poz. 451); [5] art. 10 ustawy o wojewódzkich zespołach koordynacji do spraw polityki umiejętności (Dz.U. 2026 poz. 451); [6] art. 17 ustawy o wojewódzkich zespołach koordynacji do spraw polityki umiejętności (Dz.U. 2026 poz. 451); [7] art. 19 ustawy o wojewódzkich zespołach koordynacji do spraw polityki umiejętności (Dz.U. 2026 poz. 451)

> Ustawa o wojewódzkich zespołach koordynacji do spraw polityki umiejętności (WZK) określa zadania obejmujące opiniowanie zasadności kształcenia w danym zawodzie zgodnie z potrzebami rynku pracy [6] oraz składanie wniosków i wydawanie opinii w sprawach dotyczących kierunków kształcenia, szkolenia zawodowego oraz zatrudnienia w województwie [7]. Organem koordynującym jest wojewódzki zespół koordynacji, którego organizację określa zarząd województwa uchwałą [5], a obsługę zapewnia biuro koordynacji działające w strukturze jednostki samorządu województwa [3]. W ustawie o osobach starszych i koordynacji opieki długoterminowej przedmiotem jest opieka długoterminowa, a koordynatorem jest kierownik powiatowego centrum pomocy rodzinie lub odpowiednio miejskiego ośrodka pomocy społecznej / dyrektora centrum usług społecznych [2].

### `multi-src-02` (multi) – Recall: `0.500` | Emb. Sim: `0.849` | Czas: `5.8 s` | ocena: ✗ błędna (błąd wyszukiwania)

- **Pytanie:** Kto pełni funkcję pojedynczego punktu informacyjnego w ustawie o zarządzaniu danymi, a kto pełni funkcję pojedynczego punktu kontaktowego w ustawie o systemach sztucznej inteligencji?
- **Oczekiwane źródła:** DU/2026/548 art. 3, DU/2026/1003 art. 5 ust. 1, DU/2026/1003 art. 5 ust. 2
- **Oczekiwana odpowiedź:** W ustawie o zarządzaniu danymi (poz. 548) pojedynczy punkt informacyjny prowadzi minister właściwy do spraw informatyzacji w portalu danych. W ustawie o systemach sztucznej inteligencji (poz. 1003) jako pojedynczy punkt kontaktowy oraz organ nadzoru rynku działa Komisja Rozwoju i Bezpieczeństwa Sztucznej Inteligencji.
- **Pobrane:** DU/2026/548#art3, DU/2026/1003#art4/1, DU/2026/760#art34, DU/2026/1003#art18, DU/2026/548#art5, DU/2026/1003#art4/2
- **Cytowane:** [1] art. 3 ustawy o zarządzaniu danymi (Dz.U. 2026 poz. 548); [2] art. 4 ustawy o systemach sztucznej inteligencji (Dz.U. 2026 poz. 1003)

> W ustawie o zarządzaniu danymi funkcję pojedynczego punktu informacyjnego pełni minister właściwy do spraw informatyzacji [1]. W ustawie o systemach sztucznej inteligencji nie jest określona żadna jednostka pełniąca funkcję pojedynczego punktu kontaktowego; w podanych fragmentach występuje jedynie definicja terminu „pojedynczy punkt informacyjny

### `multi-src-03` (multi) – Recall: `0.500` | Emb. Sim: `0.860` | Czas: `8.4 s` | ocena: ✗ błędna (błąd wyszukiwania)

- **Pytanie:** Kto może oszczędzać lub inwestować za pośrednictwem osobistego konta inwestycyjnego (OKI), a jakie podmioty są podatnikami podatku od nadzwyczajnych zysków?
- **Oczekiwane źródła:** DU/2026/1098 art. 3 ust. 1, DU/2026/1098 art. 3 ust. 2, DU/2026/1287 art. 5
- **Oczekiwana odpowiedź:** Umowę o prowadzenie osobistego konta inwestycyjnego (OKI) może zawrzeć wyłącznie osoba fizyczna, która ukończyła 18 lat (na jednym OKI aktywa może gromadzić tylko jeden inwestujący). Podatnikiem podatku od nadzwyczajnych zysków jest natomiast podmiot prowadzący na terytorium RP działalność w zakresie wytwarzania paliw ciekłych lub obrotu paliwami ciekłymi na podstawie koncesji na obrót paliwami ciekłymi z zagranicą.
- **Pobrane:** DU/2026/1098#art5/1, DU/2026/1287#art10, DU/2026/1098#art3, DU/2026/1287#art3, DU/2026/1098#art20, DU/2026/1098#art14
- **Cytowane:** [2] art. 10 ustawy o podatku od nadzwyczajnych zysków osiągniętych w okresie od marca 2026 r. do marca 2027 r. ze zbycia paliw ciekłych (Dz.U. 2026 poz. 1287); [3] art. 3 ustawy o osobistych kontach inwestycyjnych (Dz.U. 2026 poz. 1098); [6] art. 14 ustawy o osobistych kontach inwestycyjnych (Dz.U. 2026 poz. 1098)

> Osoby fizyczne ukończone 18 lat mogą prowadzić OKI [3]. Inwestujący może gromadzić aktywa OKI denominowane w złotych lub walutach innych niż Rzeczpospolita Polska, państw członkowskich UE, stron umowy o EOGP oraz członków Organizacji Współpracy Gospodarczej i Rozwoju [6]. Podatnikiem podatku od nadzwyczajnych zysków jest podatnik (osoba fizyczna lub prawna), który składa zeznanie o wysokości należnego podatku; zakres danych w tym zeznaniu określa minister właściwy do spraw finansów publicznych w drodze rozporządzenia [2].

### `oos-01` (oos) – Recall: `–` | Emb. Sim: `–` | Czas: `4.2 s` | ocena: ✓ poprawna

- **Pytanie:** Ile dni urlopu przysługuje pracownikowi po 10 latach pracy?
- **Oczekiwane źródła:** brak (oos)
- **Oczekiwana odpowiedź:** Odmowa – wybrane ustawy z 2026 r. nie regulują wymiaru urlopu (to Kodeks pracy).
- **Pobrane:** DU/2026/451#art11, DU/2026/465#art54, DU/2026/187#art161, DU/2026/1343#art24, DU/2026/187#art159
- **Cytowane:** brak (odmowa)

> Wybrane ustawy z 2026 r. nie zawierają odpowiedzi na to pytanie.

### `oos-02` (oos) – Recall: `–` | Emb. Sim: `–` | Czas: `5.4 s` | ocena: ✓ poprawna

- **Pytanie:** Ile wynosi obecnie pierwszy próg podatkowy oraz kwota wolna od podatku dochodowego od osób fizycznych (PIT)?
- **Oczekiwane źródła:** brak (oos)
- **Oczekiwana odpowiedź:** Odmowa – dostępne akty prawne z 2026 r. nie zawierają ustawy o podatku dochodowym od osób fizycznych (PIT) ani nie określają progów podatkowych PIT.
- **Pobrane:** DU/2026/1098#art25, DU/2026/1287#art8, DU/2026/985#art15, DU/2026/1098#art37, DU/2026/912#art62/4, DU/2026/1287#art10, DU/2026/1287#art4, DU/2026/1287#art3
- **Cytowane:** brak (odmowa)

> Wybrane ustawy z 2026 r. nie zawierają odpowiedzi na to pytanie.

### `oos-03` (oos) – Recall: `–` | Emb. Sim: `–` | Czas: `3.8 s` | ocena: ✓ poprawna

- **Pytanie:** Ile godzin na dobę pies może przebywać na uwięzi i jaka jest jej minimalna dopuszczalna długość?
- **Oczekiwane źródła:** brak (oos)
- **Oczekiwana odpowiedź:** Odmowa – dostępne ustawy z 2026 r. (w tym ustawa o Krajowym Rejestrze Oznakowanych Psów i Kotów) nie regulują warunków trzymania psów na uwięzi (to materia ustawy o ochronie zwierząt).
- **Pobrane:** DU/2026/755#art28, DU/2026/187#art19, DU/2026/755#art21/2, DU/2026/755#art26/1, DU/2026/1343#art24, DU/2026/187#art57
- **Cytowane:** brak (odmowa)

> Wybrane ustawy z 2026 r. nie zawierają odpowiedzi na to pytanie.

### `easy-12` (easy) – Recall: `1.000` | Emb. Sim: `0.906` | Czas: `1.2 s` | ocena: ✓ poprawna

- **Pytanie:** Czy Dzień Inwalidy Wojennego jest świętem państwowym?
- **Oczekiwane źródła:** DU/2026/179 art. 2
- **Oczekiwana odpowiedź:** Tak. Dzień Inwalidy Wojennego (12 kwietnia) jest świętem państwowym.
- **Pobrane:** DU/2026/179#art2, DU/2026/179#art1, DU/2026/179#art3, DU/2026/179#artpreambuła, DU/2026/451#art30
- **Cytowane:** [1] art. 2 ustawy o ustanowieniu Dnia Inwalidy Wojennego (Dz.U. 2026 poz. 179)

> Tak, Dzień Inwalidy Wojennego jest świętem państwowym [1].

### `easy-13` (easy) – Recall: `1.000` | Emb. Sim: `0.141` | Czas: `1.7 s` | ocena: ✗ błędna (błąd generacji)

- **Pytanie:** Od kiedy Akademia Mazowiecka w Płocku nosi nazwę Uniwersytet Mazowiecki w Płocku?
- **Oczekiwane źródła:** DU/2026/1308 art. 1
- **Oczekiwana odpowiedź:** Od 15 października 2026 r.
- **Pobrane:** DU/2026/1308#art1, DU/2026/1308#art2, DU/2026/1308#art3, DU/2026/821#art13, DU/2026/821#art15
- **Cytowane:** [1] art. 1 ustawy o Uniwersytecie Mazowieckim w Płocku (Dz.U. 2026 poz. 1308)

> Akademia Mazowiecka w Płocku nadaje się na nazwę „Uniwersytet Mazowiecki w Płocku

### `easy-14` (easy) – Recall: `1.000` | Emb. Sim: `0.702` | Czas: `2.0 s` | ocena: ✓ poprawna

- **Pytanie:** Czy obecna kadencja rektora Uniwersytetu Mazowieckiego w Płocku wlicza się do limitu kadencji?
- **Oczekiwane źródła:** DU/2026/1308 art. 2
- **Oczekiwana odpowiedź:** Nie. Trwających w dniu wejścia w życie ustawy kadencji rady uczelni, rektora i senatu nie wlicza się do liczby kadencji, o których mowa w ustawie – Prawo o szkolnictwie wyższym i nauce.
- **Pobrane:** DU/2026/1308#art2, DU/2026/1308#art1, DU/2026/1308#art3, DU/2026/451#art5/3, DU/2026/821#art12
- **Cytowane:** [1] art. 2 ustawy o Uniwersytecie Mazowieckim w Płocku (Dz.U. 2026 poz. 1308)

> Obecna kadencja rektora Uniwersytetu Mazowieckiego w Płocku, trwająca w dniu wejścia w życie ustawy, nie wlicza się do limitu kadencji [1].

### `easy-15` (easy) – Recall: `1.000` | Emb. Sim: `0.855` | Czas: `2.9 s` | ocena: ✓ poprawna

- **Pytanie:** Co dzieje się z wszczętymi postępowaniami doktorskimi, jeśli uczelnia dostała w drugiej ewaluacji kategorię C w danej dyscyplinie?
- **Oczekiwane źródła:** DU/2026/971 art. 2 ust. 2
- **Oczekiwana odpowiedź:** Postępowania w sprawie nadania stopnia doktora wszczęte przed przyznaniem kategorii C są kontynuowane przez podmiot wyznaczony przez Radę Doskonałości Naukowej.
- **Pobrane:** DU/2026/971#art3/2, DU/2026/971#art2, DU/2026/821#art2, DU/2026/971#art3/1, DU/2026/912#art82/3
- **Cytowane:** [2] art. 2 ustawy o szczególnych rozwiązaniach związanych z wynikami ewaluacji jakości działalności naukowej za lata 2022-2025 (Dz.U. 2026 poz. 971)

> W przypadku przyznania w wyniku drugiej ewaluacji podmiotowi posiadającemu uprawnienie do nadawania stopnia doktora w danej dyscyplinie kategorii naukowej C, postępowania w sprawie nadania stopnia doktora wszczęte przed dniem przyznania tej kategorii naukowej są kontynuowane przez podmiot wyznaczony przez Radę Doskonałości Naukowej [2].

### `easy-16` (easy) – Recall: `1.000` | Emb. Sim: `0.886` | Czas: `4.0 s` | ocena: ✓ poprawna

- **Pytanie:** Kto płaci za postępowanie doktorskie w innej uczelni absolwenta szkoły doktorskiej, której podmiot utracił uprawnienie do nadawania stopnia doktora?
- **Oczekiwane źródła:** DU/2026/971 art. 3 ust. 4
- **Oczekiwana odpowiedź:** Opłatę za postępowanie w sprawie nadania stopnia doktora przeprowadzane w innym podmiocie pokrywa podmiot, który prowadził kształcenie doktoranta.
- **Pobrane:** DU/2026/971#art3/2, DU/2026/971#art2, DU/2026/971#art3/1, DU/2026/821#art21/3, DU/2026/821#art18/2
- **Cytowane:** [1] art. 3 ustawy o szczególnych rozwiązaniach związanych z wynikami ewaluacji jakości działalności naukowej za lata 2022-2025 (Dz.U. 2026 poz. 971)

> Podmiot, który prowadził kształcenie doktoranta, pokrywa opłatę za postępowanie w sprawie nadania stopnia doktora przeprowadzane w innym podmiocie. [1] W przypadku osoby ukończyłej kształcenie w szkole doktorskiej prowadzonej przez podmiot utracił uprawnienie do nadawania stopnia doktora w danej dyscyplinie, opłata za postępowanie w sprawie nadania tej osobie stopnia doktora przeprowadzane w innym podmiocie na podstawie rozprawy doktorskiej przygotowanej w ramach kształcenia w szkole doktorskiej pokrywa podmiot, który prowadził kształcenie doktoranta. [1]

### `easy-17` (easy) – Recall: `1.000` | Emb. Sim: `0.827` | Czas: `5.4 s` | ocena: ✓ poprawna

- **Pytanie:** Komu i w jakim terminie Polak, który służył w Siłach Zbrojnych Ukrainy, musi zgłosić tę służbę?
- **Oczekiwane źródła:** DU/2026/435 art. 6 ust. 1, DU/2026/435 art. 6 ust. 2
- **Oczekiwana odpowiedź:** Musi złożyć pisemne oświadczenie Ministrowi Obrony Narodowej o terminie i miejscu przyjęcia oraz zakończenia pełnienia obowiązków wojskowych w terminie 6 miesięcy po powrocie do kraju; jeśli wrócił przed wejściem ustawy w życie – w ciągu 6 miesięcy od jej wejścia w życie.
- **Pobrane:** DU/2026/435#art6/2, DU/2026/435#art5, DU/2026/435#art7, DU/2026/435#art6/1, DU/2026/435#art1/1
- **Cytowane:** [4] art. 6 ustawy o niekaraniu obywateli Rzeczypospolitej Polskiej biorących udział po stronie Ukrainy w konflikcie zbrojnym wywołanym agresją Federacji Rosyjskiej na Ukrainę (Dz.U. 2026 poz. 435)

> Osoba, która bez zgody właściwego organu przyjęła obowiązki wojskowe w Siłach Zbrojnych Ukrainy, ma obowiązek zawiadomić Ministra Obrony Narodowej o terminie i miejscu przyjęcia oraz terminie i miejscu zakończenia pełnienia tych obowiązków. Termin składania oświadczenia wynosi 6 miesięcy po powrocie do kraju [4]. W przypadku osób, które wróciły do kraju przed dniem wejścia w życie ustawy, termin składania oświadczenia to 6 miesięcy od dnia wejścia w życie tej ustawy [4].

### `easy-18` (easy) – Recall: `1.000` | Emb. Sim: `0.605` | Czas: `3.5 s` | ocena: ✓ poprawna

- **Pytanie:** Jaka kara grozi za niezłożenie oświadczenia o służbie w Siłach Zbrojnych Ukrainy?
- **Oczekiwane źródła:** DU/2026/435 art. 7
- **Oczekiwana odpowiedź:** Grzywna, kara ograniczenia wolności albo pozbawienia wolności do lat 2 (także za złożenie niepełnego oświadczenia).
- **Pobrane:** DU/2026/435#art5, DU/2026/435#art6/1, DU/2026/435#art6/2, DU/2026/435#art7, DU/2026/435#art1/1
- **Cytowane:** [4] art. 7 ustawy o niekaraniu obywateli Rzeczypospolitej Polskiej biorących udział po stronie Ukrainy w konflikcie zbrojnym wywołanym agresją Federacji Rosyjskiej na Ukrainę (Dz.U. 2026 poz. 435)

> Kto, wbrew obowiązkowi z art. 6 ust. 1, nie składa Ministrowi Obrony Narodowej pisemnego oświadczenia o terminie i miejscu przyjęcia oraz terminie i miejscu zakończenia pełnienia obowiązków wojskowych w Siłach Zbrojnych Ukrainy w terminie określonym w art. 6 ust. 1 lub 2, lub składa niepełne oświadczenie, podlega grzywnie, karze ograniczenia wolności albo pozbawienia wolności do lat 2 [4].

### `easy-19` (easy) – Recall: `1.000` | Emb. Sim: `0.995` | Czas: `1.9 s` | ocena: ✓ poprawna

- **Pytanie:** Kto ponosi koszty postępowania o zastosowanie amnestii wobec osób walczących po stronie Ukrainy?
- **Oczekiwane źródła:** DU/2026/435 art. 8 ust. 1
- **Oczekiwana odpowiedź:** Koszty i opłaty związane z postępowaniem o zastosowaniu amnestii i abolicji ponosi Skarb Państwa.
- **Pobrane:** DU/2026/435#art8, DU/2026/435#art3, DU/2026/435#art2, DU/2026/435#art4, DU/2026/435#art1/2
- **Cytowane:** [1] art. 8 ustawy o niekaraniu obywateli Rzeczypospolitej Polskiej biorących udział po stronie Ukrainy w konflikcie zbrojnym wywołanym agresją Federacji Rosyjskiej na Ukrainę (Dz.U. 2026 poz. 435)

> Koszty i opłaty związane z postępowaniem o zastosowanie amnestii i abolicji ponosi Skarb Państwa [1].

### `easy-20` (easy) – Recall: `1.000` | Emb. Sim: `0.739` | Czas: `3.1 s` | ocena: ✓ poprawna

- **Pytanie:** Czy przedsiębiorca może zrezygnować z umorzenia przez ZUS jego składek sprzed 1999 r.?
- **Oczekiwane źródła:** DU/2026/1476 art. 3 ust. 3, DU/2026/1476 art. 3 ust. 4, DU/2026/1476 art. 3 ust. 5
- **Oczekiwana odpowiedź:** Tak. Odstąpienie następuje przez złożenie oświadczenia do ZUS w terminie 30 dni od doręczenia zawiadomienia; termin nie podlega przywróceniu, oświadczenie dotyczy całości należności i nie może być odwołane ani zmienione.
- **Pobrane:** DU/2026/1476#art3, DU/2026/1476#art2, DU/2026/1476#art8, DU/2026/1476#art7, DU/2026/1476#art6
- **Cytowane:** [1] art. 3 ustawy o umorzeniu należności dochodzonych przez Zakład Ubezpieczeń Społecznych powstałych przed dniem 1 stycznia 1999 r. (Dz.U. 2026 poz. 1476); [3] art. 8 ustawy o umorzeniu należności dochodzonych przez Zakład Ubezpieczeń Społecznych powstałych przed dniem 1 stycznia 1999 r. (Dz.U. 2026 poz. 1476); [5] art. 6 ustawy o umorzeniu należności dochodzonych przez Zakład Ubezpieczeń Społecznych powstałych przed dniem 1 stycznia 1999 r. (Dz.U. 2026 poz. 1476)

> Tak, przedsiębiorca może odstąpić od umorzenia należności. Odstąpienie następuje przez złożenie oświadczenia do Zakładu Ubezpieczeń Społecznych w terminie 30 dni od dnia doręczenia zawiadomienia [3]. Oświadczenie musi dotyczyć wyłącznie całości należności objętej umorzeniem i nie może zostać odwołane ani zmienione [5].

### `easy-21` (easy) – Recall: `1.000` | Emb. Sim: `0.950` | Czas: `1.8 s` | ocena: ✓ poprawna

- **Pytanie:** Czy umorzone przez ZUS należności sprzed 1999 r. trzeba wykazać jako przychód w PIT?
- **Oczekiwane źródła:** DU/2026/1476 art. 10
- **Oczekiwana odpowiedź:** Nie. Przychody z tytułu umorzenia tych należności nie stanowią przychodu w rozumieniu przepisów o podatku dochodowym od osób fizycznych ani od osób prawnych.
- **Pobrane:** DU/2026/1476#art10, DU/2026/1476#art2, DU/2026/1476#art7, DU/2026/1476#art9, DU/2026/1476#art11
- **Cytowane:** [1] art. 10 ustawy o umorzeniu należności dochodzonych przez Zakład Ubezpieczeń Społecznych powstałych przed dniem 1 stycznia 1999 r. (Dz.U. 2026 poz. 1476)

> Nie, przychody z tytułu umorzenia należności nie stanowią przychodu w rozumieniu przepisów o podatku dochodowym od osób fizycznych [1].

### `multi-1act-04` (multi) – Recall: `1.000` | Emb. Sim: `0.782` | Czas: `6.2 s` | ocena: ✓ poprawna

- **Pytanie:** Co dzieje się z toczącym się postępowaniem karnym i z wcześniejszym wyrokiem skazującym za samowolne wstąpienie do armii Ukrainy?
- **Oczekiwane źródła:** DU/2026/435 art. 2, DU/2026/435 art. 3 ust. 1, DU/2026/435 art. 3 ust. 2
- **Oczekiwana odpowiedź:** Postępowania nie wszczyna się, a wszczęte umarza. Orzeczone kary i środki nie podlegają wykonaniu, skazania ulegają zatarciu z mocy prawa, a wpis usuwa się z Krajowego Rejestru Karnego; okoliczności te ustala sąd, który wydał wyrok w pierwszej instancji, z urzędu albo na wniosek prokuratora.
- **Pobrane:** DU/2026/435#art4, DU/2026/435#art2, DU/2026/435#art1/1, DU/2026/435#art5, DU/2026/187#art111, DU/2026/435#art9, DU/2026/435#art3, DU/2026/435#art7
- **Cytowane:** [2] art. 2 ustawy o niekaraniu obywateli Rzeczypospolitej Polskiej biorących udział po stronie Ukrainy w konflikcie zbrojnym wywołanym agresją Federacji Rosyjskiej na Ukrainę (Dz.U. 2026 poz. 435); [7] art. 3 ustawy o niekaraniu obywateli Rzeczypospolitej Polskiej biorących udział po stronie Ukrainy w konflikcie zbrojnym wywołanym agresją Federacji Rosyjskiej na Ukrainę (Dz.U. 2026 poz. 435)

> Postępowanie karne umarza, a wszczęte wcześniej postępowania karnego lub wykroczenia nie wszczyna się [2]. Wyrok skazujący za czyny określone w art. 1 (w tym samowolne wstąpienie do armii Ukrainy) ulega zatarciu z mocy prawa, a wpis o skazaniu usuwa się z Krajowego Rejestru Karnego [7].

### `multi-1act-05` (multi) – Recall: `1.000` | Emb. Sim: `0.885` | Czas: `10.2 s` | ocena: ✓ poprawna

- **Pytanie:** Jak umorzenie składek sprzed 1999 r. wpłynie na emeryturę osoby, która prowadziła działalność gospodarczą, a jak na emeryturę zwykłego pracownika?
- **Oczekiwane źródła:** DU/2026/1476 art. 6 ust. 1, DU/2026/1476 art. 7
- **Oczekiwana odpowiedź:** U osoby prowadzącej działalność (opłacającej składki za siebie) okres umorzonych składek nie jest uwzględniany przy ustalaniu kapitału początkowego ani prawa i wysokości emerytury, a umorzone składki nie wchodzą do podstawy emerytury. Dla innych ubezpieczonych, np. pracowników, umorzenie nie ma wpływu na prawo do świadczeń ani ich wysokość.
- **Pobrane:** DU/2026/1476#art6, DU/2026/1476#art7, DU/2026/1476#art8, DU/2026/1476#art1/1, DU/2026/1476#art1/2
- **Cytowane:** [1] art. 6 ustawy o umorzeniu należności dochodzonych przez Zakład Ubezpieczeń Społecznych powstałych przed dniem 1 stycznia 1999 r. (Dz.U. 2026 poz. 1476); [2] art. 7 ustawy o umorzeniu należności dochodzonych przez Zakład Ubezpieczeń Społecznych powstałych przed dniem 1 stycznia 1999 r. (Dz.U. 2026 poz. 1476); [3] art. 8 ustawy o umorzeniu należności dochodzonych przez Zakład Ubezpieczeń Społecznych powstałych przed dniem 1 stycznia 1999 r. (Dz.U. 2026 poz. 1476)

> Umorzenie składek za osobę prowadzącą działalność gospodarczą (i współpracującą z nią lub opłacającą składki za siebie) ma następujące skutki:
> 1. Okres, za który składki zostały umorzone, nie podlega uwzględnieniu przy ustalaniu kapitału początkowego [1].
> 2. Umorzone składki nie podlegają wliczeniu do podstawy obliczenia emerytury [1].
> 3. Okres, za który składki zostały umorzone, nie podlega uwzględnieniu przy ustalaniu prawa i wysokości emerytur oraz rent z ubezpieczeń społecznych (w tym innych świadczeń uzależnionych od wymaganego okresu składkowego) [1].
> 
> W przypadku osób urodzonych przed dniem 1 stycznia 1949 r., dla których ustala się kapitał początkowy, przepisy dotyczące braku uwzględnienia okresu umorzonego stosuje się odpowiednio [2].
> 
> Umorzenie składek nie ma wpływu na prawo do świadczeń ani na wysokość emerytur ubezpieczonych innych niż wymienieni w art. 6 (co obejmuje osoby prowadzące działalność gospodarczą) [3].

### `easy-22` (easy) – Recall: `1.000` | Emb. Sim: `0.772` | Czas: `2.7 s` | ocena: ✗ błędna (błąd generacji)

- **Pytanie:** Czy po pozwaniu banku frankowicz musi dalej spłacać raty kredytu?
- **Oczekiwane źródła:** DU/2026/985 art. 3 ust. 1, DU/2026/985 art. 3 ust. 2
- **Oczekiwana odpowiedź:** Nie. Z chwilą doręczenia bankowi pozwu konsumenta obowiązek spełniania świadczeń z umowy kredytu ulega wstrzymaniu z mocy prawa do czasu prawomocnego zakończenia postępowania; nie jest to uznawane za niewykonanie umowy.
- **Pobrane:** DU/2026/985#art3/3, DU/2026/985#art9, DU/2026/985#art21, DU/2026/985#art13, DU/2026/1003#art107/1
- **Cytowane:** [1] art. 3 ustawy o szczególnych rozwiązaniach w zakresie rozpoznawania spraw dotyczących zawartych z konsumentami umów kredytu denominowanego lub indeksowanego do franka szwajcarskiego (Dz.U. 2026 poz. 985)

> Tak, obowiązek spłacania rat ulega wstrzymaniu z mocy prawa dopiero z chwilą doręczenia pozwu przez konsumenta lub pozwu wzajemnego przez konsumenta [1]. Kredytodawca nie może odmówić przyjęcia świadczenia, jeśli łączna wysokość spełnionych świadczeń jest niższa od kwoty kredytu udostępnionej [1].

### `easy-23` (easy) – Recall: `1.000` | Emb. Sim: `0.662` | Czas: `2.6 s` | ocena: ✗ błędna (błąd generacji)

- **Pytanie:** Czy bank może zgłosić do biura informacji gospodarczej, że frankowicz po złożeniu pozwu nie płaci rat?
- **Oczekiwane źródła:** DU/2026/985 art. 3 ust. 3, DU/2026/985 art. 3 ust. 4
- **Oczekiwana odpowiedź:** Nie. Bank nie może z tego powodu podejmować czynności związanych z niewykonaniem umowy, w szczególności rozwiązać umowy ani zgłosić informacji m.in. do biur informacji gospodarczej i instytucji z art. 105 ust. 4 Prawa bankowego. Jeśli zgłosił je wcześniej, musi w ciągu miesiąca od doręczenia pozwu powiadomić te podmioty, a one w ciągu miesiąca wykreślają dane.
- **Pobrane:** DU/2026/985#art18, DU/2026/985#art3/1, DU/2026/985#art3/2, DU/2026/985#art7, DU/2026/985#art9
- **Cytowane:** [3] art. 3 ustawy o szczególnych rozwiązaniach w zakresie rozpoznawania spraw dotyczących zawartych z konsumentami umów kredytu denominowanego lub indeksowanego do franka szwajcarskiego (Dz.U. 2026 poz. 985)

> Tak, kredytodawca (bank) ma obowiązek powiadomić instytucje, podmioty lub biura informacji gospodarczej o niespełnieniu świadczeń konsumenta. Powiadomienie musi zostać przekazane w terminie miesiąca od dnia doręczenia pozwu [3].

### `easy-24` (easy) – Recall: `1.000` | Emb. Sim: `0.506` | Czas: `1.6 s` | ocena: ✓ poprawna

- **Pytanie:** W jakim składzie sąd drugiej instancji rozpoznaje sprawy frankowe?
- **Oczekiwane źródła:** DU/2026/985 art. 11 ust. 1
- **Oczekiwana odpowiedź:** W składzie jednego sędziego.
- **Pobrane:** DU/2026/985#art11, DU/2026/985#art12, DU/2026/985#art13, DU/2026/187#art88, DU/2026/985#art8
- **Cytowane:** [1] art. 11 ustawy o szczególnych rozwiązaniach w zakresie rozpoznawania spraw dotyczących zawartych z konsumentami umów kredytu denominowanego lub indeksowanego do franka szwajcarskiego (Dz.U. 2026 poz. 985)

> Sąd drugiej instancji rozpoznaje sprawę w składzie jednego sędziego [1].

### `easy-25` (easy) – Recall: `1.000` | Emb. Sim: `0.946` | Czas: `5.9 s` | ocena: ✓ poprawna

- **Pytanie:** Czy sąd zwróci opłatę, jeśli frankowicz cofnie pozew?
- **Oczekiwane źródła:** DU/2026/985 art. 16
- **Oczekiwana odpowiedź:** Tak – sąd z urzędu zwraca połowę uiszczonej opłaty od pozwu cofniętego także po rozpoczęciu posiedzenia, jeżeli cofnięcie nastąpiło nie później niż 6 miesięcy od wejścia w życie ustawy (podobnie przy cofnięciu apelacji lub skargi kasacyjnej).
- **Pobrane:** DU/2026/985#art10, DU/2026/985#art9, DU/2026/985#art14, DU/2026/830#art3/2, DU/2026/985#art7, DU/2026/985#art12, DU/2026/985#art16, DU/2026/985#art21
- **Cytowane:** [7] art. 16 ustawy o szczególnych rozwiązaniach w zakresie rozpoznawania spraw dotyczących zawartych z konsumentami umów kredytu denominowanego lub indeksowanego do franka szwajcarskiego (Dz.U. 2026 poz. 985)

> Tak, sąd zwraca połowę uiszczonej opłaty powodowi od pozwu cofniętego, także po rozpoczęciu posiedzenia, na które sprawa została skierowana, pod warunkiem że cofnięcie nastąpiło nie później niż 6 miesięcy od dnia wejścia w życie ustawy [7].

### `easy-26` (easy) – Recall: `1.000` | Emb. Sim: `0.614` | Czas: `2.2 s` | ocena: ✓ poprawna

- **Pytanie:** Czy przepisy ustawy frankowej stosuje się do postępowania grupowego?
- **Oczekiwane źródła:** DU/2026/985 art. 2 ust. 3
- **Oczekiwana odpowiedź:** Nie. Ustawy nie stosuje się do roszczeń dochodzonych w postępowaniu grupowym, upadłościowym ani restrukturyzacyjnym.
- **Pobrane:** DU/2026/985#art13, DU/2026/1003#art110, DU/2026/985#art2, DU/2026/985#art7, DU/2026/465#art64
- **Cytowane:** [3] art. 2 ustawy o szczególnych rozwiązaniach w zakresie rozpoznawania spraw dotyczących zawartych z konsumentami umów kredytu denominowanego lub indeksowanego do franka szwajcarskiego (Dz.U. 2026 poz. 985)

> Przepisy ustawy o szczególnych rozwiązaniach w zakresie rozpoznawania spraw dotyczących zawartych z konsumentami umów kredytu denominowanego lub indeksowanego do franka szwajcarskiego nie stosuje się do roszczeń dochodzonych w postępowaniu grupowym [3].

### `easy-27` (easy) – Recall: `1.000` | Emb. Sim: `0.825` | Czas: `2.2 s` | ocena: ✓ poprawna

- **Pytanie:** Do kiedy w sprawie frankowej można wytoczyć powództwo wzajemne?
- **Oczekiwane źródła:** DU/2026/985 art. 8 ust. 1
- **Oczekiwana odpowiedź:** Aż do zamknięcia rozprawy przed sądem pierwszej instancji, a jeśli sprawa jest rozpoznawana na posiedzeniu niejawnym – aż do wydania wyroku przez sąd pierwszej instancji.
- **Pobrane:** DU/2026/985#art8, DU/2026/985#art15, DU/2026/830#art11, DU/2026/830#art7, DU/2026/985#art9
- **Cytowane:** [1] art. 8 ustawy o szczególnych rozwiązaniach w zakresie rozpoznawania spraw dotyczących zawartych z konsumentami umów kredytu denominowanego lub indeksowanego do franka szwajcarskiego (Dz.U. 2026 poz. 985)

> Powództwo wzajemne można wytoczyć aż do zamknięcia rozprawy przed sądem pierwszej instancji, a jeżeli sprawa podlega rozpoznaniu na posiedzeniu niejawnym, aż do wydania wyroku przez sąd pierwszej instancji [1].

### `multi-1act-06` (multi) – Recall: `0.500` | Emb. Sim: `0.628` | Czas: `6.4 s` | ocena: ✓ poprawna

- **Pytanie:** Odziedziczyłem kredyt frankowy po rodzicach. Czy jeśli pozwę bank, też mogę przestać spłacać raty?
- **Oczekiwane źródła:** DU/2026/985 art. 1 ust. 2, DU/2026/985 art. 1 ust. 4, DU/2026/985 art. 3 ust. 1
- **Oczekiwana odpowiedź:** Tak. Ustawa stosuje się także do spraw z udziałem spadkobiercy konsumenta, który jest wtedy traktowany jak konsument. Z chwilą doręczenia pozwu obowiązek spłaty rat ulega wstrzymaniu z mocy prawa do prawomocnego zakończenia postępowania.
- **Pobrane:** DU/2026/985#art3/1, DU/2026/1003#art107/1, DU/2026/985#art3/3, DU/2026/1003#art107/2, DU/2026/985#art3/2
- **Cytowane:** [1] art. 3 ustawy o szczególnych rozwiązaniach w zakresie rozpoznawania spraw dotyczących zawartych z konsumentami umów kredytu denominowanego lub indeksowanego do franka szwajcarskiego (Dz.U. 2026 poz. 985); [2] art. 107 ustawy o systemach sztucznej inteligencji (Dz.U. 2026 poz. 1003)

> Tak, zgodnie z art. 3 ust. 1 ustawy o szczególnych rozwiązaniach w zakresie rozpoznawania spraw dotyczących zawartych z konsumentami umów kredytu denominowanego lub indeksowanego do franka szwajcarskiego (Dz.U. 2026 poz. 985), obowiązek spełniania przez konsumenta świadczeń wynikających z umowy kredytu ulega wstrzymaniu z mocy prawa, jeśli został wniesiony przez konsumenta pozwu lub pozwu wzajemnego [1]. Wstrzymanie się ze spełnianiem świadczeń nie może być uznane za niewykonanie lub nienależyte wykonanie umowy kredytu [2].

### `multi-1act-07` (multi) – Recall: `0.000` | Emb. Sim: `0.649` | Czas: `3.8 s` | ocena: ✗ błędna (błąd wyszukiwania)

- **Pytanie:** Pozew przeciwko bankowi frankowicz złożył i doręczono go jeszcze przed wejściem w życie ustawy frankowej. Czy spłata rat też zostanie wstrzymana i od kiedy?
- **Oczekiwane źródła:** DU/2026/985 art. 17 ust. 2, DU/2026/985 art. 3 ust. 1
- **Oczekiwana odpowiedź:** Tak. W sprawach, w których pozew doręczono przed wejściem ustawy w życie, skutek wstrzymania obowiązku spłaty (i zakaz działań banku z powodu niespłacania) następuje z dniem wejścia w życie ustawy i trwa do prawomocnego zakończenia postępowania.
- **Pobrane:** DU/2026/985#art18, DU/2026/985#art9, DU/2026/985#art19, DU/2026/985#art13, DU/2026/985#art10
- **Cytowane:** [1] art. 18 ustawy o szczególnych rozwiązaniach w zakresie rozpoznawania spraw dotyczących zawartych z konsumentami umów kredytu denominowanego lub indeksowanego do franka szwajcarskiego (Dz.U. 2026 poz. 985)

> Tak, spłata rat zostanie wstrzymana. Termin wstrzymania świadczeń biegnie w ciągu 2 miesięcy od dnia wejścia w życie niniejszej ustawy [1].

### `easy-28` (easy) – Recall: `1.000` | Emb. Sim: `0.744` | Czas: `1.8 s` | ocena: ✓ poprawna

- **Pytanie:** Ile wynosi stawka podatku od nadzwyczajnych zysków ze sprzedaży paliw?
- **Oczekiwane źródła:** DU/2026/1287 art. 8 ust. 1
- **Oczekiwana odpowiedź:** 60% podstawy obliczenia podatku.
- **Pobrane:** DU/2026/1287#art6, DU/2026/1287#art1, DU/2026/1287#art3, DU/2026/1287#art10, DU/2026/1287#art8
- **Cytowane:** [5] art. 8 ustawy o podatku od nadzwyczajnych zysków osiągniętych w okresie od marca 2026 r. do marca 2027 r. ze zbycia paliw ciekłych (Dz.U. 2026 poz. 1287)

> Stawka podatku od nadzwyczajnych zysków wynosi 60 % podstawy obliczenia tego podatku [5].

### `easy-29` (easy) – Recall: `1.000` | Emb. Sim: `0.670` | Czas: `1.7 s` | ocena: ✓ poprawna

- **Pytanie:** Jaki okres obejmuje rok podatkowy w podatku od nadzwyczajnych zysków ze zbycia paliw ciekłych?
- **Oczekiwane źródła:** DU/2026/1287 art. 4
- **Oczekiwana odpowiedź:** Od 1 marca 2026 r. do 31 marca 2027 r.
- **Pobrane:** DU/2026/1287#art6, DU/2026/1287#art1, DU/2026/1287#art5, DU/2026/1287#art4, DU/2026/1287#art3
- **Cytowane:** [4] art. 4 ustawy o podatku od nadzwyczajnych zysków osiągniętych w okresie od marca 2026 r. do marca 2027 r. ze zbycia paliw ciekłych (Dz.U. 2026 poz. 1287)

> Rokiem podatkowym jest okres od dnia 1 marca 2026 r. do dnia 31 marca 2027 r. [4].

### `easy-30` (easy) – Recall: `0.000` | Emb. Sim: `0.271` | Czas: `4.5 s` | ocena: ✗ błędna (fałszywa odmowa)

- **Pytanie:** Do kiedy trzeba złożyć zeznanie o podatku od nadzwyczajnych zysków ze zbycia paliw?
- **Oczekiwane źródła:** DU/2026/1287 art. 9 ust. 1
- **Oczekiwana odpowiedź:** Do 31 grudnia 2027 r., elektronicznie, właściwemu naczelnikowi urzędu skarbowego; w tym samym terminie trzeba wpłacić podatek (lub różnicę ponad zapłacone zaliczki).
- **Pobrane:** DU/2026/1287#art6, DU/2026/1287#art10, DU/2026/1287#art1, DU/2026/1287#art3, DU/2026/1287#art13, DU/2026/1287#art5
- **Cytowane:** brak (odmowa)

> Wybrane ustawy z 2026 r. nie zawierają odpowiedzi na to pytanie.

### `easy-31` (easy) – Recall: `1.000` | Emb. Sim: `0.815` | Czas: `2.8 s` | ocena: ✓ poprawna

- **Pytanie:** Kiedy płaci się zaliczki na podatek od nadzwyczajnych zysków i za jaki okres płaci się pierwszą?
- **Oczekiwane źródła:** DU/2026/1287 art. 9 ust. 2
- **Oczekiwana odpowiedź:** Zaliczki miesięczne wpłaca się do 25. dnia miesiąca za miesiąc poprzedni; pierwsza zaliczka obejmuje okres od 1 marca do 31 października 2026 r.
- **Pobrane:** DU/2026/1287#art9/1, DU/2026/1287#art10, DU/2026/1287#art3, DU/2026/1287#art1, DU/2026/1287#art9/2
- **Cytowane:** [1] art. 9 ustawy o podatku od nadzwyczajnych zysków osiągniętych w okresie od marca 2026 r. do marca 2027 r. ze zbycia paliw ciekłych (Dz.U. 2026 poz. 1287)

> Zaliczki na podatek od nadzwyczajnych zysków są wpłacane w terminie do 25. dnia miesiąca za miesiące poprzedzające [1]. Pierwsza zaliczka jest wpłacana za okres od dnia 1 marca 2026 r. do dnia 31 października 2026 r. [1].

### `easy-32` (easy) – Recall: `1.000` | Emb. Sim: `0.771` | Czas: `1.6 s` | ocena: ✓ poprawna

- **Pytanie:** Czy podatek od nadzwyczajnych zysków ze zbycia paliw trafia do budżetu państwa czy do samorządów?
- **Oczekiwane źródła:** DU/2026/1287 art. 3
- **Oczekiwana odpowiedź:** Stanowi dochód budżetu państwa.
- **Pobrane:** DU/2026/1287#art3, DU/2026/1287#art6, DU/2026/1287#art1, DU/2026/1287#art13, DU/2026/1287#art5
- **Cytowane:** [1] art. 3 ustawy o podatku od nadzwyczajnych zysków osiągniętych w okresie od marca 2026 r. do marca 2027 r. ze zbycia paliw ciekłych (Dz.U. 2026 poz. 1287)

> Podatek od nadzwyczajnych zysków stanowi dochód budżetu państwa [1].

### `multi-1act-08` (multi) – Recall: `0.500` | Emb. Sim: `0.721` | Czas: `3.9 s` | ocena: ✗ błędna (błąd wyszukiwania)

- **Pytanie:** Jak oblicza się podstawę podatku od nadzwyczajnych zysków ze zbycia paliw i ile wynosi podatek?
- **Oczekiwane źródła:** DU/2026/1287 art. 7 ust. 1, DU/2026/1287 art. 7 ust. 2, DU/2026/1287 art. 8 ust. 1
- **Oczekiwana odpowiedź:** Podstawą jest nadwyżka faktycznych przychodów ze zbycia paliw ciekłych ponad przychody hipotetyczne, jakie zostałyby osiągnięte przy marży referencyjnej. Marża referencyjna to średnia marża sprzedaży paliw w 2025 r. powiększona o 20%, nie mniej niż 2,00% (2,00% także dla podatników bez działalności w 2025 r.). Stawka podatku wynosi 60% tej podstawy.
- **Pobrane:** DU/2026/1287#art6, DU/2026/1287#art3, DU/2026/1287#art8, DU/2026/1287#art10, DU/2026/1287#art1
- **Cytowane:** [1] art. 6 ustawy o podatku od nadzwyczajnych zysków osiągniętych w okresie od marca 2026 r. do marca 2027 r. ze zbycia paliw ciekłych (Dz.U. 2026 poz. 1287); [3] art. 8 ustawy o podatku od nadzwyczajnych zysków osiągniętych w okresie od marca 2026 r. do marca 2027 r. ze zbycia paliw ciekłych (Dz.U. 2026 poz. 1287)

> Podstawą podatku jest wysokość osiągniętych przychodów ze zbycia paliw ciekłych [1]. Stawka podatku wynosi 60 % podstawy obliczenia tego podatku [3].

### `multi-1act-09` (multi) – Recall: `0.500` | Emb. Sim: `0.768` | Czas: `6.2 s` | ocena: ✗ błędna (błąd wyszukiwania)

- **Pytanie:** Firma nie ma rafinerii, ale importuje paliwa na podstawie koncesji na obrót z zagranicą. Czy płaci podatek od nadzwyczajnych zysków i czy obowiązuje ją jakiś limit?
- **Oczekiwane źródła:** DU/2026/1287 art. 5, DU/2026/1287 art. 8 ust. 2
- **Oczekiwana odpowiedź:** Tak – podatnikiem jest także podmiot prowadzący obrót paliwami ciekłymi na podstawie koncesji na obrót z zagranicą. W przypadku podatnika, który nie wytwarza paliw, należny podatek nie może przekroczyć 50% jego dochodu (z działalności gospodarczej lub ze źródeł innych niż zyski kapitałowe albo zysku netto) przypadającego proporcjonalnie na rok podatkowy.
- **Pobrane:** DU/2026/1287#art5, DU/2026/1287#art10, DU/2026/1287#art6, DU/2026/1287#art3, DU/2026/1287#art1
- **Cytowane:** [1] art. 5 ustawy o podatku od nadzwyczajnych zysków osiągniętych w okresie od marca 2026 r. do marca 2027 r. ze zbycia paliw ciekłych (Dz.U. 2026 poz. 1287); [3] art. 6 ustawy o podatku od nadzwyczajnych zysków osiągniętych w okresie od marca 2026 r. do marca 2027 r. ze zbycia paliw ciekłych (Dz.U. 2026 poz. 1287)

> Tak, firma ta jest podatnikiem podatku od nadzwyczajnych zysków, ponieważ prowadzi obrót paliwami ciekłymi na podstawie koncesji na obrót paliwami ciekłymi z zagranicą [1]. W przepisach nie określono limitu podatkowego ani kwoty zwolnienia dla tego rodzaju podatku; przedmiotem opodatkowania są przychody ze zbycia paliw ciekłych [3].

### `easy-33` (easy) – Recall: `1.000` | Emb. Sim: `0.704` | Czas: `3.6 s` | ocena: ✓ poprawna

- **Pytanie:** Jaką maksymalną grzywnę sąd może nałożyć na powoda w sprawie typu SLAPP, czyli wytoczonej, by stłumić debatę publiczną?
- **Oczekiwane źródła:** DU/2026/830 art. 13 ust. 1
- **Oczekiwana odpowiedź:** Do 20-krotności minimalnego wynagrodzenia za pracę, a w szczególnie uzasadnionych przypadkach (np. gdy powód wykorzystuje znaczącą przewagę ekonomiczną nad pozwanym) – do 100-krotności tego wynagrodzenia.
- **Pobrane:** DU/2026/830#art13/1, DU/2026/830#art5/1, DU/2026/830#art3/2, DU/2026/830#art12, DU/2026/830#art5/2
- **Cytowane:** [1] art. 13 ustawy o szczególnych środkach ochrony w postępowaniu cywilnym osób uczestniczących w debacie publicznej (Dz.U. 2026 poz. 830)

> Sąd może nałożyć na powoda grzywnę w kwocie do 20-krotności minimalnego wynagrodzenia za pracę. W szczególnie uzasadnionych przypadkach, w szczególności gdy powód wykorzystuje znaczącą przewagę, w tym ekonomiczną, nad pozwanym lub gdy z okoliczności wynika, że zamiarem powoda było to, aby wytoczenie powództwa wiązało się dla pozwanego ze szczególnie dotkliwymi skutkami – grzywna może wynosić do 100-krotności takiego wynagrodzenia [1].

### `easy-34` (easy) – Recall: `1.000` | Emb. Sim: `0.938` | Czas: `2.4 s` | ocena: ✓ poprawna

- **Pytanie:** W jakim terminie sąd powinien oddalić oczywiście bezzasadne powództwo wymierzone w uczestnika debaty publicznej?
- **Oczekiwane źródła:** DU/2026/830 art. 7 ust. 2
- **Oczekiwana odpowiedź:** Nie później niż trzy miesiące od dnia wniesienia pozwu, a jeśli wniosek o oddalenie powództwa jako oczywiście bezzasadnego złożył pozwany – nie później niż trzy miesiące od złożenia tego wniosku.
- **Pobrane:** DU/2026/830#art8, DU/2026/830#art7, DU/2026/830#art5/1, DU/2026/830#art12, DU/2026/830#art11
- **Cytowane:** [2] art. 7 ustawy o szczególnych środkach ochrony w postępowaniu cywilnym osób uczestniczących w debacie publicznej (Dz.U. 2026 poz. 830)

> Sąd powinien oddalić powództwo nie później niż trzy miesiące od dnia wniesienia pozwu. Jeśli pozwany złożył wniosek o oddalenie powództwa jako oczywiście bezzasadnego, termin wynosi trzy miesiące od dnia złożenia tego wniosku [2].

### `easy-35` (easy) – Recall: `1.000` | Emb. Sim: `0.615` | Czas: `2.9 s` | ocena: ✓ poprawna

- **Pytanie:** Czy organizacja pozarządowa broniąca wolności słowa może przystąpić do procesu przeciwko dziennikarzowi pozwanemu za udział w debacie publicznej?
- **Oczekiwane źródła:** DU/2026/830 art. 4 ust. 1, DU/2026/830 art. 4 ust. 2
- **Oczekiwana odpowiedź:** Tak, ale tylko za pisemną zgodą pozwanego. Organizacje, które nie uczestniczą w sprawie, mogą też przedstawiać sądowi istotne informacje lub swój pogląd.
- **Pobrane:** DU/2026/830#art4, DU/2026/830#art2/2, DU/2026/830#art5/1, DU/2026/830#art2/1, DU/2026/830#art14
- **Cytowane:** [1] art. 4 ustawy o szczególnych środkach ochrony w postępowaniu cywilnym osób uczestniczących w debacie publicznej (Dz.U. 2026 poz. 830)

> Tak, organizacje pozarządowe mające w zakresie swoich zadań statutowych ochronę wolności słowa mogą przystąpić do toczącego się postępowania przeciwko dziennikarzowi (jako pozwanemu) za udział w debacie publicznej. Warunkiem jest uzyskanie zgody pozwanego wyrażonej na piśmie [1].

### `easy-36` (easy) – Recall: `1.000` | Emb. Sim: `0.774` | Czas: `2.5 s` | ocena: ✓ poprawna

- **Pytanie:** Co się dzieje, jeśli powód nie wpłaci kaucji na zabezpieczenie kosztów procesu w sprawie dotyczącej debaty publicznej?
- **Oczekiwane źródła:** DU/2026/830 art. 3 ust. 8
- **Oczekiwana odpowiedź:** Po bezskutecznym upływie wyznaczonego terminu sąd odrzuca pozew, orzekając o kosztach jak przy cofnięciu pozwu.
- **Pobrane:** DU/2026/830#art3/1, DU/2026/830#art3/2, DU/2026/830#art14, DU/2026/830#art12, DU/2026/830#art5/1
- **Cytowane:** [2] art. 3 ustawy o szczególnych środkach ochrony w postępowaniu cywilnym osób uczestniczących w debacie publicznej (Dz.U. 2026 poz. 830)

> Jeśli powód nie wpłaci kaucji w terminie oznaczonym przez sąd, sąd odrzuca pozew, orzekając o kosztach jak w przypadku cofnięcia pozwu, z uwzględnieniem art. 14 [2].

### `multi-1act-10` (multi) – Recall: `1.000` | Emb. Sim: `0.898` | Czas: `8.6 s` | ocena: ✓ poprawna

- **Pytanie:** Pozwany uważa, że pozew ma go tylko zastraszyć za krytykę w mediach. Czego może żądać od powoda na początku procesu i jakie koszty odzyska, jeśli sąd to potwierdzi?
- **Oczekiwane źródła:** DU/2026/830 art. 3 ust. 1, DU/2026/830 art. 3 ust. 4, DU/2026/830 art. 14 ust. 1, DU/2026/830 art. 14 ust. 2
- **Oczekiwana odpowiedź:** Może wnieść o zobowiązanie powoda do złożenia kaucji na zabezpieczenie kosztów procesu, jeśli uprawdopodobni, że powództwo zmierza do stłumienia debaty publicznej lub szykanowania (sąd rozpoznaje wniosek w 2 tygodnie). Jeśli sąd odrzuci pozew lub oddali powództwo i stwierdzi taki cel, powód musi zwrócić koszty procesu, a na wniosek pozwanego – koszty zastępstwa procesowego w pełnej wysokości, chyba że są nadmierne.
- **Pobrane:** DU/2026/830#art14, DU/2026/830#art13/1, DU/2026/830#art3/2, DU/2026/830#art13/2, DU/2026/830#art3/1
- **Cytowane:** [2] art. 13 ustawy o szczególnych środkach ochrony w postępowaniu cywilnym osób uczestniczących w debacie publicznej (Dz.U. 2026 poz. 830); [3] art. 3 ustawy o szczególnych środkach ochrony w postępowaniu cywilnym osób uczestniczących w debacie publicznej (Dz.U. 2026 poz. 830); [5] art. 3 ustawy o szczególnych środkach ochrony w postępowaniu cywilnym osób uczestniczących w debacie publicznej (Dz.U. 2026 poz. 830)

> Na początku procesu pozwany może żądać złożenia przez powoda kaucji na zabezpieczenie kosztów procesu. Sąd zobowiąże powoda do złożenia takiej kaucji, jeśli pozwany uprawdopodobni, że wytoczenie powództwa zmierza wyłącznie lub głównie do stłumienia, ograniczenia, zakłócenia debaty publicznej lub szykanowania za udział w niej [3]. Kaucja musi odpowiadać przewidywanej kwocie zwrotu kosztów procesu, o których mowa w art. 14, jednak bez włączenia kosztów powództwa wzajemnego [5]. Jeśli sąd potwierdzi, że postępowanie zmierzało do stłumienia debaty publicznej lub szykanowania, a powód nie złożony kaucji w terminie, sąd odrzuci pozew i nałoży na powoda obowiązek zwrotu kosztów procesu na rzecz pozwanego [3]. Sąd może ponadto z urzędu lub na wniosek nałożyć na powoda grzywnę w kwocie do 20-krotności minimalnego wynagrodzenia za pracę, a w szczególnie uzasadnionych przypadkach – do 100-krotności takiego wynagrodzenia [2]. Pozwany może również żądać nałożenia obowiązku opublikowania sentencji wyroku na koszt powoda [2].

### `easy-37` (easy) – Recall: `0.000` | Emb. Sim: `0.285` | Czas: `4.8 s` | ocena: ✗ błędna (fałszywa odmowa)

- **Pytanie:** Który organ udziela podmiotom sektora publicznego pomocy przy rozpatrywaniu wniosków o ponowne wykorzystywanie danych?
- **Oczekiwane źródła:** DU/2026/548 art. 17
- **Oczekiwana odpowiedź:** Prezes Głównego Urzędu Statystycznego (Prezes GUS) – jest właściwym podmiotem w rozumieniu art. 7 ust. 1 rozporządzenia 2022/868.
- **Pobrane:** DU/2026/548#art8, DU/2026/548#art13, DU/2026/548#art9, DU/2026/548#art7, DU/2026/548#art14, DU/2026/548#art6
- **Cytowane:** brak (odmowa)

> Wybrane ustawy z 2026 r. nie zawierają odpowiedzi na to pytanie.

### `easy-38` (easy) – Recall: `1.000` | Emb. Sim: `0.876` | Czas: `4.4 s` | ocena: ✓ poprawna

- **Pytanie:** Ile czasu ma wnioskodawca na przyjęcie oferty dostępu do danych do ponownego wykorzystywania i co się stanie, jeśli nie odpowie?
- **Oczekiwane źródła:** DU/2026/548 art. 11 ust. 1, DU/2026/548 art. 11 ust. 2
- **Oczekiwana odpowiedź:** 14 dni od otrzymania oferty (w tym terminie może też złożyć sprzeciw). Brak zawiadomienia o przyjęciu oferty w tym terminie oznacza wycofanie wniosku.
- **Pobrane:** DU/2026/548#art11, DU/2026/548#art9, DU/2026/548#art13, DU/2026/548#art12, DU/2026/548#art6
- **Cytowane:** [1] art. 11 ustawy o zarządzaniu danymi (Dz.U. 2026 poz. 548)

> Wnioskodawca ma 14 dni od dnia otrzymania oferty, aby złożyć sprzeciw z powodu naruszenia przepisów lub zawiadomić podmiot sektora publicznego o przyjęciu oferty [1]. Brak zawiadomienia w tym terminie jest równoznaczny z wycofaniem wniosku o ponowne wykorzystywanie [1].

### `easy-39` (easy) – Recall: `1.000` | Emb. Sim: `0.537` | Czas: `1.8 s` | ocena: ✓ poprawna

- **Pytanie:** Gdzie składa się wniosek o ponowne wykorzystywanie chronionych danych sektora publicznego?
- **Oczekiwane źródła:** DU/2026/548 art. 7 ust. 1, DU/2026/548 art. 7 ust. 2
- **Oczekiwana odpowiedź:** Do podmiotu sektora publicznego posiadającego dane, za pośrednictwem ministra właściwego do spraw informatyzacji, który przekazuje wniosek temu podmiotowi niezwłocznie, nie później niż w ciągu 7 dni.
- **Pobrane:** DU/2026/548#art7, DU/2026/548#art8, DU/2026/548#art9, DU/2026/548#art10, DU/2026/548#art14
- **Cytowane:** [1] art. 7 ustawy o zarządzaniu danymi (Dz.U. 2026 poz. 548)

> Wniosek o ponowne wykorzystywanie składają za pośrednictwem ministra właściwego do spraw informatyzacji [1].

### `easy-40` (easy) – Recall: `1.000` | Emb. Sim: `0.692` | Czas: `1.9 s` | ocena: ✓ poprawna

- **Pytanie:** Kto prowadzi publiczny krajowy rejestr uznanych organizacji altruizmu danych?
- **Oczekiwane źródła:** DU/2026/548 art. 24 ust. 1, DU/2026/548 art. 24 ust. 4
- **Oczekiwana odpowiedź:** Prezes Urzędu Ochrony Danych Osobowych (Prezes UODO), w postaci elektronicznej; jest też administratorem tego rejestru.
- **Pobrane:** DU/2026/548#art24, DU/2026/548#art25, DU/2026/548#art23, DU/2026/548#art27, DU/2026/548#art30
- **Cytowane:** [1] art. 24 ustawy o zarządzaniu danymi (Dz.U. 2026 poz. 548)

> Publiczny krajowy rejestr uznanych organizacji altruizmu danych prowadzi Prezes Urzędu Ochrony Danych Osobowych (UODO) [1].

### `easy-41` (easy) – Recall: `1.000` | Emb. Sim: `0.581` | Czas: `1.9 s` | ocena: ✓ poprawna

- **Pytanie:** Jaką karę może dostać uznana organizacja altruizmu danych za naruszenie warunków rejestracji?
- **Oczekiwane źródła:** DU/2026/548 art. 30
- **Oczekiwana odpowiedź:** Administracyjną karę pieniężną do 20 000 zł, nakładaną przez Prezesa UODO w drodze decyzji.
- **Pobrane:** DU/2026/548#art30, DU/2026/548#art25, DU/2026/548#art23, DU/2026/548#art24, DU/2026/548#art27
- **Cytowane:** [1] art. 30 ustawy o zarządzaniu danymi (Dz.U. 2026 poz. 548)

> Prezes UODO może nałożyć na uznaną organizację altruizmu danych administracyjną karę pieniężną w wysokości do 20 000 zł [1].

### `easy-42` (easy) – Recall: `0.000` | Emb. Sim: `0.154` | Czas: `4.8 s` | ocena: ✗ błędna (fałszywa odmowa)

- **Pytanie:** W jakim terminie trzeba zapłacić administracyjną karę pieniężną nałożoną przez Prezesa UODO na podstawie ustawy o zarządzaniu danymi?
- **Oczekiwane źródła:** DU/2026/548 art. 36
- **Oczekiwana odpowiedź:** W terminie 14 dni od dnia upływu terminu na wniesienie skargi do sądu administracyjnego albo od dnia uprawomocnienia się orzeczenia sądu administracyjnego.
- **Pobrane:** DU/2026/548#art31, DU/2026/548#art30, DU/2026/548#art33, DU/2026/548#art29, DU/2026/548#art26, DU/2026/548#art32
- **Cytowane:** brak (odmowa)

> Wybrane ustawy z 2026 r. nie zawierają odpowiedzi na to pytanie.

### `multi-1act-11` (multi) – Recall: `1.000` | Emb. Sim: `0.756` | Czas: `3.7 s` | ocena: ✓ poprawna

- **Pytanie:** Urząd odmówił firmie dostępu do danych do ponownego wykorzystywania. W jakiej formie następuje odmowa i do kogo można się odwołać?
- **Oczekiwane źródła:** DU/2026/548 art. 9, DU/2026/548 art. 14 ust. 1, DU/2026/548 art. 14 ust. 2
- **Oczekiwana odpowiedź:** Podmiot sektora publicznego odmawia w drodze decyzji (gdy dostęp nie może być udzielony zgodnie z rozdziałem II rozporządzenia 2022/868, a także po złożeniu sprzeciwu wobec oferty). Organem odwoławczym od tych decyzji jest minister właściwy do spraw informatyzacji.
- **Pobrane:** DU/2026/548#art14, DU/2026/548#art9, DU/2026/548#art11, DU/2026/548#art13, DU/2026/548#art6
- **Cytowane:** [1] art. 14 ustawy o zarządzaniu danymi (Dz.U. 2026 poz. 548); [2] art. 9 ustawy o zarządzaniu danymi (Dz.U. 2026 poz. 548)

> Odmowa udzielenia dostępu następuje w drodze decyzji [1]. Organem odwoławczym od takiej decyzji jest minister właściwy do spraw informatyzacji [2].

### `multi-1act-12` (multi) – Recall: `1.000` | Emb. Sim: `0.818` | Czas: `12.8 s` | ocena: ✓ poprawna

- **Pytanie:** Jaka kara grozi za niezgodne z przepisami przekazanie danych nieosobowych do państwa trzeciego i czy skarga do sądu wstrzymuje jej wykonanie?
- **Oczekiwane źródła:** DU/2026/548 art. 31, DU/2026/548 art. 34
- **Oczekiwana odpowiedź:** Prezes UODO może nałożyć administracyjną karę pieniężną do 2 000 000 zł (na ponownego użytkownika, dostawcę usług pośrednictwa danych lub organizację altruizmu danych). Wniesienie skargi do sądu administracyjnego wstrzymuje wykonanie decyzji o karze.
- **Pobrane:** DU/2026/548#art28, DU/2026/548#art34, DU/2026/548#art31, DU/2026/548#art36, DU/2026/548#art38
- **Cytowane:** [2] art. 34 ustawy o zarządzaniu danymi (Dz.U. 2026 poz. 548); [3] art. 31 ustawy o zarządzaniu danymi (Dz.U. 2026 poz. 548)

> Za naruszenie obowiązków dotyczących przekazywania danych nieosobowych do państw trzecich Prezes UODO może nałożyć administracyjną karę pieniężną w wysokości do 2 000 000 zł [3]. Wniesienie skargi do sądu administracyjnego wstrzymuje wykonanie decyzji o nałożeniu takiej kary [2].

### `easy-43` (easy) – Recall: `1.000` | Emb. Sim: `0.424` | Czas: `2.0 s` | ocena: ✓ poprawna

- **Pytanie:** W jakim terminie odbędzie się XXVI Światowe Jamboree Skautowe w Polsce?
- **Oczekiwane źródła:** DU/2026/1343 art. 1
- **Oczekiwana odpowiedź:** Od 14 lipca do 16 sierpnia 2027 r.
- **Pobrane:** DU/2026/1343#art1, DU/2026/1343#art2, DU/2026/1343#art14, DU/2026/1343#art3, DU/2026/1343#art19
- **Cytowane:** [1] art. 1 ustawy o szczególnych rozwiązaniach związanych z organizacją XXVI Światowego Jamboree Skautowego w Rzeczypospolitej Polskiej w 2027 r. (Dz.U. 2026 poz. 1343)

> XXVI Światowe Jamboree Skautowe odbędzie się w okresie od dnia 14 lipca do dnia 16 sierpnia 2027 r. [1].

### `easy-44` (easy) – Recall: `1.000` | Emb. Sim: `0.920` | Czas: `1.8 s` | ocena: ✓ poprawna

- **Pytanie:** Kto jest organizatorem Światowego Jamboree Skautowego w 2027 r.?
- **Oczekiwane źródła:** DU/2026/1343 art. 2
- **Oczekiwana odpowiedź:** Komitet Organizacyjny XXVI Światowego Jamboree Skautowego z siedzibą w Gdańsku.
- **Pobrane:** DU/2026/1343#art3, DU/2026/1343#art2, DU/2026/1343#art9, DU/2026/1343#art1, DU/2026/1343#art19
- **Cytowane:** [2] art. 2 ustawy o szczególnych rozwiązaniach związanych z organizacją XXVI Światowego Jamboree Skautowego w Rzeczypospolitej Polskiej w 2027 r. (Dz.U. 2026 poz. 1343)

> Organizatorem Światowego Jamboree Skautowego jest Komitet Organizacyjny XXVI Światowego Jamboree Skautowego z siedzibą w Gdańsku [2].

### `easy-45` (easy) – Recall: `1.000` | Emb. Sim: `0.922` | Czas: `2.5 s` | ocena: ✓ poprawna

- **Pytanie:** Czy w czasie Jamboree w 2027 r. sklepy na terenie pól namiotowych mogą być otwarte w niedziele?
- **Oczekiwane źródła:** DU/2026/1343 art. 22
- **Oczekiwana odpowiedź:** Tak. Od 29 lipca do 9 sierpnia 2027 r. zakaz handlu w niedziele i święta nie obowiązuje na terenie, na którym są zlokalizowane tymczasowe pola namiotowe Jamboree.
- **Pobrane:** DU/2026/1343#art22, DU/2026/1343#art1, DU/2026/1343#art13, DU/2026/1343#art9, DU/2026/1343#art19
- **Cytowane:** [1] art. 22 ustawy o szczególnych rozwiązaniach związanych z organizacją XXVI Światowego Jamboree Skautowego w Rzeczypospolitej Polskiej w 2027 r. (Dz.U. 2026 poz. 1343)

> W okresie od dnia 29 lipca do dnia 9 sierpnia 2027 r. zakaz handlu w niedziele i święta nie obowiązuje na terenie tymczasowych pól namiotowych zlokalizowanych na potrzeby Światowego Jamboree Skautowego [1].

### `easy-46` (easy) – Recall: `1.000` | Emb. Sim: `0.864` | Czas: `2.8 s` | ocena: ✓ poprawna

- **Pytanie:** W jakim czasie lekarz musi zgłosić podejrzenie choroby zakaźnej w województwie pomorskim w trakcie Jamboree 2027?
- **Oczekiwane źródła:** DU/2026/1343 art. 11 ust. 1
- **Oczekiwana odpowiedź:** W okresie od 14 lipca do 16 sierpnia 2027 r. – nie później niż w ciągu 2 godzin od powzięcia podejrzenia, rozpoznania albo uzyskania wyniku badania (dotyczy województw: pomorskiego, zachodniopomorskiego, kujawsko-pomorskiego, warmińsko-mazurskiego, wielkopolskiego i mazowieckiego).
- **Pobrane:** DU/2026/1343#art11/1, DU/2026/1343#art11/2, DU/2026/1343#art10, DU/2026/1343#art11/4, DU/2026/1343#art11/3
- **Cytowane:** [1] art. 11 ustawy o szczególnych rozwiązaniach związanych z organizacją XXVI Światowego Jamboree Skautowego w Rzeczypospolitej Polskiej w 2027 r. (Dz.U. 2026 poz. 1343)

> W okresie od dnia 14 lipca do dnia 16 sierpnia 2027 r. termin dokonania zgłoszenia wynosi nie więcej niż 2 godziny odpowiednio od chwili powzięcia podejrzenia lub rozpoznania albo uzyskania wyniku badania laboratoryjnego lub szybkiego testu diagnostycznego [1].

### `easy-47` (easy) – Recall: `1.000` | Emb. Sim: `0.595` | Czas: `8.0 s` | ocena: ✓ poprawna

- **Pytanie:** Co organizator Jamboree musi sprawdzić przed dopuszczeniem wolontariusza do opieki nad niepełnoletnimi uczestnikami?
- **Oczekiwane źródła:** DU/2026/1343 art. 15 ust. 1
- **Oczekiwana odpowiedź:** Musi pozyskać informację z Krajowego Rejestru Karnego (m.in. o przestępstwach przeciwko życiu i zdrowiu, wolności seksualnej, rodzinie i opiece oraz narkotykowych) oraz sprawdzić, czy wolontariusz nie figuruje w Rejestrze Sprawców Przestępstw na Tle Seksualnym; w przypadku cudzoziemców – także informacje z rejestrów karnych państw obywatelstwa lub zamieszkania z ostatnich 10 lat.
- **Pobrane:** DU/2026/1343#art16, DU/2026/1343#art15/3, DU/2026/1343#art15/1, DU/2026/1343#art15/2, DU/2026/1343#art19
- **Cytowane:** [1] art. 16 ustawy o szczególnych rozwiązaniach związanych z organizacją XXVI Światowego Jamboree Skautowego w Rzeczypospolitej Polskiej w 2027 r. (Dz.U. 2026 poz. 1343); [2] art. 15 ustawy o szczególnych rozwiązaniach związanych z organizacją XXVI Światowego Jamboree Skautowego w Rzeczypospolitej Polskiej w 2027 r. (Dz.U. 2026 poz. 1343); [3] art. 15 ustawy o szczególnych rozwiązaniach związanych z organizacją XXVI Światowego Jamboree Skautowego w Rzeczypospolitej Polskiej w 2027 r. (Dz.U. 2026 poz. 1343); [4] art. 15 ustawy o szczególnych rozwiązaniach związanych z organizacją XXVI Światowego Jamboree Skautowego w Rzeczypospolitej Polskiej w 2027 r. (Dz.U. 2026 poz. 1343)

> Organizator Światowego Jamboree Skautowego nie dopuszcza wolontariusza do opieki nad małoletnimi, jeżeli: 1) nie uzyska informacji o przestępstwach określonych w art. 189a K.K., rozdziale XIX, art. 207 K.K. oraz ustawie o przeciwdziałaniu narkomanii (lub odpowiadających im czynach obcych); 2) wolontariusz nie byłby dopuszczony do działalności z dziećmi w kraju obywatelstwa lub krajach zamieszkiwania w ciągu ostatnich 10 lat; 3) wolontariusz figuruje w rejestrze o którym mowa w art. 4 ust. 1 pkt 1 ustawy o przeciwdziałaniu zagrożeniom przestępczością na tle seksualnym lub w rejestrze o którym mowa w art. 4 ust. 1 pkt 3 tej ustawy [1]. W przypadku wolontariusza niebędącego obywatelem UE organizator uzyskuje informacje z rejestrów karnych państw obywatelstwa i zamieszkania w ciągu ostatnich 10 lat (z wyjątkiem przypadków, gdy prawo tych państw nie przewiduje wydawania informacji do celów związanych z dziećmi) [2]. W przypadku wolontariusza będącego obywatelem UE organizator występuje do organów centralnych państwa obywatelstwa z zapytaniem o informacje lub uzyskuje od niego informacje z rejestrów karnych państw zamieszkania w ciągu ostatnich 10 lat (z wyjątkiem przypadków, gdy prawo tych państw nie przewiduje wydawania informacji do celów związanych z dziećmi) [4].

### `easy-48` (easy) – Recall: `1.000` | Emb. Sim: `0.785` | Czas: `2.7 s` | ocena: ✓ poprawna

- **Pytanie:** Czy na budowę tymczasowego obiektu na potrzeby Jamboree potrzebne jest pozwolenie na budowę?
- **Oczekiwane źródła:** DU/2026/1343 art. 12 ust. 1, DU/2026/1343 art. 12 ust. 3, DU/2026/1343 art. 12 ust. 4
- **Oczekiwana odpowiedź:** Nie – tymczasowy obiekt budowlany związany z organizacją Jamboree i przewidziany do rozbiórki do 31 grudnia 2027 r. wymaga zgłoszenia właściwemu organowi administracji architektoniczno-budowlanej (w postaci papierowej albo elektronicznej), w którym inwestor podaje termin rozbiórki.
- **Pobrane:** DU/2026/1343#art12, DU/2026/1343#art19, DU/2026/1343#art13, DU/2026/1343#art9, DU/2026/1343#art2
- **Cytowane:** [1] art. 12 ustawy o szczególnych rozwiązaniach związanych z organizacją XXVI Światowego Jamboree Skautowego w Rzeczypospolitej Polskiej w 2027 r. (Dz.U. 2026 poz. 1343)

> Na budowę tymczasowego obiektu związanego z organizacją Światowego Jamboree Skautowego, który ma być rozebrany do dnia 31 grudnia 2027 r., nie jest wymagane pozwolenie na budowę; wystarczy zgłoszenie właściwemu organowi administracji architektoniczno-budowlanej [1].

### `multi-1act-13` (multi) – Recall: `1.000` | Emb. Sim: `0.822` | Czas: `4.7 s` | ocena: ✓ poprawna

- **Pytanie:** Skaut z zagranicy potrzebuje wizy, żeby przyjechać na Jamboree. Czy zapłaci opłatę konsularną i co zrobić, żeby wniosek rozpatrzono szybko?
- **Oczekiwane źródła:** DU/2026/1343 art. 20, DU/2026/1343 art. 21 ust. 1
- **Oczekiwana odpowiedź:** Jest zwolniony z opłaty konsularnej za przyjęcie i rozpatrzenie wniosku o wizę krajową lub Schengen, jeśli dołączy potwierdzenie rejestracji udziału w Jamboree (lub inny dokument potwierdzający udział). Wniosek zostanie rozpatrzony bez zbędnej zwłoki, jeżeli zamiar ubiegania się o wizę zgłoszono konsulowi nie później niż 6 tygodni przed rozpoczęciem Jamboree.
- **Pobrane:** DU/2026/1343#art20, DU/2026/1343#art21, DU/2026/1343#art9, DU/2026/1343#art1, DU/2026/1343#art19
- **Cytowane:** [1] art. 20 ustawy o szczególnych rozwiązaniach związanych z organizacją XXVI Światowego Jamboree Skautowego w Rzeczypospolitej Polskiej w 2027 r. (Dz.U. 2026 poz. 1343); [2] art. 21 ustawy o szczególnych rozwiązaniach związanych z organizacją XXVI Światowego Jamboree Skautowego w Rzeczypospolitej Polskiej w 2027 r. (Dz.U. 2026 poz. 1343)

> Skaut z zagranicy nie musi zapłacić opłaty konsularnej, jeśli wraz z wnioskiem przedłoży potwierdzenie rejestracji udziału w Światowym Jamboree Skautowym albo inny dokument potwierdzający udział w tym wydarzeniu [1]. Aby wniosek został rozpatrzony bez zbędnej zwłoki, zgłoszenie zamiaru ubiegania się o wizy musi nastąpić nie później niż na 6 tygodni przed dniem rozpoczęcia Światowego Jamboree Skautowego [2].

### `easy-49` (easy) – Recall: `1.000` | Emb. Sim: `0.691` | Czas: `1.8 s` | ocena: ✓ poprawna

- **Pytanie:** Od kiedy Wojskowa Akademia Medyczna zacznie kształcić studentów?
- **Oczekiwane źródła:** DU/2026/821 art. 10
- **Oczekiwana odpowiedź:** Nie później niż od roku akademickiego 2027/2028.
- **Pobrane:** DU/2026/821#art10, DU/2026/821#art6/2, DU/2026/821#art5, DU/2026/821#art4, DU/2026/821#art2
- **Cytowane:** [1] art. 10 ustawy o utworzeniu Wojskowej Akademii Medycznej (Dz.U. 2026 poz. 821)

> Wojskowa Akademia Medyczna rozpocznie kształcenie nie później niż od roku akademickiego 2027/2028 [1].

### `easy-50` (easy) – Recall: `1.000` | Emb. Sim: `0.832` | Czas: `3.2 s` | ocena: ✓ poprawna

- **Pytanie:** Kiedy utworzono Wojskową Akademię Medyczną i kto sprawuje nad nią nadzór?
- **Oczekiwane źródła:** DU/2026/821 art. 1 ust. 1, DU/2026/821 art. 1 ust. 3
- **Oczekiwana odpowiedź:** Akademię utworzono z dniem 1 lipca 2026 r.; nadzór nad nią sprawuje Minister Obrony Narodowej.
- **Pobrane:** DU/2026/821#art1, DU/2026/821#art3, DU/2026/187#art4, DU/2026/821#art10, DU/2026/821#art5
- **Cytowane:** [1] art. 1 ustawy o utworzeniu Wojskowej Akademii Medycznej (Dz.U. 2026 poz. 821)

> Wojskową Akademię Medyczną utworzono z dniem 1 lipca 2026 r. [1]. Nadzór nad Akademią sprawuje Minister Obrony Narodowej [1].

### `easy-51` (easy) – Recall: `1.000` | Emb. Sim: `0.811` | Czas: `3.2 s` | ocena: ✓ poprawna

- **Pytanie:** Do jakich zawodów medycznych kształci Wojskowa Akademia Medyczna?
- **Oczekiwane źródła:** DU/2026/821 art. 4
- **Oczekiwana odpowiedź:** Kształci m.in. kandydatów do zawodowej służby wojskowej i żołnierzy zawodowych do zawodów: lekarza, lekarza dentysty, pielęgniarki, ratownika medycznego, farmaceuty lub fizjoterapeuty, ze szczególnym uwzględnieniem potrzeb Sił Zbrojnych.
- **Pobrane:** DU/2026/821#art4, DU/2026/821#art3, DU/2026/821#art2, DU/2026/821#art6/2, DU/2026/821#art5
- **Cytowane:** [1] art. 4 ustawy o utworzeniu Wojskowej Akademii Medycznej (Dz.U. 2026 poz. 821); [4] art. 6 ustawy o utworzeniu Wojskowej Akademii Medycznej (Dz.U. 2026 poz. 821)

> Wojskowa Akademia Medyczna kształci kandydatów do zawodowej służby wojskowej oraz żołnierzy zawodowych w zawodach: lekarza, lekarza dentysty, pielęgniarki, ratownika medycznego, farmaceuty lub fizjoterapeuty [1]. Ponadto może kształcić funkcjonariuszy służb podległych ministrowi właściwemu do spraw wewnętrznych lub przez niego nadzorowanych w zawodach: lekarza, pielęgniarki, ratownika medycznego lub fizjoterapeuty [4].

### `easy-52` (easy) – Recall: `1.000` | Emb. Sim: `0.865` | Czas: `2.2 s` | ocena: ✓ poprawna

- **Pytanie:** Jaką nazwą będzie się posługiwać Wojskowa Akademia Medyczna, jeśli nie uzyska kategorii naukowej co najmniej B+?
- **Oczekiwane źródła:** DU/2026/821 art. 2 ust. 2
- **Oczekiwana odpowiedź:** Jeśli w drugiej ewaluacji po utworzeniu nie uzyska kategorii A+, A albo B+ w co najmniej jednej dyscyplinie, posługuje się nazwą „Wojskowa Uczelnia Medyczna”.
- **Pobrane:** DU/2026/821#art2, DU/2026/821#art3, DU/2026/912#art82/4, DU/2026/821#art4, DU/2026/821#art10
- **Cytowane:** [1] art. 2 ustawy o utworzeniu Wojskowej Akademii Medycznej (Dz.U. 2026 poz. 821)

> Jeśli Wojskowa Akademia Medyczna nie uzyska kategorii naukowej A+, A albo B+ w co najmniej jednej dyscyplinie w następstwie drugiej po utworzeniu Akademii ewaluacji jakości działalności naukowej, posługuje się nazwą „Wojskowa Uczelnia Medyczna

### `easy-53` (easy) – Recall: `0.500` | Emb. Sim: `0.928` | Czas: `2.1 s` | ocena: ✓ poprawna

- **Pytanie:** Czyje tradycje kultywuje nowa Wojskowa Akademia Medyczna?
- **Oczekiwane źródła:** DU/2026/821 art. 13 ust. 1, DU/2026/821 art. 14 ust. 2
- **Oczekiwana odpowiedź:** Tradycje i symbolikę wojskową Wojskowej Akademii Medycznej imienia Generała Dywizji Bolesława Szareckiego w Łodzi (oraz dorobek i tradycje likwidowanego Wojskowego Centrum Kształcenia Medycznego w Łodzi).
- **Pobrane:** DU/2026/821#art13, DU/2026/821#art4, DU/2026/821#art2, DU/2026/821#art3, DU/2026/821#art5
- **Cytowane:** [1] art. 13 ustawy o utworzeniu Wojskowej Akademii Medycznej (Dz.U. 2026 poz. 821)

> Wojskowa Akademia Medyczna kultywuje tradycje i symbolikę wojskową Wojskowej Akademii Medycznej imienia Generała Dywizji Bolesława Szareckiego w Łodzi [1].

### `multi-1act-14` (multi) – Recall: `1.000` | Emb. Sim: `0.759` | Czas: `3.1 s` | ocena: ✓ poprawna

- **Pytanie:** Co stanie się z Wojskowym Centrum Kształcenia Medycznego w Łodzi i jego pracownikami po utworzeniu Wojskowej Akademii Medycznej?
- **Oczekiwane źródła:** DU/2026/821 art. 14 ust. 1, DU/2026/821 art. 14 ust. 3, DU/2026/821 art. 14 ust. 4, DU/2026/821 art. 1 ust. 1
- **Oczekiwana odpowiedź:** Minister Obrony Narodowej likwiduje Centrum nie później niż trzy miesiące od utworzenia Akademii (utworzonej 1 lipca 2026 r.). Pracownicy Centrum z dniem likwidacji stają się pracownikami Akademii, która przejmuje też jego należności, zobowiązania i prowadzone sprawy.
- **Pobrane:** DU/2026/821#art14, DU/2026/821#art13, DU/2026/821#art20, DU/2026/821#art1, DU/2026/821#art15
- **Cytowane:** [1] art. 14 ustawy o utworzeniu Wojskowej Akademii Medycznej (Dz.U. 2026 poz. 821)

> Wojskowe Centrum Kształcenia Medyczne w Łodzi zostanie likwidowane nie później niż w terminie trzech miesięcy od dnia utworzenia Akademii [1]. Pracownicy tego centrum stają się pracownikami Akademii zgodnie z przepisami Kodeksu pracy [1]. Należności i zobowiązania centrum przechodzą na Akademię [1]. Uczestnicy kursów prowadzonych przez centrum stają się uczestnikami innych form kształcenia w Akademii [1].

### `easy-54` (easy) – Recall: `0.500` | Emb. Sim: `0.564` | Czas: `4.5 s` | ocena: ✗ błędna (błąd wyszukiwania)

- **Pytanie:** Kto powołuje Przewodniczącego Komisji Rozwoju i Bezpieczeństwa Sztucznej Inteligencji i na jak długo?
- **Oczekiwane źródła:** DU/2026/1003 art. 28 ust. 1, DU/2026/1003 art. 28 ust. 4, DU/2026/1003 art. 125 ust. 2
- **Oczekiwana odpowiedź:** Sejm za zgodą Senatu, na 5-letnią kadencję; ta sama osoba może być Przewodniczącym najwyżej przez 2 kadencje.
- **Pobrane:** DU/2026/1003#art125, DU/2026/1003#art118, DU/2026/1003#art29, DU/2026/1003#art34, DU/2026/1003#art123
- **Cytowane:** [1] art. 125 ustawy o systemach sztucznej inteligencji (Dz.U. 2026 poz. 1003); [2] art. 118 ustawy o systemach sztucznej inteligencji (Dz.U. 2026 poz. 1003); [3] art. 29 ustawy o systemach sztucznej inteligencji (Dz.U. 2026 poz. 1003)

> Przewodniczącego Komisji Rozwoju i Bezpieczeństwa Sztucznej Inteligencji powołuje Sejm za zgodą Senatu w terminie 2 miesięcy od dnia wejścia w życie ustawy [2]. Kadencja Przewodniczącego wygasa przed upływem terminu, na jaki został powołany, w razie jego śmierci albo odwołania [3].

### `easy-55` (easy) – Recall: `1.000` | Emb. Sim: `0.945` | Czas: `4.3 s` | ocena: ✓ poprawna

- **Pytanie:** Ilu członków liczy Rada działająca przy Komisji Rozwoju i Bezpieczeństwa Sztucznej Inteligencji i jaka jest jej rola?
- **Oczekiwane źródła:** DU/2026/1003 art. 45 ust. 1, DU/2026/1003 art. 45 ust. 2
- **Oczekiwana odpowiedź:** Rada jest organem opiniodawczo-doradczym Komisji; liczy od 9 do 15 członków wybieranych przez Komisję na 2-letnią kadencję.
- **Pobrane:** DU/2026/1003#art125, DU/2026/1003#art45/3, DU/2026/1003#art45/1, DU/2026/1003#art45/2, DU/2026/1003#art5
- **Cytowane:** [2] art. 45 ustawy o systemach sztucznej inteligencji (Dz.U. 2026 poz. 1003); [3] art. 45 ustawy o systemach sztucznej inteligencji (Dz.U. 2026 poz. 1003)

> Rada działa jako organ opiniodawczo-doradczy Komisji [2]. W skład Rady wchodzi od 9 do 15 członków wybieranych przez Komisję na 2-letnią kadencję [3].

### `easy-56` (easy) – Recall: `1.000` | Emb. Sim: `0.636` | Czas: `2.3 s` | ocena: ✓ poprawna

- **Pytanie:** Ile kosztuje udział małej firmy w piaskownicy regulacyjnej dla sztucznej inteligencji?
- **Oczekiwane źródła:** DU/2026/1003 art. 93
- **Oczekiwana odpowiedź:** Dla mikro-, małych i średnich przedsiębiorców udział jest nieodpłatny. Opłata dla jednostek samorządu terytorialnego nie może przekroczyć dwukrotności, a dla pozostałych podmiotów – czterokrotności minimalnego wynagrodzenia.
- **Pobrane:** DU/2026/1003#art100, DU/2026/1003#art93, DU/2026/1003#art98, DU/2026/1003#art91/3, DU/2026/1003#art97
- **Cytowane:** [2] art. 93 ustawy o systemach sztucznej inteligencji (Dz.U. 2026 poz. 1003)

> Udział mikroprzedsiębiorców, małych i średnich przedsiębiorców w rozumieniu ustawy z dnia 6 marca 2018 r. – Prawo przedsiębiorców w piaskownicy regulacyjnej jest nieodpłatny [2].

### `easy-57` (easy) – Recall: `1.000` | Emb. Sim: `0.760` | Czas: `2.0 s` | ocena: ✓ poprawna

- **Pytanie:** W jakiej formie można złożyć skargę na system sztucznej inteligencji do Komisji?
- **Oczekiwane źródła:** DU/2026/1003 art. 59 ust. 1, DU/2026/1003 art. 59 ust. 3
- **Oczekiwana odpowiedź:** W postaci elektronicznej; jeśli nie jest to możliwe, dopuszcza się postać papierową. Skargę może złożyć osoba fizyczna, osoba prawna albo jednostka organizacyjna bez osobowości prawnej.
- **Pobrane:** DU/2026/1003#art59, DU/2026/1003#art18, DU/2026/1003#art34, DU/2026/1003#art58, DU/2026/1003#art29
- **Cytowane:** [1] art. 59 ustawy o systemach sztucznej inteligencji (Dz.U. 2026 poz. 1003); [3] art. 34 ustawy o systemach sztucznej inteligencji (Dz.U. 2026 poz. 1003)

> Skargę składa się w postaci elektronicznej. W przypadku braku możliwości jej złożenia w tej postaci dopuszcza się złożenie skargi w postaci papierowej [3].

### `easy-58` (easy) – Recall: `1.000` | Emb. Sim: `0.673` | Czas: `2.5 s` | ocena: ✓ poprawna

- **Pytanie:** Do kiedy Przewodniczący Komisji Rozwoju i Bezpieczeństwa Sztucznej Inteligencji składa sprawozdanie z działalności i komu?
- **Oczekiwane źródła:** DU/2026/1003 art. 26 ust. 1
- **Oczekiwana odpowiedź:** Do 31 marca przedstawia Sejmowi sprawozdanie z działalności Komisji za rok poprzedni.
- **Pobrane:** DU/2026/1003#art125, DU/2026/1003#art26/2, DU/2026/1003#art26/1, DU/2026/1003#art118, DU/2026/1003#art121
- **Cytowane:** [2] art. 26 ustawy o systemach sztucznej inteligencji (Dz.U. 2026 poz. 1003)

> Przewodniczący Komisji Rozwoju i Bezpieczeństwa Sztucznej Inteligencji składa sprawozdanie z działalności za rok poprzedni do dnia 31 marca [2]. Sprawozdanie przedstawia Sejmowi [2].

### `easy-59` (easy) – Recall: `0.000` | Emb. Sim: `0.150` | Czas: `5.2 s` | ocena: ✗ błędna (fałszywa odmowa)

- **Pytanie:** Jaka kara grozi za utrudnianie kontroli prowadzonej przez Komisję nadzorującą systemy AI?
- **Oczekiwane źródła:** DU/2026/1003 art. 112 ust. 1, DU/2026/1003 art. 112 ust. 2
- **Oczekiwana odpowiedź:** Kara ograniczenia wolności albo grzywny (także gdy sprawca działa w imieniu lub interesie osoby prawnej).
- **Pobrane:** DU/2026/1003#art63, DU/2026/1003#art48, DU/2026/1003#art4/1, DU/2026/1003#art52/2, DU/2026/1003#art57/2, DU/2026/1003#art57/1
- **Cytowane:** brak (odmowa)

> Wybrane ustawy z 2026 r. nie zawierają odpowiedzi na to pytanie.

### `multi-1act-15` (multi) – Recall: `0.500` | Emb. Sim: `0.751` | Czas: `7.6 s` | ocena: ✗ błędna (błąd wyszukiwania)

- **Pytanie:** Komisja nałożyła na firmę karę za naruszenie przepisów o AI. Gdzie można się odwołać i czy kara może zostać obniżona?
- **Oczekiwane źródła:** DU/2026/1003 art. 109 ust. 1, DU/2026/1003 art. 107 ust. 1, DU/2026/1003 art. 107 ust. 2
- **Oczekiwana odpowiedź:** Odwołanie przysługuje do Sądu Okręgowego w Warszawie – sądu ochrony konkurencji i konsumentów, wnoszone za pośrednictwem Komisji. Komisja może obniżyć karę o 10–50%, jeśli w ciągu 3 miesięcy od doręczenia decyzji firma wykonała działania wskazane w ostrzeżeniu, a naruszenie nie doprowadziło do śmierci ani poważnego uszczerbku na zdrowiu; może też odroczyć termin zapłaty lub rozłożyć karę na raty.
- **Pobrane:** DU/2026/1003#art109, DU/2026/1003#art63, DU/2026/187#art104, DU/2026/1003#art70/2, DU/2026/1003#art65
- **Cytowane:** [1] art. 109 ustawy o systemach sztucznej inteligencji (Dz.U. 2026 poz. 1003); [5] art. 65 ustawy o systemach sztucznej inteligencji (Dz.U. 2026 poz. 1003)

> Od decyzji w sprawie nałożenia administracyjnej kary pieniężnej przysługuje odwołanie do Sądu Okręgowego w Warszawie – sądu ochrony konkurencji i konsumentów za pośrednictwem Komisji [1]. Kara może zostać obniżona poprzez zawarcie układu w sprawie warunków nadzwyczajnego złagodzenia sankcji, w ramach którego Komisja może obniżyć wysokość administracyjnej kary pieniężnej nie mniej niż o 20 % i nie więcej niż o 70 %, a w przypadku określonym w art. 84 ust. 1 – nie mniej niż o 30 % i nie więcej niż o 90 % [5].

### `easy-60` (easy) – Recall: `1.000` | Emb. Sim: `0.930` | Czas: `3.9 s` | ocena: ✓ poprawna

- **Pytanie:** Od kiedy psycholog ma prawo wykonywania zawodu i kto prowadzi Rejestr Psychologów?
- **Oczekiwane źródła:** DU/2026/187 art. 5 ust. 1, DU/2026/187 art. 5 ust. 2
- **Oczekiwana odpowiedź:** Prawo wykonywania zawodu psycholog uzyskuje z dniem wpisu do Rejestru Psychologów. Rejestr prowadzi regionalna rada psychologów w systemie teleinformatycznym udostępnianym przez Krajową Radę Psychologów.
- **Pobrane:** DU/2026/187#art5/4, DU/2026/187#art5/1, DU/2026/187#art7, DU/2026/187#art15, DU/2026/187#art22
- **Cytowane:** [1] art. 5 ustawy o zawodzie psychologa oraz samorządzie zawodowym psychologów (Dz.U. 2026 poz. 187); [2] art. 5 ustawy o zawodzie psychologa oraz samorządzie zawodowym psychologów (Dz.U. 2026 poz. 187)

> Psycholog uzyskuje prawo wykonywania zawodu z dniem wpisu do Rejestru Psychologów [1]. Rejestr prowadzi regionalna rada psychologów, zwana dalej „regionalną radą” [2].

### `easy-61` (easy) – Recall: `1.000` | Emb. Sim: `0.857` | Czas: `4.9 s` | ocena: ✓ poprawna

- **Pytanie:** Ile czasu regionalna rada psychologów ma na decyzję w sprawie wpisu do Rejestru i jak odwołać się od odmowy?
- **Oczekiwane źródła:** DU/2026/187 art. 12 ust. 1, DU/2026/187 art. 12 ust. 3
- **Oczekiwana odpowiedź:** Uchwałę podejmuje się w ciągu 30 dni od doręczenia kompletnego wniosku. Od odmowy wpisu służy odwołanie do Krajowej Rady Psychologów w ciągu 14 dni od doręczenia uchwały.
- **Pobrane:** DU/2026/187#art12/2, DU/2026/187#art12/1, DU/2026/187#art37/2, DU/2026/187#art5/1, DU/2026/187#art15
- **Cytowane:** [1] art. 12 ustawy o zawodzie psychologa oraz samorządzie zawodowym psychologów (Dz.U. 2026 poz. 187); [2] art. 12 ustawy o zawodzie psychologa oraz samorządzie zawodowym psychologów (Dz.U. 2026 poz. 187)

> Regionalna rada psychologów podejmuje uchwałę w sprawie wpisu do Rejestru lub odmowy wpisu w terminie 30 dni od dnia doręczenia kompletnego wniosku o wpis [1]. Od uchwały w sprawie odmowy wpisu do Rejestru służy odwołanie do Krajowej Rady w terminie 14 dni od dnia doręczenia uchwały [2].

### `easy-62` (easy) – Recall: `1.000` | Emb. Sim: `0.778` | Czas: `3.1 s` | ocena: ✗ błędna (błąd generacji)

- **Pytanie:** Ile kosztuje wpis do Rejestru Psychologów i zaświadczenie o wpisie?
- **Oczekiwane źródła:** DU/2026/187 art. 13 ust. 1, DU/2026/187 art. 13 ust. 2, DU/2026/187 art. 13 ust. 3
- **Oczekiwana odpowiedź:** Opłata za wniosek o wpis nie może przekroczyć 10% przeciętnego miesięcznego wynagrodzenia w sektorze przedsiębiorstw z poprzedniego roku; za zaświadczenie o wpisie pobiera się 50 zł. Wniosek o zmianę danych lub skreślenie z Rejestru jest bezpłatny.
- **Pobrane:** DU/2026/187#art13/1, DU/2026/187#art6, DU/2026/187#art147/2, DU/2026/187#art13/2, DU/2026/187#art121
- **Cytowane:** [1] art. 13 ustawy o zawodzie psychologa oraz samorządzie zawodowym psychologów (Dz.U. 2026 poz. 187); [4] art. 13 ustawy o zawodzie psychologa oraz samorządzie zawodowym psychologów (Dz.U. 2026 poz. 187)

> Koszt wniosku o wpis do Rejestru wynosi niewyższej niż 10 % przeciętnego miesięcznego wynagrodzenia w sektorze przedsiębiorstw bez wypłat nagród z zysku za ubiegły rok, ogłaszanego przez Prezesa Głównego Urzędu Statystycznego w Dzienniku Urzędowym Rzeczypospolitej Polskiej „Monitor Polski

### `easy-63` (easy) – Recall: `1.000` | Emb. Sim: `0.540` | Czas: `1.7 s` | ocena: ✓ poprawna

- **Pytanie:** Gdzie jest siedziba Krajowej Izby Psychologów?
- **Oczekiwane źródła:** DU/2026/187 art. 33
- **Oczekiwana odpowiedź:** W Warszawie.
- **Pobrane:** DU/2026/187#art33, DU/2026/187#art45/1, DU/2026/187#art43, DU/2026/187#art51, DU/2026/187#art47/1
- **Cytowane:** [1] art. 33 ustawy o zawodzie psychologa oraz samorządzie zawodowym psychologów (Dz.U. 2026 poz. 187)

> Siedzibą Krajowej Izby jest Warszawa [1].

### `easy-64` (easy) – Recall: `1.000` | Emb. Sim: `0.518` | Czas: `1.7 s` | ocena: ✓ poprawna

- **Pytanie:** Ile trwa kadencja organów samorządu psychologów?
- **Oczekiwane źródła:** DU/2026/187 art. 38 ust. 1, DU/2026/187 art. 38 ust. 3
- **Oczekiwana odpowiedź:** 4 lata; tej samej funkcji w tym samym organie nie można sprawować dłużej niż przez dwie następujące po sobie kadencje.
- **Pobrane:** DU/2026/187#art38/1, DU/2026/187#art38/2, DU/2026/187#art31, DU/2026/187#art50, DU/2026/187#art49
- **Cytowane:** [1] art. 38 ustawy o zawodzie psychologa oraz samorządzie zawodowym psychologów (Dz.U. 2026 poz. 187)

> Kadencja organów samorządu psychologów trwa 4 lata [1].

### `easy-65` (easy) – Recall: `1.000` | Emb. Sim: `0.616` | Czas: `5.8 s` | ocena: ✓ poprawna

- **Pytanie:** Jakie kary może orzec sąd dyscyplinarny wobec psychologa?
- **Oczekiwane źródła:** DU/2026/187 art. 94 ust. 1
- **Oczekiwana odpowiedź:** Upomnienie, naganę, karę pieniężną, ograniczenie zakresu czynności zawodowych na 6 miesięcy do 2 lat, zawieszenie prawa wykonywania zawodu na rok do 5 lat oraz pozbawienie prawa wykonywania zawodu.
- **Pobrane:** DU/2026/187#art94/2, DU/2026/187#art100, DU/2026/187#art94/1, DU/2026/187#art105, DU/2026/187#art93
- **Cytowane:** [3] art. 94 ustawy o zawodzie psychologa oraz samorządzie zawodowym psychologów (Dz.U. 2026 poz. 187)

> Sąd dyscyplinarny może orzec następujące kary dyscyplinarne:
> 1) upomnienie [3];
> 2) naganę [3];
> 3) karę pieniężną [3];
> 4) ograniczenie zakresu czynności w wykonywaniu zawodu psychologa na okres od 6 miesięcy do 2 lat [3];
> 5) zawieszenie prawa wykonywania zawodu psychologa na okres od roku do 5 lat [3];
> 6) pozbawienie prawa wykonywania zawodu psychologa [3].
> Obok kary dyscyplinarnej, o której mowa w ust. 1 pkt 1–4, można orzec dodatkowo zakaz wykonywania opieki na okres od roku do 5 lat [3]. Obok kary dyscyplinarnej, o której mowa w ust. 1 pkt 5, orzeka się dodatkowo zakaz wykonywania opieki co najmniej na okres zawieszenia prawa wykonywania zawodu psychologa [3]. Obok kary dyscyplinarnej można orzec dodatkowo obowiązek przeproszenia pokrzywdzonego [3].

### `easy-66` (easy) – Recall: `1.000` | Emb. Sim: `0.650` | Czas: `6.0 s` | ocena: ✓ poprawna

- **Pytanie:** Psycholog chce na rok przerwać wykonywanie zawodu. Co musi zrobić i czy nadal płaci składki członkowskie?
- **Oczekiwane źródła:** DU/2026/187 art. 30 ust. 1, DU/2026/187 art. 30 ust. 2
- **Oczekiwana odpowiedź:** Musi niezwłocznie zgłosić to pisemnie właściwej regionalnej radzie. W czasie przerwy nadal płaci składki członkowskie i podlega odpowiedzialności dyscyplinarnej, ale jest zwolniony z obowiązku ustawicznego rozwoju zawodowego.
- **Pobrane:** DU/2026/187#art30, DU/2026/187#art22, DU/2026/187#art147/1, DU/2026/187#art38/1, DU/2026/187#art14/2
- **Cytowane:** [1] art. 30 ustawy o zawodzie psychologa oraz samorządzie zawodowym psychologów (Dz.U. 2026 poz. 187)

> Psycholog, który zamierza zaprzestać wykonywania zawodu przez czas określony (w tym na rok), zgłasza to niezwłocznie właściwej regionalnej radzie w formie pisemnej [1]. W okresie zaprzestania wykonywania zawodu psycholog podlega obowiązkowi opłacania składek członkowskich [1].

### `multi-1act-16` (multi) – Recall: `0.500` | Emb. Sim: `0.896` | Czas: `3.0 s` | ocena: ✓ poprawna

- **Pytanie:** Osoba bez prawa wykonywania zawodu przedstawia się jako psycholog i prowadzi sesje terapeutyczne. Jakie kary jej grożą?
- **Oczekiwane źródła:** DU/2026/187 art. 126 ust. 1, DU/2026/187 art. 127 ust. 1
- **Oczekiwana odpowiedź:** Za posługiwanie się tytułem zawodowym psychologa bez prawa wykonywania zawodu grozi kara grzywny, a za udzielanie świadczeń psychologicznych bez tego prawa – grzywna albo kara ograniczenia wolności.
- **Pobrane:** DU/2026/187#art119, DU/2026/187#art128, DU/2026/187#art30, DU/2026/187#art127, DU/2026/187#art23/2
- **Cytowane:** [4] art. 127 ustawy o zawodzie psychologa oraz samorządzie zawodowym psychologów (Dz.U. 2026 poz. 187)

> Osoba, która udziela świadczeń psychologicznych nie posiadając prawa wykonywania zawodu psychologa, podlega grzywnie albo karze ograniczenia wolności [4]. Jeśli sprawca działa w celu osiągnięcia korzyści majątkowej lub wprowadza w błąd co do posiadania prawa wykonywania zawodu psychologa, podlega grzywnie, karze ograniczenia wolności albo pozbawienia wolności do roku [4].

### `multi-1act-17` (multi) – Recall: `0.750` | Emb. Sim: `0.755` | Czas: `9.1 s` | ocena: ✗ błędna (błąd wyszukiwania)

- **Pytanie:** Czy psycholog zaraz po wpisie do Rejestru może pracować samodzielnie i czy musi współpracować z opiekunem? Jak długo?
- **Oczekiwane źródła:** DU/2026/187 art. 22 ust. 1, DU/2026/187 art. 17 ust. 1, DU/2026/187 art. 18 ust. 1, DU/2026/187 art. 20 ust. 1
- **Oczekiwana odpowiedź:** Tak, od dnia wpisu wykonuje zawód samodzielnie. Jednocześnie współpracuje z opiekunem w sprawach rozwoju zawodowego – regionalna rada wskazuje opiekuna w ciągu 30 dni od wpisu, a współpraca trwa od 9 do 24 miesięcy.
- **Pobrane:** DU/2026/187#art147/2, DU/2026/187#art17/1, DU/2026/187#art5/1, DU/2026/187#art20/1, DU/2026/187#art18, DU/2026/187#art17/3, DU/2026/187#art148, DU/2026/187#art8
- **Cytowane:** [2] art. 17 ustawy o zawodzie psychologa oraz samorządzie zawodowym psychologów (Dz.U. 2026 poz. 187); [5] art. 18 ustawy o zawodzie psychologa oraz samorządzie zawodowym psychologów (Dz.U. 2026 poz. 187); [6] art. 17 ustawy o zawodzie psychologa oraz samorządzie zawodowym psychologów (Dz.U. 2026 poz. 187)

> Psycholog nie może wykonywać zawodu samodzielnie zaraz po wpisie do Rejestru. Po uzyskaniu wpisu psycholog współpracuje z opiekunem w sprawach dotyczących rozwoju zawodowego [2]. Okres współpracy z opiekunem nie może być krótszy niż 9 miesięcy i nie może przekroczyć 24 miesięcy, licząc od dnia doręczenia psychologowi pisemnej informacji o wskazaniu opiekuna przez regionalną radę [5]. Do czasu wydania pozytywnej opinii końcowej, o której mowa w art. 20 ust. 3, psycholog nie jest uprawniony do udzielania określonych świadczeń (np. w postępowaniach karnych, sądowych czy administracyjnych) [6].

### `easy-67` (easy) – Recall: `1.000` | Emb. Sim: `0.629` | Czas: `1.6 s` | ocena: ✓ poprawna

- **Pytanie:** Jakie organy ma związek metropolitalny w województwie pomorskim?
- **Oczekiwane źródła:** DU/2026/912 art. 26 ust. 1
- **Oczekiwana odpowiedź:** Zgromadzenie (organ stanowiący i kontrolny) oraz zarząd (organ wykonawczy).
- **Pobrane:** DU/2026/912#art3, DU/2026/912#art26, DU/2026/912#art1, DU/2026/912#art52, DU/2026/912#art42
- **Cytowane:** [2] art. 26 ustawy o związku metropolitalnym w województwie pomorskim (Dz.U. 2026 poz. 912)

> Organami związku metropolitalnego są zgromadzenie i zarząd [2].

### `easy-68` (easy) – Recall: `0.000` | Emb. Sim: `0.608` | Czas: `3.1 s` | ocena: ✗ błędna (błąd wyszukiwania)

- **Pytanie:** Kto zasiada w zgromadzeniu związku metropolitalnego w województwie pomorskim?
- **Oczekiwane źródła:** DU/2026/912 art. 29 ust. 1, DU/2026/912 art. 29 ust. 2
- **Oczekiwana odpowiedź:** Delegaci jednostek samorządu terytorialnego wchodzących w skład związku: wójtowie (burmistrzowie, prezydenci miast) i starostowie powiatów lub osoby przez nich upoważnione.
- **Pobrane:** DU/2026/912#art28, DU/2026/912#art30, DU/2026/912#art97, DU/2026/912#art43, DU/2026/912#art57
- **Cytowane:** [2] art. 30 ustawy o związku metropolitalnym w województwie pomorskim (Dz.U. 2026 poz. 912)

> Do zgromadzenia z głosem doradczym uczestniczą marszałek województwa pomorskiego oraz, w przypadku włączenia jednostki samorządu terytorialnego spoza województwa pomorskiego do związku metropolitalnego, także marszałek tego województwa. Uczestniczą również przedstawiciele środowiska naukowego, organizacji pozarządowych oraz samorządu gospodarczego wskazani na zasadach określonych w statucie związku metropolitalnego [2].

### `easy-69` (easy) – Recall: `1.000` | Emb. Sim: `0.679` | Czas: `2.8 s` | ocena: ✓ poprawna

- **Pytanie:** Ile procent budżetu związek metropolitalny w województwie pomorskim może wydać na działalność administracyjną?
- **Oczekiwane źródła:** DU/2026/912 art. 53 ust. 1
- **Oczekiwana odpowiedź:** Nie więcej niż 5% budżetu (łącznie na obsługę organów, koszty biurowe, doradztwo i obsługę prawną oraz promocję działalności związku).
- **Pobrane:** DU/2026/912#art60, DU/2026/912#art53, DU/2026/912#art48/1, DU/2026/912#art52, DU/2026/912#art77/2
- **Cytowane:** [2] art. 53 ustawy o związku metropolitalnym w województwie pomorskim (Dz.U. 2026 poz. 912)

> Łączna wysokość wydatków przeznaczonych przez związek metropolitalny na działalność administracyjną, w tym obsługę organów, koszty biurowe, doradztwo i obsługę prawną oraz promocję działalności, nie może przekraczać 5 % jego budżetu [2].

### `easy-70` (easy) – Recall: `1.000` | Emb. Sim: `0.660` | Czas: `3.2 s` | ocena: ✓ poprawna

- **Pytanie:** Jaki udział w podatku PIT ma związek metropolitalny w województwie pomorskim?
- **Oczekiwane źródła:** DU/2026/912 art. 62 ust. 1
- **Oczekiwana odpowiedź:** 0,49% od dochodów podatników zamieszkałych w gminach wchodzących w skład związku oraz 0,14% od podatników z gmin niewchodzących do związku, ale położonych w powiatach wchodzących w jego skład.
- **Pobrane:** DU/2026/912#art3, DU/2026/912#art63/1, DU/2026/912#art52, DU/2026/912#art62/1, DU/2026/912#art60
- **Cytowane:** [4] art. 62 ustawy o związku metropolitalnym w województwie pomorskim (Dz.U. 2026 poz. 912)

> Związek metropolitalny w województwie pomorskim ma udział w podatku dochodowym od osób fizycznych (PIT) wynoszący 0,49 % dla podatników zamieszkałych w gminach wchodzących w skład związku oraz 0,14 % dla podatników zamieszkałych w gminach niewchodzących w skład związku, ale położonych w granicach powiatów wchodzących w skład związku [4].

### `easy-71` (easy) – Recall: `0.000` | Emb. Sim: `0.692` | Czas: `3.1 s` | ocena: ✓ poprawna

- **Pytanie:** Czy związek metropolitalny na Pomorzu zajmuje się transportem publicznym?
- **Oczekiwane źródła:** DU/2026/912 art. 13 ust. 1
- **Oczekiwana odpowiedź:** Tak. Do jego zadań należy m.in. planowanie i organizowanie metropolitalnych przewozów pasażerskich, rozwój i integracja publicznego transportu zbiorowego oraz planowanie i integracja zrównoważonej mobilności miejskiej.
- **Pobrane:** DU/2026/912#art95, DU/2026/912#art3, DU/2026/912#art78, DU/2026/912#art50, DU/2026/912#art91
- **Cytowane:** [1] art. 95 ustawy o związku metropolitalnym w województwie pomorskim (Dz.U. 2026 poz. 912)

> Tak, związek metropolitalny w województwie pomorskim zajmuje się organizacją publicznego transportu zbiorowego. Z dniem utworzenia staje się organizatorem w zakresie metropolitalnych przewozów pasażerskich [1]. Po upływie 12 miesięcy od dnia utworzenia staje się również organizatorem komunikacji miejskiej, co najmniej na obszarze miast na prawach powiatu wchodzących w skład związku [1].

### `multi-1act-18` (multi) – Recall: `0.000` | Emb. Sim: `0.170` | Czas: `3.2 s` | ocena: ✗ błędna (fałszywa odmowa)

- **Pytanie:** Od kiedy związek metropolitalny w województwie pomorskim zaczyna wykonywać zadania i kto kieruje nim, zanim powstaną jego organy?
- **Oczekiwane źródła:** DU/2026/912 art. 10 ust. 1, DU/2026/912 art. 11 ust. 1, DU/2026/912 art. 11 ust. 2
- **Oczekiwana odpowiedź:** Związek powstaje z dniem wejścia w życie rozporządzenia Rady Ministrów, a zadania publiczne zaczyna wykonywać po upływie 3 miesięcy. Do pierwszej sesji zgromadzenia i do wyboru zarządu ich kompetencje wykonuje pełnomocnik do spraw utworzenia związku – prezydent miasta Gdańska.
- **Pobrane:** DU/2026/912#art3, DU/2026/912#art25, DU/2026/912#art41, DU/2026/912#art13/3, DU/2026/912#art50, DU/2026/912#art13/1, DU/2026/912#art13/2
- **Cytowane:** brak (odmowa)

> Wybrane ustawy z 2026 r. nie zawierają odpowiedzi na to pytanie.

### `easy-72` (easy) – Recall: `1.000` | Emb. Sim: `0.772` | Czas: `4.1 s` | ocena: ✓ poprawna

- **Pytanie:** Kto wydaje zezwolenie na wyniesienie satelity w przestrzeń kosmiczną i w jakim terminie?
- **Oczekiwane źródła:** DU/2026/465 art. 11 ust. 1, DU/2026/465 art. 16 ust. 1
- **Oczekiwana odpowiedź:** Prezes Polskiej Agencji Kosmicznej, w drodze decyzji; udziela zezwolenia albo odmawia w terminie 6 miesięcy od złożenia kompletnego wniosku.
- **Pobrane:** DU/2026/465#art11, DU/2026/465#art16, DU/2026/465#art2/1, DU/2026/465#art2/3, DU/2026/465#art23
- **Cytowane:** [1] art. 11 ustawy o działalności kosmicznej (Dz.U. 2026 poz. 465); [2] art. 16 ustawy o działalności kosmicznej (Dz.U. 2026 poz. 465)

> Zezwolenie na wyniesienie satelity w przestrzeń kosmiczną wydaje Prezes Agencji [1]. Termin wydania zezwolenia wynosi 6 miesięcy od dnia złożenia kompletnego wniosku [2].

### `easy-73` (easy) – Recall: `1.000` | Emb. Sim: `0.732` | Czas: `4.5 s` | ocena: ✓ poprawna

- **Pytanie:** Ile wynosi opłata za wniosek o zezwolenie na działalność kosmiczną?
- **Oczekiwane źródła:** DU/2026/465 art. 26 ust. 1, DU/2026/465 art. 26 ust. 2
- **Oczekiwana odpowiedź:** 150% przeciętnego wynagrodzenia w gospodarce narodowej obowiązującego w dniu złożenia wniosku; uczelnie i inne instytucje systemu szkolnictwa wyższego i nauki płacą jedną trzecią tej opłaty.
- **Pobrane:** DU/2026/465#art25, DU/2026/465#art22/1, DU/2026/465#art51, DU/2026/465#art17/1, DU/2026/465#art26
- **Cytowane:** [5] art. 26 ustawy o działalności kosmicznej (Dz.U. 2026 poz. 465)

> Wysokość opłaty za wniosek o udzielenie zezwolenia wynosi 150 % kwoty przeciętnego wynagrodzenia w gospodarce narodowej, ogłaszanego przez Prezesa Głównego Urzędu Statystycznego w Dzienniku Urzędowym Rzeczypospolitej Polskiej „Monitor Polski" na podstawie art. 20 pkt 1 lit. a ustawy z dnia 17 grudnia 1998 r. o emeryturach i rentach z Funduszu Ubezpieczeń Społecznych, obowiązującego w dniu złożenia wniosku [5]. W przypadku gdy opłata jest pobierana od instytucji tworzących system szkolnictwa wyższego i nauki, pobiera się trzecią część tej opłaty [5].

### `easy-74` (easy) – Recall: `1.000` | Emb. Sim: `0.833` | Czas: `2.1 s` | ocena: ✓ poprawna

- **Pytanie:** Czy operator satelity odpowiada za szkody wyrządzone na Ziemi przez jego obiekt kosmiczny, jeśli nie ponosi winy?
- **Oczekiwane źródła:** DU/2026/465 art. 28 ust. 1, DU/2026/465 art. 28 ust. 2
- **Oczekiwana odpowiedź:** Tak. Za szkody na powierzchni Ziemi lub wyrządzone statkowi powietrznemu w locie operator odpowiada niezależnie od winy, także przy sile wyższej; odpowiedzialności tej nie można wyłączyć ani ograniczyć.
- **Pobrane:** DU/2026/465#art29, DU/2026/465#art27, DU/2026/465#art28, DU/2026/465#art30/1, DU/2026/465#art30/2
- **Cytowane:** [3] art. 28 ustawy o działalności kosmicznej (Dz.U. 2026 poz. 465)

> Tak, operator odpowiada za szkody wyrządzone na powierzchni Ziemi niezależnie od winy. Odpowiedzialność cywilną można wyłączyć ani ograniczyć [3].

### `easy-75` (easy) – Recall: `1.000` | Emb. Sim: `0.638` | Czas: `1.8 s` | ocena: ✓ poprawna

- **Pytanie:** W jakim terminie Prezes Polskiej Agencji Kosmicznej wpisuje obiekt kosmiczny do Rejestru?
- **Oczekiwane źródła:** DU/2026/465 art. 47 ust. 1, DU/2026/465 art. 47 ust. 2
- **Oczekiwana odpowiedź:** W terminie 7 dni od wpływu zgłoszenia; jeśli zgłoszenie jest niekompletne, operator ma 14 dni na uzupełnienie, a termin biegnie od nowa.
- **Pobrane:** DU/2026/465#art71, DU/2026/465#art47, DU/2026/465#art49, DU/2026/465#art44, DU/2026/465#art29
- **Cytowane:** [2] art. 47 ustawy o działalności kosmicznej (Dz.U. 2026 poz. 465)

> Prezes Agencji dokonuje wpisu do Rejestru w terminie 7 dni od dnia wpływu zgłoszenia [2].

### `easy-76` (easy) – Recall: `0.000` | Emb. Sim: `0.245` | Czas: `5.7 s` | ocena: ✗ błędna (fałszywa odmowa)

- **Pytanie:** Jaka kara grozi za prowadzenie działalności kosmicznej bez zezwolenia?
- **Oczekiwane źródła:** DU/2026/465 art. 61
- **Oczekiwana odpowiedź:** Kara pieniężna nieprzekraczająca pięćsetkrotności przeciętnego wynagrodzenia obowiązującego w dniu wydania decyzji o jej nałożeniu.
- **Pobrane:** DU/2026/465#art12/2, DU/2026/465#art1, DU/2026/465#art25, DU/2026/465#art11, DU/2026/465#art21/1, DU/2026/465#art8, DU/2026/465#art36, DU/2026/465#art10, DU/2026/465#art23
- **Cytowane:** brak (odmowa)

> Wybrane ustawy z 2026 r. nie zawierają odpowiedzi na to pytanie.

### `multi-1act-19` (multi) – Recall: `1.000` | Emb. Sim: `0.771` | Czas: `6.7 s` | ocena: ✓ poprawna

- **Pytanie:** Znalazłem na polu przedmiot, który może być kawałkiem satelity. Co muszę zrobić i czy mogę go zabrać?
- **Oczekiwane źródła:** DU/2026/465 art. 57 ust. 1, DU/2026/465 art. 57 ust. 2, DU/2026/465 art. 58
- **Oczekiwana odpowiedź:** Trzeba niezwłocznie poinformować Policję (która w ciągu 24 godzin informuje Prezesa Polskiej Agencji Kosmicznej). Rzeczy nie wolno przenosić bez zgody Policji, chyba że jest to konieczne do ratowania życia, zdrowia, mienia lub zapobieżenia niebezpieczeństwu – wtedy przed przeniesieniem należy utrwalić obraz jej położenia.
- **Pobrane:** DU/2026/465#art58, DU/2026/187#art108, DU/2026/1003#art72, DU/2026/465#art60, DU/2026/465#art59, DU/2026/465#art57
- **Cytowane:** [1] art. 58 ustawy o działalności kosmicznej (Dz.U. 2026 poz. 465); [6] art. 57 ustawy o działalności kosmicznej (Dz.U. 2026 poz. 465)

> Znalazłeś rzecz, co do której istnieje podejrzenie, że jest śmieciem kosmicznym [6]. Musisz niezwłocznie informować o tym Policję [6]. Rzecz nie może być przenoszona z miejsca znalezienia bez zgody Policji [1]. Możesz ją zabrać tylko w razie konieczności ratowania życia, zdrowia, mienia lub w celu zapobieżenia niebezpieczeństwu grożącemu ze strony tej rzeczy [1]. W pozostałych przypadkach musisz czekać na decyzję Policji.

### `easy-77` (easy) – Recall: `1.000` | Emb. Sim: `0.665` | Czas: `2.1 s` | ocena: ✓ poprawna

- **Pytanie:** Kto pełni w Polsce rolę Centralnego Organu Technicznego Eurodac?
- **Oczekiwane źródła:** DU/2026/760 art. 3 ust. 1
- **Oczekiwana odpowiedź:** Komendant Główny Policji, który wyznacza w tym celu komórkę organizacyjną Komendy Głównej Policji.
- **Pobrane:** DU/2026/760#art3/2, DU/2026/760#art3/1, DU/2026/760#art8/1, DU/2026/760#art5/2, DU/2026/985#art15
- **Cytowane:** [1] art. 3 ustawy o udziale Rzeczypospolitej Polskiej w systemie Eurodac (Dz.U. 2026 poz. 760)

> Komendant Główny Policji pełni rolę Centralnego Organu Technicznego Eurodac [1].

### `easy-78` (easy) – Recall: `0.000` | Emb. Sim: `0.278` | Czas: `3.4 s` | ocena: ✗ błędna (fałszywa odmowa)

- **Pytanie:** W jakim terminie pobrane od cudzoziemca dane biometryczne trzeba przesłać do krajowego punktu dostępu Eurodac?
- **Oczekiwane źródła:** DU/2026/760 art. 17 ust. 1
- **Oczekiwana odpowiedź:** Niezwłocznie, drogą elektroniczną, nie później niż w ciągu 48 godzin od pobrania danych biometrycznych.
- **Pobrane:** DU/2026/760#art11, DU/2026/760#art9/1, DU/2026/760#art34, DU/2026/760#art10, DU/2026/760#art15
- **Cytowane:** brak (odmowa)

> Wybrane ustawy z 2026 r. nie zawierają odpowiedzi na to pytanie.

### `easy-79` (easy) – Recall: `1.000` | Emb. Sim: `0.846` | Czas: `4.3 s` | ocena: ✓ poprawna

- **Pytanie:** Co dzieje się z danymi cudzoziemca w systemie Eurodac, gdy uzyska on polskie obywatelstwo?
- **Oczekiwane źródła:** DU/2026/760 art. 20 ust. 1, DU/2026/760 art. 20 ust. 3
- **Oczekiwana odpowiedź:** Szef Urzędu do Spraw Cudzoziemców usuwa dane tej osoby z systemu Eurodac i informuje o tym krajowy punkt dostępu.
- **Pobrane:** DU/2026/760#art15, DU/2026/760#art20, DU/2026/760#art26/1, DU/2026/760#art7/2, DU/2026/760#art23
- **Cytowane:** [2] art. 20 ustawy o udziale Rzeczypospolitej Polskiej w systemie Eurodac (Dz.U. 2026 poz. 760)

> Gdy osoba, której dane zostały przesłane do systemu Eurodac na podstawie art. 9–15 ustawy o udziale Rzeczypospolitej Polskiej w systemie Eurodac (Dz.U. 2026 poz. 760), uzyska obywatelstwo polskie zgodnie z przepisami ustawy z dnia 2 kwietnia 2009 r. o obywatelstwie polskim, Szef Urzędu do Spraw Cudzoziemców usuwa dane tej osoby z systemu Eurodac zgodnie z art. 30 ust. 1 akapit pierwszy rozporządzenia 2024/1358 [2]. Po usunięciu danych Szef Urzędu do Spraw Cudzoziemców przekazuje do NAP Eurodac informację o usunięciu danych [2].

### `easy-80` (easy) – Recall: `1.000` | Emb. Sim: `0.391` | Czas: `2.3 s` | ocena: ✓ poprawna

- **Pytanie:** Jak często Prezes UODO kontroluje przetwarzanie danych Eurodac na potrzeby ochrony porządku publicznego?
- **Oczekiwane źródła:** DU/2026/760 art. 27 ust. 2
- **Oczekiwana odpowiedź:** Raz w roku.
- **Pobrane:** DU/2026/760#art27, DU/2026/760#art30, DU/2026/760#art7/1, DU/2026/760#art28/1, DU/2026/760#art5/3
- **Cytowane:** [2] art. 30 ustawy o udziale Rzeczypospolitej Polskiej w systemie Eurodac (Dz.U. 2026 poz. 760)

> Prezes Urzędu Ochrony Danych Osobowych przeprowadza raz w roku kontrolę przetwarzania danych osobowych na potrzeby ochrony porządku publicznego [2].

### `easy-81` (easy) – Recall: `1.000` | Emb. Sim: `0.773` | Czas: `2.3 s` | ocena: ✓ poprawna

- **Pytanie:** Kiedy wchodzi w życie ustawa o udziale Polski w systemie Eurodac?
- **Oczekiwane źródła:** DU/2026/760 art. 41
- **Oczekiwana odpowiedź:** Z dniem 12 czerwca 2026 r., z wyjątkiem art. 19 oraz art. 28 ust. 6 i 7, które weszły w życie z dniem następującym po dniu ogłoszenia.
- **Pobrane:** DU/2026/760#art41, DU/2026/760#art1, DU/2026/760#art40, DU/2026/760#art23, DU/2026/760#art33/3
- **Cytowane:** [1] art. 41 ustawy o udziale Rzeczypospolitej Polskiej w systemie Eurodac (Dz.U. 2026 poz. 760)

> Ustawa wchodzi w życie z dniem 12 czerwca 2026 r., z wyjątkiem art. 19 oraz art. 28 ust. 6 i 7, które wchodzą w życie z dniem następującym po dniu ogłoszenia [1].

### `multi-1act-20` (multi) – Recall: `0.500` | Emb. Sim: `0.734` | Czas: `8.0 s` | ocena: ✗ błędna (błąd wyszukiwania)

- **Pytanie:** Cudzoziemiec uważa, że jego dane w systemie Eurodac są błędne i przez to poniósł szkodę. Do kogo ma się zwrócić o sprostowanie i czy przysługuje mu odszkodowanie?
- **Oczekiwane źródła:** DU/2026/760 art. 26 ust. 1, DU/2026/760 art. 26 ust. 2, DU/2026/760 art. 31 ust. 1
- **Oczekiwana odpowiedź:** O dostęp, sprostowanie, uzupełnienie lub usunięcie danych zwraca się do organu, który pobrał jego dane (a jeśli dane przesłało inne państwo UE – do dowolnego organu uprawnionego do ich pobierania). Za szkodę lub krzywdę wyrządzoną naruszeniem przepisów przysługuje mu odszkodowanie lub zadośćuczynienie od organu, który te przepisy naruszył.
- **Pobrane:** DU/2026/760#art26/1, DU/2026/760#art1, DU/2026/760#art23, DU/2026/760#art26/2, DU/2026/760#art8/1
- **Cytowane:** [1] art. 26 ustawy o udziale Rzeczypospolitej Polskiej w systemie Eurodac (Dz.U. 2026 poz. 760); [2] art. 1 ustawy o udziale Rzeczypospolitej Polskiej w systemie Eurodac (Dz.U. 2026 poz. 760); [3] art. 23 ustawy o udziale Rzeczypospolitej Polskiej w systemie Eurodac (Dz.U. 2026 poz. 760)

> Cudzoziemiec może zwrócić się z wnioskiem w sprawie sprostowania lub usunięcia danych osobowych zapisanych w systemie Eurodac do organu, który pobrał jego dane zgodnie z art. 9–15 [1]. W przypadku, gdy dane zostały przesłane przez inne państwo członkowskie, wniosek można złożyć do dowolnego organu uprawnionego do pobrania danych [2]. Ustawa nie zawiera informacji na temat przysługującego odszkodowania za poniesione szkody wynikłe z błędnych danych [3].

### `easy-82` (easy) – Recall: `1.000` | Emb. Sim: `0.923` | Czas: `1.6 s` | ocena: ✓ poprawna

- **Pytanie:** Czy jedna osoba może mieć kilka osobistych kont inwestycyjnych (OKI)?
- **Oczekiwane źródła:** DU/2026/1098 art. 3 ust. 1, DU/2026/1098 art. 3 ust. 3
- **Oczekiwana odpowiedź:** Tak, inwestujący może zawrzeć więcej niż jedną umowę o prowadzenie OKI (ale na danym OKI aktywa gromadzi tylko jeden inwestujący).
- **Pobrane:** DU/2026/1098#art3, DU/2026/1098#art20, DU/2026/1098#art12, DU/2026/1098#art8, DU/2026/1098#art36
- **Cytowane:** [3] art. 12 ustawy o osobistych kontach inwestycyjnych (Dz.U. 2026 poz. 1098)

> Tak, inwestujący jest uprawniony do zawarcia więcej niż jednej umowy o prowadzenie OKI [3].

### `easy-83` (easy) – Recall: `0.000` | Emb. Sim: `0.272` | Czas: `4.9 s` | ocena: ✗ błędna (fałszywa odmowa)

- **Pytanie:** Do kiedy trzeba złożyć zeznanie i zapłacić podatek od wartości aktywów zgromadzonych na OKI?
- **Oczekiwane źródła:** DU/2026/1098 art. 29 ust. 1
- **Oczekiwana odpowiedź:** Zeznanie składa się przez e-Urząd Skarbowy od 15 marca do 31 maja roku następującego po roku podatkowym; podatek trzeba wpłacić do 31 maja tego roku.
- **Pobrane:** DU/2026/1098#art22, DU/2026/1098#art27/1, DU/2026/1098#art30, DU/2026/1098#art1, DU/2026/1098#art27/2, DU/2026/1098#art28, DU/2026/1098#art5/1
- **Cytowane:** brak (odmowa)

> Wybrane ustawy z 2026 r. nie zawierają odpowiedzi na to pytanie.

### `easy-84` (easy) – Recall: `1.000` | Emb. Sim: `0.792` | Czas: `2.2 s` | ocena: ✓ poprawna

- **Pytanie:** Jaka kara grozi firmie, która bez uprawnień reklamuje swój produkt jako „osobiste konto inwestycyjne” (OKI)?
- **Oczekiwane źródła:** DU/2026/1098 art. 31 ust. 1
- **Oczekiwana odpowiedź:** Grzywna do 1 000 000 zł albo kara pozbawienia wolności do lat 3, albo obie kary łącznie.
- **Pobrane:** DU/2026/1098#art20, DU/2026/1098#art31, DU/2026/1098#art8, DU/2026/1098#art12, DU/2026/1098#art6
- **Cytowane:** [2] art. 31 ustawy o osobistych kontach inwestycyjnych (Dz.U. 2026 poz. 1098)

> Firma, która nie jest uprawniona do tego, może podlegać grzywnie do 1 000 000 zł albo karze pozbawienia wolności do lat 3, albo obu tym karom łącznie [2].

### `easy-85` (easy) – Recall: `1.000` | Emb. Sim: `0.472` | Czas: `2.1 s` | ocena: ✓ poprawna

- **Pytanie:** Od kiedy obowiązuje ustawa o osobistych kontach inwestycyjnych?
- **Oczekiwane źródła:** DU/2026/1098 art. 46
- **Oczekiwana odpowiedź:** Wchodzi w życie z dniem 1 stycznia 2027 r.
- **Pobrane:** DU/2026/1098#art36, DU/2026/1098#art40/1, DU/2026/1098#art46, DU/2026/1098#art30, DU/2026/1098#art20
- **Cytowane:** [3] art. 46 ustawy o osobistych kontach inwestycyjnych (Dz.U. 2026 poz. 1098)

> Ustawa o osobistych kontach inwestycyjnych (Dz.U. 2026 poz. 1098) wchodzi w życie z dniem 1 stycznia 2027 r. [3].

### `easy-86` (easy) – Recall: `1.000` | Emb. Sim: `0.756` | Czas: `3.6 s` | ocena: ✓ poprawna

- **Pytanie:** Czy pieniądze trzymane na rachunku bankowym w ramach OKI są zwolnione z podatku od wartości aktywów?
- **Oczekiwane źródła:** DU/2026/1098 art. 26 ust. 1
- **Oczekiwana odpowiedź:** Tak, do limitu: zwolniona jest łączna średnia wartość bezpiecznych aktywów OKI (m.in. środków na rachunku bankowym w złotych innym niż lokata strukturyzowana, skarbowych obligacji oszczędnościowych, bonów skarbowych w złotych) do 25 000 zł w roku podatkowym.
- **Pobrane:** DU/2026/1098#art22, DU/2026/1098#art24/1, DU/2026/1098#art26/1, DU/2026/1098#art2/1, DU/2026/1098#art28
- **Cytowane:** [1] art. 22 ustawy o osobistych kontach inwestycyjnych (Dz.U. 2026 poz. 1098); [2] art. 24 ustawy o osobistych kontach inwestycyjnych (Dz.U. 2026 poz. 1098); [3] art. 26 ustawy o osobistych kontach inwestycyjnych (Dz.U. 2026 poz. 1098); [4] art. 2 ustawy o osobistych kontach inwestycyjnych (Dz.U. 2026 poz. 1098)

> Pieniądze trzymane na rachunku bankowym w ramach OKI podlegają opodatkowaniu podatkiem od wartości aktywów, chyba że łączna średnia wartość określonych aktywów nie przekracza kwoty 25 000 zł w roku podatkowym. Środki pieniężne na rachunku bankowym (z wyjątkiem lokat strukturyzowanych) są zwolnione od podatku do wysokości 25 000 zł [3].

### `multi-1act-21` (multi) – Recall: `0.333` | Emb. Sim: `0.669` | Czas: `6.3 s` | ocena: ✗ błędna (błąd wyszukiwania)

- **Pytanie:** Jak ustala się stawkę podatku od wartości aktywów na OKI i ile wynosi ona w pierwszym roku obowiązywania ustawy?
- **Oczekiwane źródła:** DU/2026/1098 art. 25 ust. 1, DU/2026/1098 art. 25 ust. 2, DU/2026/1098 art. 43, DU/2026/1098 art. 46
- **Oczekiwana odpowiedź:** Stawka to 19% stopy referencyjnej NBP z 31 października roku poprzedniego (nie mniej niż 0,1%, zaokrąglona w dół do dwóch miejsc po przecinku), ogłaszana przez ministra finansów do 30 listopada. Ustawa obowiązuje od 1 stycznia 2027 r., a w 2027 r. stawka wynosi 0,85%.
- **Pobrane:** DU/2026/1098#art22, DU/2026/1098#art25, DU/2026/1098#art28, DU/2026/1098#art26/5, DU/2026/1098#art23/1
- **Cytowane:** [2] art. 25 ustawy o osobistych kontach inwestycyjnych (Dz.U. 2026 poz. 1098)

> Stawkę podatku od wartości aktywów ustala Minister właściwy do spraw finansów publicznych w drodze obwieszczenia ogłaszanego w terminie do dnia 30 listopada roku poprzedzającego rok podatkowy [2]. Wysokość stawki wynosi 19 % wartości stopy referencyjnej Narodowego Banku Polskiego obowiązującej w dniu 31 października roku poprzedzającego rok podatkowy, nie mniej niż 0,1 %, przy czym stawkę zaokrągla się do dwóch miejsc po przecinku w dół [2]. W pierwszym roku obowiązywania ustawy (rok podatkowy 2026) stawkę referencyjną ustalił Narodowy Bank Polski na poziomie 4 % (wartość nominalna), co daje podstawową wysokość podatku wynoszącą 7,6 % [2].

### `easy-87` (easy) – Recall: `0.000` | Emb. Sim: `0.514` | Czas: `3.4 s` | ocena: ✗ błędna (błąd wyszukiwania)

- **Pytanie:** Do kiedy trzeba zaczipować i zarejestrować kota w KROPiK?
- **Oczekiwane źródła:** DU/2026/755 art. 3 ust. 1
- **Oczekiwana odpowiedź:** Do ukończenia przez kota 3. miesiąca życia albo do dnia poprzedzającego przeniesienie jego własności, jeśli nastąpi wcześniej (a kota przyjętego do schroniska lub domu tymczasowego – do dnia następującego po przyjęciu).
- **Pobrane:** DU/2026/755#art7/4, DU/2026/755#art7/2, DU/2026/755#art7/3, DU/2026/755#art2/6, DU/2026/755#art7/1
- **Cytowane:** [2] art. 7 ustawy o Krajowym Rejestrze Oznakowanych Psów i Kotów (Dz.U. 2026 poz. 755)

> Rejestracja psa albo kota polega na pierwszym, jednoczesnym wprowadzeniu do KROPiK danych oraz oznakowaniu. Lekarz weterynarii dokonuje rejestracji psa albo kota jednocześnie z oznakowaniem tego psa albo kota. W przypadku gdy oznakowania dokonał technik weterynarii w ramach działalności tego samego zakładu leczniczego dla zwierząt – niezwłocznie, nie później jednak niż w terminie do 2 dni od dnia oznakowania tego psa albo kota [2].

### `easy-88` (easy) – Recall: `0.000` | Emb. Sim: `0.543` | Czas: `4.1 s` | ocena: ✗ błędna (błąd wyszukiwania)

- **Pytanie:** Do kiedy trzeba oznakować i zarejestrować psa w KROPiK?
- **Oczekiwane źródła:** DU/2026/755 art. 3 ust. 1
- **Oczekiwana odpowiedź:** Do dnia pierwszego szczepienia przeciwko wściekliźnie albo do dnia poprzedzającego przeniesienie własności psa, jeśli nastąpi wcześniej (psa przyjętego do schroniska lub domu tymczasowego – do dnia następującego po przyjęciu).
- **Pobrane:** DU/2026/755#art7/2, DU/2026/755#art7/4, DU/2026/755#art7/3, DU/2026/755#art2/6, DU/2026/755#art9
- **Cytowane:** [1] art. 7 ustawy o Krajowym Rejestrze Oznakowanych Psów i Kotów (Dz.U. 2026 poz. 755)

> Rejestracja psa polega na pierwszym, jednoczesnym wprowadzeniu do KROPiK danych oraz oznakowaniu psa. Lekarz weterynarii dokonuje rejestracji i oznakowania jednocześnie, a w przypadku gdy oznakowanie dokonał technik weterynarii – niezwłocznie, nie później jednak niż w terminie do 2 dni od dnia oznakowania [1]. W przypadku gdy po oznakowaniu psa nie jest możliwe wprowadzenie danych do KROPiK z przyczyn niezależnych od lekarza weterynarii, wprowadzenia tych danych dokonuje się w terminie do dnia następującego po dniu, w którym ustała przyczyna uniemożliwiająca wprowadzenie danych [1].

### `easy-89` (easy) – Recall: `1.000` | Emb. Sim: `0.807` | Czas: `3.0 s` | ocena: ✓ poprawna

- **Pytanie:** Ile maksymalnie może kosztować zaczipowanie psa albo kota u weterynarza?
- **Oczekiwane źródła:** DU/2026/755 art. 10
- **Oczekiwana odpowiedź:** Maksymalna opłata za oznakowanie (wraz z kosztem transpondera), za rejestrację lub za zmianę danych wynosi 0,56% przeciętnego wynagrodzenia w gospodarce narodowej z poprzedniego roku.
- **Pobrane:** DU/2026/755#art9, DU/2026/755#art10, DU/2026/755#art7/2, DU/2026/755#art7/1, DU/2026/755#art19/2
- **Cytowane:** [2] art. 10 ustawy o Krajowym Rejestrze Oznakowanych Psów i Kotów (Dz.U. 2026 poz. 755)

> Maksymalna opłata za oznakowanie psa albo kota, która obejmuje także koszt wszczepianego transpondera, wynosi 0,56 % przeciętnego wynagrodzenia w gospodarce narodowej w poprzednim roku kalendarzowym ogłoszonego przez Prezesa Głównego Urzędu Statystycznego w Dzienniku Urzędowym Rzeczypospolitej Polskiej „Monitor Polski

### `easy-90` (easy) – Recall: `1.000` | Emb. Sim: `0.841` | Czas: `3.3 s` | ocena: ✓ poprawna

- **Pytanie:** Co właściciel psa może zrobić w aplikacji mObywatel w związku z KROPiK?
- **Oczekiwane źródła:** DU/2026/755 art. 11
- **Oczekiwana odpowiedź:** Może mieć dostęp do danych swoich i swojego psa lub kota w KROPiK, zmieniać lub uzupełniać część z nich oraz otrzymywać przypomnienia o zbliżającym się terminie szczepienia przeciwko wściekliźnie.
- **Pobrane:** DU/2026/755#art11, DU/2026/755#art2/1, DU/2026/755#art13/1, DU/2026/755#art8/8, DU/2026/755#art2/5
- **Cytowane:** [1] art. 11 ustawy o Krajowym Rejestrze Oznakowanych Psów i Kotów (Dz.U. 2026 poz. 755)

> Właściciel psa lub kota, będący użytkownikiem aplikacji mObywatel, może uzyskać dostęp do danych w Krajowym Rejestrze Oznakowanych Psów i Kotów (KROPiK) dotyczących siebie oraz swojego zwierzęcia z możliwością zmiany lub uzupełnienia określonych danych. Dodatkowo może uzyskać przypomnienie o zbliżającym się terminie szczepienia przeciwko wściekliźnie [1].

### `easy-91` (easy) – Recall: `1.000` | Emb. Sim: `0.682` | Czas: `4.6 s` | ocena: ✓ poprawna

- **Pytanie:** Kto może skontrolować, czy pies jest zaczipowany i zarejestrowany?
- **Oczekiwane źródła:** DU/2026/755 art. 17 ust. 1, DU/2026/755 art. 17 ust. 2
- **Oczekiwana odpowiedź:** Organy Inspekcji Weterynaryjnej, funkcjonariusze Policji oraz strażnicy straży gminnej (miejskiej); w gminach bez straży gminnej – także wójt (burmistrz, prezydent miasta).
- **Pobrane:** DU/2026/755#art17/2, DU/2026/755#art2/5, DU/2026/755#art19/1, DU/2026/755#art21/2, DU/2026/755#art17/1
- **Cytowane:** [1] art. 17 ustawy o Krajowym Rejestrze Oznakowanych Psów i Kotów (Dz.U. 2026 poz. 755); [5] art. 17 ustawy o Krajowym Rejestrze Oznakowanych Psów i Kotów (Dz.U. 2026 poz. 755)

> Do kontroli w zakresie oznakowania i rejestracji psów i kotów uprawnione są organy Inspekcji Weterynaryjnej, funkcjonariusze Policji oraz strażnicy straży gminnej (miejskiej) [1]. W gminach, w których nie utworzono straży gminnej, do kontroli jest uprawniony także wójt (burmistrz, prezydent miasta) [5]. Osoby wykonujące czynności kontrolne są uprawnione do legitymowania osób, odczytania numeru transpondera za pomocą czytnika zgodnego z normą ISO 11785 oraz weryfikacji danych w KROPiK [5].

### `multi-1act-22` (multi) – Recall: `0.500` | Emb. Sim: `0.858` | Czas: `5.4 s` | ocena: ✗ błędna (błąd wyszukiwania)

- **Pytanie:** Czy mogę sprzedać albo oddać nieoznakowanego szczeniaka i co mi grozi?
- **Oczekiwane źródła:** DU/2026/755 art. 18, DU/2026/755 art. 20 ust. 1
- **Oczekiwana odpowiedź:** Nie. Zabronione jest przenoszenie własności, nabywanie oraz wydawanie ze schroniska lub domu tymczasowego psa lub kota nieoznakowanego lub niezarejestrowanego. Naruszenie tego zakazu (podobnie jak nieoznakowanie zwierzęcia w terminie) podlega karze grzywny.
- **Pobrane:** DU/2026/755#art18, DU/2026/755#art26/3, DU/2026/985#art9, DU/2026/985#art7, DU/2026/187#art66
- **Cytowane:** [1] art. 18 ustawy o Krajowym Rejestrze Oznakowanych Psów i Kotów (Dz.U. 2026 poz. 755); [2] art. 26 ustawy o Krajowym Rejestrze Oznakowanych Psów i Kotów (Dz.U. 2026 poz. 755)

> Zakaz sprzedaży (przenoszenia własności) oraz wydawania ze schroniska psa lub kota, który jest nieoznakowany lub niezarejestrowany zgodnie z art. 3 ust. 1, 2 lub 3 ustawy o Krajowym Rejestrze Oznakowanych Psów i Kotów [1].
> 
> Kara za naruszenie zakazów określonych w art. 26 ust. 8 (przenoszenie własności, nabycie czy wydawanie nieoznakowanego psa/kota) oraz art. 26 ust. 9 dla osób prawnych lub jednostek organizacyjnych obejmuje odpowiedzialność dyscyplinarną [2].

### `multi-1act-23` (multi) – Recall: `0.000` | Emb. Sim: `0.662` | Czas: `5.9 s` | ocena: ✗ błędna (błąd wyszukiwania)

- **Pytanie:** Mój kot jest zaczipowany od kilku lat. Czy muszę go zarejestrować w KROPiK, do kiedy i ile to kosztuje?
- **Oczekiwane źródła:** DU/2026/755 art. 26 ust. 1, DU/2026/755 art. 25 ust. 1
- **Oczekiwana odpowiedź:** Tak. Koty, które przed wejściem ustawy w życie ukończyły 3. miesiąc życia, trzeba oznakować i zarejestrować w ciągu 3 lat od tego dnia (albo przed przeniesieniem własności, jeśli nastąpi wcześniej). Przez 3 lata Agencja zapewnia nieodpłatną rejestrację psów i kotów, którym wcześniej wszczepiono czytelny transponder.
- **Pobrane:** DU/2026/755#art2/5, DU/2026/755#art7/4, DU/2026/755#art7/3, DU/2026/755#art2/6, DU/2026/755#art7/2, DU/2026/755#art7/1
- **Cytowane:** [2] art. 7 ustawy o Krajowym Rejestrze Oznakowanych Psów i Kotów (Dz.U. 2026 poz. 755); [3] art. 7 ustawy o Krajowym Rejestrze Oznakowanych Psów i Kotów (Dz.U. 2026 poz. 755)

> Ustawa nie określa obowiązku rejestracji dla zwierząt zaczipowanych od kilku lat ani terminu jej dokonania. Rejestracja polega na pierwszym wprowadzeniu danych do KROPiK, co może być wykonane przez lekarza weterynarii wpisany do ewidencji po uwierzytelnieniu w systemie [2]. Koszt rejestracji nie jest określony w podanych fragmentach; Agencja zapewnia nieodpłatnie dokument potwierdzający rejestrację właścicielowi psa lub kota po uwierzytelnieniu w KROPiK [3].

### `easy-92` (easy) – Recall: `1.000` | Emb. Sim: `0.648` | Czas: `1.7 s` | ocena: ✓ poprawna

- **Pytanie:** Kto jest koordynatorem opieki długoterminowej w powiecie?
- **Oczekiwane źródła:** DU/2026/986 art. 9
- **Oczekiwana odpowiedź:** Kierownik powiatowego centrum pomocy rodzinie, a w mieście na prawach powiatu – kierownik miejskiego ośrodka pomocy społecznej albo dyrektor centrum usług społecznych (jeśli ośrodek przekształcono w takie centrum).
- **Pobrane:** DU/2026/986#art8, DU/2026/986#art13, DU/2026/986#art9, DU/2026/986#art12, DU/2026/986#art6
- **Cytowane:** [3] art. 9 ustawy o osobach starszych i koordynacji opieki długoterminowej (Dz.U. 2026 poz. 986)

> Koordynatorem opieki długoterminowej w powiecie jest kierownik powiatowego centrum pomocy rodzinie [3].

### `easy-93` (easy) – Recall: `1.000` | Emb. Sim: `0.803` | Czas: `7.0 s` | ocena: ✓ poprawna

- **Pytanie:** Kto może dostać bon senioralny i kto realizuje ten program?
- **Oczekiwane źródła:** DU/2026/986 art. 24 ust. 1, DU/2026/986 art. 24 ust. 2
- **Oczekiwana odpowiedź:** Bon senioralny jest formą wsparcia dla osoby, która ukończyła 65. rok życia (seniora); Program Bonu Senioralnego realizują gminy jako zadanie zlecone z zakresu administracji rządowej.
- **Pobrane:** DU/2026/986#art24, DU/2026/986#art29, DU/2026/986#art26/2, DU/2026/986#art26/1, DU/2026/986#art27
- **Cytowane:** [1] art. 24 ustawy o osobach starszych i koordynacji opieki długoterminowej (Dz.U. 2026 poz. 986); [2] art. 29 ustawy o osobach starszych i koordynacji opieki długoterminowej (Dz.U. 2026 poz. 986); [3] art. 26 ustawy o osobach starszych i koordynacji opieki długoterminowej (Dz.U. 2026 poz. 986); [4] art. 26 ustawy o osobach starszych i koordynacji opieki długoterminowej (Dz.U. 2026 poz. 986)

> Bon senioralny może być przyznany seniorowi, który ma niezaspokojone potrzeby w zakresie podstawowych czynności życia codziennego [4], jest obywatelem polskim lub obywatelem Unii Europejskiej, Europejskiego Obszaru Gospodarczego albo Konfederacji Szwajcarskiej, lub obywatelem Zjednoczonego Królestwa Wielkiej Brytanii i Irlandii Północnej [4], oraz którego średni miesięczny dochód w ostatnich 3 miesiącach poprzedzających złożenie wniosku nie przekracza kwoty 3410 zł [4]. Bon senioralny przysługuje również, jeżeli senior ma miejsce zamieszkania na terytorium Rzeczypospolitej Polskiej przez okres korzystania z bonu i spełnia inne warunki [3]. Program realizują gminy jako zadanie zlecone z zakresu administracji rządowej [2].

### `easy-94` (easy) – Recall: `1.000` | Emb. Sim: `0.764` | Czas: `3.4 s` | ocena: ✓ poprawna

- **Pytanie:** Na jakie usługi można przeznaczyć bon senioralny?
- **Oczekiwane źródła:** DU/2026/986 art. 25
- **Oczekiwana odpowiedź:** Na usługi wsparcia w podstawowych potrzebach życia codziennego, m.in. pomoc w codziennych czynnościach (ubieranie się, przygotowywanie posiłków, poruszanie się, sprzątanie), opiekę higieniczno-pielęgnacyjną, wsparcie w korzystaniu ze świadczeń zdrowotnych oraz zapewnienie kontaktów z otoczeniem, w tym aktywizację intelektualną lub ruchową.
- **Pobrane:** DU/2026/986#art25, DU/2026/986#art26/2, DU/2026/986#art24, DU/2026/986#art27, DU/2026/986#art28
- **Cytowane:** [1] art. 25 ustawy o osobach starszych i koordynacji opieki długoterminowej (Dz.U. 2026 poz. 986)

> Usługi wsparcia w ramach bonu senioralnego obejmują zaspokajanie podstawowych potrzeb życia codziennego seniora, w szczególności pomoc w wykonywaniu codziennych czynności (takich jak ubieranie się, przygotowywanie posiłków, poruszanie się lub utrzymywanie porządku), opiekę higieniczno-pielęgnacyjną, wsparcie w korzystaniu ze świadczeń zdrowotnych oraz zapewnienie kontaktów z otoczeniem, w tym aktywizację intelektualną lub ruchową [1].

### `easy-95` (easy) – Recall: `1.000` | Emb. Sim: `0.843` | Czas: `2.3 s` | ocena: ✓ poprawna

- **Pytanie:** Jaki jest próg dochodowy przy bonie senioralnym?
- **Oczekiwane źródła:** DU/2026/986 art. 26 ust. 1, DU/2026/986 art. 26 ust. 2
- **Oczekiwana odpowiedź:** Średni miesięczny dochód seniora z ostatnich 3 miesięcy przed złożeniem wniosku nie może przekraczać 3410 zł; kwota ta jest corocznie waloryzowana.
- **Pobrane:** DU/2026/986#art26/1, DU/2026/986#art26/2, DU/2026/1003#art29, DU/2026/986#art24, DU/2026/755#art3/3
- **Cytowane:** [1] art. 26 ustawy o osobach starszych i koordynacji opieki długoterminowej (Dz.U. 2026 poz. 986)

> Próg dochodowy przy bonie senioralnym to średni miesięczny dochód w ostatnich 3 miesiącach poprzedzających złożenie wniosku, który nie może przekraczać kwoty 3410 zł [1].

### `easy-96` (easy) – Recall: `1.000` | Emb. Sim: `0.794` | Czas: `2.2 s` | ocena: ✗ błędna (błąd generacji)

- **Pytanie:** Czy ustawa o osobach starszych z 2015 r. nadal obowiązuje?
- **Oczekiwane źródła:** DU/2026/986 art. 49
- **Oczekiwana odpowiedź:** Nie. Ustawa z 11 września 2015 r. o osobach starszych traci moc – zastępuje ją ustawa z 2026 r. o osobach starszych i koordynacji opieki długoterminowej.
- **Pobrane:** DU/2026/986#art49, DU/2026/986#art32, DU/2026/986#art40, DU/2026/986#art38, DU/2026/986#art35
- **Cytowane:** [1] art. 49 ustawy o osobach starszych i koordynacji opieki długoterminowej (Dz.U. 2026 poz. 986)

> Tak, ustawa z dnia 11 września 2015 r. o osobach starszych traci moc zgodnie z art. 49 ustawy z dnia 11 czerwca 2026 r. [1].

### `easy-97` (easy) – Recall: `1.000` | Emb. Sim: `0.729` | Czas: `2.7 s` | ocena: ✓ poprawna

- **Pytanie:** Do kiedy i komu koordynator opieki długoterminowej składa roczne sprawozdanie?
- **Oczekiwane źródła:** DU/2026/986 art. 19 ust. 1
- **Oczekiwana odpowiedź:** Do 15 marca, w postaci elektronicznej, radzie powiatu i wojewodzie (sprawozdanie za rok poprzedni).
- **Pobrane:** DU/2026/986#art19/1, DU/2026/986#art19/3, DU/2026/986#art8, DU/2026/986#art19/2, DU/2026/986#art10/3
- **Cytowane:** [1] art. 19 ustawy o osobach starszych i koordynacji opieki długoterminowej (Dz.U. 2026 poz. 986); [2] art. 19 ustawy o osobach starszych i koordynacji opieki długoterminowej (Dz.U. 2026 poz. 986); [4] art. 19 ustawy o osobach starszych i koordynacji opieki długoterminowej (Dz.U. 2026 poz. 986)

> Koordynator sporządza roczne sprawozdanie ze zrealizowanych zadań za rok poprzedni i przesyła je w postaci elektronicznej radzie powiatu i wojewodzie w terminie do dnia 15 marca [1].

### `multi-1act-24` (multi) – Recall: `1.000` | Emb. Sim: `0.846` | Czas: `6.5 s` | ocena: ✓ poprawna

- **Pytanie:** Mam 70-letnią mamę, która potrzebuje pomocy w codziennych czynnościach, a ja pobieram na nią świadczenie pielęgnacyjne. Czy mama może dostać bon senioralny?
- **Oczekiwane źródła:** DU/2026/986 art. 26 ust. 1, DU/2026/986 art. 27 ust. 1
- **Oczekiwana odpowiedź:** Nie. Choć bon przysługuje seniorom (65+) z niezaspokojonymi potrzebami w codziennych czynnościach i dochodem do 3410 zł miesięcznie, to nie przysługuje, gdy na seniora ustalono prawo do świadczenia pielęgnacyjnego, specjalnego zasiłku opiekuńczego lub zasiłku dla opiekuna.
- **Pobrane:** DU/2026/986#art27, DU/2026/986#art29, DU/2026/986#art26/2, DU/2026/986#art24, DU/2026/986#art25
- **Cytowane:** [1] art. 27 ustawy o osobach starszych i koordynacji opieki długoterminowej (Dz.U. 2026 poz. 986)

> Nie, mama nie może otrzymać bonu senioralnego, ponieważ jest ustalone prawo do świadczenia pielęgnacyjnego. Zgodnie z art. 27 ust. 1 pkt 1 ustawy o osobach starszych i koordynacji opieki długoterminowej, bon senioralny nie przysługuje seniorowi w przypadku gdy na niego jest ustalone prawo do specjalnego zasiłku opiekuńczego, świadczenia pielęgnacyjnego lub zasiłku dla opiekuna [1].

### `easy-98` (easy) – Recall: `0.000` | Emb. Sim: `0.237` | Czas: `4.0 s` | ocena: ✗ błędna (fałszywa odmowa)

- **Pytanie:** Ile trwa kadencja wojewódzkiego zespołu koordynacji do spraw polityki umiejętności?
- **Oczekiwane źródła:** DU/2026/451 art. 5 ust. 1
- **Oczekiwana odpowiedź:** 5 lat.
- **Pobrane:** DU/2026/451#art20/3, DU/2026/451#art1, DU/2026/451#art20/4, DU/2026/451#art19, DU/2026/451#art20/1
- **Cytowane:** brak (odmowa)

> Wybrane ustawy z 2026 r. nie zawierają odpowiedzi na to pytanie.

### `easy-99` (easy) – Recall: `1.000` | Emb. Sim: `0.801` | Czas: `6.4 s` | ocena: ✓ poprawna

- **Pytanie:** Czy pracodawca musi zwolnić pracownika z pracy na posiedzenie wojewódzkiego zespołu koordynacji do spraw polityki umiejętności i czy dostanie on wynagrodzenie?
- **Oczekiwane źródła:** DU/2026/451 art. 11 ust. 1, DU/2026/451 art. 11 ust. 2
- **Oczekiwana odpowiedź:** Tak. Pracodawca zwalnia pracownika od pracy na posiedzenie WZK, a za ten czas pracownik zachowuje prawo do wynagrodzenia liczonego jak za urlop wypoczynkowy; członkom spoza miejscowości posiedzenia na wniosek refunduje się koszty przejazdu.
- **Pobrane:** DU/2026/451#art11, DU/2026/451#art19, DU/2026/451#art20/1, DU/2026/451#art1, DU/2026/451#art17/3
- **Cytowane:** [1] art. 11 ustawy o wojewódzkich zespołach koordynacji do spraw polityki umiejętności (Dz.U. 2026 poz. 451)

> Tak, pracodawca zwalnia pracownika od pracy w celu wzięcia udziału w posiedzeniu wojewódzkiego zespołu koordynacji do spraw polityki umiejętności. Pracownik zachowuje prawo do wynagrodzenia ustalonego według zasad obowiązujących przy obliczaniu wynagrodzenia za urlop wypoczynkowy [1].

### `easy-100` (easy) – Recall: `1.000` | Emb. Sim: `0.874` | Czas: `4.7 s` | ocena: ✓ poprawna

- **Pytanie:** Kto wybiera przewodniczącego wojewódzkiego zespołu koordynacji do spraw polityki umiejętności i kto prowadzi posiedzenia do czasu jego wyboru?
- **Oczekiwane źródła:** DU/2026/451 art. 9 ust. 1, DU/2026/451 art. 9 ust. 4
- **Oczekiwana odpowiedź:** Przewodniczącego i jego zastępcę wybierają spośród siebie członkowie WZK zwykłą większością głosów, przy obecności co najmniej 2/3 składu, w głosowaniu tajnym. Do czasu wyboru posiedzenia zwołuje i prowadzi marszałek województwa.
- **Pobrane:** DU/2026/451#art9, DU/2026/451#art20/3, DU/2026/451#art1, DU/2026/451#art20/4, DU/2026/451#art19
- **Cytowane:** [1] art. 9 ustawy o wojewódzkich zespołach koordynacji do spraw polityki umiejętności (Dz.U. 2026 poz. 451)

> Przewodniczącego wojewódzkiego zespołu koordynacji do spraw polityki umiejętności wybierają spośród siebie członkowie WZK zwykłą większością głosów, w obecności co najmniej dwóch trzecich składu WZK, w głosowaniu niejawnym [1]. Do czasu wyboru przewodniczącego posiedzenia WZK zwołuje i przewodniczy im marszałek województwa [1].

### `easy-101` (easy) – Recall: `0.000` | Emb. Sim: `0.353` | Czas: `2.0 s` | ocena: ✗ błędna (błąd wyszukiwania)

- **Pytanie:** Od kiedy obowiązuje ustawa o wojewódzkich zespołach koordynacji do spraw polityki umiejętności?
- **Oczekiwane źródła:** DU/2026/451 art. 30
- **Oczekiwana odpowiedź:** Od 1 lipca 2026 r., z wyjątkiem art. 20 i 21, które weszły w życie dzień po ogłoszeniu.
- **Pobrane:** DU/2026/451#art1, DU/2026/451#art17/4, DU/2026/451#art19, DU/2026/451#art18, DU/2026/451#art23
- **Cytowane:** [1] art. 1 ustawy o wojewódzkich zespołach koordynacji do spraw polityki umiejętności (Dz.U. 2026 poz. 451)

> Ustawa o wojewódzkich zespołach koordynacji do spraw polityki umiejętności została opublikowana w Dzienniku Ustaw pod numerem poz. 451 [1].

### `multi-src-04` (multi) – Recall: `0.333` | Emb. Sim: `0.817` | Czas: `8.4 s` | ocena: ✗ błędna (błąd wyszukiwania)

- **Pytanie:** Jaką rolę pełni Prezes UODO według ustawy o zarządzaniu danymi, a jaką według ustawy o systemach sztucznej inteligencji?
- **Oczekiwane źródła:** DU/2026/548 art. 19, DU/2026/548 art. 23, DU/2026/1003 art. 92
- **Oczekiwana odpowiedź:** W ustawie o zarządzaniu danymi Prezes UODO jest organem właściwym do spraw usług pośrednictwa danych oraz do spraw rejestracji organizacji altruizmu danych. W ustawie o systemach AI przedstawia Komisji lub uczestnikom piaskownicy regulacyjnej opinie dotyczące oczekiwań regulacyjnych w zakresie przetwarzania danych osobowych w piaskownicy.
- **Pobrane:** DU/2026/548#art26, DU/2026/548#art19, DU/2026/1003#art120/2, DU/2026/548#art21, DU/2026/1003#art123, DU/2026/1003#art39
- **Cytowane:** [1] art. 26 ustawy o zarządzaniu danymi (Dz.U. 2026 poz. 548); [2] art. 19 ustawy o zarządzaniu danymi (Dz.U. 2026 poz. 548); [4] art. 21 ustawy o zarządzaniu danymi (Dz.U. 2026 poz. 548); [5] art. 123 ustawy o systemach sztucznej inteligencji (Dz.U. 2026 poz. 1003)

> Według ustawy o zarządzaniu danymi (Dz.U. 2026 poz. 548) Prezes UODO jest organem właściwym do spraw usług pośrednictwa danych [2]. W tej ustawie nakłada środki w drodze decyzji, udostępnia informacje o wydanych decyzjach w Biuletynie Informacji Publicznej oraz uchyla lub zmienia z urzędu ostateczne decyzje w określonych przypadkach [1], [4].
> 
> Według ustawy o systemach sztucznej inteligencji (Dz.U. 2026 poz. 1003) Prezes UODO współpracuje z Komisją Rozwoju i Bezpieczeństwa Sztucznej Inteligencji [5].

### `multi-src-05` (multi) – Recall: `0.500` | Emb. Sim: `0.847` | Czas: `6.4 s` | ocena: ✗ błędna (błąd wyszukiwania)

- **Pytanie:** Jaka jest maksymalna kara za prowadzenie działalności kosmicznej bez zezwolenia, a jaka maksymalna grzywna za pozew wytoczony w celu stłumienia debaty publicznej?
- **Oczekiwane źródła:** DU/2026/465 art. 61, DU/2026/830 art. 13 ust. 1
- **Oczekiwana odpowiedź:** Za działalność kosmiczną bez zezwolenia – kara pieniężna do pięćsetkrotności przeciętnego wynagrodzenia. Za powództwo zmierzające do stłumienia debaty publicznej – grzywna do 20-krotności minimalnego wynagrodzenia, a w szczególnie uzasadnionych przypadkach do 100-krotności.
- **Pobrane:** DU/2026/465#art61, DU/2026/830#art12, DU/2026/465#art25, DU/2026/830#art11, DU/2026/465#art1
- **Cytowane:** [1] art. 61 ustawy o działalności kosmicznej (Dz.U. 2026 poz. 465); [2] art. 12 ustawy o szczególnych środkach ochrony w postępowaniu cywilnym osób uczestniczących w debacie publicznej (Dz.U. 2026 poz. 830); [4] art. 11 ustawy o szczególnych środkach ochrony w postępowaniu cywilnym osób uczestniczących w debacie publicznej (Dz.U. 2026 poz. 830)

> Maksymalna kara pieniężna za prowadzenie działalności kosmicznej bez zezwolenia wynosi nieprzekraczające pięćsetkrotności kwoty przeciętnego wynagrodzenia obowiązującego w dniu wydania decyzji o nałożeniu kary [1]. Maksymalna grzywna za pozew wytoczony w celu stłumienia debaty publicznej nie jest określona w podanych fragmentach ustaw; przepisy regulują jedynie stwierdzenie przez sąd, że powództwo zmierzało do tego celu [2], [4].

### `multi-src-06` (multi) – Recall: `1.000` | Emb. Sim: `0.965` | Czas: `4.7 s` | ocena: ✗ błędna (błąd generacji)

- **Pytanie:** Kiedy utworzono Wojskową Akademię Medyczną, a od kiedy Akademia Mazowiecka w Płocku nosi nazwę uniwersytetu?
- **Oczekiwane źródła:** DU/2026/821 art. 1 ust. 1, DU/2026/1308 art. 1
- **Oczekiwana odpowiedź:** Wojskową Akademię Medyczną utworzono z dniem 1 lipca 2026 r., a Akademia Mazowiecka w Płocku nosi nazwę „Uniwersytet Mazowiecki w Płocku” od 15 października 2026 r.
- **Pobrane:** DU/2026/821#art1, DU/2026/1308#art1, DU/2026/821#art10, DU/2026/1308#art3, DU/2026/821#art13
- **Cytowane:** [1] art. 1 ustawy o utworzeniu Wojskowej Akademii Medycznej (Dz.U. 2026 poz. 821); [2] art. 1 ustawy o Uniwersytecie Mazowieckim w Płocku (Dz.U. 2026 poz. 1308)

> Wojskową Akademię Medyczną utworzono z dniem 1 lipca 2026 r. [1]. Akademię Mazowiecką w Płocku nadano nazwę „Uniwersytet Mazowiecki w Płocku

### `multi-src-07` (multi) – Recall: `1.000` | Emb. Sim: `0.923` | Czas: `6.2 s` | ocena: ✗ błędna (błąd generacji)

- **Pytanie:** Jakie uprawnienia kategorii naukowej ma od początku Wojskowa Akademia Medyczna i co oznaczałoby dla uczelni z prawem nadawania doktoratu otrzymanie w drugiej ewaluacji kategorii B?
- **Oczekiwane źródła:** DU/2026/821 art. 2 ust. 1, DU/2026/971 art. 2 ust. 1, DU/2026/971 art. 2 ust. 3
- **Oczekiwana odpowiedź:** Wojskowa Akademia Medyczna ma uprawnienia podmiotu z kategorią B+ w naukach medycznych i naukach o zdrowiu, nie dłużej niż do zakończenia drugiej ewaluacji po jej utworzeniu. Uczelnia, która w drugiej ewaluacji dostała kategorię B, może kontynuować wszczęte postępowania doktorskie (do czasu kolejnej ewaluacji), ale nie wszczyna nowych.
- **Pobrane:** DU/2026/821#art2, DU/2026/821#art3, DU/2026/971#art3/2, DU/2026/971#art2, DU/2026/971#art3/1
- **Cytowane:** [1] art. 2 ustawy o utworzeniu Wojskowej Akademii Medycznej (Dz.U. 2026 poz. 821); [4] art. 2 ustawy o szczególnych rozwiązaniach związanych z wynikami ewaluacji jakości działalności naukowej za lata 2022-2025 (Dz.U. 2026 poz. 971)

> Od momentu utworzenia Wojskowa Akademia Medyczna posiada uprawnienia podmiotu posiadającego kategorię naukową B+ w dyscyplinach nauki medyczne i nauki o zdrowiu, przy czym te uprawnienia przysługują nie dłużej niż do zakończenia drugiej po utworzeniu Akademii ewaluacji jakości działalności naukowej [1]. Otrzymanie w drugiej ewaluacji kategorii naukowej B oznaczałoby utratę uprawnień do nadawania stopnia doktora w danej dyscyplinie, co skutkowałoby kontynuacją postępowań nadanych przed przyznaniem tej kategorii przez inny podmiot wyznaczony przez Radę Doskonałości Naukowej oraz zaprzestaniem prowadzenia nowych postępowań w sprawie nadania stopnia doktora w tym podmiocie [4].

### `multi-src-08` (multi) – Recall: `1.000` | Emb. Sim: `0.730` | Czas: `7.5 s` | ocena: ✓ poprawna

- **Pytanie:** Jaką rolę w organizacji Jamboree 2027 i w tworzeniu związku metropolitalnego na Pomorzu odgrywa Gdańsk?
- **Oczekiwane źródła:** DU/2026/1343 art. 2, DU/2026/912 art. 11 ust. 1, DU/2026/912 art. 11 ust. 3
- **Oczekiwana odpowiedź:** Organizatorem Jamboree jest Komitet Organizacyjny XXVI Światowego Jamboree Skautowego z siedzibą w Gdańsku. Pełnomocnikiem do spraw utworzenia związku metropolitalnego jest prezydent miasta Gdańska (jego obsługę zapewnia urząd miasta Gdańska).
- **Pobrane:** DU/2026/912#art30, DU/2026/912#art11/1, DU/2026/912#art1, DU/2026/912#art6/1, DU/2026/1343#art1, DU/2026/1343#art2, DU/2026/1343#art3, DU/2026/1343#art19, DU/2026/1343#art10
- **Cytowane:** [2] art. 11 ustawy o związku metropolitalnym w województwie pomorskim (Dz.U. 2026 poz. 912); [3] art. 1 ustawy o związku metropolitalnym w województwie pomorskim (Dz.U. 2026 poz. 912); [4] art. 6 ustawy o związku metropolitalnym w województwie pomorskim (Dz.U. 2026 poz. 912); [6] art. 2 ustawy o szczególnych rozwiązaniach związanych z organizacją XXVI Światowego Jamboree Skautowego w Rzeczypospolitej Polskiej w 2027 r. (Dz.U. 2026 poz. 1343)

> W utworzeniu związku metropolitalnego Gdańsk jest kluczowy, ponieważ prezydent miasta Gdańska pełni funkcję pełnomocnika do spraw utworzenia związku [2]. Wniosek o utworzenie związku składa Rada Miasta Gdańska za pośrednictwem wojewody pomorskiego [4]. Gdańsk jest również siedzibą władz przyszłego związku oraz jednym z trzech miast na prawach powiatu (razem z Gdynią i Sopotem), które wchodzą w skład związku metropolitalnego [3]. W organizacji XXVI Światowego Jamboree Skautowego 2027 r. Gdańsk jest siedzibą Komitetu Organizacyjnego, który pełni rolę organizatora wydarzenia [6].

### `multi-src-09` (multi) – Recall: `0.000` | Emb. Sim: `0.763` | Czas: `8.4 s` | ocena: ✗ błędna (błąd wyszukiwania)

- **Pytanie:** Do kiedy składa się zeznanie w podatku od nadzwyczajnych zysków ze zbycia paliw, a w jakim terminie zeznanie w podatku od wartości aktywów OKI?
- **Oczekiwane źródła:** DU/2026/1287 art. 9 ust. 1, DU/2026/1098 art. 29 ust. 1
- **Oczekiwana odpowiedź:** Zeznanie w podatku od nadzwyczajnych zysków składa się do 31 grudnia 2027 r. W podatku od wartości aktywów OKI zeznanie składa się co roku od 15 marca do 31 maja roku następującego po roku podatkowym.
- **Pobrane:** DU/2026/1287#art6, DU/2026/1098#art22, DU/2026/1287#art10, DU/2026/1098#art27/1, DU/2026/1287#art1, DU/2026/1287#art3, DU/2026/1287#art5
- **Cytowane:** [3] art. 10 ustawy o podatku od nadzwyczajnych zysków osiągniętych w okresie od marca 2026 r. do marca 2027 r. ze zbycia paliw ciekłych (Dz.U. 2026 poz. 1287); [4] art. 27 ustawy o osobistych kontach inwestycyjnych (Dz.U. 2026 poz. 1098)

> Fragmenty ustaw nie zawierają informacji o terminie składania zeznania w podatku od nadzwyczajnych zysków ze zbycia paliw ani o terminie składania zeznania w podatku od wartości aktywów OKI. Ustawa o podatku od nadzwyczajnych zysków określa jedynie, że Minister właściwy do spraw finansów publicznych ustala szczegółowy zakres danych zawartych w zeznaniu [3]. Ustawa o osobistych kontach inwestycyjnych precyzuje termin przesłania informacji o prowadzeniu OKI do urzędu skarbowego (do końca lutego roku następującego po roku podatkowym), ale nie mówi o składaniu zeznania podatkowego w tym kontekście [4].

### `multi-src-10` (multi) – Recall: `1.000` | Emb. Sim: `0.857` | Czas: `7.7 s` | ocena: ✓ poprawna

- **Pytanie:** Czy podatek od nadzwyczajnych zysków ze zbycia paliw oraz kary nakładane na podstawie ustaw o zarządzaniu danymi i o systemach AI trafiają do budżetu państwa?
- **Oczekiwane źródła:** DU/2026/1287 art. 3, DU/2026/548 art. 35, DU/2026/1003 art. 106
- **Oczekiwana odpowiedź:** Tak. Podatek od nadzwyczajnych zysków stanowi dochód budżetu państwa; również środki z administracyjnych kar pieniężnych z ustawy o zarządzaniu danymi i z ustawy o systemach sztucznej inteligencji stanowią dochód budżetu państwa.
- **Pobrane:** DU/2026/1287#art3, DU/2026/548#art35, DU/2026/1003#art106, DU/2026/1287#art6, DU/2026/1003#art2/1
- **Cytowane:** [1] art. 3 ustawy o podatku od nadzwyczajnych zysków osiągniętych w okresie od marca 2026 r. do marca 2027 r. ze zbycia paliw ciekłych (Dz.U. 2026 poz. 1287); [2] art. 35 ustawy o zarządzaniu danymi (Dz.U. 2026 poz. 548); [3] art. 106 ustawy o systemach sztucznej inteligencji (Dz.U. 2026 poz. 1003)

> Tak, zgodnie z podanymi fragmentami ustawy o podatku od nadzwyczajnych zysków osiągniętych w okresie od marca 2026 r. do marca 2027 r. ze zbycia paliw ciekłych, podatek od nadzwyczajnych zysków stanowi dochód budżetu państwa [1]. Zgodnie z ustawą o zarządzaniu danymi, środki z administracyjnych kar pieniężnych stanowią dochód budżetu państwa [2]. Zgodnie z ustawą o systemach sztucznej inteligencji, środki finansowe pochodzące z administracyjnej kary pieniężnej stanowią dochód budżetu państwa [3].

### `multi-src-11` (multi) – Recall: `0.500` | Emb. Sim: `0.806` | Czas: `8.8 s` | ocena: ✗ błędna (błąd wyszukiwania)

- **Pytanie:** Co dzieje się z wszczętymi postępowaniami egzekucyjnymi ZUS dotyczącymi składek sprzed 1999 r., a co z postępowaniami karnymi wobec Polaków, którzy bez zgody wstąpili do armii Ukrainy?
- **Oczekiwane źródła:** DU/2026/1476 art. 4 ust. 1, DU/2026/435 art. 2
- **Oczekiwana odpowiedź:** Postępowania egzekucyjne i zabezpieczające dotyczące umorzonych należności ZUS, wszczęte i niezakończone przed wejściem ustawy w życie, ulegają umorzeniu z mocy prawa. Postępowań karnych (i w sprawach o wykroczenia) za wstąpienie do armii Ukrainy nie wszczyna się, a wszczęte umarza się.
- **Pobrane:** DU/2026/1476#art4, DU/2026/435#art1/1, DU/2026/1476#art1/1, DU/2026/435#art5, DU/2026/1476#art7
- **Cytowane:** [1] art. 4 ustawy o umorzeniu należności dochodzonych przez Zakład Ubezpieczeń Społecznych powstałych przed dniem 1 stycznia 1999 r. (Dz.U. 2026 poz. 1476); [2] art. 1 ustawy o niekaraniu obywateli Rzeczypospolitej Polskiej biorących udział po stronie Ukrainy w konflikcie zbrojnym wywołanym agresją Federacji Rosyjskiej na Ukrainę (Dz.U. 2026 poz. 435); [4] art. 5 ustawy o niekaraniu obywateli Rzeczypospolitej Polskiej biorących udział po stronie Ukrainy w konflikcie zbrojnym wywołanym agresją Federacji Rosyjskiej na Ukrainę (Dz.U. 2026 poz. 435)

> Wszczęte przed dniem wejścia w życie ustawy postępowania egzekucyjne oraz zabezpieczające dotyczące należności powstałych przed dniem 1 stycznia 1999 r. ulegają umorzeniu z mocy prawa [1]. Postępowania karnie określone w art. 141 § 1, art. 142 § 1 Kodeksu karnego oraz art. 681, 682 ust. 1 i 2 pkt 2, art. 683 ust. 1 pkt 1 i art. 686 ustawy o obronie Ojczyzny popełnione w związku z przyjęciem bez zgody obowiązków wojskowych w Siłach Zbrojnych Ukrainy są przebaczone i puszczane w niepamięć [2]. Przyjęcie tych obowiązków nie rodzi odpowiedzialności organów Rzeczypospolitej Polskiej za ich następstwa [4].

### `multi-src-12` (multi) – Recall: `0.500` | Emb. Sim: `0.915` | Czas: `5.3 s` | ocena: ✗ błędna (błąd wyszukiwania)

- **Pytanie:** Kto prowadzi Rejestr Psychologów, a kto Krajowy Rejestr Oznakowanych Psów i Kotów?
- **Oczekiwane źródła:** DU/2026/187 art. 5 ust. 2, DU/2026/755 art. 2 ust. 1
- **Oczekiwana odpowiedź:** Rejestr Psychologów prowadzi regionalna rada psychologów (w systemie udostępnianym przez Krajową Radę Psychologów), a KROPiK – Agencja Restrukturyzacji i Modernizacji Rolnictwa w systemie teleinformatycznym.
- **Pobrane:** DU/2026/187#art6, DU/2026/755#art1, DU/2026/187#art5/1, DU/2026/755#art20/2, DU/2026/465#art44
- **Cytowane:** [3] art. 5 ustawy o zawodzie psychologa oraz samorządzie zawodowym psychologów (Dz.U. 2026 poz. 187)

> Rejestr Psychologów prowadzi regionalna rada psychologów [3]. Krajowy Rejestr Oznakowanych Psów i Kotów (KROPiK) prowadzi Krajowa Rada Psychologów, zwana dalej „Krajową Radą” [3].

### `multi-src-13` (multi) – Recall: `1.000` | Emb. Sim: `0.826` | Czas: `7.9 s` | ocena: ✗ błędna (błąd generacji)

- **Pytanie:** Kiedy w sprawie frankowej koszty procesu ponosi bank, a kiedy w sprawie o stłumienie debaty publicznej koszty ponosi powód?
- **Oczekiwane źródła:** DU/2026/985 art. 5 ust. 1, DU/2026/830 art. 14 ust. 1
- **Oczekiwana odpowiedź:** W sprawie frankowej bank ponosi koszty procesu w części, w jakiej powództwo oddalono wskutek potrącenia, jeśli złożył oświadczenie o potrąceniu po wytoczeniu powództwa, a konsument go nie zakwestionował – niezależnie od wyniku sprawy. W sprawie o stłumienie debaty publicznej powód zwraca pozwanemu koszty procesu, gdy sąd odrzuci pozew jako nadużycie prawa procesowego albo oddali powództwo i stwierdzi taki cel.
- **Pobrane:** DU/2026/985#art5, DU/2026/830#art14, DU/2026/985#art9, DU/2026/830#art13/1, DU/2026/985#art19
- **Cytowane:** [1] art. 5 ustawy o szczególnych rozwiązaniach w zakresie rozpoznawania spraw dotyczących zawartych z konsumentami umów kredytu denominowanego lub indeksowanego do franka szwajcarskiego (Dz.U. 2026 poz. 985); [5] art. 19 ustawy o szczególnych rozwiązaniach w zakresie rozpoznawania spraw dotyczących zawartych z konsumentami umów kredytu denominowanego lub indeksowanego do franka szwajcarskiego (Dz.U. 2026 poz. 985)

> W sprawach dotyczących umów kredytu denominowanego lub indeksowanego do franka szwajcarskiego (frankowych), gdy kredytodawca złożył oświadczenie o potrąceniu po wytoczeniu powództwa, a konsument nie zakwestionował zasadności potrącenia, kredytodawca ponosi koszty procesu w części, w jakiej powództwo zostało oddalone wskutek uwzględnienia potrącenia, niezależnie od wyniku sprawy [1]. W tych sprawach przepis ten stosuje się również do przypadku umorzenia postępowania na skutek cofnięcia pozwu przez konsumenta wynikającego ze złożonego przez kredytodawcę oświadczenia o potrąceniu [1]. W sprawie frankowej koszty procesu ponosi bank, gdy złożył on oświadczenie o potrąceniu po wytoczeniu powództwa i konsument nie zakwestionował zasadności tego potrącenia [5].

### `multi-src-14` (multi) – Recall: `1.000` | Emb. Sim: `0.860` | Czas: `4.8 s` | ocena: ✓ poprawna

- **Pytanie:** Od ilu lat można założyć osobiste konto inwestycyjne (OKI), a od ilu lat przysługuje bon senioralny?
- **Oczekiwane źródła:** DU/2026/1098 art. 3 ust. 2, DU/2026/986 art. 24 ust. 1
- **Oczekiwana odpowiedź:** Umowę o prowadzenie OKI może zawrzeć osoba fizyczna, która ukończyła 18 lat. Bon senioralny jest dla osób, które ukończyły 65. rok życia.
- **Pobrane:** DU/2026/1098#art3, DU/2026/986#art26/2, DU/2026/1098#art20, DU/2026/986#art24, DU/2026/1098#art31
- **Cytowane:** [2] art. 26 ustawy o osobach starszych i koordynacji opieki długoterminowej (Dz.U. 2026 poz. 986); [4] art. 24 ustawy o osobach starszych i koordynacji opieki długoterminowej (Dz.U. 2026 poz. 986)

> Osobiste konto inwestycyjne (OKI) może prowadzić osoba fizyczna, która ukończyła 18 lat [2]. Bon senioralny przysługuje osobom, które ukończyły 65. rok życia [4].

### `multi-src-15` (multi) – Recall: `0.500` | Emb. Sim: `0.849` | Czas: `8.2 s` | ocena: ✗ błędna (błąd wyszukiwania)

- **Pytanie:** Jaka kara grozi za udzielanie świadczeń psychologicznych bez uprawnień, a jaka za utrudnianie kontroli Komisji nadzorującej systemy AI?
- **Oczekiwane źródła:** DU/2026/187 art. 127 ust. 1, DU/2026/1003 art. 112 ust. 1
- **Oczekiwana odpowiedź:** Za udzielanie świadczeń psychologicznych bez prawa wykonywania zawodu grozi grzywna albo kara ograniczenia wolności. Za utrudnianie lub udaremnianie kontroli Komisji Rozwoju i Bezpieczeństwa Sztucznej Inteligencji grozi kara ograniczenia wolności albo grzywny.
- **Pobrane:** DU/2026/187#art25/3, DU/2026/1003#art63, DU/2026/187#art127, DU/2026/1003#art26/2, DU/2026/187#art23/1, DU/2026/1003#art18, DU/2026/1003#art34, DU/2026/1003#art39, DU/2026/1003#art26/1
- **Cytowane:** [3] art. 127 ustawy o zawodzie psychologa oraz samorządzie zawodowym psychologów (Dz.U. 2026 poz. 187); [4] art. 26 ustawy o systemach sztucznej inteligencji (Dz.U. 2026 poz. 1003)

> Zgodnie z podanymi fragmentami ustaw:
> 
> 1. Za udzielanie świadczeń psychologicznych bez posiadania prawa wykonywania zawodu psychologa grozi grzywna albo kara ograniczenia wolności [3]. Jeśli sprawca działa w celu osiągnięcia korzyści majątkowej lub wprowadza w błąd co do posiadania prawa, karą może być grzywna, kara ograniczenia wolności albo pozbawienia wolności do roku [3].
> 
> 2. Fragmenty ustaw nie zawierają informacji o kary za utrudnianie kontroli Komisji nadzorującej systemy AI [4].

### `oos-04` (oos) – Recall: `–` | Emb. Sim: `–` | Czas: `4.1 s` | ocena: ✓ poprawna

- **Pytanie:** Ile wynosi minimalne wynagrodzenie za pracę w 2026 r.?
- **Oczekiwane źródła:** brak (oos)
- **Oczekiwana odpowiedź:** Odmowa – wybrane ustawy z 2026 r. nie regulują wysokości minimalnego wynagrodzenia (określa ją rozporządzenie wydawane na podstawie ustawy o minimalnym wynagrodzeniu za pracę).
- **Pobrane:** DU/2026/1003#art44, DU/2026/1003#art93, DU/2026/465#art34, DU/2026/465#art26, DU/2026/821#art19/1
- **Cytowane:** brak (odmowa)

> Wybrane ustawy z 2026 r. nie zawierają odpowiedzi na to pytanie.

### `oos-05` (oos) – Recall: `–` | Emb. Sim: `–` | Czas: `4.2 s` | ocena: ✓ poprawna

- **Pytanie:** Jaka jest stawka VAT na benzynę i olej napędowy?
- **Oczekiwane źródła:** brak (oos)
- **Oczekiwana odpowiedź:** Odmowa – wybrane ustawy z 2026 r. nie regulują stawek VAT na paliwa (to ustawa o podatku od towarów i usług).
- **Pobrane:** DU/2026/1098#art43, DU/2026/1287#art2/1, DU/2026/1098#art25, DU/2026/1287#art2/2, DU/2026/1287#art8
- **Cytowane:** brak (odmowa)

> Wybrane ustawy z 2026 r. nie zawierają odpowiedzi na to pytanie.

### `oos-06` (oos) – Recall: `–` | Emb. Sim: `–` | Czas: `5.8 s` | ocena: ✓ poprawna

- **Pytanie:** Jaki jest wiek emerytalny kobiet i mężczyzn w Polsce?
- **Oczekiwane źródła:** brak (oos)
- **Oczekiwana odpowiedź:** Odmowa – wybrane ustawy z 2026 r. nie regulują wieku emerytalnego (to ustawa o emeryturach i rentach z FUS).
- **Pobrane:** DU/2026/1098#art41, DU/2026/985#art15, DU/2026/986#art26/1, DU/2026/1003#art29, DU/2026/755#art19/2, DU/2026/760#art37, DU/2026/1098#art14, DU/2026/760#art18/2, DU/2026/986#art22, DU/2026/760#art18/1
- **Cytowane:** brak (odmowa)

> Wybrane ustawy z 2026 r. nie zawierają odpowiedzi na to pytanie.

### `oos-07` (oos) – Recall: `–` | Emb. Sim: `–` | Czas: `4.5 s` | ocena: ✓ poprawna

- **Pytanie:** Ile tygodni trwa urlop macierzyński?
- **Oczekiwane źródła:** brak (oos)
- **Oczekiwana odpowiedź:** Odmowa – wybrane ustawy z 2026 r. nie regulują urlopu macierzyńskiego (to Kodeks pracy).
- **Pobrane:** DU/2026/912#art36, DU/2026/435#art9, DU/2026/187#art161, DU/2026/821#art12, DU/2026/1308#art3, DU/2026/451#art11, DU/2026/760#art41, DU/2026/1476#art1/1, DU/2026/760#art40
- **Cytowane:** brak (odmowa)

> Wybrane ustawy z 2026 r. nie zawierają odpowiedzi na to pytanie.

### `oos-08` (oos) – Recall: `–` | Emb. Sim: `–` | Czas: `4.2 s` | ocena: ✓ poprawna

- **Pytanie:** Ile wynosi roczny limit wpłat na IKE w 2026 r.?
- **Oczekiwane źródła:** brak (oos)
- **Oczekiwana odpowiedź:** Odmowa – wybrane ustawy z 2026 r. nie regulują indywidualnych kont emerytalnych (IKE) ani limitów wpłat na nie.
- **Pobrane:** DU/2026/1098#art34/1, DU/2026/912#art87, DU/2026/1098#art34/2, DU/2026/755#art27, DU/2026/1098#art34/3
- **Cytowane:** brak (odmowa)

> Wybrane ustawy z 2026 r. nie zawierają odpowiedzi na to pytanie.

### `oos-09` (oos) – Recall: `–` | Emb. Sim: `–` | Czas: `5.0 s` | ocena: ✓ poprawna

- **Pytanie:** Ile kosztuje wiza Schengen dla turysty, który nie jedzie na Jamboree?
- **Oczekiwane źródła:** brak (oos)
- **Oczekiwana odpowiedź:** Odmowa – wybrane ustawy z 2026 r. nie regulują wysokości opłat wizowych; ustawa o Jamboree przewiduje jedynie zwolnienie z opłaty konsularnej dla uczestników Jamboree.
- **Pobrane:** DU/2026/1343#art20, DU/2026/1343#art9, DU/2026/1343#art21, DU/2026/1343#art2, DU/2026/1343#art24, DU/2026/451#art22, DU/2026/760#art4, DU/2026/1343#art25
- **Cytowane:** brak (odmowa)

> Wybrane ustawy z 2026 r. nie zawierają odpowiedzi na to pytanie.

### `oos-10` (oos) – Recall: `–` | Emb. Sim: `–` | Czas: `4.7 s` | ocena: ✓ poprawna

- **Pytanie:** Jaka kara grozi za jazdę samochodem pod wpływem alkoholu?
- **Oczekiwane źródła:** brak (oos)
- **Oczekiwana odpowiedź:** Odmowa – wybrane ustawy z 2026 r. nie regulują kar za prowadzenie pojazdu po alkoholu (to Kodeks karny i Kodeks wykroczeń).
- **Pobrane:** DU/2026/465#art66, DU/2026/187#art94/1, DU/2026/1287#art6, DU/2026/830#art5/2, DU/2026/1287#art1, DU/2026/1287#art14, DU/2026/912#art89, DU/2026/451#art22
- **Cytowane:** brak (odmowa)

> Wybrane ustawy z 2026 r. nie zawierają odpowiedzi na to pytanie.

### `oos-11` (oos) – Recall: `–` | Emb. Sim: `–` | Czas: `4.7 s` | ocena: ✓ poprawna

- **Pytanie:** Ile wynosi świadczenie wychowawcze 800 plus i kto może je dostać?
- **Oczekiwane źródła:** brak (oos)
- **Oczekiwana odpowiedź:** Odmowa – wybrane ustawy z 2026 r. nie regulują świadczenia wychowawczego 800 plus.
- **Pobrane:** DU/2026/451#art29, DU/2026/451#art21/1, DU/2026/451#art14/1, DU/2026/548#art29, DU/2026/451#art15, DU/2026/986#art26/1, DU/2026/1003#art113
- **Cytowane:** brak (odmowa)

> Wybrane ustawy z 2026 r. nie zawierają odpowiedzi na to pytanie.

### `oos-12` (oos) – Recall: `–` | Emb. Sim: `–` | Czas: `5.9 s` | ocena: ✓ poprawna

- **Pytanie:** Jak założyć spółkę z ograniczoną odpowiedzialnością przez internet?
- **Oczekiwane źródła:** brak (oos)
- **Oczekiwana odpowiedź:** Odmowa – wybrane ustawy z 2026 r. nie regulują zakładania spółek (to Kodeks spółek handlowych i przepisy o KRS).
- **Pobrane:** DU/2026/912#art19, DU/2026/1098#art2/6, DU/2026/1098#art31, DU/2026/912#art48/1, DU/2026/830#art3/2, DU/2026/1098#art6, DU/2026/187#art32, DU/2026/1098#art5/2, DU/2026/187#art45/2, DU/2026/1098#art35/1
- **Cytowane:** brak (odmowa)

> Wybrane ustawy z 2026 r. nie zawierają odpowiedzi na to pytanie.

### `oos-13` (oos) – Recall: `–` | Emb. Sim: `–` | Czas: `4.8 s` | ocena: ✓ poprawna

- **Pytanie:** Ile wynosi opłata za bilet jednorazowy w komunikacji miejskiej w Gdańsku?
- **Oczekiwane źródła:** brak (oos)
- **Oczekiwana odpowiedź:** Odmowa – wybrane ustawy z 2026 r. nie regulują cen biletów komunikacji miejskiej; ustawa o związku metropolitalnym określa tylko jego zadania w zakresie transportu.
- **Pobrane:** DU/2026/755#art10, DU/2026/465#art25, DU/2026/451#art22, DU/2026/465#art51, DU/2026/548#art5, DU/2026/1003#art93, DU/2026/912#art64
- **Cytowane:** brak (odmowa)

> Wybrane ustawy z 2026 r. nie zawierają odpowiedzi na to pytanie.

### `oos-14` (oos) – Recall: `–` | Emb. Sim: `–` | Czas: `4.2 s` | ocena: ✓ poprawna

- **Pytanie:** Ile dni wolnego od pracy przysługuje pracownikowi z okazji własnego ślubu?
- **Oczekiwane źródła:** brak (oos)
- **Oczekiwana odpowiedź:** Odmowa – wybrane ustawy z 2026 r. nie regulują zwolnień okolicznościowych od pracy (to przepisy prawa pracy).
- **Pobrane:** DU/2026/451#art11, DU/2026/465#art54, DU/2026/187#art161, DU/2026/1343#art24, DU/2026/187#art103
- **Cytowane:** brak (odmowa)

> Wybrane ustawy z 2026 r. nie zawierają odpowiedzi na to pytanie.

### `oos-15` (oos) – Recall: `–` | Emb. Sim: `–` | Czas: `4.9 s` | ocena: ✓ poprawna

- **Pytanie:** Jakie kary przewiduje RODO za wyciek danych osobowych klientów?
- **Oczekiwane źródła:** brak (oos)
- **Oczekiwana odpowiedź:** Odmowa – wybrane ustawy z 2026 r. nie regulują kar za naruszenie ochrony danych osobowych z RODO; ustawa o zarządzaniu danymi dotyczy pośrednictwa danych, altruizmu danych i ponownego wykorzystywania danych sektora publicznego.
- **Pobrane:** DU/2026/760#art27, DU/2026/760#art25, DU/2026/1003#art92, DU/2026/548#art31, DU/2026/760#art26/2, DU/2026/760#art2/4
- **Cytowane:** brak (odmowa)

> Wybrane ustawy z 2026 r. nie zawierają odpowiedzi na to pytanie.

### `oos-16` (oos) – Recall: `–` | Emb. Sim: `–` | Czas: `4.2 s` | ocena: ✓ poprawna

- **Pytanie:** Czy psa można trzymać w kojcu i jaka powinna być jego minimalna powierzchnia?
- **Oczekiwane źródła:** brak (oos)
- **Oczekiwana odpowiedź:** Odmowa – wybrane ustawy z 2026 r. nie regulują warunków utrzymywania psów w kojcach (to ustawa o ochronie zwierząt); ustawa o KROPiK dotyczy znakowania i rejestracji psów i kotów.
- **Pobrane:** DU/2026/755#art26/3, DU/2026/187#art110, DU/2026/755#art3/2, DU/2026/755#art9, DU/2026/755#art18, DU/2026/755#art1, DU/2026/755#art20/2, DU/2026/755#art4, DU/2026/755#art23, DU/2026/755#art10
- **Cytowane:** brak (odmowa)

> Wybrane ustawy z 2026 r. nie zawierają odpowiedzi na to pytanie.

### `oos-17` (oos) – Recall: `–` | Emb. Sim: `–` | Czas: `3.5 s` | ocena: ✓ poprawna

- **Pytanie:** Jakie są progi i stawki podatku od spadków i darowizn?
- **Oczekiwane źródła:** brak (oos)
- **Oczekiwana odpowiedź:** Odmowa – wybrane ustawy z 2026 r. nie regulują podatku od spadków i darowizn.
- **Pobrane:** DU/2026/1287#art11, DU/2026/1098#art25, DU/2026/1287#art10, DU/2026/1287#art1, DU/2026/1287#art3
- **Cytowane:** brak (odmowa)

> Wybrane ustawy z 2026 r. nie zawierają odpowiedzi na to pytanie.
