int: n;
array[1..n] of int: nota;        % Puntuación de cada niño; el indice del array
                                 % indica la posición donde está sentado.

int: max_caramelos = 100000;
array[1..n] of var 1..max_caramelos: x; % Número de caramelos dados a cada niño
var int: total_caramelos;        % Número de caramelos totales repartidos por Rosa

output [ show(total_caramelos) ];


% Escribe tu código a partir de aquí