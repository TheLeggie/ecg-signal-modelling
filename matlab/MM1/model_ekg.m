function ds = model_ekg(t, s, p)
%   Składnia
%       ds = model_ekg(t, s, p)
%
%   Argumenty wejściowe
%       t - punkt czasu
%       s - pionowy wektor stanu [x; y; z]
%       p - struktura parametrów (jak w parametry_testowe)
%
%   Argumenty wyjściowe
%       ds - pionowy wektor pochodnych [dx/dt; dy/dt; dz/dt]

    w = 2*pi*p.fh;
    % xi od razu dla wszystkich 5 załamków
    xi = atan2(s(2), s(1)) - p.th;

    ds = [ -w*s(2);
            w*s(1);
            p.A*sin(2*pi*p.fr*t) - sum(p.a .* xi .* exp(-xi.^2 ./ (2*p.b.^2))) ];
end
