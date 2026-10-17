include "globals.mzn";

enum Women = {Ana, Marta, Patricia};
enum Men = {Carlos, Marco, Juan};

array[Women, Men] of int: wrank = [|1, 2, 3, |3, 2, 1, |3, 1, 2 |];
array[Men, Women] of int: mrank = [|2, 1, 3, |1, 2, 3, |1, 3, 2 |];

%Escribir el código a partir de aquí

array[Men] of var Women: wife;
array[Women] of var Men: husband;

% Evita inconsistencias en los rankings: si Ana con Juan, Juan con Ana
constraint inverse(husband, wife);

% Si hombre m prefiere más a w que su actual -> entonces mujer w debe preferir hombre m
constraint forall(m in Men, w in Women)
  (mrank[m, w] < mrank[m, wife[m]] -> wrank[w, husband[w]] < wrank[w, m]);

% Si mujer w prefiere más a m que su actual -> entonces hombre m debe preferir mujer w
constraint forall(m in Men, w in Women)
  (wrank[w, m] < wrank[w, husband[w]] -> mrank[m, wife[m]] < mrank[m, w]);
  
% obj_men = suma de hombres que están con su mujer favorita  
var int: obj_men = sum(m in Men where mrank[m, wife[m]] = 1)(1);
% obj_women = suma de mujeres que están con su hombre favorito
var int: obj_women = sum(w in Women where wrank[w, husband[w]] = 1)(1);

solve maximize obj_men;

output["wife: ", show(wife), "\n", "husband: ", show(husband), "\n", "obj_men: ", show(obj_men), "\n", "obj_women: ", show(obj_women), "\n"];


