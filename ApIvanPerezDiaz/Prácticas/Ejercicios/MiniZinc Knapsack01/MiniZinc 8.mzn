int: n; 
int: capacity; 
set of int: ITEMS = 1..n; 
array[ITEMS] of int: value; 
array[ITEMS] of int: weight;

%Escribir el código a partir de aquí

array[ITEMS] of var 0..1: robar;

constraint sum(i in ITEMS)(robar[i] * weight[i]) <= capacity;

var int: x = sum(i in ITEMS)(robar[i] * value[i]);

solve maximize x;

output["Pillados: ", show(robar), " Valor: ", show(x), "\n"];
