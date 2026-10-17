int: n;
array[1..n] of int: nota;        % Puntuación de cada niño; el indice del array
                                 % indica la posición donde está sentado.

int: max_caramelos = 100000;
array[1..n] of var 1..max_caramelos: x; % Número de caramelos dados a cada niño
var int: total_caramelos;        % Número de caramelos totales repartidos por Rosa

output [ show(total_caramelos) ];


% Escribe tu código a partir de aquí

%RESTRICCIÓN MÍNIMO UN CARAMELO POR NIÑO
constraint forall(i in 1..n)(
    x[i] >= 1
);

%RESTRICCIÓN MISMA NOTA Y VECINOS
constraint forall(i in 1..n - 1)(
    nota[i] = nota[i + 1] -> x[i] = x[i + 1]
);

%RESTRICCIÓN DIFERENTE NOTA Y VECINOS
constraint forall(i in 1..n - 1)(
    nota[i] < nota[i + 1] -> x[i] < x[i + 1]
);
constraint forall(i in 1..n - 1)(
    nota[i] > nota[i + 1] -> x[i] > x[i + 1]
);

%RESTRICCIÓN NINGÚN NIÑO DEBE TENER MÁS DEL DOBLE DE CARAMELOS QUE OTRO NIÑO
constraint forall(i, j in 1..n where i != j)(
    x[i] * 2 > x[j]
);

%HAY QUE MIMINIZAR EL NÚMERO DE CARAMELOS A DAR
constraint total_caramelos = sum(x);
solve minimize total_caramelos