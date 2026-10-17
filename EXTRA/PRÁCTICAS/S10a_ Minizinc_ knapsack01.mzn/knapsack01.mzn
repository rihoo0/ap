int:n; 
int: capacity; 
set of int: ITEMS = 1..n; 
array[ITEMS] of int: value; 
array[ITEMS] of int: weight;

%Escribir el código a partir de aquí

%DECLARAMOS LAS VARIABLES INICIALES
array[1..n] of var 0..1: taken;
var int: v_total = sum(i in 1..n)(value[i] * taken[i]);
var int: p_total = sum(i in 1..n)(weight[i] * taken[i]); 

%RESTRICCIÓN, EL PESO NO PUEDE SER MAYOR QUE LA CAPACIDAD
constraint p_total <= capacity;

%QUEREMOS MAXIMIZAR LA SUMA
solve maximize v_total;

%OUTPUT
output["taken = ", show(taken), "\nTotal Value = ", show(v_total)];