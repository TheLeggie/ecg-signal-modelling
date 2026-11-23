# Dodatkowe metody przetwarzania sygnałów (DSP) — wsparcie algorytmu estymacji EKG

Dokument stanowi uzupełnienie głównej metodyki estymacji 19 parametrów modelu McSharry'ego. Zebrane poniżej techniki (na podstawie przeglądu *Singh & Krishnan, BioMedical Engineering OnLine, 2023*) nie zastępują końcowej optymalizacji nieliniowej (VarPro / Levenberg-Marquardt), lecz **wzmacniają etap inicjalizacji DSP** oraz **diagnostykę** przy wysokim poziomie szumu i rzeczywistych sygnałach EKG (np. z bazy PhysioNet).

---

## 1. Algorytm Pan-Tompkinsa (*Pan-Tompkins Algorithm*)

* **Dziedzina:** Czasowa (*Time-domain*)
* **Jak działa:** Zamiast prostego szukania lokalnych maksimów, algorytm przepuszcza sygnał przez sekwencję operacji: filtrację pasmowoprzepustową (wycinającą pasmo zespołu QRS), różniczkowanie (wykrywanie najbardziej stromych zboczy), podniesienie do kwadratu (wszystkie wartości stają się dodatnie, a duży pik R zostaje mocno uwypuklony względem szumu) oraz całkowanie w ruchomym oknie.
* **W czym pomaga w naszym algorytmie:**
  * Zapewnia odporną na szum i dryf linii bazowej detekcję położeń pików R ($t_{R,k}$), gdy zwykłe progowanie zawodzi (np. gdy załamek T jest wyższy niż R przez falowanie linii bazowej).
  * Daje pewny punkt startowy dla tętna $f_h = 1 / \text{mediana}(t_{R,k+1} - t_{R,k})$ oraz bazę do segmentacji uderzeń.

---

## 2. Segmentacja R-centryczna i analiza odstępów R–R (*HRV / R–R intervals*)

* **Dziedzina:** Czasowa (*Time-domain*)
* **Jak działa:** Zamiast zawijać sygnał według sztywnego okresu $1/f_h$, tnie się nagranie na pojedyncze okna czasowe wycentrowane wokół każdego wykrytego piku R (np. $0.3\text{ s}$ przed pikiem i $0.5\text{ s}$ po piku), a następnie nakłada je na siebie i uśrednia. Równolegle wyznacza się średnią i wariancję odstępów między kolejnymi pikami R (miara zmienności rytmu serca — HRV).
* **W czym pomaga w naszym algorytmie:**
  * Na rzeczywistym EKG (gdzie tętno lekko pływa w czasie) zapobiega „rozmywaniu się” uśrednianego cyklu serca $\bar{z}(\phi)$, co pozwala znacznie dokładniej odczytać startowe położenia $\vartheta_i$ i szerokości $b_i$ załamków P, Q, R, S, T.
  * Wariancja odstępów R–R służy w raporcie jako ilościowy wskaźnik niestacjonarności tętna, wyjaśniający narastanie błędu fazowego w modelu ze stałym $f_h$.

---

## 3. Gęstość widmowa mocy — estymator Welcha (*Power Spectral Density, PSD*)

* **Dziedzina:** Częstotliwościowa (*Frequency-domain*)
* **Jak działa:** W przeciwieństwie do pojedynczej transformaty FFT liczonej dla całego nagrania naraz, metoda Welcha dzieli sygnał na nakładające się okna, liczy osobne widma mocy dla każdego z nich i na końcu je uśrednia.
* **W czym pomaga w naszym algorytmie:**
  * Znacząco spłaszcza losowe piki szumu w widmie częstotliwościowym, dzięki czemu dominujące częstotliwości (tętno $f_h$ oraz słabsza składowa oddechowa $f_r$) wyraźnie wystają ponad tło.
  * Zwiększa odporność etapu inicjalizacji $f_r$ i $f_h$ w eksperymentach z silnym zaszumieniem sygnału $z(t)$.

---

## 4. Dyskretna Transformata Falkowa (*Discrete Wavelet Transform, DWT*)

