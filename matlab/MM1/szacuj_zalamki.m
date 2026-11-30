function [th, b] = szacuj_zalamki(tau, cykl, tR1, fh)
% funkcja szacuje położenia (th) i szerokości (b) załamków P, Q, R, S, T
% z uśrednionego cyklu. tR1 to chwila pierwszego R.
% findpeaks od razu daje szerokość w połowie wysokości (FWHM),
% a dla krzywej Gaussa FWHM = 2.355 * odchylenie

    w = 2*pi*fh;                % przelicznik: czas -> faza
    RR = 1/fh;

    % gdzie szukamy każdego załamka (w okresach względem R): P, Q, R, S, T
    okna = [-0.30 -0.10; -0.08 -0.01; -0.02 0.02; 0.01 0.14; 0.15 0.70] * RR;
    znak = [1 -1 1 -1 1];       % P, R, T to górki, Q i S to dołki
    izo = median(cykl);         % linia izoelektryczna (poziom "spoczynkowy")

    th3 = angle(exp(1i*(pi + w*tR1)));     % faza pierwszego R (x = -cos, y = -sin)
    th = zeros(1, 5);
    b = zeros(1, 5);

    for i = 1:5
        % dołki odwracamy, żeby też były górkami; wysokość liczymy od izo
        y = znak(i) * (cykl - izo);
        [pk, loc, szer] = findpeaks(y, tau, 'WidthReference', 'halfheight');

        % najwyższy szczyt w oknie danego załamka
        pk(loc < okna(i, 1) | loc > okna(i, 2)) = -Inf;
        [najwyzszy, k] = max(pk);

        if ~isinf(najwyzszy)
            th(i) = th3 + w*loc(k);     % przesunięcie względem R -> faza
            b(i) = w*szer(k) / 2.355;   % FWHM w sekundach -> b
        else
            % w oknie nie ma żadnego szczytu (np. brak wyraźnego Q albo
            % dołek S leży na skraju okna): bierzemy najwyższy punkt okna,
            % a szerokość na oko = 1/4 szerokości okna
            okno = find(tau >= okna(i, 1) & tau <= okna(i, 2));
            [~, j] = max(y(okno));
            th(i) = th3 + w*tau(okno(j));
            b(i) = w*(okna(i, 2) - okna(i, 1)) / 4;
        end
    end

    th = angle(exp(1i*th));     % do przedziału [-pi, pi]
end
