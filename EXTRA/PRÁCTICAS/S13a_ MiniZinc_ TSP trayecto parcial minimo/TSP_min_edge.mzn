%TSP trayecto parcial mínimo

include "globals.mzn";
int: numCities;          % número de ciudades
set of int: City = 1..numCities; 
int: maxAllowedEdge;     % máxima distancia permitida de un trayecto del recorrido

% distancia entre ciudades 
% -1 significa que no hay conexión directa
array[City,City] of int: distance; 

% Introducir el codigo a partir de aqui ------------------------------------------

% Variables de decisión
array[City] of var City: succ;  % sucesor de cada ciudad
array[City] of var 0..maxAllowedEdge: edgeWeight;  % peso de cada arista usada
var 0..maxAllowedEdge: maxEdge;  % mayor distancia usada en el circuito

% Todas las ciudades deben formar un solo ciclo
constraint circuit(succ);

% Solo se pueden usar aristas válidas (distancia >= 0)
constraint
  forall(i in City) (
    let {
      var City: j = succ[i]
    } in
      distance[i,j] >= 0 /\
      edgeWeight[i] = distance[i,j]
  );

% El máximo de los trayectos parciales
constraint maxEdge = max(edgeWeight);

% No se permiten trayectos mayores al máximo permitido
constraint maxEdge <= maxAllowedEdge;

% Optimización: minimizar el trayecto más largo
solve minimize maxEdge;

output["succ = array1d(1..", show(numCities), show(succ), ");",  "\nmaxEdge = ", show(maxEdge)];
