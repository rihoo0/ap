int: num_nodes;                          % número de nodos del grafo
int: num_edges;                          % número de aristas del grafo

1..num_nodes:source;                     % nodo fuente
1..num_nodes:sink;                       % nodo sumidero

array[1..num_edges, 1..2] of int: edges; % aristas del grafo (origen->destino)
array[1..num_edges] of int: capacity;    % capacidad de cada arista

var int: max_flow;                       % variable de decision para el valor
                                         % del flujo máximo
array[1..num_edges] of var int: flow;    % variable de decisión para el flujo
                                         % final de cada arista

output
[ 
  "max flow =" ++ show(max_flow)
];

% Escribir el código a partir de aquí-----------------------------------------

%EL FLUJO DEBE SER MAYOR O IGUAL QUE 0
constraint forall(i in 1..num_edges)(
    flow[i] >= 0
);

%EL FLUJO QUE ATRAVIESA UNA ARISTA NUNCA SERÁ MAYOR QUE SU CAPACIDAD
constraint forall(i in 1..num_edges)(
    flow[i] <= capacity[i]
);

%EL FLUJO QUE ENTRA EN UN VÉRTICE ES IGUAL QUE EL QUE SALE
