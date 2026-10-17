int: N_TRANS = 30;
int: N = 5;
array[1..N_TRANS, 1..3] of int: transiciones = array2d(1..N_TRANS, 1..3, [
    1, 3, 2,
    1, 5, 3,
    1, 1, 1,
    1, 2, 1,
    1, 4, 1,
    1, 6, 1,

    2, 3, 3,
    2, 4, 3,
    2, 5, 3,
    2, 6, 3,
    2, 1, 4,
    2, 2, 4,

    3, 6, 4,
    3, 2, 2,
    3, 1, 1,
    3, 3, 1,
    3, 4, 1,
    3, 5, 1,

    4, 4, 5,
    4, 5, 5,
    4, 6, 5,
    4, 1, 6,
    4, 2, 6,
    4, 3, 6,

    5, 1, 7,
    5, 2, 7,
    5, 3, 7,
    5, 4, 7,
    5, 5, 7,
    5, 6, 7
]);
set of int: Valores = 1..6;
set of int: Estados = 1..7;
%Escribir aqui
array[1..N] of var Valores: numeros_dado;
array[0..N] of var Estados: cada_estado;
constraint cada_estado[0] = 1;
constraint cada_estado[N] = 5;
constraint forall(i in 1..N)(table([cada_estado[i-1], numeros_dado[i], cada_estado[i]], transiciones));

solve satisfy;