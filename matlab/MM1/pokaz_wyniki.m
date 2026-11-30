function [] = pokaz_wyniki(wynik, start, t, z, prawdziwe)
% funkcja wypisuje RMSE, R^2 i tabelkę: start, wynik
% (i prawdziwe wartości z błędem, jak je podamy - dla danych testowych)

    q = wynik.q;
    c = wynik.c;
    z_model = przebiegi(q, t) * c;

    rmse = sqrt(mean((z - z_model).^2));
    R2 = 1 - sum((z - z_model).^2) / sum((z - mean(z)).^2);
    fprintf('RMSE = %.3g,  R^2 = %.4f\n', rmse, R2);

    nazwy = {'fh', 'fr', 'A', 'z0', 'a1', 'a2', 'a3', 'a4', 'a5', ...
             'b1', 'b2', 'b3', 'b4', 'b5', 'th1', 'th2', 'th3', 'th4', 'th5'};
    % kolejność: fh, fr, A, z0, a, b, th
    w = [q(1), q(2), c(2), c(1), c(3:7)', q(3:7), angle(exp(1i*q(8:12)))];
    s = [start.fh, start.fr, NaN, NaN, NaN(1, 5), start.b, start.th];   % NaN = liczy MNK

    if nargin < 5
        v = NaN(1, 19);
    else
        p = prawdziwe;
        v = [p.fh, p.fr, p.A, p.z0, p.a, p.b, p.th];
    end
    blad = 100 * abs(w - v) ./ abs(v);      % w %, dla th3 = 0 wyjdzie Inf

    fprintf('%-5s %11s %11s %11s %9s\n', 'param', 'prawdziwy', 'start', 'wynik', 'blad [%]');
    for i = 1:19
        fprintf('%-5s %11.4g %11.4g %11.4g %9.2f\n', nazwy{i}, v(i), s(i), w(i), blad(i));
    end
end
