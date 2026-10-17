% Perfect Match minimum cost

include "globals.mzn";

int: n;
set of int: VERTEX = 1..n;

array[VERTEX, VERTEX] of int: weights;

array[VERTEX] of var VERTEX: edge;

% Escribir el código a partir de aquí ---------
constraint forall(i in 1..n)(edge[i] != i);

constraint forall(i in 1..n)(edge[edge[i]] = i);% Simetría: si i se empareja con j, j se empareja con i

var int: suma_total = sum(i in 1..n)(weights[edge[i], i])div(2);

solve minimize suma_total;