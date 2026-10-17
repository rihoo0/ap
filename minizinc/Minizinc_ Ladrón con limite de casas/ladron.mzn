int: n;
int: x;
array[1..n] of int: value;

% Introduce tu código a partir de esta línea -------------------------
array[1..n] of var 0..1: taken;

%RESTRICCIÓN NO SE PUEDEN ROBAR CASAS CONSECUTIVAS
constraint forall(i in 1..n - 1)(
    taken[i] + taken[i + 1] <= 1
);

%RESTRICCIÓN NO SE DEBE PASAR DEL LIMITE DE CASAS ROBADAS
constraint sum(taken) <= x;

%VALORES OBTENIDOS
var int: max_value = sum(i in 1..n)(taken[i] * value[i]);

solve maximize max_value;

output["taken = ", show(taken), "\ntotal_value = ", show(max_value)]






