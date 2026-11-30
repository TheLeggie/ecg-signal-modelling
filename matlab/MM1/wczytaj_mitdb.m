function [t, z] = wczytaj_mitdb(numer, od, dlugosc)
% funkcja czyta nagranie z bazy MIT-BIH prosto z plików z PhysioNetu:
% Dane/<numer>.hea (nagłówek) i Dane/<numer>.dat (próbki, format 212).
% zwraca pierwszy kanał (prawie zawsze MLII) w mV,
% od sekundy od, o długości dlugosc sekund

    if isnumeric(numer), numer = num2str(numer); end
    numer = char(numer);

    % nagłówek: pomijamy komentarze (#) i puste linijki
    f = fopen(fullfile('Dane', [numer '.hea']));
    linie = {};
    while true
        l = fgetl(f);
        if ~ischar(l), break; end
        if ~isempty(strtrim(l)) && l(1) ~= '#', linie{end+1} = l; end
    end
    fclose(f);

    % nazwa, liczba kanałów, fs, liczba próbek  (np. "100 2 360 650000")
    pola = strsplit(strtrim(linie{1}));
    fs = str2double(pola{3});

    % linijka = kanał 1: plik, format, wzmocnienie, bity, zero, ...
    pola = strsplit(strtrim(linie{2}));
    wzmocnienie = sscanf(pola{3}, '%f'); 
    zero = str2double(pola{5});            
    fprintf('nagranie %s: kanal 1 = %s, fs = %g Hz\n', numer, pola{end}, fs);

    f = fopen(fullfile('Dane', [numer '.dat']));
    bajty = fread(f, [3, Inf], 'uint8');
    fclose(f);
    k1 = bajty(1, :) + 256 * bitand(bajty(2, :), 15);
    k1(k1 > 2047) = k1(k1 > 2047) - 4096;

    z = (k1' - zero) / wzmocnienie;

    i = round(od*fs) + (1 : round(dlugosc*fs))';
    z = z(i);
    t = (i - 1) / fs;
end
