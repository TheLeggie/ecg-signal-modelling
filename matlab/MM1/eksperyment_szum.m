clearvars; close all; clc;

p = parametry_testowe();
fs = 250;
t = (0 : 1/fs : 30)';
z = generuj_ekg(p, t);

poziomy = [0.02, 0.05, 0.10];
L = 20;
nazwy = {'fh', 'fr', 'A', 'z0', 'a1', 'a2', 'a3', 'a4', 'a5', ...
         'b1', 'b2', 'b3', 'b4', 'b5', 'th1', 'th2', 'th3', 'th4', 'th5'}';
v = [p.fh, p.fr, p.A, p.z0, p.a, p.b, p.th];

rng(0);
for j = 1:numel(poziomy)
    w = zeros(L, 19);
    for l = 1:L
        zs = dodaj_szum(z, poziomy(j));
        start = punkt_startowy(t, zs, []);
        wynik = dopasuj(t, zs, start, [], false);
        q = wynik.q;
        c = wynik.c;
        w(l, :) = [q(1), q(2), c(2), c(1), c(3:7)', q(3:7), angle(exp(1i*q(8:12)))];
        if l == 1
            rysuj_dopasowanie(t, zs, wynik, sprintf('Sygnał testowy, szum %g%%', 100*poziomy(j)), ...
                sprintf('dopasowanie_szum_%g.png', 100*poziomy(j)));
        end
    end

    sigma = poziomy(j) * (max(z) - min(z));
    SNR = 10*log10(mean((z - mean(z)).^2) / sigma^2);
    fprintf('p = %g%%, SNR = %.1f dB\n', 100*poziomy(j), SNR);

    obciazenie = mean(w) - v;
    tabela = table(nazwy, v', mean(w)', obciazenie', std(w)', 100*abs(obciazenie)'./abs(v'), ...
        'VariableNames', {'parametr', 'prawdziwy', 'srednia', 'obciazenie', 'odchylenie', 'blad_proc'});
    disp(tabela);
    writetable(tabela, sprintf('szum_%g.csv', 100*poziomy(j)));
    writetable(array2table(w, 'VariableNames', nazwy), sprintf('szum_%g_estymaty.csv', 100*poziomy(j)));
end
