%Sudoku

include "globals.mzn";
set of int: R = 1..9;

array[R,R] of var R: s;

%Escribir el código a partir de aquí
constraint forall(i in R)(all_different([s[i,j]|j in R]));
constraint forall(j in R)(all_different([s[i,j]|i in R]));
constraint forall(i in 0..2, j in 0..2)(all_different([s[3*i+x,3*j+y]|x in 1..3, y in 1..3]));%recorre todas las j y luego cambia de y, recorre todas las y y luego cambia de x
%hasta que las x e y no terminen no cambia la j.

solve satisfy;
