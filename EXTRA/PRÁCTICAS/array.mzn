int: n;

%Introduzca el código a partir de esta línea

array [1..n] of var 1..9: lista; 


constraint forall(i, j in 1..n where i < j)(lista[i] <= lista[j]);

var int: suma;
constraint suma = sum(i in 1..n)(lista[i]);

constraint suma = product(j in 1..n)(lista[j]);

solve maximize suma;

output["x = array1d(1..", show(n), ", ", show(lista),")"];