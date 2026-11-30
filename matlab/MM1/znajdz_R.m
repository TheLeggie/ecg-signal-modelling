function iR = znajdz_R(z, fs)
% funkcja szuka załamków R: najwyższe szczyty w sygnale
% (wyższe niż 60% zakresu sygnału), co najmniej 0.3 s od siebie

    prog = min(z) + 0.6*(max(z) - min(z));
    [~, iR] = findpeaks(z, 'MinPeakHeight', prog, 'MinPeakDistance', round(0.3*fs));
end
