int: n;
array[1..n] of int: value;

%Introduzca el código a partir de esta línea
array[1..n] of var 0..1: robar;

constraint forall(i in 1..n-1)(robar[i] + robar[i+1] < 2);

var int: x = sum(i in 1..n)(robar[i] * value[i]);

solve maximize x;

output["taken = ", show(i in 1..n)(robar[i]), "\n", "max_value = ", show(x)];