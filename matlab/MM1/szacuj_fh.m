function [fh, tR] = szacuj_fh(t, z, fs)
% funkcja szacuje tętno fh = 1 / (typowy odstęp między załamkami R)
% zwraca też chwile załamków R

    tR = t(znajdz_R(z, fs));
    fh = 1 / median(diff(tR));
end
