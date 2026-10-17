% Use this editor as a MiniZinc scratch book
int:n;                    % numero maximo de items
int: capacity;            % capacidad de la mochila

set of int: ITEMS = 1..n; 
array[ITEMS] of int: value; 
array[ITEMS] of int: weight;

set of ITEMS: limitation;
int:m;                    % Numero maximo de items a elegir dentro del 
                          % conjunto limitation
var set of ITEMS: taken;
var int: total_value = sum(i in ITEMS where i in taken)(value[i]);
constraint sum(i in taken)(weight[i]) <= capacity;

constraint sum(i in ITEMS where i in taken /\ i in limitation)(1) <= m;

solve maximize total_value;
output[show(taken), "\n", show(total_value)];
