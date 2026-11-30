function [t, z] = przytnij_do_R(t, z, przed_r, od_r)
% funkcja przycina EKG tak, żeby zaczynało się przed_r sekund przed R numer od_r.
% w modelu t = 0 to faza pi (tam atan2 przeskakuje), więc początek
% musi wypaść w przerwie między końcem T a początkiem P

    fs = 1 / (t(2) - t(1));
    iR = znajdz_R(z, fs);
    poczatek = round((t(iR(od_r)) - t(1) - przed_r) * fs) + 1;

    z = z(poczatek:end);
    t = (0:numel(z) - 1)' / fs;     % czas od nowa od 0
end
