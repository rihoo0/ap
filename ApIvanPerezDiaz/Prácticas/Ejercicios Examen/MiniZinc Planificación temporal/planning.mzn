include "globals.mzn";

int:n; % total programas

int:k; % numero total de programadores
int:z; % numero total de analistas

int:max_tiempo; % limite superior de tiempo

array [1..n] of int: tiempo;
array [1..n] of int: programadores;
array [1..n] of int: analistas;

output["Total: "++show(total)++"\n"];

% Activa esta linea si quieres ver cuando comienza cada tarea
% ... pero recuerda desactivarla para evaluar este VPL.
% output [show(comienzo[i])++" " | i in 1..n];


% Introducir el codigo a partir de aqui -------------------------------------

