function [] = sprawdz_dokladnosc(p, t)
% funkcja sprawdza jak dokładnie liczy ode45:
% porównuje wynik przy RelTol 1e-6 i 1e-8 z wynikiem przy 1e-11

    z1 = generuj_ekg(p, t, 1e-6);
    z2 = generuj_ekg(p, t, 1e-8);
    z3 = generuj_ekg(p, t, 1e-11);
    zakres = max(z3) - min(z3);

    fprintf('Dokladnosc ode45 (wzgledem RelTol = 1e-11):\n');
    fprintf('  RelTol = 1e-6: max roznica %.1e (%.4f%% zakresu sygnalu)\n', ...
        max(abs(z1 - z3)), 100*max(abs(z1 - z3))/zakres);
    fprintf('  RelTol = 1e-8: max roznica %.1e (%.4f%% zakresu sygnalu)\n', ...
        max(abs(z2 - z3)), 100*max(abs(z2 - z3))/zakres);
end
