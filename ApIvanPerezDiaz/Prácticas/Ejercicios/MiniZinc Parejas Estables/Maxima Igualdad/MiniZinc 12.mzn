include "globals.mzn";

enum Women = {Ana, Marta, Patricia};
enum Men = {Carlos, Marco, Juan};

array[Women, Men] of int: wrank = [|1, 2, 3, |3, 2, 1, |3, 1, 2 |];
array[Men, Women] of int: mrank = [|2, 1, 3, |1, 2, 3, |1, 3, 2 |];

%Escribir el código a partir de aquí

array[Women] of var Men: husband;
array[Men] of var Women: wife;

constraint inverse(husband, wife);

constraint forall(m in Men, w in Women)
  (mrank[m, w] < mrank[m, wife[m]] -> wrank[w, husband[w]] < wrank[w, m]);
 
constraint forall(m in Men, w in Women)
  (wrank[w, m] < wrank[w, husband[w]] -> mrank[m, wife[m]] < mrank[m, w]);
  
var int: obj_men = sum(m in Men where mrank[m, wife[m]] = 1)(1);
var int: obj_women = sum(w in Women where wrank[w, husband[w]] = 1)(1);

solve minimize abs(obj_women - obj_men);

output["wife: ", show(wife), "\n", "husband: ", show(husband), "\n", "obj_men: ", show(obj_men), "\n", "obj_women: ", show(obj_women), "\n"];