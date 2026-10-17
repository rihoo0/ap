% Parámetros del problema
% Problema de flujo máximo en una red de tuberías de petróleo

% Número de puntos de conexión en el sistema
int: num_nodes;

% Número de tuberías en el sistema
int: num_edges;

% Fuente principal
int: source;

% Contenedor o depósito final
int: sink;

% Definición de las tuberías: [punto de entrada, punto de salida]
array[1..num_edges, 1..2] of int: edges;

% Capacidad de cada tubería en litros/segundo
array[1..num_edges] of int: capacity;

% Rango de presión operativa seguro: [presión minima, presión máxima]
array[1..num_edges, 1..2] of int: pressure_range;

% Presión base de cada tubería (presión mínima sin flujo)
array[1..num_edges] of int: base_pressure;

% Constante conocida
int: k;

% Variable de decisión que representa el flujo máximo que llega al contenedor
var int: max_flow;

% Variable de decisión que indica el volumen de agua en cada tubería
array[1..num_edges] of var 0..max(capacity): flow;


%----------------------------------


constraint forall(e in 1..num_edges)(flow[e] <= capacity[e] /\ flow[e] >=0);

constraint forall(n in 1..num_nodes where n != sink /\ n != source)(
  sum(e in 1..num_edges where n == edges[e,2])(flow[e])== sum(e in 1..num_edges where n == edges[e,1])(flow[e])
);
%podia haber creado un array de presiones es mucbo mejor
constraint forall(e in 1..num_edges)(base_pressure[e]+k*flow[e] >= pressure_range[e,1] /\ 
base_pressure[e]+k*flow[e] <= pressure_range[e,2]);

max_flow = sum(e in 1..num_edges where sink == edges[e, 2])(flow[e]);
solve maximize max_flow;