function fr = szacuj_fr(z, fs)
% funkcja szacuje częstotliwość oddechu fr jako najwyższy prążek
% widma FFT w zakresie 0.05-0.5 Hz.
% serce daje prążki dopiero od ok. 1 Hz, więc filtr nie jest potrzebny

    % bez średniej, inaczej najwyższy prążek byłby przy 0 Hz
    x = z(:) - mean(z);
    N = numel(x);
    F = abs(fft(x));
    f = (0:N-1)' * fs / N;

    zakres = find(f >= 0.05 & f <= 0.5);
    [~, k] = max(F(zakres));
    fr = f(zakres(k));
end
