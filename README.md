# Modelowanie sygnałów EKG i estymacja parametrów

[![MATLAB](https://img.shields.io/badge/MATLAB-R2024b+-0076A8?logo=mathworks&logoColor=white)](#uruchomienie)
[![Python](https://img.shields.io/badge/Python-3.10+-3776AB?logo=python&logoColor=white)](#uruchomienie)
[![Dane](https://img.shields.io/badge/Dane-MIT--BIH%20Arrhythmia%20DB-2E7D32)](https://physionet.org/content/mitdb/1.0.0/)

Estymacja **19 parametrów** dynamicznego modelu sygnału EKG (McSharry i in., 2003) na danych syntetycznych oraz rzeczywistych nagraniach klinicznych z bazy **MIT-BIH Arrhythmia Database**.

> **Pełny raport z projektu:** [report.pdf](./report.pdf)  
> *Politechnika Warszawska, Wydział MiNI — Modelowanie Matematyczne (2026/2027)*  
> *Autorzy: Karol Wójcik, Julian Sowiński*

---

## O projekcie

Projekt rozwiązuje zadanie odwrotne dla układu trzech równań różniczkowych opisującego sygnał EKG jako sumę pięciu załamków (**P, Q, R, S, T**) i wahań linii bazowej wywołanych oddechem. Estymujemy łącznie **19 parametrów**: tętno $f_h$, częstotliwość oddechu $f_r$, amplitudę oddechu $A$, poziom początkowy $z_0$ oraz fazę $\vartheta_i$, amplitudę $a_i$ i szerokość $b_i$ każdego załamka.

### Co zaimplementowaliśmy

- **Redukcja wymiaru (19 → 12 parametrów):** Analityczne rozwiązanie równań fazy i całkowanie numeryczne (`cumtrapz`) rozdziela parametry na 12 nieliniowych i 7 liniowych, wyznaczanych dokładnie w każdym kroku metodą najmniejszych kwadratów (`M \ z`).
- **Automatyczny punkt startowy:** Wyznaczanie parametrów początkowych prosto z sygnału (detekcja załamków R, mediana odstępów R–R, FFT dla oddechu, uśrednianie cyklu i szerokość połówkowa FWHM).
- **Optymalizacja z ograniczeniami:** Skalowana metoda Neldera–Meada (`fminsearch` / `scipy.optimize.minimize`) oraz funkcją kary wymuszającą fizjologiczny kształt i kolejność załamków.
- **MATLAB + Python:** Główna implementacja w MATLAB-ie (`matlab/MM1/`) oraz w Pythonie (`src/`) z własnym parserem binarnego formatu **MIT-BIH 212** i równoległym przetwarzaniem nagrań.

---

## Najważniejsze wyniki

- **Dane syntetyczne (bez szumu):** odtworzenie wszystkich 19 parametrów z błędem względnym **$\le 0{,}17\%$**, $\text{RMSE} = 4{,}2 \cdot 10^{-8}\text{ mV}$, **$R^2 > 0{,}9999$**.
- **Odporność na szum (1–10%, 20 prób Monte Carlo):** parametry globalne ($f_h, f_r, A, z_0$), położenie załamka R i załamek T pozostają stabilne (błąd $f_h, f_r, \vartheta_5 < 1\%$ nawet przy 10% szumu); wąskie załamki Q i S wymagają ograniczeń fizjologicznych.
- **Rzeczywiste EKG (MIT-BIH: 100, 101, 103, 105, 115):**
  - równe rytmicznie fragmenty (4 uderzenia): **$R^2 = 0{,}935\text{–}0{,}985$**, $\text{RMSE} = 0{,}032\text{–}0{,}066\text{ mV}$,
  - 87 kolejnych fragmentów (pierwsze 60 s nagrań): mediana **$R^2 = 0{,}458\text{–}0{,}869$** (do **$0{,}969$**). Głównym ograniczeniem modelu jest założenie stałego tętna ($r = -0{,}66$ między $R^2$ a odchyleniem R–R).

| Dopasowanie do MIT-BIH 100 ($R^2 = 0{,}963$) | Zależność $R^2$ od zmienności rytmu R–R (87 fragmentów) |
| :---: | :---: |
| ![MIT-BIH 100](matlab/MM1/dopasowanie_mitdb100.png) | ![R2 vs RR std](matlab/MM1/R2_RRstd.png) |

---

## Struktura repozytorium

```text
ecg-signal-modelling/
├── report.pdf           # Pełny raport (metodyka, wyniki, wykresy, listingi)
├── matlab/MM1/          # Główna implementacja w MATLAB-ie + nagrania MIT-BIH (Dane/)
├── src/                 # Implementacja w Pythonie (NumPy, SciPy, Matplotlib) + pipeline wsadowy
├── results/             # Wyniki analizy 60-sekundowych nagrań dla 5 pacjentów
└── requirements.txt     # Zależności Pythona
```

---

## Uruchomienie

### MATLAB
W katalogu `matlab/MM1/`:
```matlab
main                      % Eksperyment 1: sygnał syntetyczny
eksperyment_szum          % Eksperyment 2: analiza szumu (1–10%)
dopasuj_nagranie('100')   % Eksperyment 3: dopasowanie do nagrania MIT-BIH 100
```

### Python
```bash
pip install -r requirements.txt
python src/main.py              # Test na sygnale syntetycznym i MIT-BIH 100
python src/patient_pipeline.py  # Analiza 60 s nagrań dla 5 pacjentów
```
