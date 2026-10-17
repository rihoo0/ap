include "globals.mzn";

% Número de donantes/receptores
int: n;
set of int: PARTICIPANTS = 1..n;

% Enumerado para las categorías (colores)
enum COLOR = {Azul, Naranja, Verde, Rojo};

% Matriz fija de compatibilidad (4x4) para los colores
array[COLOR, COLOR] of int: compatibility = [|
    100,  50,  20,   0 | % Azul
     50, 100,   0,  70 | % Naranja
     20,   0, 100,  60 | % Verde
      0,  70,  60, 100 | % Rojo
|];

% Categorías de los donantes y receptores
array[PARTICIPANTS] of COLOR: donor_categories;
array[PARTICIPANTS] of COLOR: recipient_categories;

%-------------------
array[1..n] of var 1..n: receptores;
array[1..n] of var int:comp_indv;
constraint forall(i in 1..n)(comp_indv[i] = compatibility[donor_categories[i], recipient_categories[receptores[i]]]);
constraint all_different(receptores);

constraint forall(i in 1..n)(comp_indv[i] > 0);
var int:suma_total = sum(comp_indv);
solve maximize suma_total;
output["suma total es \(suma_total)\n \(receptores)\n \(comp_indv)"];