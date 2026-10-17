include "globals.mzn";

int:n = 3; % total programas
int:k = 5; % numero total de programadores
int:z = 3; % numero total de analistas

int:max_tiempo = 10; % limite superior de tiempo

array [1..n] of int: tiempo = [3, 4, 2];
array [1..n] of int: programadores = [2, 3, 1];
array [1..n] of int: analistas = [1, 1, 1];

% output["Total: "++show(total)++"\n"];

% Activa esta linea si quieres ver cuando comienza cada tarea
% ... pero recuerda desactivarla para evaluar este VPL.
output [
    "Total: ", show(total), "\n",
    "Comienzo: ", show(start), "\n",
    "Fin: ", show(end), "\n"
];


% Introducir el codigo a partir de aqui -------------------------------------
array[1..n] of var 0..max_tiempo: start;
array[1..n] of var 0..max_tiempo: end;

constraint forall(i in 1..n)(end[i] = start[i] + tiempo[i]);

constraint forall(i in 1..n)(start[i] <= max_tiempo);

constraint alldifferent(start);

constraint cumulative(start, tiempo, programadores, k);
constraint cumulative(start, tiempo, analistas, z);

%constraint forall(time in 0..max_tiempo)(
%    sum(i in 1..n where start[i] <= time /\ time < end[i])%(programadores[i]) <= k /\
%    sum(i in 1..n where start[i] <= time /\ time < end[i])(analistas[i]) <= z);
    
var int: total = max([end[i] | i in 1..n]);

solve minimize total;
