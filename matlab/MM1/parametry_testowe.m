function p = parametry_testowe()

% Przykladowe parametry modelu z tresci zadania 
% OUTPUT:
%   p - struktura z polami fh, fr, A, z0, a, b, th
%       (a, b, th to wektory 1x5 dla zalamkow P, Q, R, S, T)

p.fh = 1.2;
p.fr = 0.25;
p.A  = 5e-5;
p.z0 = -2e-4;
p.a  = [0.01, -0.08, 0.75, -0.11, 0.01];
p.b  = [0.25,  0.10, 0.10,  0.10, 0.40];
p.th = pi * [-0.33, -0.08, 0, 0.08, 0.55];

end
