%Sudoku

include "globals.mzn";
set of int: R = 1..9;

array[R,R] of var R: s;

% Los 0 son los huecos vacíos en el sudoku.
array[R, R] of int: puzzle = [|
    5, 3, 0, 0, 7, 0, 0, 0, 0,|
    6, 0, 0, 1, 9, 5, 0, 0, 0,|
    0, 9, 8, 0, 0, 0, 0, 6, 0,|
    8, 0, 0, 0, 6, 0, 0, 0, 3,|
    4, 0, 0, 8, 0, 3, 0, 0, 1,|
    7, 0, 0, 0, 2, 0, 0, 0, 6,|
    0, 6, 0, 0, 0, 0, 2, 8, 0,|
    0, 0, 0, 4, 1, 9, 0, 0, 5,|
    0, 0, 0, 0, 8, 0, 0, 7, 9|];

% Ejercicio ----------------------------

% Restricción para fijar los valores del sudocu actual
constraint forall(i, j in R where puzzle[i, j] != 0)(s[i, j] = puzzle[i, j]);

% Restricción para que todos los valores de la misma fila sean diferentes
constraint forall(i in R)(alldifferent([s[i, j] | j in R]));

% Restricción para que todos los valores de la misma fila sean diferentes
constraint forall(j in R)(alldifferent([s[i, j] | i in R]));

% Restricción para que todos los cuadrados 3*3 no contengan repetidos
constraint forall(i in 1..3, j in 1..3)(alldifferent([s[((3*i)-2) + di, ((3*j)-2) + dj] | di in 0..2, dj in 0..2]));

solve satisfy;

