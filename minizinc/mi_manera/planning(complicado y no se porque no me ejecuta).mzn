%Planificacion temporal

include "cumulative.mzn";

int:n; % total programas

int:k; % numero total de programadores

int:max_tiempo; % limite superior de tiempo

array [1..n] of int: tiempo;
array [1..n] of int: prog;

output["Total: "++show(total)++"\n"]++[show(comienzo_tarea[i])++" " | i in 1..n];

%Introducir el codigo a partir de aqui
array[1..n] of var int:comienzo_tarea;
constraint cumulative(comienzo_tarea, tiempo, prog, k);
array[1..n] of var int:finalizacion_tarea;
constraint forall(i in 1..n)(finalizacion_tarea[i] = comienzo_tarea[i] + tiempo[i]);
var int: total = max(finalizacion_tarea);
constraint total <= max_tiempo;

solve minimize total;
