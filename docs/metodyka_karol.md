# Metodyka rozwiązania — Zadanie projektowe nr 1: Modelowanie sygnałów elektrokardiograficznych

## 1. Cel projektu i sformułowanie problemu

Celem projektu jest opracowanie, przetestowanie oraz walidacja algorytmu rozwiązującego **zadanie odwrotne (identyfikację parametrów)** dla dynamicznego modelu generacji sygnału EKG (model McSharry'ego). Na podstawie dyskretnego wektora czasu $t$ oraz odpowiadających mu wartości sygnału EKG $z(t)$ należy wyestymować zestaw **19 nieznanych parametrów**:
* parametry globalne i linii bazowej: $f_h, f_r, A, z_0$,
* parametry pięciu załamków (P, Q, R, S, T): amplitudy $a_1, \dots, a_5$, szerokości $b_1, \dots, b_5$ oraz położenia kątowe $\vartheta_1, \dots, \vartheta_5$.

Realizacja projektu obejmuje trzy główne etapy badawcze:
1. Weryfikację poprawności estymacji na danych syntetycznych wygenerowanych z układu równań różniczkowych (1).
2. Analizę wrażliwości estymat na niepewność pomiarową (zaszumienie sygnału $z(t)$).
3. Ocenę przydatności modelu do odwzorowania rzeczywistych sygnałów EKG z publicznej bazy danych.

---

## 2. Analiza struktury matematycznej modelu

Kluczowym elementem metodyki jest wykorzystanie analitycznej struktury układu równań (1) w celu redukcji złożoności obliczeniowej i poprawy stabilności numerycznej optymalizacji.

### 2.1. Analityczne rozwiązanie podukładu fazowego
Pierwsze dwa równania układu opisują oscylator harmoniczny z warunkami początkowymi $x(0) = -1, y(0) = 0$. Dla stałej częstotliwości tętna $f_h$ posiadają one dokładne rozwiązanie analityczne:
$$x(t) = -\cos(2\pi f_h t), \qquad y(t) = -\sin(2\pi f_h t)$$
Dzięki temu kąt fazowy cyklu pracy serca $\phi(t) = \text{atan2}(y(t), x(t))$ można wyznaczać bezpośrednio, bez konieczności numerycznego całkowania równań na $x(t)$ i $y(t)$ w trakcie optymalizacji.

### 2.2. Podział parametrów na liniowe i nieliniowe
Po obustronnym scałkowaniu trzeciego równania układu (1) w granicach od $0$ do $t$ otrzymuje się postać:
$$z(t) = z_0 + A \underbrace{\int_0^t \sin(2\pi f_r \tau)\,d\tau}_{\Phi_0(t)} + \sum_{i=1}^{5} a_i \underbrace{\left( - \int_0^t \xi_i(\tau) e^{-\xi_i^2(\tau)/(2b_i^2)}\,d\tau \right)}_{\Phi_i(t)}$$
gdzie $\xi_i(\tau) = \phi(\tau) - \vartheta_i$. Z powyższej postaci wynika naturalny podział przestrzeni parametrów:
* **7 parametrów liniowych:** $z_0, A, a_1, \dots, a_5$ (występują wyłącznie jako współczynniki kombinacji liniowej funkcji bazowych).
* **12 parametrów nieliniowych:** $f_h, f_r, b_1, \dots, b_5, \vartheta_1, \dots, \vartheta_5$ (występują wewnątrz funkcji trygonometrycznych i wykładniczych).

---

## 3. Architektura algorytmu estymacji (podejście dwuetapowe)

Bezpośrednia optymalizacja w przestrzeni 19-wymiarowej jest silnie podatna na utknięcie w minimach lokalnych (zwłaszcza przez okresowość fazy i wrażliwość na błędy częstotliwości $f_h$). Z tego powodu zastosowano architekturę dwuetapową: **ekstrakcję wstępną (DSP)** połączoną ze **wspólną optymalizacją nieliniową (VarPro)**.

### Etap I: Wstępna izolacja parametrów metodami przetwarzania sygnałów (DSP)
Celem tego etapu jest wyznaczenie bliskiego optimum punktu startowego dla parametrów nieliniowych bezpośrednio z sygnału $z(t)$:

1. **Separacja linii bazowej (estymacja $f_r$):**
   * Ponieważ częstotliwość oddechu ($f_r \approx 0.1\text{--}0.4\text{ Hz}$) jest znacznie niższa od tętna ($f_h \approx 0.8\text{--}2.5\text{ Hz}$), sygnał $z(t)$ poddawany jest filtracji dolnoprzepustowej (np. filtr Butterwortha z częstotliwością odcięcia ok. $0.5\text{ Hz}$).
   * Otrzymany sygnał linii bazowej $z_{\text{base}}(t)$ analizuje się w dziedzinie częstotliwości (FFT) — dominujący pik widma wyznacza wstępną wartość $f_r$.
   * Odjęcie wektora $z_{\text{base}}(t)$ od $z(t)$ pozwala uzyskać wyizolowany sygnał pracy serca $z_{\text{heart}}(t) = z(t) - z_{\text{base}}(t)$.

2. **Estymacja tętna ($f_h$):**
   * Na sygnale $z_{\text{heart}}(t)$ przeprowadza się detekcję głównych maksimów (załamków R) lub analizę widmową / autokorelację.
   * Wstępne tętno wyznaczane jest jako odwrotność mediany odstępów czasowych między kolejnymi załamkami R:
     $$f_h \approx \frac{1}{\text{mediana}(t_{R,k+1} - t_{R,k})}$$

3. **Uśrednianie fazowe (redukcja szumu):**
   * Wykorzystując wstępne $f_h$, oś czasu $t$ jest transformowana do dziedziny fazy $\phi(t) \in [-\pi, \pi]$.
   * Wszystkie zarejestrowane cykle pracy serca zostają nałożone na siebie i uśrednione w przedziałach (koszykach) kątowych, co tworzy jeden uśredniony profil pojedynczego bicia serca $\bar{z}(\phi)$ o znacznie podwyższonym stosunku sygnału do szumu (SNR).

4. **Geometryczna inicjalizacja załamków P, Q, R, S, T ($\vartheta_i, b_i$):**
   * Z postaci całkowej modelu wynika, że pojedynczy załamek w $z(t)$ ma kształt zbliżony do dzwonu Gaussa o odchyleniu standardowym $b_i$.
   * Na uśrednionym profilu $\bar{z}(\phi)$ wyznacza się położenia kątowe $\vartheta_i$ pięciu lokalnych ekstremów (maksimów dla P, R, T oraz minimów dla Q, S).
   * Wstępne szerokości $b_i$ szacowane są na podstawie szerokości połówkowej piku ($\text{FWHM}_i$) z zależności dla krzywej Gaussa:
     $$b_i \approx \frac{\text{FWHM}_i}{2\sqrt{2\ln 2}} \approx \frac{\text{FWHM}_i}{2.355}$$

### Etap II: Wspólne dostrojenie — optymalizacja z Variable Projection (VarPro)
Wstępne estymaty DSP (szczególnie dla blisko położonych i częściowo nakładających się załamków Q, R, S) są obarczone błędami systematycznymi oraz ewentualnym dryfem fazy. Dlatego stanowią one wyłącznie punkt startowy dla globalnego dopasowania całego sygnału w dziedzinie czasu:

* **Pętla zewnętrzna (optymalizacja nieliniowa):** Minimalizuje błąd średniokwadratowy (sumę kwadratów residuów) względem **12 parametrów nieliniowych** ($f_h, f_r, b_1, \dots, b_5, \vartheta_1, \dots, \vartheta_5$) przy użyciu nieliniowej metody najmniejszych kwadratów z ograniczeniami fizycznymi (np. *Trust Region Reflective* lub *Levenberg-Marquardt* z więzami $f_h, f_r, b_i > 0$ oraz $\vartheta_i \in [-\pi, \pi]$).
* **Pętla wewnętrzna (regresja liniowa):** W każdej iteracji, dla bieżącego zestawu 12 parametrów nieliniowych, budowana jest macierz funkcji bazowych $\mathbf{M} = [1, \Phi_0, \Phi_1, \dots, \Phi_5]$ (poprzez szybkie całkowanie numeryczne po siatce czasowej), a optymalny wektor **7 parametrów liniowych** $\mathbf{c} = [z_0, A, a_1, \dots, a_5]^T$ wyznaczany jest dokładnie w jednym kroku za pomocą liniowej metody najmniejszych kwadratów ($\mathbf{M}\mathbf{c} \approx \mathbf{z}$).
* **Zalety podejścia:** Redukcja wymiarowości zadania nieliniowego z 19 do 12 zmiennych, eliminacja silnego sprzężenia między szerokością $b_i$ a wysokością załamka (proporcjonalną do $a_i b_i^2$) oraz precyzyjne rozdzielenie nakładających się składowych zespołu QRS.

---

## 4. Plan eksperymentów i walidacji

### 4.1. Weryfikacja na danych syntetycznych
1. Wygenerowanie sygnału odniesienia $z_{\text{ref}}(t)$ dla przykładowych parametrów zadanych w treści projektu poprzez numeryczne rozwiązanie pełnego układu ODE (1) z wysoką dokładnością (np. metoda Rungego-Kutty wysokiego rzędu).
2. Uruchomienie algorytmu estymacji wyłącznie na wektorach $(t, z_{\text{ref}})$.
3. Ocena jakości poprzez:
   * błędy względne i bezwzględne dla każdego z 19 wyestymowanych parametrów,
   * błędy rekonstrukcji przebiegu czasowego (RMSE, $R^2$, maksymalny błąd punktowy).

### 4.2. Analiza wpływu niepewności wartości $z(t)$ (badanie szumu)
1. Konstrukcja serii sygnałów zaszumionych:
   $$z_{\text{noisy}}(t) = z_{\text{ref}}(t) + \varepsilon(t), \qquad \varepsilon(t) \sim \mathcal{N}(0, \sigma^2)$$
   dla kilku rosnących poziomów odchylenia standardowego $\sigma$ (wyrażonych również w skali SNR w decybelach).
2. Przeprowadzenie powtórzeń (symulacja Monte Carlo dla każdego poziomu szumu) w celu wyznaczenia obciążenia (bias) oraz rozrzutu (odchylenia standardowego) estymat każdego parametru.
3. Identyfikacja parametrów najbardziej odpornych na szum (np. $f_h$, $\vartheta_3$) oraz najbardziej wrażliwych (np. małe amplitudy załamków $a_1, a_5$, parametry linii bazowej $A, f_r$).

### 4.3. Weryfikacja na rzeczywistych danych EKG
1. Pozyskanie krótkiego, stabilnego fragmentu rzeczywistego zapisu EKG (np. z bazy **PhysioNet — MIT-BIH Normal Sinus Rhythm Database** lub **PTB Diagnostic ECG Database**).
2. **Wstępne przygotowanie danych (preprocessing):**
   * Usunięcie ewentualnych zakłóceń sieciowych ($50/60\text{ Hz}$) oraz szumu wysokoczęstotliwościowego.
   * Wyrównanie fazy początkowej: przycięcie początku fragmentu tak, aby punkt $t = 0$ przypadał w przybliżeniu w połowie odstępu między dwoma załamkami R (co odpowiada warunkowi początkowemu modelu $x(0) = -1, y(0) = 0$ oraz położeniu załamka R w okolicach $\vartheta_3 \approx 0$).
3. Dopasowanie modelu za pomocą opracowanego algorytmu oraz krytyczna analiza wyników z uwzględnieniem ograniczeń modelu (1):
   * ocena wpływu naturalnej zmienności rytmu serca (**HRV** — niestałego $f_h$ w czasie) na narastanie błędu fazowego przy dłuższych fragmentach sygnału,
   * porównanie dopasowania dla krótkich odcinków (np. 1–3 cykle) względem odcinków dłuższych (np. 10–15 sekund),
   * ocena zdolności modelu do odwzorowania rzeczywistego, asymetrycznego kształtu załamków (np. załamka T) oraz niestacjonarnego dryfu linii bazowej.