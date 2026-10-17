%Sudoku

include "globals.mzn";
set of int: R = 1..9;

array[R,R] of var R: s;

%Escribir el código a partir de aquí
constraint forall(i in R)(
    all_different(s[i, R])
);

constraint forall(i in R)(
    all_different(s[R, i])
);


constraint forall(i in 0..2, j in 0..2)
(all_different([s[3*i + x,j*3 + y] | x in 1..3, 
y in 1..3]));



