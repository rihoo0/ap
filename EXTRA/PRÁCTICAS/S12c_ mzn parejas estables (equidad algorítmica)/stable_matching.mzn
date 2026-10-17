include "globals.mzn";

%enum Women;
%enum Men;
enum Women = {Maria, Ana, Lucia};
enum Men = {Carlos, Marco, Juan};

%array[Women, Men] of int: wrank;
%array[Men, Women] of int: mrank;
array[Women, Men] of int: wrank= [|1, 2, 3, |3, 2, 1, |2, 3, 1 |];
array[Men, Women] of int: mrank= [|2, 1, 3, |1, 2, 3, |1, 3, 2 |];

%Escribir el código a partir de aquí

array[Men] of var Women: wife;
array[Women] of var Men: husband;

%RESTRICCIÓN TODAS LAS ESPOSAS Y MARIDOS DEBEN SER DIFERENTES
constraint forall(m in Men)(husband[wife[m]] = m);
constraint forall(w in Women)(wife[husband[w]] = w);

array [Men] of var int: taken;
array [Women] of var int: taken_w;

var int: take_men = sum(i in Men where taken[i] = 1)(taken[i]);
var int: take_woman = sum(i in Women where taken_w[i] = 1)(taken_w[i]);

constraint forall(i in Men, w in Women)(
     mrank[i, wife[i]] <= wrank[w, husband[w]]-> taken[i] = mrank[i, wife[i]] 
);

constraint forall(w in Women, i in Men)(
    mrank[i, wife[i]] <= wrank[w, husband[w]]-> taken_w[w] = wrank[w, husband[w]] 
);

%SOLVE PARA HOMBRES solve minimize sum(taken); 
%SOLVE PARA MUJERES solve minimize sum(taken_w);
solve maximize take_men + take_woman;
output["wife:", show(wife), "\nhusband:", show(husband), "\nobj_men:", show(take_men),           "\nobj_women:", show(take_woman)];