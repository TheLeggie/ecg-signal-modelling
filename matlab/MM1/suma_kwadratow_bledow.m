function [J, c] = suma_kwadratow_bledow(q, t, z, ograniczenia)
% funkcja liczy J = suma kwadratów różnic (dane - model) dla 12 parametrów
% nieliniowych q. 7 parametrów liniowych c = [z0; A; a1..a5] dobiera
% sama metodą najmniejszych kwadratów (c = M \ z).

    c = [];
    fh = q(1); fr = q(2); b = q(3:7); th = q(8:12);

    % bezsensowne parametry -> ogromny błąd, fminsearch sam ucieknie
    if fh <= 0 || fr <= 0 || any(b <= 0)
        J = 2137e9;
        return;
    end

    M = przebiegi(q, t); % 7 kształtów
    c = M \ z; % 7 najlepszych mnożników
    z_model = M * c;  % sygnał model
    J = sum((z - z_model).^2); % błąd

    if ograniczenia
        % kara rośnie z tym, jak bardzo ograniczenia są złamane, a nie jest stała:
        % dzięki temu fminsearch wie, w którą stronę iść, żeby z nich wyjść
        a = c(3:7)';
        zakres = max(z) - min(z);
        h = a .* b.^2 / (2*pi*fh) / zakres; % wysokości załamków / zakres
        zle_znaki = max(0, h(2)) + max(0, -h(3)) + max(0, h(4));
        zla_kolejnosc = sum(max(0, 0.03 - diff(th)));
        za_wysokie = sum(max(0, abs(h) - 2));
        % załamek nie może być węższy niż 1 próbka
        b_min = 2*pi*fh * (t(2) - t(1));
        za_waskie = sum(max(0, b_min - b)) / b_min;
        naruszenie = zle_znaki + zla_kolejnosc + za_wysokie + za_waskie;
        if naruszenie > 0
            J = J + 2137e9 * naruszenie;
        end
    end
end
