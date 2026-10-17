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
int: horizon = sum(i in 1..n)(durations[i]);

% Variables
array[1..n] of var 0..horizon: start_times;
array[1..n] of var 0..horizon: end_times;

%CUMULATIVE PARA LOS CAMIONES
constraint cumulative(start_times, durations, camiones, t);

%CUMULATIVE PARA LOS TRANSPORTISTAS
constraint cumulative(start_times, durations, transportistas, k);

%RESTRICCIÓN TIEMPO TOTAL Y TIEMPOS DE INICIO
var 0..horizon: total_time = max(end_times);

constraint forall(i in 1..n)(
    end_times[i] = start_times[i] + durations[i]
);

constraint forall(i in 1..n, j in 1..n where priorities[j] = 2 /\ priorities[i] = 1)(
    start_times[i] < start_times[j]
);

%RESTRICCIÓN NO PUEDEN HABER MÁS DE DOS ENVIOS SIMULTÁNEOS
constraint forall(i, j in 1..n where i <j)(
    start_times[i] != start_times[j]
);

solve minimize total_time;


