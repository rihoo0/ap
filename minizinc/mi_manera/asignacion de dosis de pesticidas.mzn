% Use this editor as a MiniZinc scratch book
include "globals.mzn";

% Número de parcelas
int: N;

% Rango de las dosis permitidas
int: min_dosis = 1;
int: max_dosis = 30;

% Salida
output ["Dosis para cada parcela: \(dosis_cada_parcela) suma =\(suma))"];
%Hacer a partir de aqui
array[1..N] of var min_dosis..max_dosis: dosis_cada_parcela;
constraint all_different([dosis_cada_parcela[i] | i in 1..N]);
constraint forall(i in 1..N-2)(dosis_cada_parcela[i+1] != (dosis_cada_parcela[i] + dosis_cada_parcela[i+2])div(2));
constraint forall(i in 1..N)(
sum(j in 1..N div(2) where N mod 2==0)(dosis_cada_parcela[j]) < sum(x in (N div 2)+1.. N where N mod 2==0)(dosis_cada_parcela[x])
  );
var int: suma = sum(dosis_cada_parcela);
solve minimize suma;

