include "globals.mzn";
int: numCities;      %número de ciudades
set of int: City = 1..numCities; 
int: maxAllowedEdge;     % máxima distancia permitida de un trayecto del recorrido

% Distancia entre ciudades 
% -1 significa que no hay conexión directa
array[City,City] of int: distance; 

% Carreteras prohibidas
int: num_forbidden_edges;
array[1..num_forbidden_edges, 1..2] of City : forbidden_edges;

output ["succ = \(succ)\nmaxEdge = \(maxEdge)\n"];

% Introducir el codigo a partir de aqui ------------------------------------
