clearvars; close all; clc;

p = parametry_testowe();
fs = 250;
t = (0 : 1/fs : 30)';

rng(0);
z = dodaj_szum(generuj_ekg(p, t), 0.00);

start = punkt_startowy(t, z, []); 
wynik = dopasuj(t, z, start, [], false);

pokaz_wyniki(wynik, start, t, z, p);
rysuj_dopasowanie(t, z, wynik, 'Sygnał testowy', 'dopasowanie_testowe.png');