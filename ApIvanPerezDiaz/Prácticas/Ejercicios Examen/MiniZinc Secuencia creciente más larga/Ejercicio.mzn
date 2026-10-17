% Longitud de la secuencia creciente más larga

int: n = 6;
set of int : INDEX = 1..n;
array[INDEX] of int: value = [4, 3, 5, 6, 2, 7];

output["taken = \(taken)\nlength = \(length)"];

% Introduzca el código a partir de esta línea ---------------------
array[1..n] of var 0..1: taken;

constraint forall(i in 1..n-1)(value[i] < value[i + 1] -> taken[i] = 1);
constraint forall(i in 1..n-1)(value[i] >= value[i + 1] -> taken[i] = 0);

var int: length = sum(i in 1..n where taken[i] = 1)(1);

solve maximize length;