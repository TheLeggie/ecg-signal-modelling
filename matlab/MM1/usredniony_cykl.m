function [tau, cykl] = usredniony_cykl(t, z, tR, fh, fs)
% funkcja nakłada wszystkie uderzenia na siebie (wycinki wokół każdego R)
% i uśrednia je. kształt zostaje, a szum się znosi.
% tau to czas względem R: od 0.45 okresu przed R do 0.75 okresu po R

    RR = 1/fh; % okres jednego uderzenia
    tau = (-0.45*RR : 1/fs : 0.75*RR)'; % okno wokół R

    % bierzemy tylko uderzenia, które mieszczą się w całości
    tR = tR(tR + tau(1) >= t(1) & tR + tau(end) <= t(end));

    % każda kolumna to jedno uderzenie
    wycinki = interp1(t, z, tau + tR');
    cykl = mean(wycinki, 2);
end
