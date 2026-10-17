int: n = 3;
array[1..n] of int: nota = [7, 6, 9];        % Puntuación de cada niño; el indice del array
                                             % indica la posición donde está sentado.

int: max_caramelos = 100000;
array[1..n] of var 1..max_caramelos: x; % Número de caramelos dados a cada niño
var int: total_caramelos = sum(x);        % Número de caramelos totales repartidos por Rosa

output["Caramelos = ", show(x), "\n", "Total de caramelos = ", show(total_caramelos)];

% Escribe tu código a partir de aquí

constraint forall(i in 1..n-1)(
    (nota[i] = nota[i+1] -> x[i] = x[i+1]) /\
    (nota[i] > nota[i+1] -> x[i] > x[i+1]) /\
    (nota[i] < nota[i+1] -> x[i] < x[i+1]));

% No permitir que ningún niño reciba más del doble que otro
constraint forall(i, j in 1..n where i != j)(x[i] < 2 * x[j]);

% Resolver minimizando el número total de caramelos
solve minimize total_caramelos;

