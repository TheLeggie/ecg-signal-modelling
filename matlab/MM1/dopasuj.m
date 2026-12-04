function wynik = dopasuj(t, z, start, fr_stale, ograniczenia)
% funkcja szuka parametrów: fminsearch zmienia 12 parametrów
% nieliniowych, a 7 liniowych liczy suma_kwadratow_bledow (MNK).
% fr_stale ([] albo liczba) - czy fr ma zostać na sztywno
% zwraca wynik.q (12 nieliniowych), wynik.c (7 liniowych), wynik.J

    q0 = [start.fh, start.fr, start.b, start.th];

    % o ile mniej więcej mogą się zmieniać parametry:
    % fh o 0.1%, fr o 10%, b o 20%, th o 0.05 rad
    skala = [0.001*q0(1), 0.1*q0(2), 0.2*q0(3:7), 0.05*ones(1, 5)];
    if ~isempty(fr_stale)
        skala(2) = 0;
    end

    % fminsearch szuka x, a parametry to q = q0 + skala .* (x - 20).
    % start x = 20, bo fminsearch robi pierwsze kroki o 5% x, czyli o 1,
    % więc każdy parametr rusza się na początku o jedną "skalę"
    q = @(x) q0 + skala .* (x - 20);
    J = @(x) suma_kwadratow_bledow(q(x), t, z, ograniczenia);

    opts = optimset('MaxFunEvals', 2e4, 'MaxIter', 2e4, 'TolX', 1e-8, 'TolFun', 1e-16);

    x = 20 * ones(1, 12);
    for k = 1:3
        x = fminsearch(J, x, opts);
    end

    wynik.q = q(x);
    [wynik.J, wynik.c] = suma_kwadratow_bledow(wynik.q, t, z, false);
end
