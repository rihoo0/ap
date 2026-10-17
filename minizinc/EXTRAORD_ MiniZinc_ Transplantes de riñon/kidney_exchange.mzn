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

% ------------------------------------ Resuelve el ejercicio a partir de aqui

%ESPECIFICAMOS LA SALIDA DEL PROGRAMA
output["Compatibilidad total: ", show(compatibilidad), "\nEmparejamiento: ", show(taken)];

%DECLARAMOS LAS VARIABLES A USAR
var int: compatibilidad = sum(p in PARTICIPANTS)(compatibility[donor_categories[p], recipient_categories[p]]);
array [PARTICIPANTS] of var PARTICIPANTS: taken;

constraint all_different(taken);
solve maximize compatibilidad;
















