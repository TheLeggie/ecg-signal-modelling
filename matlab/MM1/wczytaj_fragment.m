function [t, z] = wczytaj_fragment(plik, przed_r, od_r)
% funkcja wczytuje prawdziwe EKG z csv (kolumny: czas, sygnał w mV)
% i przycina je tak, żeby zaczynało się przed_r sekund przed R numer od_r

    d = readmatrix(plik);
    [t, z] = przytnij_do_R(d(:, 1), d(:, 2), przed_r, od_r);
end
