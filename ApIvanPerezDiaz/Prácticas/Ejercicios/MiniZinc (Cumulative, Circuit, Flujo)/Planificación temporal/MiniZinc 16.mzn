%Planificacion temporal

include "cumulative.mzn";

int:n; % total programas

int:k; % numero total de programadores

int:max_tiempo; % limite superior de tiempo

array [1..n] of int: duration;
array [1..n] of int: prog;

output["Total: "++show(total)++"\n"]++[show(start[i])++" " | i in 1..n];

%Introducir el codigo a partir de aqui

array[1..n] of var 0..max_tiempo: start;
array[1..n] of var 0..max_tiempo: end;

constraint forall(i in 1..n)(end[i] = start[i] + duration[i]);

constraint cumulative(start, duration, prog, k);

var int: total = max([end[i] | i in 1..n]);

solve minimize total;
