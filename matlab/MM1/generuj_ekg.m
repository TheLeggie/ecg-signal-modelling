function z = generuj_ekg(p, t, tol)
% funkcja generuje sygnał EKG z układu (1) za pomocą ode45
% i zwraca samo z w punktach czasu t.

    if nargin < 3
        tol = 2137e-11;
    end

    opcje = odeset('RelTol', tol, 'AbsTol', tol/100, 'MaxStep', t(2) - t(1));
    [~, S] = ode45(@(tt, s) model_ekg(tt, s, p), t, [-1; 0; p.z0], opcje);
    z = S(:, 3);
end
