%KNAPSACK 0-1
int:n; 
int: capacity; 
set of int: ITEMS = 1..n; 
array[ITEMS] of int: value; 
array[ITEMS] of int: weight;

%Escribir el código a partir de aquí
array[1..n] of var 0..1 : taken;
var int :valor = sum(i in 1.. n) (value[i] * taken[i]);

constraint sum(i in 1..n)(weight[i] * taken[i]) <= capacity;

solve maximize valor;

output["taken = ", show(taken),"\n", "Total Value = ", show(valor)];
