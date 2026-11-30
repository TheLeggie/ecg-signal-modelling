function [od, dlugosc] = najrowniejszy_fragment(numer, ile_RR)
% funkcja szuka w pierwszych 5 minutach nagrania fragmentu, w którym
% ile_RR kolejnych odstępów R-R jest najbardziej równych.
% model ma stałe tętno fh, więc na nierównym rytmie nie trafi we wszystkie R
% (R jest bardzo wąski, więc różnica 20-30 ms to już duży błąd)

    if nargin < 2, ile_RR = 3; end

    [t, z] = wczytaj_mitdb(numer, 0, 300);
    tR = t(znajdz_R(z, 1 / (t(2) - t(1))));
    RR = diff(tR);

    % dla każdego miejsca: rozrzut (max - min) ile_RR kolejnych odstępów
    rozrzut = Inf(numel(RR) - ile_RR, 1);
    for i = 2:numel(RR) - ile_RR
        okno = RR(i : i + ile_RR - 1);
        rozrzut(i) = max(okno) - min(okno);
    end
    [~, i] = min(rozrzut);

    % fragment zaczyna się trochę przed R numer i-1 (przytnij_do_R i tak
    % obetnie go do 0.22 s przed R numer i) i kończy pół cyklu po ostatnim R
    od = tR(i - 1) - 0.3;
    dlugosc = tR(i + ile_RR) + 0.5*mean(RR) - od;

    fprintf('najrowniejszy fragment: od %.1f s, R-R = %s ms\n', od, mat2str(round(1000*RR(i : i + ile_RR - 1)')));
end