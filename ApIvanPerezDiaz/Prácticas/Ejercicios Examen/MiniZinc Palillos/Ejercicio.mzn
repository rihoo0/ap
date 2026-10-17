include "globals.mzn";

set of int: DIGIT = 1..9;

array[DIGIT] of int: palillos = [1, 2, 3, 4, 5, 2, 3, 4, 5];
int: suma_palillos = 12;

array[1..5] of var DIGIT: x; % 5 incognitas

output["Digitos: \(x)"];

% Escribe aquí tu código -------------------------------------------
constraint (2303 + 10*x[1]) + (1000*x[2] + 980 + x[3]) = (1000*x[4] + 301 + 10*x[5]);

constraint alldifferent(x);

constraint sum([palillos[x[i]] | i in 1..5]) = suma_palillos;

solve satisfy;