function start = punkt_startowy(t, z, fr_stale)
% funkcja szacuje z samego sygnału punkt startowy dla fminsearch
% (12 parametrów nieliniowych: fh, fr, b1..b5, th1..th5).
% fr_stale - jak fragment jest krótszy niż oddech, fr i tak się nie da
% odczytać, więc podajemy je na sztywno

    fs = 1 / (t(2) - t(1)); % częstotliwość próbkowania

    % najpierw fh, bo z niego liczymy fazę
    [start.fh, tR] = szacuj_fh(t, z, fs);

    if isempty(fr_stale)
        start.fr = szacuj_fr(z, fs);
    else
        start.fr = fr_stale;
    end

    [tau, cykl] = usredniony_cykl(t, z, tR, start.fh, fs);
    [start.th, start.b] = szacuj_zalamki(tau, cykl, tR(1), start.fh);
end
