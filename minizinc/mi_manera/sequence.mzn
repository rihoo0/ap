
% SEQUENCE
%Se quiere construir una secuencia de números enteros de longitud fija.
%La secuencia tiene n = 5 posiciones.
%Cada elemento de la secuencia puede tomar valores enteros entre 0 y 3, ambos inclusive.
%Restricciones:
%El primer valor de la secuencia debe ser 0.

%El último valor de la secuencia debe ser 3.

%Restricción entre elementos consecutivos

%Para cualquier par de posiciones consecutivas, la suma de sus valores no puede superar 3.

%Restricción en posiciones múltiplos de 3

%En todas las posiciones cuyo índice sea múltiplo de 3, el valor debe ser mayor o igual que 2.

%Objetivo:
%Maximizar la suma total de los valores de la secuencia.
int : n = 5;    %Parametro para definir tamaño del array 
array [1..n] of var 0..3: sequence;    %Array segun condiciones

constraint sequence[1] =0;
constraint sequence[n] =3;
constraint forall(i in 1.. n-1)(sequence[i] + sequence[i+1] <= 3);
constraint forall(i in 1.. n where i mod 3 == 0)(sequence[i] > 2);
var int: suma = sum(sequence);
solve maximize suma;
output["Secuencia = \(sequence)\n Suma = \(suma)"];