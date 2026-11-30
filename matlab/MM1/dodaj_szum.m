function zs = dodaj_szum(z, poziom)
% funkcja dodaje do sygnału szum.
% poziom to odchylenie standardowe jako ułamek zakresu sygnału,
% czyli np. 0.05 to 5% wysokości R

    sigma = poziom * (max(z) - min(z));
    zs = z + sigma * randn(size(z));
end
