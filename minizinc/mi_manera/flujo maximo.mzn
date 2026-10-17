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
constraint forall(i in 1..num_edges)(flow[i] >= 0 /\ flow[i] <= capacity[i]);
constraint forall(nodo in 1..num_nodes where nodo != sink /\ nodo != source)(
    sum(arista in 1..num_edges where nodo == edges[arista, 2])(flow[arista]) == sum(arista in 1..num_edges where nodo == edges[arista, 1])(flow[arista])
);

var int: flujo_sumidero = sum(arista in 1..num_edges where sink == edges[arista, 2])(flow[arista]);
solve maximize flujo_sumidero;