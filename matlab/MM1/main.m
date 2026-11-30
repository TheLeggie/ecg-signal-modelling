%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%
% Modelowanie Matematyczne 2026/2027 - semestr zimowy
% Projekt 1: Modelowanie sygnałów elektrokardiograficznych
%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%

clearvars; close all; clc;

%% Część 1: sygnał testowy z układu równań

p = parametry_testowe();
fs = 250;
t = (0 : 1/fs : 30)';

% najpierw sprawdzamy, czy ode45 liczy dość dokładnie
sprawdz_dokladnosc(p, t);

% dane: sygnał z modelu + szum 5% (rng(0) -> za każdym razem ten sam szum)
rng(0);
z = dodaj_szum(generuj_ekg(p, t), 0.05);

start = punkt_startowy(t, z, []);           % fr szacujemy z widma
wynik = dopasuj(t, z, start, [], false);    % bez więzów

pokaz_wyniki(wynik, start, t, z, p);
rysuj_dopasowanie(t, z, wynik, 'Sygnal testowy, szum 5%', 'dopasowanie_testowe.png');

%% Część 2: prawdziwe EKG (MIT-BIH, nagranie 100)

% start 0.22 s przed drugim R (pierwszy odstęp R-R jest dłuższy)
[t, z] = wczytaj_fragment(fullfile('Dane', 'mitdb_100_fragment.csv'), 0.22, 2);

% 3 s to mniej niż jeden oddech -> fr na sztywno 0.25 Hz
% więzy włączone, inaczej Q, R, S zamieniają się rolami
start = punkt_startowy(t, z, 0.25);
wynik = dopasuj(t, z, start, 0.25, true);

pokaz_wyniki(wynik, start, t, z);
rysuj_dopasowanie(t, z, wynik, 'MIT-BIH 100', 'dopasowanie_mitdb100.png');

% TODO: Monte Carlo z szumem, dłuższe fragmenty, inne nagrania
