int: num_nodes = 6;                          % número de nodos del grafo
int: num_edges = 8;                          % número de aristas del grafo

1..num_nodes: source = 1;                     % nodo fuente
1..num_nodes: sink = 6;                       % nodo sumidero

array[1..num_edges, 1..2] of int: edges = [|1, 2, |1, 3, |3, 2, |3, 4, |3, 5, |2, 4, |4, 6, |5, 6 |]; % aristas del grafo (origen->destino)

array[1..num_edges] of int: capacity = [5, 3, 1, 4, 2, 2, 3, 4];    % capacidad de cada arista

var int: max_flow;                       % variable de decision para el valor
                                         % del flujo máximo
array[1..num_edges] of var int: flow;    % variable de decisión para el flujo
                                         % final de cada arista

output
[ 
  "max flow = ", show(max_flow), "\n", show(flow)
];

% Escribir el código a partir de aquí-----------------------------------------

% Restricción de flujo siempre positivo
constraint forall(i in 1..num_edges)(flow[i] >= 0);

% Restricción, el flujo que entra es igual al que sale
constraint forall(i in 1..num_nodes where i != source /\ i != sink)(sum(j in 1..num_edges where edges[j, 2] = i)(flow[j]) = sum(j in 1..num_edges where edges[j, 1] = i)(flow[j]));

% Restricción, el flujo en las aristas no puede superar la capacidad
constraint forall(i in 1..num_edges)(flow[i] <= capacity[i]);

% El flujo máximo es la suma del flujo de las aristas al sumidero
max_flow = sum(i in 1..num_edges where edges[i, 2] = sink)(flow[i]);

solve maximize max_flow;






