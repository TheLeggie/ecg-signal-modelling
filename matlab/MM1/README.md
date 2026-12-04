# Projekt 1 – Modelowanie sygnałów EKG

Estymacja 19 parametrów modelu EKG (układ (1) z treści zadania):
`fminsearch` szuka 12 parametrów nieliniowych (fh, fr, b1..b5, θ1..θ5),
a 7 liniowych (z0, A, a1..a5) w każdym kroku liczy metoda najmniejszych kwadratów.

Uruchomienie: `main.m` (sekcje: Część 1 – sygnał testowy, Część 2 – MIT-BIH 100).

| Plik | Co robi |
| --- | --- |
| `main.m` | główny skrypt |
| `parametry_testowe.m` | parametry z treści zadania |
| `model_ekg.m` | prawa strona układu równań |
| `generuj_ekg.m` | sygnał z ode45 |
| `sprawdz_dokladnosc.m` | dokładność ode45 przy różnych tolerancjach |
| `dodaj_szum.m` | szum gaussowski |
| `znajdz_R.m` | detekcja załamków R |
| `szacuj_fh.m` | tętno z odstępów R–R (mediana) |
| `szacuj_fr.m` | oddech z widma FFT (0,05–0,5 Hz) |
| `usredniony_cykl.m` | uśrednianie uderzeń wokół R |
| `szacuj_zalamki.m` | położenia θ i szerokości b z uśrednionego cyklu (FWHM) |
| `punkt_startowy.m` | start dla 12 parametrów |
| `przebiegi.m` | macierz M = [1, Φ0, Φ1..Φ5] |
| `suma_kwadratow_bledow.m` | J = suma kwadratów różnic (+ MNK dla 7 parametrów) |
| `dopasuj.m` | fminsearch ze skalowaniem i restartami |
| `wczytaj_fragment.m` | wczytanie i przycięcie fragmentu prawdziwego EKG |
| `pokaz_wyniki.m` | tabela wyników, RMSE, R² |
| `rysuj_dopasowanie.m` | wykres dane/model i różnicy |
| `Dane/mitdb_100_fragment.csv` | 4 s nagrania 100 z MIT-BIH (kanał MLII) |
