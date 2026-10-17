include "globals.mzn";

int: min_energy;
int: min_protein;
int: max_salt;
int: max_fat;

set of FOOD: desserts;
set of FOOD: mains;
set of FOOD: sides;
enum FEATURE = { name, energy, protein, salt, fat, cost};
enum FOOD;
array[FOOD, FEATURE] of int: dd;

set of FOOD: special_foods;
int: max_special_foods;
int: num_main;                                 % Número de platos principales

array[FEATURE, 1..num_main] of var int: main;  % Ahora es una matriz
array[FEATURE] of var int: side;
array[FEATURE] of var int: dessert;
var 0..infinity: budget;

output [
  if i = 1 then "main= " else ", " endif ++
    show(to_enum(FOOD, main[name,i]))
  | i in 1..num_main
];

output [" side = ", show(to_enum(FOOD,side[name])),
        ", dessert = ", show(to_enum(FOOD,dessert[name])),
        ", cost = ", show(budget), "\n"];

% Escribe el código a partir de aquí ---------------------------------------
constraint forall(i in 1..num_main)(
    main[name, i] in mains
);
constraint side[name] in sides;
constraint dessert[name] in desserts;

constraint forall(i in 1..num_main)(
    table(col(main, i), dd)
);

constraint table(side, dd);
constraint table(dessert, dd);

%suma de variables de energia, proteina, sal, y fat, de main
var int: m_e = sum(i in 1..num_main)(main[energy, i]);
var int: m_p = sum(i in 1..num_main)(main[protein, i]);
var int: m_s = sum(i in 1..num_main)(main[salt, i]);
var int: m_f = sum(i in 1..num_main)(main[fat, i]);
var int: m_c = sum(i in 1..num_main)(main[cost, i]);

constraint m_e + side[energy] + dessert[energy] >= min_energy;
constraint m_p + side[protein] + dessert[protein] >= min_protein;
constraint m_s + side[salt] + dessert[salt] <= max_salt;
constraint m_f + side[fat] + dessert[fat] <= max_fat;
constraint budget = m_c + side[cost] + dessert[cost];

var int: controlador = sum(i in special_foods where forall(j in 1..num_main)(i = main[name, j]) \/ i = side[name] \/ i = dessert[name])(1);
constraint controlador <= max_special_foods;

constraint forall(i in 1..num_main)(
    all_different(main[i, ])
);

solve minimize budget;
