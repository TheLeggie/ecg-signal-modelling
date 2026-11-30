function wynik = dopasuj_nagranie(numer, od, dlugosc)
% funkcja bierze nagranie numer z MIT-BIH (pliki Dane/<numer>.dat i .hea)
% i dopasowuje model do jego krótkiego fragmentu.
%   dopasuj_nagranie('103')          - sama wybiera fragment z równym rytmem
%   dopasuj_nagranie('103', 60, 4)   - fragment od 60 s, długości 4 s

    if isnumeric(numer), numer = num2str(numer); end
    if nargin < 2
        [od, dlugosc] = najrowniejszy_fragment(numer);
    end

    [t, z] = wczytaj_mitdb(numer, od, dlugosc);

    % tak jak dla nagrania 100: start 0.22 s przed drugim R,
    % fr na sztywno 0.25 Hz (krótki fragment), więzy włączone
    [t, z] = przytnij_do_R(t, z, 0.22, 2);

    % model ma stałe tętno, więc warto widzieć, jak równe są odstępy R-R
    RR = diff(t(znajdz_R(z, 1 / (t(2) - t(1)))));
    fprintf('odstepy R-R w dopasowywanym fragmencie: %s ms\n', mat2str(round(1000*RR')));

    start = punkt_startowy(t, z, 0.25);
    wynik = dopasuj(t, z, start, 0.25, true);

    pokaz_wyniki(wynik, start, t, z);
    rysuj_dopasowanie(t, z, wynik, ['MIT-BIH ' numer], ['dopasowanie_mitdb' numer '.png']);
end