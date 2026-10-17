% Job Shop Scheduling (JSP)

include "globals.mzn";

int : n = 3;
array[1..n] of int: duration = [6, 4, 5];
array[1..n] of int: due_date = [8, 4, 12];

% Resuelve tu ejercicio aqui ------------------------------------

array[1..n] of var 0..max(due_date) * 2: start;  % Lo multiplico * 2 porque puedo empezar el doble de tarde del plazo
array[1..n] of var 0..max(due_date) * 2: delay;  % Lo multiplico * 2 porque puedo retrasarme el doble del plazo
array[1..n] of var 0..max(due_date) * 2: end;    % Lo multiplico * 2 porque puedo acabar más tarde del plazo

constraint forall(i in 1..n)(end[i] = start[i] + duration[i]);

constraint forall(i in 1..n)(delay[i] = max(0, end[i] - due_date[i]));

constraint forall(a, b in 1..n where a != b)(start[a] >= end[b] \/ end[a] <= start[b]);

var int: total_delay = sum(delay);

solve minimize total_delay;

output["start = \(start)\n"];
output["delay = \(delay)\n"];
output["end = \(end)\n"];
output["total_delay = \(total_delay)\n"];


