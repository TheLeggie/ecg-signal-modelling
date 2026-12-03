clearvars; close all; clc;

osoby = [3, 5];
nagrania = {'103', '105'};
fragmenty = [8, 6];

for k = 1:2
    d = readtable(sprintf('../../results/osoba_%d/podsumowanie.csv', osoby(k)));
    d = d(d.fragment == fragmenty(k), :);
    [t, z] = wczytaj_mitdb(nagrania{k}, d.t_start_s, d.t_end_s - d.t_start_s);
    t = t - t(1);
    wynik.q = [d.fh, d.fr, d.b1, d.b2, d.b3, d.b4, d.b5, d.th1, d.th2, d.th3, d.th4, d.th5];
    wynik.c = [d.z0; d.A; d.a1; d.a2; d.a3; d.a4; d.a5];
    rysuj_dopasowanie(t, z, wynik, sprintf('MIT-BIH %s, fragment %d', nagrania{k}, fragmenty(k)), ...
        sprintf('dopasowanie_mitdb%s_fragment%d.png', nagrania{k}, fragmenty(k)));
end
