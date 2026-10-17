int:n; 
int: capacity; 
set of int: ITEMS = 1..n; 
array[ITEMS] of int: value; 
array[ITEMS] of int: weight;

%Escribir el código a partir de aquí
var set of ITEMS: taken;

%RESTRICCIÓN LA SUMA DE SUS PESOS NO DEBE SER MAYOR QUE CAPACIDAD
var int: suma_p = sum(i in ITEMS where i in taken)(weight[i]);
constraint suma_p <= capacity; 

%RESTRICCIÓN LA SUMA DE SUS VALORES DEBE SER MÁXIMA
var int: suma = sum(i in ITEMS where i in taken)(value[i]);
solve maximize suma;

output["taken = ", show(taken), "\nTotal Value = ", show(suma)]



