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

% Poner el código a partir de aquí ------------------------------------------

%RESTRICCIÓN EL FLUJO NO PUEDE SUPERAR SU CAPACIDAD MÁXIMA
constraint forall(i in 1..num_edges)(
    flow[i] <= capacity[i]
);

%FLUJO ENTRANTE = SALIENTE MENOS PARA SINK Y SOURCE
constraint forall(node in 1..num_nodes where node != source /\ node != sink)(
    sum(j in 1..num_edges where edges[j, 1] = node)(flow[j]) = sum(j in 1..num_edges where edges[j, 2] = node)(flow[j])
);

%EL FLUJO DEBE SER SIEMPRE POSITIVO
constraint forall(i in 1..num_edges)(
    flow[i] >= 0
);

%RESTRICCIÓN DE PRESIÓN
array[1..num_edges] of var int: presion;
constraint forall(i in 1..num_edges)(
    presion[i] = base_pressure[i] + k*flow[i]
);

constraint forall(i in 1..num_edges)(
    presion[i] >= pressure_range[i, 1] /\  presion[i] <= pressure_range[i, 2]
);

%RESTRICCIÓN PARA QUE SE MAXIMIZE MAX_FLOW
constraint max_flow = sum(i in 1..num_edges where edges[i, 2] == sink)(flow[i]); 

% Objetivo
solve maximize max_flow;
output["max_flow = ", show(max_flow), "\nflow = ", show(flow)];