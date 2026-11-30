function fr = szacuj_fr(z, fs)
% funkcja szacuje częstotliwość oddechu fr jako najwyższy prążek
% widma FFT w zakresie 0.05-0.5 Hz. Bo w 0.05-0.5 Hz oddech to
% jedyny wyraźny "prążek"

    x = z(:) - mean(z);
    N = numel(x);
    F = abs(fft(x));
    f = (0:N-1)' * fs / N;

    zakres = find(f >= 0.05 & f <= 0.5); % pasmo
    [~, k] = max(F(zakres)); % najwyższy słupek w tym paśmie
    fr = f(zakres(k));
end
