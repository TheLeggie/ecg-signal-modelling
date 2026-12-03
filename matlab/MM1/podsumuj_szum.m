clearvars; clc;

p = parametry_testowe();
v = [p.fh, p.fr, p.A, p.z0, p.a, p.b, p.th];
poziomy = [2, 5, 10];

for j = 1:numel(poziomy)
    d = readtable(sprintf('szum_%g_estymaty.csv', poziomy(j)));
    w = d{:, :};
    poprawne = all(abs(w(:, 5:14) - v(5:14)) <= 0.5*abs(v(5:14)), 2) & all(abs(w(:, 15:19) - v(15:19)) <= 0.1, 2);
    fprintf('p = %g%%: poprawne realizacje %d z %d\n', poziomy(j), sum(poprawne), numel(poprawne));

    w = w(poprawne, :);
    obciazenie = mean(w) - v;
    tabela = table(d.Properties.VariableNames', v', mean(w)', obciazenie', std(w)', 100*abs(obciazenie)'./abs(v'), ...
        'VariableNames', {'parametr', 'prawdziwy', 'srednia', 'obciazenie', 'odchylenie', 'blad_proc'});
    disp(tabela);
    writetable(tabela, sprintf('szum_%g_poprawne.csv', poziomy(j)));
end
