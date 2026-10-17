int:n;                    % numero maximo de items
int: capacity;            % capacidad de la mochila

set of int: ITEMS = 1..n; 
array[ITEMS] of int: value; 
array[ITEMS] of int: weight;

set of ITEMS: limitation;
int:m;                    % Numero maximo de items a elegir dentro del 
                          % conjuto limitation

% Escribe el código a partir de aquí ----------------------------------
