int:n;                    % numero maximo de items
int: capacity;            % capacidad de la mochila

set of int: ITEMS = 1..n; 
array[ITEMS] of int: value; 
array[ITEMS] of int: weight;

set of ITEMS: limitation;
int:m;                    % Numero maximo de items a elegir dentro del 
                          % conjunto limitation

% Escribe el código a partir de aquí ----------------------------------
var set of ITEMS: taken;
var int: suma_p = sum(i in ITEMS where i in taken)(weight[i]);
var int: suma = sum(i in ITEMS where i in taken)(value[i]);

%RESTRICCIÓN PESO MÁXIMO
constraint suma_p <= capacity;

%RESTRICCIÓN LIMITADA
var int: control;
constraint control = sum(i in ITEMS where i in limitation /\ i in taken)(1);
constraint control <= m;

%SOLVE Y OUTPUT
solve maximize suma;
output[show(taken), "\n", show(suma)];






