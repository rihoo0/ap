include "globals.mzn";
include "table.mzn";

int: min_energy = 3300;
int: min_protein = 500;
int: max_salt = 180;
int: max_fat = 320;

enum FOOD = {icecream, banana, chocolatecake, lasagna, steak, rice, chips, brocolli, beans, spaghetti, mashedpotato};

enum FEATURE = {name, energy, protein, salt, fat, cost};

set of FOOD: desserts = {icecream, banana, chocolatecake};
set of FOOD: mains = {lasagna, steak, rice};
set of FOOD: sides = {chips, brocolli, beans};

array[FOOD, FEATURE] of int: dd = [|icecream, 1200, 50, 10, 120, 400
                                   |banana, 800, 120, 5, 20, 120
                                   |chocolatecake, 2500, 400, 20, 100, 600
                                   |lasagna, 3000, 200, 100, 250, 450
                                   |steak, 1800, 800, 50, 100, 1200
                                   |rice, 1200, 50, 5, 20, 100
                                   |chips, 2000, 50, 200, 200, 250
                                   |brocolli, 700, 100, 10, 10, 125
                                   |beans, 1900, 250, 60, 90, 150 
                                   |spaghetti, 3200, 150, 30, 20, 750,
                                   |mashedpotato, 1200, 100, 50, 50, 800
                                   |];

set of FOOD: special_foods = {icecream, chocolatecake, spaghetti, mashedpotato, banana};
int: max_special_foods = 2;
int: num_main;                                 % Número de platos principales

array[FEATURE, 1..num_main] of var int: main;  % Ahora es una matriz
array[FEATURE] of var int: side;
array[FEATURE] of var int: dessert;
var 0..infinity: budget;

output [
  if i = 1 then "main = " else ", " endif ++
    show(to_enum(FOOD, main[name,i]))
  | i in 1..num_main
];

output [" side = ", show(to_enum(FOOD,side[name])),
        ", dessert = ", show(to_enum(FOOD,dessert[name])),
        ", cost = ", show(total_cost), "\n"];

% Escribe el código a partir de aquí ---------------------------------------

var int: total_cost = sum(i in 1..num_main)(main[cost, i]) + side[cost] + dessert[cost];

var int: total_energy = sum(i in 1..num_main)(main[energy, i]) + side[energy] + dessert[energy];

var int: total_fat = sum(i in 1..num_main)(main[fat, i]) + side[fat] + dessert[fat];

var int: total_protein = sum(i in 1..num_main)(main[protein, i]) + side[protein] + dessert[protein];

var int: total_salt = sum(i in 1..num_main)(main[salt, i]) + side[salt] + dessert[salt];

var int: total_special = sum(i in 1..num_main)(bool2int(main[name, i] in special_foods)) + (bool2int(side[name] in special_foods)) + (bool2int(dessert[name] in special_foods));

constraint total_cost <= budget;
constraint total_energy >= min_energy;
constraint total_salt <= max_salt;
constraint total_fat <= max_fat;
constraint total_protein >= min_protein;
constraint total_special <= max_special_foods;

constraint forall(i in 1..num_main)(main[name, i] in mains);
constraint side[name] in sides;
constraint dessert[name] in desserts;

constraint forall(i in 1..num_main)(alldifferent(main[i, ..]));
constraint forall(j in 1..num_main)(alldifferent(main[.., j]));

solve satisfy;





