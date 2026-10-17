%TSP Trayecto total mínimo

include "globals.mzn";
int: numCities;          % número de ciudades
set of int: City = 1..numCities; 
int: maxAllowedEdge;     % máxima distancia permitida de un trayecto del recorrido

% distancia entre ciudades 
% -1 significa que no hay conexión directa
array[City,City] of int: distance; 

output ["succ = \(succ)\ntotal_distance = \(total_distance)"];

% Introducir el codigo a partir de aqui ------------------------------------
