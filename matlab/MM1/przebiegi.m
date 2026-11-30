function M = przebiegi(q, t)
% funkcja liczy 7 kształtów (kolumny macierzy M), które potem mnożymy
% przez z0, A, a1..a5:   M = [1, oddech, P, Q, R, S, T]
% q = 12 parametrów nieliniowych [fh, fr, b1..b5, th1..th5]

    fh = q(1); fr = q(2); b = q(3:7); th = q(8:12);

    % załamki: całka numeryczna (trapezy) na 4 razy gęstszej siatce,
    % bo R jest bardzo wąski
    tg = linspace(t(1), t(end), 4*(numel(t) - 1) + 1)';
    faza = atan2(-sin(2*pi*fh*tg), -cos(2*pi*fh*tg));
    xi = faza - th;
    zalamki = cumtrapz(tg, -xi .* exp(-xi.^2 ./ (2*b.^2)));
    zalamki = zalamki(1:4:end, :);     % z powrotem w chwilach t

    % oddech: całka z sin(2*pi*fr*t), policzona ręcznie
    oddech = (1 - cos(2*pi*fr*t)) / (2*pi*fr);

    M = [ones(size(t)), oddech, zalamki];
end
