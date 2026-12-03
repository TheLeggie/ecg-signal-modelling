function [] = rysuj_dopasowanie(t, z, wynik, tytul, plik_png)
% funkcja rysuje dane z modelem (góra) i różnicę dane - model (dół),
% pierwsze 5 s. jak w różnicy jest sam szum, to model niczego nie pomija

    z_model = przebiegi(wynik.q, t) * wynik.c;

    figure('Theme', 'light');
    subplot(2, 1, 1);
    plot(t, z, '.', 'Color', [0.6 0.6 0.6]);
    hold on;
    plot(t, z_model, 'r', 'LineWidth', 1.1);
    legend('dane', 'model');
    ylabel('z [mV]');
    title(tytul);
    xlim([0, min(t(end), 5)]);
    grid on;

    subplot(2, 1, 2);
    plot(t, z - z_model, 'k');
    ylabel('dane - model [mV]');
    xlabel('t [s]');
    xlim([0, min(t(end), 5)]);
    grid on;

    fontsize(gcf, 12, 'points');
    exportgraphics(gcf, plik_png, 'Resolution', 300);
end
