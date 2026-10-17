% Problema del Flujo de Agua en un Sistema de Tuberías con Estaciones de Bombeo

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

% Capacidad de manejo de las estaciones de bombeo. Usamos -1 para los puntos que no son estaciones.
array[1..num_nodes] of int: node_capacity;

% Salida
output
[
"max flow =" ++ show(max_flow)
];

% Variable de decisión que representa el flujo máximo que llega al contenedor
var int: max_flow;

% Variable de decisión que indica el volumen de agua en cada tubería
array[1..num_edges] of var int: flow;

% ------------------------------------ Resuelve el ejercicio a partir de aqui

%RESTRICCIÓN AGUA ENTRA = AGUA SALE
constraint forall(node in 1..num_nodes where node != source /\ node != sink)(
    sum(entrada in 1..num_edges where edges[entrada, 2] = node)(flow[entrada]) = sum(salida in 1..num_edges where edges[salida,1] = node)(flow[salida])
);

%RESTRICCIÓN FLUJO NUNCA SUPERA CAPACIDAD
constraint forall(i in 1..num_edges)(flow[i] <= capacity[i]);

%RESTRICCIÓN EL FLUJO SIEMPRE DEBE SER POSITIVO
constraint forall(i in 1..num_edges)(flow[i] >= 0);

%VOLUMEN EN ESTACIONES DE BOMBEO < CAPACIDAD DE LA ESTACIÓN
constraint forall(node in 1..num_nodes where node_capacity[node] != -1)(
    sum(entrada in 1..num_edges where edges[entrada, 2] = node)(flow[entrada]) <= node_capacity[node]
);

%RESTRICCIÓN FLUJO MÁXIMO
constraint max_flow = sum(ar in 1..num_edges where edges[ar, 2] = sink)(flow[ar]);

%SOLVE

solve maximize max_flow;