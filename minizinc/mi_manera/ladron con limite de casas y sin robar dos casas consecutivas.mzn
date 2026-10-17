% Use this editor as a MiniZinc scratch book
int: n;
int: x; %numero maximo de casas que puedes robar
array[1..n] of int: value;
%Escribir el code a partir de aqui
array[1..n] of var 0..1: taken;
var int: total_value;

constraint forall(i in 1..n-2)(taken[i] + taken[i+1] + taken[i+2] <= 1);% esto seri ala condicion en el caso de que si robas una casa no puedas robar las dos siguientes casas, en el caso normal seria quitandole el taken[i+2] y poniendole en el rango i in 1..n-1
constraint sum(i in 1..n where taken[i]==1)(1) <= x;
total_value = sum(i in 1..n where taken[i]==1)(value[i]);

solve maximize total_value;