int: n = 5;
array[1..n] of int: value = [3,10,3,1,2];

%Introduzca el código a partir de esta línea

var int: suma = sum(i in 1..n where taken[i] = 1)(value[i]);

array [1..n] of var 0..1: taken;

constraint forall(i in 1..n - 1)(
    taken[i] + taken[i + 1] <= 1
);

solve maximize suma;

output["taken= ", show(taken), "\ntotal_value= ", show(suma)];