* **Dziedzina:** Czasowo-częstotliwościowa (*Joint Time-Frequency Domain*)
* **Jak działa:** Rozkłada sygnał na różne skale (od szybkich, drobnych drgań po wolne fale), zachowując informację o czasie wystąpienia każdego zdarzenia. Odszumianie polega na tzw. miękkim progowaniu (*soft thresholding*) drobnych współczynników szumu, przy jednoczesnym zachowaniu dużych współczynników odpowiadających ostrym załamkom.
* **W czym pomaga w naszym algorytmie:**
  * Usuwa szum wysokoczęstotliwościowy **bez rozmywania i spłaszczania ostrego zespołu QRS** (w przeciwieństwie do klasycznych filtrów dolnoprzepustowych).
  * Ułatwia wyznaczenie punktów startowych $\vartheta_i$ i $b_i$ przy dużym szumie pomiarowym.
  * *Uwaga implementacyjna:* Należy stosować odszumianie przez progowanie współczynników (a nie rekonstrukcję z jednej wybranej warstwy), a końcową optymalizację VarPro zawsze uruchamiać na oryginalnym sygnale $z(t)$, aby nie wprowadzać sztucznego obciążenia parametrów $a_i, b_i$.

---

## 5. Empiryczna Dekompozycja Modów (*Empirical Mode Decomposition, EMD*)

* **Dziedzina:** Dekompozycji (*Decomposition Domain*)
* **Jak działa:** Adaptacyjnie rozkłada sygnał na zbiór funkcji oscylacyjnych (IMF — *Intrinsic Mode Functions*) od najszybszych drgań (szum) po najwolniejsze fale (dryf linii bazowej i oddech), bez konieczności ręcznego narzucania częstotliwości odcięcia filtra.
* **W czym pomaga w naszym algorytmie:**
  * Stanowi adaptacyjną alternatywę dla filtra Butterwortha przy separacji linii bazowej $z_{\text{base}}(t)$ — najwolniejsze składowe IMF i residuum naturalnie izolują *baseline wander* ($f_r, A$), szczególnie na niestacjonarnych, rzeczywistych zapisach EKG.

---

## 6. Krótkoczasowa Transformata Fouriera (*Short-Time Fourier Transform, STFT*)

* **Dziedzina:** Czasowo-częstotliwościowa (*Joint Time-Frequency Domain*)
* **Jak działa:** Oblicza FFT w krótkim, przesuwanym oknie czasowym, tworząc spektrogram (mapę zmian widma częstotliwościowego w czasie).
* **W czym pomaga w naszym algorytmie:**
  * Pełni rolę narzędzia diagnostycznego przed uruchomieniem estymacji na rzeczywistym EKG (np. PhysioNet). Pozwala wizualnie sprawdzić, w którym fragmencie nagrania pasmo tętna $f_h$ i oddechu $f_r$ jest najbardziej stabilne (poziome linie na spektrogramie), co ułatwia dobór fragmentów testowych do oceny przydatności modelu (1).

---

## Podsumowanie — mapa zastosowań w potoku estymacji

| Etap algorytmu | Podstawowa metoda | Rozszerzenie (na szum / prawdziwe EKG) | Cel |
| :--- | :--- | :--- | :--- |
| Separacja linii bazowej ($f_r, A$) | Filtr Butterwortha + FFT | **EMD** + **Welch PSD** | Odporna izolacja oddechu bez ręcznego strojenia odcięcia |
| Detekcja tętna ($f_h$) | `find_peaks` | **Pan-Tompkins** + **Welch PSD** | Pewne wyznaczanie pików R przy dużym szumie i dryfie |
| Uśrednianie cyklu ($\vartheta_i, b_i$) | Zawijanie po fazie $\phi(t)$ | **Segmentacja R-centryczna** + **DWT** | Brak rozmycia przy zmiennym tętnie (HRV) i zachowanie ostrości QRS |
| Walidacja na prawdziwym EKG | RMSE / $R^2$ | **STFT** + **wariancja R–R (HRV)** | Diagnostyka stacjonarności tętna i uzasadnienie ograniczeń modelu |
