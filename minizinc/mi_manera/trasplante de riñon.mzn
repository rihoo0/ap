include "globals.mzn";
% 1. VARIABLE: x[i] es el receptor elegido para el donante i
% 2. REGLA ÚNICA: Que no se repitan los receptores
% 3. EL FILTRO: Solo permitimos si la compatibilidad es mayor a 0
% 4. OBJETIVO: Sumar los puntos de esa tabla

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
array[PARTICIPANTS] of COLOR: donor_categories;%categorias de los donantes
array[PARTICIPANTS] of COLOR: recipient_categories;%categorias de los receptores


% ------------------------------------ Resuelve el ejercicio a partir de aqui
array[PARTICIPANTS] of var PARTICIPANTS: receptores;
array[PARTICIPANTS] of var PARTICIPANTS: donadores;
constraint all_different(receptores);
constraint all_different(donadores);
constraint forall(i in 1..n)(compatibility[donor_categories[donadores[i]], recipient_categories[receptores[i]]] > 0);
var int: compatibilidad = sum(i in 1..n)(compatibility[donor_categories[donadores[i]], recipient_categories[receptores[i]]]);

solve maximize compatibilidad;