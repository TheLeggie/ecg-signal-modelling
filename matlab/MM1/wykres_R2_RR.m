clearvars; close all; clc;

nagrania = {'MIT-BIH 100', 'MIT-BIH 115', 'MIT-BIH 103', 'MIT-BIH 101', 'MIT-BIH 105'};
RR_std = [];
R2 = [];

figure('Theme', 'light');
hold on;
for i = 1:5
    d = readtable(sprintf('../../results/osoba_%d/podsumowanie.csv', i));
    d = d(d.n_beats >= 4, :);
    plot(d.RR_std_ms, d.R2, 'o', 'LineWidth', 1.1);
    RR_std = [RR_std; d.RR_std_ms];
    R2 = [R2; d.R2];
end
set(gca, 'XScale', 'log');
xlim([1, 300]);
legend(nagrania, 'Location', 'southwest');
xlabel('odchylenie standardowe odstępów R-R [ms]');
ylabel('R^2');
grid on;
fontsize(gcf, 12, 'points');
exportgraphics(gcf, 'R2_RRstd.png', 'Resolution', 300);

r = corrcoef(RR_std, R2);
fprintf('liczba fragmentow: %d, wspolczynnik korelacji: %.2f\n', numel(R2), r(1, 2));
