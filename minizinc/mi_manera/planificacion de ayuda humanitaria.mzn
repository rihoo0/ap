include "globals.mzn";

int: n;  % Número de envíos
int: k;  % Número de transportistas disponibles
int: t;  % Número de camiones disponibles

array[1..n] of int: durations;      % Duración de cada envío
array[1..n] of int: transportistas; % Transportistas necesarios para cada envío
array[1..n] of int: camiones;       % Camiones necesarios para cada envío
array[1..n] of int: priorities;     % Prioridad de cada envío

% Salida
output [
    "Tiempo total: \(show(total_time))\n",
    "\(show([start_times[i] | i in 1..n]))"
];

% ----------------------- Resuelve el ejercicio a partir de aqui
%int: horizon = sum(i in 1..n)(durations[i]);
array[1..n] of var 0..n: start_times;
array[1..n] of var 0..n: end_times;
constraint forall(i in 1..n)(end_times[i] = durations[i] + start_times[i]);
constraint cumulative(start_times, start_times, transportistas, k);
constraint cumulative(start_times, start_times, camiones, t);
constraint all_different(start_times);
constraint forall(i in 1..n, j in 1..n where priorities[i] = 1 /\ priorities[i] = 2)(start_times[i] < start_times[j]);
%priorities = 1 tiene mas prioridad que priorities = 2

var int: total_time = max(end_times);

solve minimize total_time;